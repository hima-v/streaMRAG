"""--transfer-from <archive>/<node>: a new archive's root node starts from another archive's node
(its memory strategy AND meta harness, unchanged), e.g. an evolved DisasterVQA node scored on M3-Bench."""
from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

import streamrag.meta.archive as A
from scripts import run_experiment as runner
from streamrag.meta.archive import Archive, Node, text_id

S_TEXT = "Keep one line per object with its latest location.\nDrop small talk."
H_TEXT = "When revising the strategy, look at wrong answers first."


class Log:
    def __init__(self):
        self.msgs, self.node, self.stream = [], None, None

    def __call__(self, msg):
        self.msgs.append(msg)


@pytest.fixture
def out(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "OUTPUT_DIR", tmp_path)
    monkeypatch.setattr(A, "OUTPUT_DIR", tmp_path)
    src = Archive("disastervqa", "qwen_population")
    for nid, s in ((0, "seed strategy"), (19, S_TEXT)):
        n = Node(nid, None if nid == 0 else 0, "disastervqa", "len10", 512, text_id(s), text_id(H_TEXT),
                 {"memory_strategy": "dynamic", "meta_harness": "dynamic"}, {"kind": "meta"},
                 scores={"esqa_mean": 0.28}, models={"memory_agent": "qwen2-vl-7b", "profile": "minimal"})
        src.save(n, s, H_TEXT)
    return tmp_path


def test_resolve_by_archive_name_and_with_dataset(out):
    t = runner.resolve_transfer("qwen_population/19")
    assert t["from"] == "disastervqa/qwen_population/19"
    assert t["strategy"].strip() == S_TEXT and t["harness"].strip() == H_TEXT
    assert t["source_score"] == 0.28 and t["source_memory_agent"] == "qwen2-vl-7b"
    assert runner.resolve_transfer("disastervqa/qwen_population/19")["strategy"] == t["strategy"]


@pytest.mark.parametrize("spec, msg", [
    ("qwen_population", "expects <archive>/<node>"),
    ("qwen_population/x", "expects <archive>/<node>"),
    ("nope/3", "not found"),
    ("qwen_population/7", r"has no node 7 \(nodes \[0, 19\]\)"),
])
def test_bad_specs_fail_early(out, spec, msg):
    with pytest.raises(SystemExit, match=msg):
        runner.resolve_transfer(spec)


def test_same_archive_name_in_two_datasets_needs_the_dataset(out):
    other = Archive("m3bench", "qwen_population")
    n = Node(19, None, "m3bench", "w120", 512, "a", "b", {}, {"kind": "seed"})
    other.save(n, "other strategy", "other harness")
    with pytest.raises(SystemExit, match="several datasets"):
        runner.resolve_transfer("qwen_population/19")
    assert runner.resolve_transfer("m3bench/qwen_population/19")["strategy"].strip() == "other strategy"


def test_root_node_gets_strategy_and_harness_of_the_source_node(out, monkeypatch):
    stream = {"stream_id": "m3r-v", "n_steps": 3, "questions": [{}] * 10}
    monkeypatch.setattr(runner, "list_streams", lambda ds, pool: ["m3r-v.json"])
    monkeypatch.setattr(runner, "load_stream", lambda p, modality=None: stream)
    monkeypatch.setattr(runner, "select_streams", lambda pool, *a: pool)
    monkeypatch.setattr(runner, "write_streams_md", lambda d, chosen, setup: d / "evaluation_streams.md")
    setup = {"dataset": "m3bench", "experiment": "transfer5", "profile": "minimal_v2", "budget": 512, "pool": "w120",
             "stream_length": None, "n_streams": "all", "stream_selection": "random", "selection_seed": 0,
             "streams": [], "memory_strategy": "dynamic", "meta_harness": "dynamic",
             "transfer_from": "qwen_population/19"}
    roles = {"memory_agent": "nemotron-12b-vl", "meta_agent": "m", "answering_agent": "a", "evaluator": "e"}
    log = Log()
    arch = Archive("m3bench", "m3_transfer")
    node = runner.create_root(arch, setup, roles, log)
    assert arch.strategy(0).strip() == S_TEXT and arch.harness(0).strip() == H_TEXT
    assert node.strategy_id == text_id(arch.strategy(0)) and node.harness_id == text_id(arch.harness(0))
    assert node.created_by["kind"] == "transfer" and node.created_by["from"] == "disastervqa/qwen_population/19"
    assert "strategy" not in node.created_by and node.created_by["source_score"] == 0.28
    saved = json.loads((arch.dir / "archive.json").read_text())[0]
    assert saved["created_by"]["kind"] == "transfer" and saved["models"]["experiment"]["transfer_from"]
    assert any("created root node 0 from node disastervqa/qwen_population/19" in m for m in log.msgs)
    assert any("warning" in m and "qwen2-vl-7b" in m for m in log.msgs)      # memory agent differs from source


def _args(**kw):
    base = {k: None for k in runner.OVERRIDABLE}
    base.update(dataset="m3bench", config=None, experiment="transfer5", iterations=None,
                memory_method=None, eviction_policy=None, reject_duplicates=None)
    base.update(kw)
    return SimpleNamespace(**base)


def test_setup_keeps_transfer_from_and_rejects_bad_combinations():
    setup = runner.load_setup(_args(transfer_from="qwen_population/19"))
    assert setup["transfer_from"] == "qwen_population/19"
    assert setup["memory_agent"] == "qwen2-vl-7b" and setup["reject_duplicates"] is True
    with pytest.raises(SystemExit, match="either transfer_from or seed_strategy"):
        runner.load_setup(_args(transfer_from="qwen_population/19", seed_strategy="strategies/seeds/nli_prompt.md"))
    with pytest.raises(SystemExit, match="needs memory_method=agent"):
        runner.load_setup(_args(experiment="transfer5_fifo", transfer_from="qwen_population/19"))
