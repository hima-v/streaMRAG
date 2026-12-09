"""Generate LaTeX tables, a vector figure, and a feedback preview from diagnostic CSVs."""

import argparse
import csv
import json
from pathlib import Path
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
DATASETS = (("disastervqa", "DisasterVQA"), ("m3bench", "M3-Bench"))
CASES = ("office_01_G03", "living_room_23_G04", "study_18_Q07")


def read_rows(root, name):
    with (root / f"{name}.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def cohort_rows(root, name):
    names = {dataset for dataset, _ in DATASETS}
    rows = {row["cohort"]: row for row in read_rows(root, name)
            if row["scope"] == "cohort" and row["cohort"] in names}
    if rows.keys() != names:
        raise ValueError(f"{name} must contain both fixed-baseline cohorts")
    return rows


def fraction(numerator, denominator):
    n, d = float(numerator), int(denominator)
    return f"{n:g}/{d} ({100 * n / d:.1f}\\%)" if d else "--"


def table(caption, label, header, rows):
    lines = [r"\begin{table}[t]", r"\centering", r"\small",
             r"\begin{tabular}{@{}lrr@{}}", r"\hline",
             " & ".join(header) + r" \\", r"\hline"]
    lines.extend(" & ".join(row) + r" \\" for row in rows)
    lines.extend([r"\hline", r"\end{tabular}", rf"\caption{{{caption}}}",
                  rf"\label{{{label}}}", r"\end{table}"])
    return "\n".join(lines) + "\n"


def baseline_table(outcomes):
    fields = (
        ("Pooled ESQA", "points", "questions"),
        ("Answerable-only ESQA", "answerable_points", "answerable"),
        ("Answerable abstention", "incorrect_abstentions", "answerable"),
        ("Full correctness given attempt", "correct_attempts", "attempts"),
        ("Partial correctness given attempt", "partial_attempts", "attempts"),
    )
    return table("Fixed baselines pooled within each dataset. Counts represent method--question "
                 "evaluations. Correctness given attempt is measured before citation and evidence checks.",
                 "tab:streamrag-failure-baselines", ("Metric", "DisasterVQA", "M3-Bench"),
                 [[label, *(fraction(outcomes[d][num], outcomes[d][den]) for d, _ in DATASETS)]
                  for label, num, den in fields])


def source_table(retention):
    fields = (
        ("Source ID present at ask", "retained", "annotated"),
        ("Previously present, then lost", "lost", "annotated"),
        ("Never observed in snapshots", "never_observed", "annotated"),
        ("Abstention with source ID present", "retained_abstentions", "retained"),
    )
    return table("Annotated source coverage. The M3-Bench denominator covers generated answerable "
                 "questions with evidence IDs. Coverage is measured over saved snapshots.",
                 "tab:streamrag-failure-sources", ("Metric", "DisasterVQA", "M3-Bench"),
                 [[label, *(fraction(retention[d][num], retention[d][den]) for d, _ in DATASETS)]
                  for label, num, den in fields])


def source_figure(retention):
    colors = ("#236689", "#cd8058", "#64748b")
    states = (("retained", "Present at ask"), ("lost", "Previously present"),
              ("never_observed", "Never observed"))
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="280" viewBox="0 0 840 280" '
           'role="img" aria-labelledby="title desc">',
           '<title id="title">Annotated source coverage at question time</title>',
           '<desc id="desc">Stacked bars show present, previously present, and never observed source IDs '
           'for each dataset. Segments are labeled with raw counts.</desc>',
           '<rect width="840" height="280" fill="white"/>', '<g font-family="Arial, sans-serif">']

    def label(x, y, value, *, size=15, anchor="start", color="#172534"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">'
                   f'{escape(value)}</text>')

    label(30, 33, "Annotated source coverage at question time", size=24)
    label(30, 59, "Fixed baselines pooled by dataset. Segments show evaluation counts.")
    for index, (dataset, name) in enumerate(DATASETS):
        row = retention[dataset]
        denominator = int(row["annotated"])
        y, x = 82 + 57 * index, 185
        label(30, y + 22, f"{name} (n={denominator})")
        for (field, _), color in zip(states, colors, strict=True):
            count = int(row[field])
            width = 620 * count / denominator
            svg.append(f'<rect x="{x:.2f}" y="{y}" width="{width:.2f}" height="34" fill="{color}"/>')
            if width >= 28:
                label(f"{x + width / 2:.2f}", y + 22, str(count), anchor="middle", color="white")
            x += width
    for index, ((_, name), color) in enumerate(zip(states, colors, strict=True)):
        x = 35 + 255 * index
        svg.append(f'<rect x="{x}" y="204" width="16" height="16" fill="{color}"/>')
        label(x + 23, 217, name)
    label(30, 252, "M3-Bench includes annotated generated questions. Source IDs measure provenance coverage.")
    return "\n".join([*svg, "</g></svg>", ""])


def feedback_preview(rows):
    index = {(r["qa_id"], r["archive"], r["node"]): r for r in rows
             if r["dataset"] == "m3bench" and r["node_status"] == "scored"}
    lines = ["# Evidence-aware feedback preview", "",
             "Offline preview for M3-Bench V2 evolution nodes 0 and 6 and one FIFO comparison. "
             "Source IDs describe provenance. "
             "Semantic support requires review of the notes and available evidence.", ""]
    for case in CASES:
        runs = [("m3_evolution", "0"), ("m3_evolution", "6")]
        if case == "living_room_23_G04":
            runs.append(("transfer5_frames_fifo", "0"))
        for archive, node in runs:
            row = index[case, archive, node]
            source_ids = json.loads(row["supporting_sources"])
            notes = json.loads(row["relevant_notes"])
            lines.extend([
                f"## {case} in {archive} node {node}", "",
                f"- Archive and stream — `m3bench/m3_evolution/node_{int(node):04d}/runs/{row['stream']}`",
                f"- Question — {row['question']}",
                f"- Gold — {row['gold']}",
                f"- Outcome — {row['category']} at step {row['step']}, score {row['score']}",
                f"- Prediction — {row['pred'] or 'Abstained'}",
                f"- Citation validity — {row['citation_valid'] or 'Not assessed'}",
                f"- Annotated sources — {', '.join(source_ids) or 'Unavailable'}",
                f"- Source state — {row['evidence_state']}",
                f"- Source history — `{row['source_history']}`",
                f"- Note selection — {row['note_selection']}", "",
            ])
            lines.extend(f"- `{note['id']}` [{', '.join(note['sources'])}] {note['text']}" for note in notes)
            for source, history in json.loads(row["last_notes_for_lost_sources"]).items():
                lines.extend(["", f"Last notes citing {source} at step {history['step']}", ""])
                lines.extend(f"- `{note['id']}` {note['text']}" for note in history["lines"])
            lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diagnostics", type=Path, default=ROOT / "outputs/diagnostics/failure_analysis")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "docs/research/generated")
    args = parser.parse_args()
    source, out = args.diagnostics.resolve(), args.output_dir.resolve()
    if any(out.is_relative_to(path) or path.is_relative_to(out)
           for path in (source, ROOT / "outputs/archive", ROOT / "data")):
        parser.error("Choose a separate report output directory")
    outcomes = cohort_rows(source, "abstention_analysis")
    retention = cohort_rows(source, "evidence_retention_analysis")
    artifacts = {
        "baseline_results.tex": baseline_table(outcomes),
        "source_retention.tex": source_table(retention),
        "source_coverage.svg": source_figure(retention),
        "feedback_preview.md": feedback_preview(read_rows(source, "question_failures")),
    }
    out.mkdir(parents=True, exist_ok=True)
    for filename, content in artifacts.items():
        (out / filename).write_text(content, encoding="utf-8")
    print(f"Generated {len(artifacts)} research artifacts in {out}")


if __name__ == "__main__":
    main()
