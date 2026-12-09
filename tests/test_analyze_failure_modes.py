"""Unit tests for the archive-only diagnostics."""

import json

import pytest

from scripts import analyze_failure_modes as analysis


def outcome(label="answerable", category="correct", score=1, abstained=False, **fields):
    return dict(label=label, category=category, score=score, abstained=abstained, **fields)


def test_correct_control_abstention_is_excluded_from_answerable_esqa():
    stats = analysis.question_stats([
        outcome("unanswerable", "correct_abstention", abstained=True),
        outcome("unanswerable", "answered_unanswerable", score=0),
        outcome(score=0.5, category="partially_correct", correctness=0.5),
    ])
    assert stats["esqa"] == 0.5
    assert stats["answerable_esqa"] == 0.5
    assert stats["correct_control_abstentions"] == 1
    assert stats["correct_control_abstention_rate"] == 0.5
    assert stats["incorrect_abstentions"] == 0


def test_answerable_abstention_and_not_yet_abstention_are_distinct():
    stats = analysis.question_stats([
        outcome(category="abstained", score=0, abstained=True),
        outcome("not_yet", "correct_abstention", abstained=True),
    ])
    assert stats["abstentions"] == 2
    assert stats["answerable"] == stats["incorrect_abstentions"] == 1
    assert stats["correct_premature_abstentions"] == 1
    assert stats["attempts"] == 0
    assert stats["full_correctness_given_attempt"] is None


def test_partial_credit_is_separate_from_full_correctness():
    stats = analysis.question_stats([
        outcome(category="partially_correct", score=0.5, correctness=0.5, citation_valid=True),
        outcome(correctness=1, citation_valid=True),
    ])
    assert stats["answerable_points"] == 1.5
    assert stats["attempts"] == stats["adjudicated_attempts"] == 2
    assert stats["full_correctness_given_attempt"] == 0.5
    assert stats["partial_given_attempt"] == 0.5


def test_malformed_nonabstention_is_an_attempt():
    stats = analysis.question_stats([
        outcome(category="wrong_answer", score=0, parsed=False, correctness=0, citation_valid=False),
        outcome(category="evaluator_error", score=0, parsed=True, correctness=None),
    ])
    assert stats["malformed_attempts"] == 1
    assert stats["attempts"] == 2
    assert stats["adjudicated_attempts"] == 1
    assert stats["wrong_attempts"] == 1
    assert stats["evaluator_errors"] == 1


def test_citation_checks_include_failures_hidden_by_wrong_answer_outcome():
    stats = analysis.question_stats([
        outcome(category="invalid_citation", score=0, correctness=1, citation_valid=False),
        outcome(category="wrong_answer", score=0, correctness=0, citation_valid=False),
        outcome(correctness=1, citation_valid=True),
    ])
    assert stats["citation_checks"] == 3
    assert stats["failed_citation_checks"] == 2
    assert stats["scored_invalid_citations"] == 1
    assert stats["correct_attempts"] == 2


def test_unannotated_question_does_not_count_as_evidence_loss():
    result = analysis.trace_evidence([], {1: {"E01"}}, 1)
    stats = analysis.evidence_stats([dict(result, abstained=True)])
    assert result["evidence_state"] == "unannotated"
    assert stats["annotated"] == stats["never_observed"] == 0
    assert stats["unannotated"] == 1
    assert stats["source_coverage"] is None


def test_multiple_supporting_sources_report_any_all_and_each_state():
    trace = analysis.trace_evidence(["E01", "E02", "E03"], {1: {"E01"}, 2: {"E02"}}, 2)
    assert trace["evidence_state"] == "retained"
    assert trace["sources_at_ask"] == ["E02"]
    assert trace["sources_ever_seen"] == ["E01", "E02"]
    assert not trace["all_sources_at_ask"]
    assert trace["source_history"]["E01"]["state"] == "lost"
    assert trace["source_history"]["E03"]["state"] == "never_observed"


def test_source_disappearance_and_reintroduction():
    timeline = {1: {"E01"}, 2: set(), 3: {"E01"}, 4: set(), 5: {"E01"}}
    lost = analysis.trace_evidence(["E01"], timeline, 4)
    retained = analysis.trace_evidence(["E01"], timeline, 5)
    assert lost["evidence_state"] == "lost"
    assert lost["source_history"]["E01"] == dict(first_seen=1, last_seen=3, loss_steps=[2, 4], state="lost")
    assert retained["evidence_state"] == "retained"
    assert retained["source_history"]["E01"]["last_seen"] == 5


def test_duplicate_payload_prefers_the_named_baseline():
    canonical = dict(dataset="disastervqa", archive="short5_qwen_fifo", node=0, fixed_baseline=True)
    alias = dict(dataset="disastervqa", archive="fifo_baseline", node=0, fixed_baseline=False)
    other = dict(dataset="disastervqa", archive="another_run", node=0, fixed_baseline=False)
    canonical["payload_sha256"] = analysis.digest({"snapshots": [], "answers": [1]})
    alias["payload_sha256"] = analysis.digest({"answers": [1], "snapshots": []})
    other["payload_sha256"] = analysis.digest({"snapshots": [], "answers": [2]})
    assert analysis.mark_duplicate_payloads([alias, other, canonical]) == [[canonical, alias]]
    assert alias["duplicate_of"] == "disastervqa/short5_qwen_fifo/0"
    assert "duplicate_of" not in other


def test_incomplete_node_and_unscored_node(monkeypatch):
    archive = analysis.Path("test-archive")
    run_root = archive / "node_0000" / "runs"
    partial_run = run_root / "stream-a"
    monkeypatch.setattr(analysis.Path, "is_dir", lambda p: p in {run_root, partial_run})
    monkeypatch.setattr(analysis.Path, "iterdir", lambda p: iter([partial_run]))
    monkeypatch.setattr(analysis.Path, "is_file", lambda p: p.name == "snapshots.json")
    common = dict(budget=512, eval_streams=["stream-a"])
    incomplete, questions, memory = analysis.inspect_node(
        archive, "m3bench", dict(common, node_id=0), {}, 0.65)
    unscored, _, _ = analysis.inspect_node(archive, "m3bench", dict(common, node_id=1), {}, 0.65)
    assert incomplete["status"] == "incomplete"
    assert incomplete["observed_streams"] == 1
    assert "judgments.json" in incomplete["errors"][0]
    assert not questions and not memory
    assert unscored["status"] == "unscored"
    assert unscored["score_matches"] is None


def test_stream_reconstruction_provenance_and_score(monkeypatch):
    answer = dict(qa_id="video_G01", step=1, label="answerable", abstained=False, parsed=True, cited_lines=["m1"])
    judgment = dict(answer, score=0.5, category="partially_correct", correctness=0.5, citation_valid=True)
    snap = dict(step=1, tokens=8, lines=[dict(id="m1", text="A blue cup", sources=["E01"])])
    data = dict(answers=[answer], judgments=[judgment], snapshots=[snap], memory_log=[dict(step=1)],
                scores=dict(esqa_mean=0.5, n_questions=1, n_items=1))
    report_row = dict(ask_item="E01", question="What color is the cup?", gold="Blue", supporting_sources=["E01"])
    monkeypatch.setattr(analysis, "read_json", lambda path: data[path.stem])
    monkeypatch.setattr(analysis, "evaluation_question_rows",
                        lambda *args: [(report_row["question"], report_row["gold"])])
    origin = dict(dataset="m3bench", archive="test", node=0, stream="video")
    rows, memory, validation = analysis.inspect_stream(analysis.Path("unused"), origin, [report_row], 16, 0.65)
    assert validation["score_matches"]
    assert rows[0]["metadata_provenance"] == "archive_report+evaluation_table"
    assert rows[0]["sources_at_ask"] == ["E01"]
    assert memory["snapshot_utilization"] == 0.5
    data["scores"]["esqa_mean"] = 1
    _, _, mismatch = analysis.inspect_stream(analysis.Path("unused"), origin, [report_row], 16, 0.65)
    assert not mismatch["score_matches"]


def test_duplicate_answer_key_is_rejected():
    rows = [dict(qa_id="a", step=1), dict(qa_id="a", step=1)]
    with pytest.raises(ValueError, match="Duplicate record key"):
        analysis.unique_index(rows, analysis.answer_key)


def test_diagnostic_json_fields_are_parseable():
    value = {"E01": {"loss_steps": [2, 4]}}
    assert json.loads(analysis.csv_value(value)) == value
