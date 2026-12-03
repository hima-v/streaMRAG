"""Human check of the LLM evaluator (codebase_plan.md §10.7): sample its decisions, label them, measure agreement.

The evaluator makes two kinds of LLM decision (everything else is rule-based):
  answer    open-ended answers that are not an exact match: correct | partial | incorrect
  evidence  answers that were correct with a valid citation: does the cited photo support the answer?
            supported | unsupported | insufficient

  # 1. build the labelling sheet from finished archives (no GPU; needs the built streams in data/processed)
  python scripts/judge_audit.py sample --dataset disastervqa --n-evidence 100
  # 2. open outputs/judge_audit/<dataset>/sheet.md (photos, facts, judge verdicts) and fill the
  #    `human_verdict` column of sheet.csv WITHOUT looking at `judge_verdict` first if you can (hide the column)
  # 3. agreement report -> outputs/judge_audit/<dataset>/agreement.md
  python scripts/judge_audit.py score --dataset disastervqa

Identical decisions (same question, answer and cited photos give the same evaluator prompt, hence the same
cached verdict) appear once, with `n_occurrences` = how many scored answers across the archives they decided.
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import os
import random
from pathlib import Path

from streamrag.config import OUTPUT_DIR
from streamrag.data.streams import load_stream, stream_dir
from streamrag.eval.judge import answer_text_of

FIELDS = ["case_id", "kind", "n_occurrences", "example_run", "stream_id", "qa_id", "question", "options",
          "reference", "answer", "cited_items", "dataset_facts", "cited_memory", "judge_verdict", "judge_reason",
          "human_verdict", "human_note"]
VERDICTS = {"answer": ["correct", "partial", "incorrect"], "evidence": ["supported", "unsupported", "insufficient"]}


def _streams(dataset: str, ids: set[str], length: int) -> dict:
    d = stream_dir(dataset, f"len{length}")
    out = {}
    for sid in ids:
        p = d / f"{sid}.json"
        if not p.exists():
            raise SystemExit(f"stream {sid} not found at {p}; run: python scripts/build_streams.py {dataset} "
                             f"--length {length}")
        out[sid] = load_stream(p)
    return out


def collect(dataset: str, archives: list[str] | None) -> tuple[list[dict], dict]:
    """Every LLM decision in the archives (evaluator v2 files only), de-duplicated."""
    root = OUTPUT_DIR / "archive" / dataset
    names = archives or sorted(p.name for p in root.iterdir() if (p / "archive.json").exists())
    runs = []
    for name in names:
        nodes = json.loads((root / name / "archive.json").read_text())
        length = nodes[0].get("stream_length", 10)
        for jf in sorted((root / name).glob("node_*/runs/*/judgments.json")):
            runs.append((name, length, jf))
    streams = {}
    for length in {r[1] for r in runs}:
        streams.update(_streams(dataset, {r[2].parent.name for r in runs if r[1] == length}, length))

    cases: dict[tuple, dict] = {}
    for name, _, jf in runs:
        sid = jf.parent.name
        s = streams[sid]
        qs = {q["qa_id"]: q for q in s["questions"]}
        snaps = json.loads((jf.parent / "snapshots.json").read_text())
        for r in json.loads(jf.read_text()):
            if r.get("abstained"):
                continue
            q = qs[r["qa_id"]]
            ans = answer_text_of(q, r["pred"])
            snap = next(sn for sn in snaps if sn["step"] == r["step"])
            cited = [i for i in q["evidence_scope"] if i in set(r.get("cited_items") or [])]
            base = {"stream_id": sid, "qa_id": q["qa_id"], "question": q["original"],
                    "options": "; ".join(f"{k}. {v}" for k, v in (q.get("options") or {}).items()),
                    "reference": "; ".join(map(str, q["accepted_answers"])) if q["format"] == "open"
                    else answer_text_of(q, q["gold"]), "answer": ans}
            found = []
            if str(r.get("correctness_by", "")).startswith("llm:") and r["correctness_by"] != "llm:unparsed":
                found.append(("answer", (sid, q["qa_id"], ans), r["correctness_by"][4:], "", []))
            if r.get("evidence_verdict") in VERDICTS["evidence"]:
                found.append(("evidence", (sid, q["qa_id"], ans, tuple(cited)), r["evidence_verdict"],
                              r.get("evidence_reason") or "", cited))
            for kind, key, verdict, reason, items in found:
                key = (kind,) + key
                if key in cases:
                    cases[key]["n_occurrences"] += 1
                    continue
                mem = [f"{l['id']} [{', '.join(l['sources'])}] {l['text']}" for l in snap["lines"]
                       if set(l["sources"]) & set(items)]
                cases[key] = {**base, "kind": kind, "n_occurrences": 1,
                              "example_run": f"{name}/{jf.parent.parent.parent.name}",
                              "cited_items": ", ".join(items),
                              "dataset_facts": " | ".join(f"{i}: " + "; ".join(s["reference_facts"].get(i, []))
                                                          for i in items),
                              "cited_memory": " || ".join(mem), "judge_verdict": verdict, "judge_reason": reason,
                              "human_verdict": "", "human_note": "",
                              "_images": [f["path"] for i in items for f in s_items(s)[i]["frames"]][:3]}
    return list(cases.values()), streams


def s_items(stream: dict) -> dict:
    return {it["item_id"]: it for it in stream["items"]}


def sample(a) -> None:
    cases, _ = collect(a.dataset, a.archives)
    rng = random.Random(a.seed)
    out = []
    for kind, n in (("answer", a.n_answer), ("evidence", a.n_evidence)):
        pool = [c for c in cases if c["kind"] == kind]
        if n is not None and n < len(pool):          # stratified by judge verdict so rare verdicts are covered
            by = collections.defaultdict(list)
            for c in pool:
                by[c["judge_verdict"]].append(c)
            pick = []
            for v, cs in sorted(by.items()):
                rng.shuffle(cs)
                pick += cs[:max(1, round(n * len(cs) / len(pool)))]
            pool = pick[:n]
        out += sorted(pool, key=lambda c: (c["stream_id"], c["qa_id"], c["answer"]))
    rng.shuffle(out)                                   # label in random order, not grouped by judge verdict
    for i, c in enumerate(out, 1):
        c["case_id"] = f"{c['kind'][0]}{i:03d}"

    d = OUTPUT_DIR / "judge_audit" / a.dataset
    d.mkdir(parents=True, exist_ok=True)
    sheet = d / "sheet.csv"
    if sheet.exists() and not a.force:
        raise SystemExit(f"{sheet} exists (it may hold labels); pass --force to overwrite")
    with open(sheet, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)

    md = [f"# Evaluator audit sheet ({a.dataset})", "",
          f"{len(out)} cases. Label each in `sheet.csv` (`human_verdict`), deciding from the question, the reference "
          "and the photo/facts. Try to decide before reading the judge's verdict.", "",
          "- **answer** cases: is the answer `correct`, `partial` or `incorrect` against the reference?",
          "- **evidence** cases: does the cited photo `supported` / `unsupported` / `insufficient` the answer?", ""]
    for c in out:
        md += [f"## {c['case_id']} · {c['kind']} · `{c['stream_id']}` {c['qa_id']} (×{c['n_occurrences']})", "",
               f"**Q:** {c['question']}" + (f"  \n**Options:** {c['options']}" if c["options"] else ""),
               f"**Reference:** {c['reference']}  \n**Answer given:** {c['answer']}", ""]
        if c["kind"] == "evidence":
            md += [" ".join(f'<img src="{Path(os.path.relpath(p, d)).as_posix()}" width="260">' for p in c["_images"]),
                   "", f"**Dataset facts:** {c['dataset_facts']}", "", f"**Cited memory:** {c['cited_memory'] or '—'}", ""]
        md += [f"<details><summary>judge verdict</summary>{c['judge_verdict']} — {c['judge_reason']}</details>", ""]
    (d / "sheet.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    n = collections.Counter(c["kind"] for c in out)
    print(f"{len(out)} cases ({dict(n)}) from {len(cases)} distinct LLM decisions -> {sheet} and sheet.md")


def kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Cohen's kappa between judge and human labels."""
    n = len(pairs)
    if not n:
        return None
    po = sum(j == h for j, h in pairs) / n
    cj, ch = collections.Counter(j for j, _ in pairs), collections.Counter(h for _, h in pairs)
    pe = sum(cj[k] * ch[k] for k in set(cj) | set(ch)) / n ** 2
    return round((po - pe) / (1 - pe), 3) if pe < 1 else 1.0


def score(a) -> None:
    d = OUTPUT_DIR / "judge_audit" / a.dataset
    with open(d / "sheet.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    md = [f"# Evaluator agreement with human labels ({a.dataset})", ""]
    for kind, verdicts in VERDICTS.items():
        lab = [r for r in rows if r["kind"] == kind and r["human_verdict"].strip()]
        bad = [r["case_id"] for r in lab if r["human_verdict"].strip().lower() not in verdicts]
        if bad:
            raise SystemExit(f"invalid human_verdict in {bad}; expected one of {verdicts}")
        pairs = [(r["judge_verdict"], r["human_verdict"].strip().lower()) for r in lab]
        total = sum(r["kind"] == kind for r in rows)
        md += [f"## {kind} decisions: {len(pairs)} of {total} labelled", ""]
        if not pairs:
            continue
        agree = sum(j == h for j, h in pairs)
        w = [int(r["n_occurrences"]) for r in lab]
        w_agree = sum(wi for wi, (j, h) in zip(w, pairs) if j == h)
        md += [f"- agreement: **{agree}/{len(pairs)} = {agree / len(pairs):.0%}** "
               f"(weighted by occurrences in the archives: {w_agree / sum(w):.0%})",
               f"- Cohen's kappa: {kappa(pairs)}", "", "| judge \\ human | " + " | ".join(verdicts) + " |",
               "|---|" + "---|" * len(verdicts)]
        cm = collections.Counter(pairs)
        md += [f"| {j} | " + " | ".join(str(cm[(j, h)]) for h in verdicts) + " |" for j in verdicts]
        dis = [r for r in lab if r["judge_verdict"] != r["human_verdict"].strip().lower()]
        if dis:
            md += ["", "Disagreements:", "", "| case | question | reference | answer | judge | human | note |",
                   "|---|---|---|---|---|---|---|"]
            md += [f"| {r['case_id']} | {r['question']} | {r['reference']} | {r['answer']} | {r['judge_verdict']} | "
                   f"{r['human_verdict']} | {r['human_note']} |".replace("\n", " ") for r in dis]
        md.append("")
    (d / "agreement.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample", help="write the labelling sheet")
    s.add_argument("--dataset", default="disastervqa")
    s.add_argument("--archives", nargs="+", help="archive names (default: all in outputs/archive/<dataset>)")
    s.add_argument("--n-answer", type=int, default=None, help="answer cases to sample (default: all)")
    s.add_argument("--n-evidence", type=int, default=100, help="evidence cases to sample")
    s.add_argument("--seed", type=int, default=0)
    s.add_argument("--force", action="store_true", help="overwrite an existing sheet")
    s.set_defaults(fn=sample)
    c = sub.add_parser("score", help="agreement report from the labelled sheet")
    c.add_argument("--dataset", default="disastervqa")
    c.set_defaults(fn=score)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
