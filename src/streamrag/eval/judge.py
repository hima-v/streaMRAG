"""Evaluation of probes (codebase_plan.md §10.6): deterministic checks first, then the fixed
local evaluator (Qwen2-VL-7B with the prompts in configs/judge/) for open-answer correctness and
evidence support. Also builds the evaluation log fed to the meta agent (§11.4).

Evaluator version 2 (scores carry `evaluator_version`):
- open answers get rule-based credit only for an exact (normalized) match; everything else is graded
  by the evaluator model (version 1 also accepted substrings, so "no fire" matched "fire")
- a citation is invalid if any cited memory line does not exist
- evaluator replies must be one of the expected verdicts; an unreadable reply is retried once and never
  cached; if the retry also fails the question is scored 0 with outcome `evaluator_error`
- the verdict cache is keyed by the image bytes, not the image path (new file judge_cache_v2.jsonl)
"""
from __future__ import annotations

import collections
import hashlib
import json
import re
from pathlib import Path

from PIL import Image

from streamrag.config import CONFIG_DIR, OUTPUT_DIR
from streamrag.parsing import parse_json_object
from streamrag.records import write_json

ANSWER_PROMPT = (CONFIG_DIR / "judge" / "answer.txt").read_text()
EVIDENCE_PROMPT = (CONFIG_DIR / "judge" / "evidence.txt").read_text()
CACHE_PATH = OUTPUT_DIR / "judge_cache_v2.jsonl"     # version 1 used judge_cache.jsonl (path-keyed)
EVALUATOR_VERSION = 2
ANSWER_VERDICTS = {"correct", "partial", "incorrect"}
EVIDENCE_VERDICTS = {"supported", "unsupported", "insufficient"}
RETRY_NOTE = "\n\nYour previous reply could not be read. Reply with ONLY the JSON object, nothing else."
# Datasets without per-item reference facts or a known evidence item (M3-Bench: the evidence lies
# somewhere before the ask time). Scored on answer correctness + citation validity only: no evidence
# judge, and no "evidence retained" check (it would always be true with an all-prior-items scope).
NO_EVIDENCE_JUDGE = {"m3bench"}


def evidence_judged(stream: dict) -> bool:
    return stream.get("dataset") not in NO_EVIDENCE_JUDGE


def _norm(s) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", str(s).lower())).strip()


def norm_verdict(v) -> str:
    return re.sub(r"[^a-z_]", "", str(v or "").lower())


def _file_sha(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Evaluator:
    """Fixed evaluator with a persistent verdict cache keyed by (model, prompt, image contents)."""

    def __init__(self, vlm, model_name: str):
        self.vlm, self.model_name = vlm, model_name
        self.cache = {}
        if CACHE_PATH.exists():
            for line in CACHE_PATH.read_text().splitlines():
                r = json.loads(line)
                self.cache[r["key"]] = r["out"]
        self.n_calls = 0

    def _ask(self, prompt: str, images: list[str], valid: set[str] | None = None) -> dict:
        """One evaluator call. Readable replies (a JSON object whose verdict is in `valid`, if given)
        are cached; unreadable ones return verdict "unparsed" and are not cached, so a later call retries."""
        key = hashlib.sha256(json.dumps([self.model_name, prompt, [_file_sha(p) for p in images]]).encode()).hexdigest()
        if key in self.cache:
            return self.cache[key]
        imgs = [Image.open(p).convert("RGB") for p in images]
        raw = self.vlm.generate(prompt, images=imgs or None, max_new_tokens=80)
        self.n_calls += 1
        out = parse_json_object(raw)
        if out is None or (valid is not None and norm_verdict(out.get("verdict")) not in valid):
            return {"verdict": "unparsed", "reason": str(raw)[:200]}
        if valid is not None:
            out = {**out, "verdict": norm_verdict(out["verdict"])}
        self.cache[key] = out
        CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(CACHE_PATH, "a") as f:
            f.write(json.dumps({"key": key, "out": out}) + "\n")
        return out

    def _verdict(self, prompt: str, images: list[str], valid: set[str]) -> dict:
        """_ask with one retry (stricter instruction) if the first reply is unreadable."""
        out = self._ask(prompt, images, valid)
        if out["verdict"] == "unparsed":
            out = self._ask(prompt + RETRY_NOTE, images, valid)
        return out

    answer_prompt = ANSWER_PROMPT

    def set_domain(self, dataset: str | None) -> None:
        """Use configs/judge/answer_<dataset>.txt if it exists (M3-Bench), else the default answer prompt."""
        p = CONFIG_DIR / "judge" / f"answer_{dataset}.txt"
        self.answer_prompt = p.read_text() if dataset and p.exists() else ANSWER_PROMPT

    def answer_verdict(self, q: dict, pred: str) -> dict:
        ref = "; ".join(map(str, q["accepted_answers"]))
        return self._verdict(self.answer_prompt.format(question=q["original"], reference=ref, candidate=pred), [],
                             ANSWER_VERDICTS)

    def evidence_verdict(self, q: dict, answer_text: str, items: list[dict], facts: dict) -> dict:
        desc = ", ".join(f"{it['item_id']} (posted {it['time_str']})" for it in items)
        fact_txt = "\n".join(f"{it['item_id']}: " + "; ".join(facts.get(it["item_id"], [])) for it in items)
        prompt = EVIDENCE_PROMPT.format(items=desc, facts=fact_txt, question=q["original"], answer=answer_text)
        return self._verdict(prompt, [f["path"] for it in items for f in it["frames"]][:3], EVIDENCE_VERDICTS)


def answer_text_of(q: dict, pred) -> str:
    """Readable form of a prediction (letters -> option text) for the judges and logs."""
    if q.get("options") and pred is not None:
        letters = pred if isinstance(pred, list) else [pred]
        return ", ".join(f"{l} ({q['options'].get(l, '?')})" for l in letters)
    return str(pred)


def correctness(q: dict, a: dict, ev: Evaluator) -> tuple[float | None, str]:
    """Answer correctness in {0, 0.5, 1}, or None if the evaluator could not grade it."""
    fmt, pred = q["format"], a["pred"]
    if fmt == "mc":
        return float(pred == q["gold"]), "exact"
    if fmt == "mc_multi":
        return float(isinstance(pred, list) and sorted(pred) == sorted(q["gold"])), "exact"
    if fmt == "yesno":
        return float(_norm(pred) == _norm(q["gold"])), "exact"
    p = _norm(pred)
    if p and any(p == _norm(acc) for acc in q["accepted_answers"]):   # open: exact match only, else the LLM
        return 1.0, "accepted_match"
    v = norm_verdict(ev.answer_verdict(q, str(pred)).get("verdict"))
    if v not in ANSWER_VERDICTS:
        return None, "llm:unparsed"
    return {"correct": 1.0, "partial": 0.5, "incorrect": 0.0}[v], f"llm:{v}"


def retention_history(item_id: str, snaps: list[dict], upto: int) -> dict:
    """When the item entered memory and whether it was still there at step `upto`."""
    hist = [(sn["step"], item_id in {s for l in sn["lines"] for s in l["sources"]})
            for sn in snaps if sn["step"] <= upto]
    present = [p for _, p in hist]
    if not any(present):
        return {"status": "never_stored"}
    stored = hist[present.index(True)][0]
    if present[-1]:
        return {"status": "in_memory", "stored_at": stored}
    deleted = next(st for st, p in hist if st > stored and not p)
    return {"status": "deleted", "stored_at": stored, "deleted_at": deleted}


def evaluate(stream: dict, snaps: list[dict], answers: list[dict], ev: Evaluator, out_path: Path,
             progress=print) -> list[dict]:
    """Score every answered probe (a question answered from the snapshot at step `a["step"]`).
    Datasets in NO_EVIDENCE_JUDGE: correctness + citation validity only (categories correct,
    partially_correct, invalid_citation, wrong_answer, abstained, evaluator_error)."""
    items = {it["item_id"]: it for it in stream["items"]}
    qs = {q["qa_id"]: q for q in stream["questions"]}
    snap_at = {sn["step"]: sn for sn in snaps}
    judged = evidence_judged(stream)
    if hasattr(ev, "set_domain"):
        ev.set_domain(stream.get("dataset"))
    rows = []
    for a in answers:
        q, t = qs[a["qa_id"]], a["step"]
        snap = snap_at[t]
        scope = q["evidence_scope"]
        delivered = {it["item_id"] for it in stream["items"] if it["step"] <= t}
        mem_src = {s for l in snap["lines"] for s in l["sources"]}
        retained = any(s in mem_src for s in scope) if judged else None
        if not judged and q.get("evidence_items"):          # generated M3 questions: exact evidence items known
            retained = any(s in mem_src for s in q["evidence_items"])
        r = {"step": t, "qa_id": q["qa_id"], "label": a["label"], "abstained": a["abstained"],
             "pred": a["pred"], "cited_items": a["cited_items"], "retained": retained}
        if a["label"] == "not_yet":
            r.update(score=1.0 if a["abstained"] else 0.0,
                     category="correct_abstention" if a["abstained"] else "premature_answer")
        elif a["label"] == "unanswerable":                  # control question: abstaining is the right answer
            r.update(score=1.0 if a["abstained"] else 0.0,
                     category="correct_abstention" if a["abstained"] else "answered_unanswerable")
        elif a["abstained"]:
            r.update(score=0.0, category="abstained" if not judged else
                     "unnecessary_abstention" if retained else "abstained_evidence_missing")
        else:
            c, how = correctness(q, a, ev)
            cited = set(a["cited_items"])
            unknown = list(a.get("cited_unknown") or [])
            cite_ok = not unknown and cited <= delivered and bool(cited & set(scope))
            r.update(correctness=c, correctness_by=how, citation_valid=cite_ok, cited_unknown=unknown)
            if c is None:
                r.update(score=0.0, category="evaluator_error")
            elif c == 0:
                r.update(score=0.0, category="wrong_answer" if not judged else
                         "wrong_answer_evidence_in_memory" if retained else "wrong_answer_evidence_missing")
            elif not cite_ok:
                r.update(score=0.0, category="invalid_citation")
            elif not judged:
                r.update(score=c, category="correct" if c == 1 else "partially_correct", evidence_verdict="skipped")
            else:
                ev_items = [items[i] for i in scope if i in cited]
                v = ev.evidence_verdict(q, answer_text_of(q, a["pred"]), ev_items, stream["reference_facts"])
                verdict = norm_verdict(v.get("verdict"))
                r["evidence_verdict"] = verdict
                r["evidence_reason"] = v.get("reason")
                if verdict == "supported":
                    r.update(score=c, category="correct" if c == 1 else "partially_correct")
                elif verdict == "unsupported":
                    r.update(score=0.0, category="unsupported")
                elif verdict == "insufficient":
                    r.update(score=0.5 * c, category="evidence_insufficient")
                else:
                    r.update(score=0.0, category="evaluator_error")
        rows.append(r)
    write_json(out_path, rows)
    n_err = sum(r["category"] == "evaluator_error" for r in rows)
    progress(f"evaluated {len(rows)} questions: score {sum(r['score'] for r in rows) / max(1, len(rows)):.2f} "
             f"({ev.n_calls} evaluator calls" + (f", {n_err} EVALUATOR ERRORS" if n_err else "") + ")")
    return rows


def _breakdown(stream: dict, rows: list[dict], field: str) -> dict:
    """Per value of a question field (set / evidence_source): n, sums of score, correct, abstained,
    and retention counts (summed so streams can be combined; `mean` = score / n)."""
    qs = {q["qa_id"]: q for q in stream["questions"]}
    out: dict[str, dict] = {}
    for r in rows:
        b = out.setdefault(str(qs[r["qa_id"]].get(field) or "-"),
                           {"n": 0, "score": 0.0, "correct": 0, "abstained": 0, "retained": 0, "retention_n": 0})
        b["n"] += 1
        b["score"] += r["score"]
        b["correct"] += int(r["score"] == 1)
        b["abstained"] += int(r["abstained"])
        if r["retained"] is not None:
            b["retention_n"] += 1
            b["retained"] += int(r["retained"])
    for b in out.values():
        b["score"] = round(b["score"], 4)
        b["mean"] = round(b["score"] / b["n"], 4)
    return out


def summarize(stream: dict, rows: list[dict], mem_logs: list[dict], snaps: list[dict]) -> dict:
    """Scores for one evidence stream evaluated at its end. M3-Bench: retention_final covers only the
    questions with known evidence items (the generated set); by_set / by_evidence_source split the scores."""
    mean = lambda xs: round(sum(xs) / len(xs), 4) if xs else None
    return {
        "by_set": _breakdown(stream, rows, "set"),
        "by_evidence_source": _breakdown(stream, rows, "evidence_source"),
        "esqa_mean": mean([r["score"] for r in rows]),
        "answered_correct": mean([float(r.get("correctness", 0) == 1) for r in rows]),
        "abstained": mean([float(r["abstained"]) for r in rows]),
        "correct_count": f"{sum(r['score'] == 1 for r in rows)}/{len(rows)}",
        "retention_final": mean([float(r["retained"]) for r in rows if r["retained"] is not None]),
        "retention_n": sum(r["retained"] is not None for r in rows),
        "categories": dict(collections.Counter(r["category"] for r in rows)),
        "budget_fallbacks": sum(1 for l in mem_logs if l.get("fallback")),
        "final_memory_tokens": snaps[-1]["tokens"],
        "final_memory_lines": len(snaps[-1]["lines"]),
        "n_questions": len(rows), "n_items": len(stream["items"]),
        "evaluator_errors": sum(r["category"] == "evaluator_error" for r in rows),
        "evaluator_version": EVALUATOR_VERSION,
    }


def _merge_breakdowns(parts: list[dict]) -> dict:
    out: dict[str, dict] = {}
    for part in parts:
        for k, b in part.items():
            o = out.setdefault(k, {"n": 0, "score": 0.0, "correct": 0, "abstained": 0, "retained": 0, "retention_n": 0})
            for f in o:
                o[f] += b.get(f, 0)
    for o in out.values():
        o["score"] = round(o["score"], 4)
        o["mean"] = round(o["score"] / o["n"], 4) if o["n"] else None
    return out


def combine(per_stream: dict[str, dict]) -> dict:
    """Node score = mean of the per-stream scores."""
    vals = [s["esqa_mean"] for s in per_stream.values() if s["esqa_mean"] is not None]
    cats = collections.Counter()
    for s in per_stream.values():
        cats.update(s["categories"])
    n_q = sum(s["n_questions"] for s in per_stream.values())
    n_right = sum(int(s["correct_count"].split("/")[0]) for s in per_stream.values())
    ret = [s for s in per_stream.values() if s["retention_final"] is not None]     # None: not measured
    rn = lambda s: s.get("retention_n", s["n_questions"])     # M3: only generated questions are measured
    return {"esqa_mean": round(sum(vals) / len(vals), 4) if vals else None,
            "correct_count": f"{n_right}/{n_q}",
            "retention_final": round(sum(s["retention_final"] * rn(s) for s in ret)
                                     / sum(rn(s) for s in ret), 4) if ret else None,
            "by_set": _merge_breakdowns([s.get("by_set", {}) for s in per_stream.values()]),
            "by_evidence_source": _merge_breakdowns([s.get("by_evidence_source", {}) for s in per_stream.values()]),
            "abstained": round(sum(s["abstained"] * s["n_questions"] for s in per_stream.values()) / n_q, 4),
            "budget_fallbacks": sum(s["budget_fallbacks"] for s in per_stream.values()),
            "evaluator_errors": sum(s.get("evaluator_errors", 0) for s in per_stream.values()),
            "evaluator_version": min((s.get("evaluator_version", 1) for s in per_stream.values()), default=EVALUATOR_VERSION),
            "categories": dict(cats), "streams": per_stream}


def build_meta_log(stream: dict, rows: list[dict], snaps: list[dict], mem_logs: list[dict],
                   scores: dict, budget: int, max_cases: int = 12) -> str:
    """Evaluation log of one evidence stream for the meta agent (§11.4)."""
    qs = {q["qa_id"]: q for q in stream["questions"]}
    items = {it["item_id"]: it for it in stream["items"]}
    snap_at = {sn["step"]: sn for sn in snaps}
    if not evidence_judged(stream):
        return _meta_log_no_evidence(stream, rows, snaps, mem_logs, scores, budget, max_cases)
    L = [f"STREAM {stream['stream_id']}: {len(stream['items'])} photos ({stream['items'][0]['item_id']}-"
         f"{stream['items'][-1]['item_id']}), memory budget {budget} tokens. The memory agent never sees the "
         f"questions; {len(qs)} questions were asked once, after the last photo.",
         f"SCORE: {scores['esqa_mean']} ({scores['correct_count']} questions correct with valid evidence; "
         f"abstained on {scores['abstained']}; evidence still in memory for {scores['retention_final']} of the "
         f"questions; final memory {scores['final_memory_lines']} lines / {scores['final_memory_tokens']} tokens; "
         f"budget fallbacks {scores['budget_fallbacks']}).",
         "OUTCOMES: " + ", ".join(f"{k}={v}" for k, v in sorted(scores["categories"].items())),
         "", "PER QUESTION (asked after the last photo):"]
    for r in rows[:max_cases]:
        q = qs[r["qa_id"]]
        scope = q["evidence_scope"][0]
        hist = retention_history(scope, snaps, r["step"])
        diag = {"never_stored": "evidence never stored (no memory line ever cited this photo)",
                "deleted": f"evidence stored at step {hist.get('stored_at')}, deleted at step {hist.get('deleted_at')}",
                "in_memory": f"evidence in memory (stored at step {hist.get('stored_at')})"}[hist["status"]]
        mem = [l["text"] for l in snap_at[r["step"]]["lines"] if scope in l["sources"]]
        L.append(f"* {r['category']} | {scope} (posted {items[scope]['time_str']}): {q['original']}")
        L.append(f"  gold: {answer_text_of(q, q['gold'])} | given: "
                 f"{'NOT_ENOUGH_EVIDENCE' if r['abstained'] else answer_text_of(q, r['pred'])} | {diag}")
        if r["category"] == "evaluator_error":
            L.append("  the evaluator could not grade this answer (an evaluation failure, not a memory failure)")
            continue
        if r.get("cited_unknown"):
            L.append(f"  cited memory line(s) that do not exist: {', '.join(r['cited_unknown'])}")
        if r["score"] < 1:
            L.append(f"  memory about {scope}: " + (" | ".join(mem) if mem else "(none)"))
            L.append(f"  what the photo actually shows (dataset facts): " + "; ".join(stream["reference_facts"][scope]))
        if r.get("evidence_reason") and r["score"] < 1:
            L.append(f"  evaluator: {r.get('evidence_verdict')} - {r['evidence_reason']}")
    L.append("MEMORY PER STEP (lines / tokens / fallback): " + "; ".join(
        f"{m['step']}:{m['n_lines']}/{m['tokens']}{'/' + m['fallback'] if m.get('fallback') else ''}" for m in mem_logs))
    L.append("FINAL MEMORY:")
    L += [f"  {l['id']} [src {', '.join(l['sources'])}] {l['text']}" for l in snaps[-1]["lines"]]
    return "\n".join(L)


def _meta_log_no_evidence(stream: dict, rows: list[dict], snaps: list[dict], mem_logs: list[dict],
                          scores: dict, budget: int, max_cases: int) -> str:
    """Evaluation log for datasets without reference facts (M3-Bench): each question is answered from
    the memory at its ask time; the evidence location is unknown, so no per-item diagnosis."""
    qs = {q["qa_id"]: q for q in stream["questions"]}
    items = {it["item_id"]: it for it in stream["items"]}
    snap_at = {sn["step"]: sn for sn in snaps}
    L = [f"STREAM {stream['stream_id']}: {len(stream['items'])} items ({stream['items'][0]['item_id']}-"
         f"{stream['items'][-1]['item_id']}; each item = {stream['items'][0]['source']}), memory budget "
         f"{budget} tokens. The memory agent never sees the questions; each question was answered from the "
         f"memory as it was right after the item in which the question is asked.",
         f"SCORE: {scores['esqa_mean']} ({scores['correct_count']} questions correct with a valid citation; "
         f"abstained on {scores['abstained']}; final memory {scores['final_memory_lines']} lines / "
         f"{scores['final_memory_tokens']} tokens; budget fallbacks {scores['budget_fallbacks']}).",
         "OUTCOMES: " + ", ".join(f"{k}={v}" for k, v in sorted(scores["categories"].items())),
         "", "PER QUESTION:"]
    for r in rows[:max_cases]:
        q = qs[r["qa_id"]]
        snap = snap_at[r["step"]]
        ask_item = q.get("ask_item") or q["evidence_scope"][-1]
        L.append(f"* {r['category']} | asked during {ask_item} ({items[ask_item]['time_str']}), answered from the "
                 f"memory after step {r['step']} ({len(snap['lines'])} lines): {q['original']}")
        L.append(f"  gold: {answer_text_of(q, q['gold'])} | given: "
                 f"{'NOT_ENOUGH_EVIDENCE' if r['abstained'] else answer_text_of(q, r['pred'])}"
                 + (f" | cited items: {', '.join(r['cited_items'])}" if r.get("cited_items") else ""))
        if r["category"] == "evaluator_error":
            L.append("  the evaluator could not grade this answer (an evaluation failure, not a memory failure)")
        if r.get("cited_unknown"):
            L.append(f"  cited memory line(s) that do not exist: {', '.join(r['cited_unknown'])}")
        if r["category"] == "invalid_citation" and not r.get("cited_unknown"):
            L.append("  the answer cited no memory line from an item received before the question")
    L.append("MEMORY PER STEP (lines / tokens / fallback): " + "; ".join(
        f"{m['step']}:{m['n_lines']}/{m['tokens']}{'/' + m['fallback'] if m.get('fallback') else ''}" for m in mem_logs))
    L.append("FINAL MEMORY:")
    L += [f"  {l['id']} [src {', '.join(l['sources'])}] {l['text']}" for l in snaps[-1]["lines"]]
    return "\n".join(L)
