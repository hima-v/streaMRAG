import csv
from types import SimpleNamespace

import pytest

from scripts import judge_audit as ja


def test_kappa_perfect_and_chance():
    assert ja.kappa([("a", "a"), ("b", "b")]) == 1.0
    # 2x2 textbook case: po = 0.7, pe = 0.5 -> kappa 0.4
    pairs = [("y", "y")] * 35 + [("n", "n")] * 35 + [("y", "n")] * 15 + [("n", "y")] * 15
    assert ja.kappa(pairs) == pytest.approx(0.4)
    assert ja.kappa([]) is None


def _sheet(tmp_path, rows):
    d = tmp_path / "judge_audit" / "disastervqa"
    d.mkdir(parents=True)
    with open(d / "sheet.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ja.FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in ja.FIELDS})
    return d


def test_score_reports_agreement_and_skips_unlabelled(tmp_path, monkeypatch):
    monkeypatch.setattr(ja, "OUTPUT_DIR", tmp_path)
    d = _sheet(tmp_path, [
        {"case_id": "e1", "kind": "evidence", "n_occurrences": 3, "judge_verdict": "supported", "human_verdict": "supported"},
        {"case_id": "e2", "kind": "evidence", "n_occurrences": 1, "judge_verdict": "supported", "human_verdict": "Unsupported"},
        {"case_id": "e3", "kind": "evidence", "n_occurrences": 1, "judge_verdict": "unsupported", "human_verdict": ""},
        {"case_id": "a1", "kind": "answer", "n_occurrences": 2, "judge_verdict": "partial", "human_verdict": "correct"},
    ])
    ja.score(SimpleNamespace(dataset="disastervqa"))
    rep = (d / "agreement.md").read_text(encoding="utf-8")
    assert "evidence decisions: 2 of 3 labelled" in rep
    assert "1/2 = 50%" in rep and "weighted by occurrences in the archives: 75%" in rep
    assert "answer decisions: 1 of 1 labelled" in rep and "0/1 = 0%" in rep


def test_score_rejects_unknown_labels(tmp_path, monkeypatch):
    monkeypatch.setattr(ja, "OUTPUT_DIR", tmp_path)
    _sheet(tmp_path, [{"case_id": "e1", "kind": "evidence", "n_occurrences": 1,
                       "judge_verdict": "supported", "human_verdict": "yes"}])
    with pytest.raises(SystemExit, match="invalid human_verdict"):
        ja.score(SimpleNamespace(dataset="disastervqa"))
