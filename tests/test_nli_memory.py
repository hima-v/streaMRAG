"""NLI-guided memory baseline: relations, temporal gate, eviction protection, pass output, runner wiring."""
import json
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from PIL import Image

from scripts import run_experiment as runner
from streamrag.baselines import nli_memory as nm
from streamrag.baselines.nli_memory import Fact, NLIMemory, parse_facts, run_nli_pass

CONTRA = {("flooded", "clear"), ("clear", "flooded"), ("intact", "collapsed"), ("collapsed", "intact")}


class FakeNLI:
    """Entailment for identical values, contradiction for the known opposite pairs, else neutral."""

    def predict(self, pairs):
        out = []
        for p, h in pairs:
            pv, hv = p.rsplit(" is ", 1)[1].rstrip("."), h.rsplit(" is ", 1)[1].rstrip(".")
            ps, hs = p.rsplit(" is ", 1)[0], h.rsplit(" is ", 1)[0]
            if p == h:
                out.append({"entailment": 0.9, "neutral": 0.05, "contradiction": 0.05})
            elif ps == hs and (pv, hv) in CONTRA:
                out.append({"entailment": 0.05, "neutral": 0.05, "contradiction": 0.9})
            else:
                out.append({"entailment": 0.05, "neutral": 0.9, "contradiction": 0.05})
        return out


def fact(value, t, item="E01", thing="road", attr="condition", certain=True):
    return Fact(thing, attr, value, item, t, f"t+{int(t)}s", certain)


@pytest.fixture(autouse=True)
def word_tokens(monkeypatch):
    """Count memory tokens as words (no tokenizer download in unit tests)."""
    monkeypatch.setattr("streamrag.memory.agent.count_tokens", lambda s: len(s.split()))


def test_add_then_reinforce_adds_source_not_a_line():
    m = NLIMemory(10_000, FakeNLI())
    m.update([fact("flooded", 0, "E01")])
    log = m.update([fact("flooded", 60, "E02")])
    assert log[0]["relation"] == "reinforce"
    assert len(m.entries) == 1
    assert m.entries[0].sources == ["E01", "E02"] and m.entries[0].support == 2


class OneWayNLI(FakeNLI):
    """Like the real model: "completely flooded" entails "flooded", but not the other way round."""

    def predict(self, pairs):
        return [{"entailment": 0.95, "neutral": 0.05, "contradiction": 0.0}
                if p.endswith("completely flooded.") and h.endswith(" flooded.") and "completely" not in h
                else r for (p, h), r in zip(pairs, super().predict(pairs))]


def test_more_specific_value_reinforces_via_backward_entailment():
    m = NLIMemory(10_000, OneWayNLI())
    m.update([fact("flooded", 0, "E01")])
    log = m.update([fact("completely flooded", 60, "E02")])
    assert log[0]["relation"] == "reinforce" and len(m.entries) == 1


def test_unrelated_thing_is_added():
    m = NLIMemory(10_000, FakeNLI())
    m.update([fact("flooded", 0)])
    log = m.update([fact("collapsed", 0, "E02", thing="building")])
    assert log[0]["relation"] == "add" and len(m.entries) == 2


def test_contradiction_later_is_state_change_and_keeps_history():
    m = NLIMemory(10_000, FakeNLI(), tau_seconds=1800)
    m.update([fact("flooded", 0, "E01")])
    log = m.update([fact("clear", 3600, "E02")])
    assert log[0]["relation"] == "state_change"
    old, new = m.entries
    assert old.status == "closed" and old.until == "t+3600s" and "until t+3600s" in old.text()
    assert new.status == "active" and new.linked == [old.id] and "since t+3600s" in new.text()
    assert m.current_ids() == {new.id}


def test_contradiction_at_same_time_is_conflict_and_both_kept():
    m = NLIMemory(10_000, FakeNLI(), tau_seconds=1800)
    m.update([fact("flooded", 0, "E01")])
    log = m.update([fact("clear", 60, "E02")])
    assert log[0]["relation"] == "conflict"
    a, b = m.entries
    assert a.status == b.status == "conflict"
    assert a.linked == [b.id] and b.linked == [a.id]
    assert all(e.text().startswith("CONFLICT") for e in m.entries)


def test_uncertain_report_conflicts_even_when_later():
    m = NLIMemory(10_000, FakeNLI(), tau_seconds=1800)
    m.update([fact("flooded", 0, "E01")])
    log = m.update([fact("clear", 7200, "E02", certain=False)])
    assert log[0]["relation"] == "conflict"


def test_eviction_order_protects_current_state_history_and_conflicts():
    m = NLIMemory(10_000, FakeNLI(), tau_seconds=1800)
    m.update([fact("flooded", 0, "E01")])                                  # -> closed history
    m.update([fact("clear", 3600, "E02")])                                 # current road state
    m.update([fact("intact", 0, "E03", thing="building")])                 # conflict pair
    m.update([fact("collapsed", 60, "E04", thing="building")])
    m.update([fact("orange", 100, "E05", thing="sky", attr="color")])      # current, seen once
    m.update([fact("red", 50, "E06", thing="sky", attr="color")])          # non-current one-off (older t_last)
    cur = m.current_ids()
    tiers = {e.value: m.tier(e, cur) for e in m.entries}
    assert tiers["red"] < tiers["flooded"] < tiers["orange"] < tiers["intact"]
    assert tiers["clear"] == tiers["orange"]                               # both current, seen once
    assert tiers["intact"] == tiers["collapsed"] == max(tiers.values())

    m.budget = m.memory().tokens({}) - 1                                   # force exactly one eviction
    evicted = m.enforce_budget({})
    assert len(evicted) == 1 and "= red" in evicted[0]["text"] and evicted[0]["tier"] == 0


def test_evicting_a_conflict_partner_resolves_the_survivor():
    m = NLIMemory(10_000, FakeNLI())
    m.update([fact("flooded", 0, "E01"), fact("clear", 60, "E02")])
    first, second = m.entries
    m.entries.remove(first)
    first.t_last = -1                      # make it the eviction choice once re-inserted
    m.entries.insert(0, first)
    m.budget = m.memory().tokens({}) - 1
    m.enforce_budget({})
    assert m.entries == [second]
    assert second.status == "active" and second.linked == [] and not second.text().startswith("CONFLICT")


def test_budget_is_respected_after_update():
    m = NLIMemory(40, FakeNLI())
    for i in range(12):
        m.update([fact(f"value{i}", i * 10, f"E{i:02d}", thing=f"thing{i}")])
        m.enforce_budget({})
        assert m.memory().tokens({}) <= 40


def test_parse_facts_normalises_dedupes_and_caps():
    raw = ('noise {"facts": [{"thing": "Road", "attribute": "Condition", "value": "Flooded!", "certain": true},'
           '{"thing": "road", "attribute": "condition", "value": "flooded"},'
           '{"thing": "", "attribute": "x", "value": "y"},'
           '{"thing": "people", "attribute": "activity", "value": "wading", "certain": "false"},'
           '{"thing": "sky", "attribute": "color", "value": "grey"}]}')
    fs = parse_facts(raw, {"item_id": "E03", "t": 120, "time_str": "2017-09-19 17:03 UTC"}, max_facts=4)
    assert [(f.thing, f.attribute, f.value) for f in fs] == [("road", "condition", "flooded"),
                                                            ("people", "activity", "wading")]
    assert fs[1].certain is False and fs[0].item_id == "E03" and fs[0].t == 120.0
    assert parse_facts("not json", {"item_id": "E01", "time_str": "x"}, 6) == []


def test_run_nli_pass_writes_answerable_memory(tmp_path):
    img = tmp_path / "p.jpg"
    Image.new("RGB", (8, 8)).save(img)
    stream = {"stream_id": "s", "items": [
        {"item_id": "E01", "step": 1, "t": 0, "time_str": "16:33", "frames": [{"path": str(img)}]},
        {"item_id": "E02", "step": 2, "t": 3600, "time_str": "17:33", "frames": [{"path": str(img)}]}]}
    replies = iter(['{"facts": [{"thing": "road", "attribute": "condition", "value": "flooded"}]}',
                    '{"facts": [{"thing": "road", "attribute": "condition", "value": "clear"}]}'])
    vlm = Mock()
    vlm.generate.side_effect = lambda *a, **k: next(replies)
    snaps = run_nli_pass(vlm, FakeNLI(), stream, 1000, tmp_path / "run", progress=lambda m: None)
    assert len(snaps) == 2
    lines = snaps[-1]["lines"]
    assert {tuple(l["sources"]) for l in lines} == {("E01",), ("E02",)}
    assert any("until 17:33" in l["text"] for l in lines)
    log = json.loads((tmp_path / "run" / "memory_log.json").read_text())
    assert log[1]["relations"]["state_change"] == 1 and log[1]["fallback"] is None


def _args(**kw):
    base = {k: None for k in runner.OVERRIDABLE}
    base.update(dataset="disastervqa", config=None, experiment=None, iterations=None,
                memory_method=None, eviction_policy=None)
    base.update(kw)
    return SimpleNamespace(**base)


def test_nli_experiment_setup():
    setup = runner.load_setup(_args(experiment="short5_qwen_nli"))
    assert setup["memory_method"] == "nli"
    assert setup["nli"]["model"] == "nli-deberta-large" and setup["nli"]["tau_seconds"] == 1800
    assert setup["memory_strategy"] == setup["meta_harness"] == "fixed"


def test_nli_rejects_source_aware_eviction():
    with pytest.raises(SystemExit, match="requires memory_method=agent"):
        runner.load_setup(_args(experiment="short5_qwen_nli", eviction_policy="source_aware"))


def test_memory_passes_dispatches_to_nli(tmp_path, monkeypatch):
    stream = {"stream_id": "s1", "n_steps": 1, "items": [{"item_id": "E01"}]}
    node = SimpleNamespace(node_id=0, dataset="disastervqa", budget=512, models={"profile": "minimal"})
    arch = Mock()
    arch.nodes = {0: node}
    arch.node_dir.return_value = tmp_path
    nli_model, vlm = object(), Mock()
    loaded = []
    monkeypatch.setattr(runner, "eval_streams", lambda n: [stream])
    monkeypatch.setattr(runner, "profile_files", lambda *a: {"memory_frame": "f"})
    monkeypatch.setattr(runner, "load_model", lambda name: loaded.append(name) or nli_model)
    nli_pass = Mock(return_value=[{"step": 1, "tokens": 0, "lines": []}])
    monkeypatch.setattr(runner, "run_nli_pass", nli_pass)
    monkeypatch.setattr(runner, "run_memory_pass", Mock(side_effect=AssertionError("agent pass used")))
    runner.memory_passes(arch, node, vlm, Mock(), memory_method="nli",
                         nli_settings={"model": "nli-deberta-large", "tau_seconds": 60.0})
    assert loaded == ["nli-deberta-large"]
    args, kwargs = nli_pass.call_args
    assert args[:4] == (vlm, nli_model, stream, 512) and kwargs["tau_seconds"] == 60.0
