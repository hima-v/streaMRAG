"""M3-Bench evaluation path: answers from the memory at each question's ask time; scored on
correctness + citation validity only (no evidence judge, no reference facts). Fake models only."""
from __future__ import annotations

import json

import streamrag.eval.judge as J
from streamrag.eval.reports import write_stream_eval_md, write_streams_md
from streamrag.qa.answering import ask_step, run_answer_pass


class CountingEvaluator:
    def __init__(self, answer="correct"):
        self.answer, self.calls, self.n_calls = answer, [], 0

    def answer_verdict(self, q, pred):
        self.calls.append(("answer", pred))
        return {"verdict": self.answer, "reason": "fake"}

    def evidence_verdict(self, *a):
        self.calls.append(("evidence",))
        return {"verdict": "supported", "reason": "fake"}


class EchoAnswerer:
    """Answers with the text of the last memory line and cites it (abstains on empty memory)."""
    def __init__(self):
        self.prompts = []

    def generate(self, prompt, images=None, max_new_tokens=80):
        self.prompts.append(prompt)
        mem = prompt.split("MEMORY", 1)[-1]
        ids = [w for w in mem.split() if w.startswith("m") and w[1:].isdigit()]
        if not ids:
            return json.dumps({"answer": "NOT_ENOUGH_EVIDENCE", "cited": []})
        return json.dumps({"answer": "wardrobe", "cited": [ids[-1]]})


def _q(i, ask_item, ask_time, n=4):
    step = int(ask_item[1:])
    return {"qa_id": f"q{i}", "question": f"(Asked at {ask_time} of the video) Where is it {i}?",
            "original": f"Where is it {i}?", "gold": "In the wardrobe.", "accepted_answers": ["In the wardrobe."],
            "options": None, "format": "open", "qtype": "Multi-Detail Reasoning", "ask_time": ask_time,
            "ask_item": ask_item, "evidence_scope": [f"E{k:02d}" for k in range(1, step + 1)],
            "evidence_source": "dialogue", "answerability": ["not_yet"] * (step - 1) + ["answerable"] * (n - step + 1)}


def _stream(tmp_path):
    img = tmp_path / "k.jpg"
    from PIL import Image
    Image.new("RGB", (8, 8)).save(img)
    items = [{"item_id": f"E{k:02d}", "step": k, "t": 120.0 * (k - 1), "time_str": f"{2 * (k - 1):02d}:00-{2 * k:02d}:00 of the video",
              "source": "robot camera keyframe + dialogue", "text": "", "dialogue": [],
              "frames": [{"path": str(img), "t": 120.0 * k - 60}]} for k in range(1, 5)]
    return {"stream_id": "m3r-v", "dataset": "m3bench", "modality": "frames+dialogue", "n_steps": 4, "items": items,
            "reference_facts": {it["item_id"]: [] for it in items},
            "questions": [_q(1, "E01", "01:18"), _q(2, "E03", "05:10"), _q(3, "E04", "07:00")]}


SNAPS = [  # memory after each step: E01 has nothing, then one line per step
    {"step": 1, "tokens": 0, "lines": []},
    {"step": 2, "tokens": 5, "lines": [{"id": "m1", "sources": ["E02"], "text": "bag put in wardrobe"}]},
    {"step": 3, "tokens": 9, "lines": [{"id": "m1", "sources": ["E02"], "text": "bag put in wardrobe"},
                                       {"id": "m2", "sources": ["E03"], "text": "coat on hanger"}]},
    {"step": 4, "tokens": 9, "lines": [{"id": "m2", "sources": ["E03"], "text": "coat on hanger"},
                                       {"id": "m3", "sources": ["E04"], "text": "mask in drawer"}]},
]


def test_ask_step(tmp_path):
    s = _stream(tmp_path)
    assert [ask_step(s, q) for q in s["questions"]] == [1, 3, 4]
    assert ask_step(s, {"qa_id": "x"}) == 4                       # no ask item (DisasterVQA): last step


def test_each_question_answered_once_from_its_ask_time_snapshot(tmp_path):
    s, vlm = _stream(tmp_path), EchoAnswerer()
    rows = run_answer_pass(vlm, s, SNAPS, tmp_path / "a.json", lambda m: None, at_ask_time=True)
    assert [(r["qa_id"], r["step"]) for r in rows] == [("q1", 1), ("q2", 3), ("q3", 4)]
    assert rows[0]["abstained"]                                   # memory still empty at 01:18
    assert rows[1]["cited_lines"] == ["m2"] and rows[2]["cited_lines"] == ["m3"]
    assert all(r["label"] == "answerable" for r in rows)
    assert len(vlm.prompts) == 3


def test_default_still_answers_every_question_from_given_snapshots(tmp_path):
    s = _stream(tmp_path)
    rows = run_answer_pass(EchoAnswerer(), s, [SNAPS[-1]], tmp_path / "a.json", lambda m: None)
    assert [(r["qa_id"], r["step"]) for r in rows] == [("q1", 4), ("q2", 4), ("q3", 4)]


def _ans(qa, step, pred="wardrobe", cited_items=("E02",), cited_unknown=(), abstained=False):
    return {"step": step, "qa_id": qa, "label": "answerable", "pred": None if abstained else pred,
            "abstained": abstained, "cited_lines": ["m1"], "cited_unknown": list(cited_unknown),
            "cited_items": list(cited_items), "answer_raw": pred}


def test_scoring_without_evidence_judge(tmp_path):
    s, ev = _stream(tmp_path), CountingEvaluator(answer="correct")
    answers = [_ans("q2", 3, cited_items=["E02"]),                 # correct, valid citation
               _ans("q3", 4, cited_items=[]),                      # correct text, no citation -> invalid
               _ans("q1", 1, abstained=True, cited_items=[])]
    rows = J.evaluate(s, SNAPS, answers, ev, tmp_path / "j.json", lambda m: None)
    assert [r["category"] for r in rows] == ["correct", "invalid_citation", "abstained"]
    assert [r["score"] for r in rows] == [1.0, 0.0, 0.0]
    assert rows[0]["evidence_verdict"] == "skipped" and all(r["retained"] is None for r in rows)
    assert ("evidence",) not in ev.calls
    sc = J.summarize(s, rows, [], SNAPS)
    assert sc["retention_final"] is None and sc["correct_count"] == "1/3"
    comb = J.combine({"m3r-v": sc})
    assert comb["retention_final"] is None and comb["esqa_mean"] == round(1 / 3, 4)


def test_wrong_partial_unknown_line_and_future_citation(tmp_path):
    s = _stream(tmp_path)
    rows = J.evaluate(s, SNAPS, [_ans("q2", 3)], CountingEvaluator(answer="incorrect"), tmp_path / "j.json", lambda m: None)
    assert rows[0]["category"] == "wrong_answer"
    rows = J.evaluate(s, SNAPS, [_ans("q2", 3)], CountingEvaluator(answer="partial"), tmp_path / "j.json", lambda m: None)
    assert (rows[0]["category"], rows[0]["score"]) == ("partially_correct", 0.5)
    rows = J.evaluate(s, SNAPS, [_ans("q2", 3, cited_unknown=["m9"])], CountingEvaluator(), tmp_path / "j.json", lambda m: None)
    assert rows[0]["category"] == "invalid_citation"
    rows = J.evaluate(s, SNAPS, [_ans("q2", 3, cited_items=["E04"])], CountingEvaluator(), tmp_path / "j.json", lambda m: None)
    assert rows[0]["category"] == "invalid_citation"              # E04 arrives after the question


def test_disastervqa_still_uses_evidence_judge():
    assert J.evidence_judged({"dataset": "disastervqa"}) and J.evidence_judged({})
    assert not J.evidence_judged({"dataset": "m3bench"})


def test_meta_log_and_reports(tmp_path):
    s = _stream(tmp_path)
    answers = run_answer_pass(EchoAnswerer(), s, SNAPS, tmp_path / "a.json", lambda m: None, at_ask_time=True)
    rows = J.evaluate(s, SNAPS, answers, CountingEvaluator(), tmp_path / "j.json", lambda m: None)
    sc = J.summarize(s, rows, [], SNAPS)
    log = J.build_meta_log(s, rows, SNAPS, [{"step": k, "n_lines": 1, "tokens": 5} for k in range(1, 5)], sc, 512)
    assert "asked during E03" in log and "dataset facts" not in log and "answered from the memory after step 3" in log
    md = write_stream_eval_md(tmp_path, s, SNAPS[-1], answers, rows, sc, 0, 512, SNAPS).read_text(encoding="utf-8")
    assert "### After step 1" in md and "### After step 3" in md and "### After step 4" in md
    assert "no evidence judge" in md and "dataset facts" not in md
    sm = write_streams_md(tmp_path, [s], {"experiment": "transfer5", "dataset": "m3bench", "answer_at": "ask_time"})
    assert "E03 **(asked)**" in sm.read_text(encoding="utf-8")


def test_generated_set_unanswerable_control_retention_and_breakdowns(tmp_path):
    s = _stream(tmp_path)
    for q in s["questions"]:
        q["set"] = "m3"
    gen = {**_q(4, "E04", "07:00"), "qa_id": "v_G01", "set": "generated", "evidence_source": "frames",
           "evidence_items": ["E03"], "evidence_age_min": 4.0}
    ctrl = {**_q(5, "E04", "07:00"), "qa_id": "v_G02", "set": "generated", "evidence_source": "neither",
            "qtype": "unanswerable", "evidence_items": [], "answerability": ["unanswerable"] * 4}
    s["questions"] += [gen, ctrl]
    answers = run_answer_pass(EchoAnswerer(), s, SNAPS, tmp_path / "a.json", lambda m: None, at_ask_time=True)
    assert {a["qa_id"]: a["label"] for a in answers}["v_G02"] == "unanswerable"
    rows = J.evaluate(s, SNAPS, answers, CountingEvaluator(), tmp_path / "j.json", lambda m: None)
    r = {x["qa_id"]: x for x in rows}
    assert (r["v_G02"]["category"], r["v_G02"]["score"]) == ("answered_unanswerable", 0.0)   # echo always answers
    assert r["v_G01"]["retained"] is True and r["q3"]["retained"] is None    # m2 (from E03) still in memory at step 4
    abst = J.evaluate(s, SNAPS, [{**_ans("v_G02", 4, abstained=True), "label": "unanswerable"}],
                      CountingEvaluator(), tmp_path / "j.json", lambda m: None)
    assert (abst[0]["category"], abst[0]["score"]) == ("correct_abstention", 1.0)
    sc = J.summarize(s, rows, [], SNAPS)
    assert sc["retention_final"] == 1.0 and sc["retention_n"] == 1
    assert sc["by_set"]["m3"]["n"] == 3 and sc["by_set"]["generated"]["n"] == 2
    assert sc["by_set"]["generated"]["retention_n"] == 1 and sc["by_set"]["m3"]["retention_n"] == 0
    assert set(sc["by_evidence_source"]) == {"dialogue", "frames", "neither"}
    comb = J.combine({"a": sc, "b": sc})
    assert comb["by_set"]["generated"]["n"] == 4 and comb["retention_final"] == 1.0
    assert comb["by_set"]["m3"]["mean"] == sc["by_set"]["m3"]["mean"]
    md = write_stream_eval_md(tmp_path, s, SNAPS[-1], answers, rows, sc, 0, 512, SNAPS).read_text(encoding="utf-8")
    assert "Score by question set" in md and "E03 (4.0 min)" in md and "none (unanswerable control)" in md
    sm = write_streams_md(tmp_path, [s], {"experiment": "t", "dataset": "m3bench", "answer_at": "ask_time"})
    assert "| generated |" in sm.read_text(encoding="utf-8")
