"""Render the audited streaMRAG paper figures to vector PDF/SVG and PNG."""

import argparse
import csv
import os
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
DATASETS = ("disastervqa", "m3bench")
BLUE, ORANGE = "#56B4E9", "#D55E00"
GREEN, GOLD, MAUVE, GRAY = "#009E73", "#E69F00", "#CC79A7", "#666666"
INK, GRID, MUTED = "#161616", "#DADADA", "#454545"
SCALE = 4


def read_csv(directory, name):
    with (directory / f"{name}.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def load_data(directory):
    def fixed_cohorts(name):
        return {r["cohort"]: r for r in read_csv(directory, name)
                if r["scope"] == "cohort" and r["cohort"] in DATASETS}

    def pair(row, count, total):
        return int(row[count]), int(row[total])

    outcomes = fixed_cohorts("abstention_analysis")
    retention = fixed_cohorts("evidence_retention_analysis")["m3bench"]
    baseline_nodes = {(r["dataset"], r["archive"], r["node"])
                      for r in read_csv(directory, "experiment_summary") if r["fixed_baseline"] == "True"}
    memory = read_csv(directory, "memory_statistics")
    baseline = {d: [r for r in memory if r["dataset"] == d and
                    (d, r["archive"], r["node"]) in baseline_nodes] for d in DATASETS}
    evolution = [r for r in memory if r["dataset"] == "m3bench" and r["archive"] == "m3_evolution"]

    def totals(rows, *fields):
        return tuple(sum(int(r[k]) for r in rows) for k in fields)

    retained = pair(retention, "retained_abstentions", "retained")
    absent = (int(retention["lost_abstentions"]) + int(retention["never_observed_abstentions"]),
              int(retention["lost"]) + int(retention["never_observed"]))
    return {
        "abstention": [pair(outcomes[d], "incorrect_abstentions", "answerable") for d in DATASETS],
        "correct": [pair(outcomes[d], "correct_attempts", "attempts") for d in DATASETS],
        "sources": [pair(retention, k, "annotated") for k in ("retained", "lost", "never_observed")],
        "conditional": [retained, absent],
        "near": [totals(baseline[d], "near_duplicate_pairs", "line_pairs") for d in DATASETS],
        "eviction": [totals(baseline[d], "eviction_steps", "logged_steps") for d in DATASETS],
        "edits": totals(evolution, "proposed_adds", "proposed_updates", "proposed_deletes", "items"),
    }


def percent(pair):
    count, total = pair
    return 100 * count / total


def pdf_color(color):
    return " ".join(f"{int(color[i:i + 2], 16) / 255:.4f}" for i in (1, 3, 5))


def write_pdf(path, width, height, commands):
    stream = "\n".join(commands).encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Count 1 /Kids [3 0 R] >>",
        (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} {height}] "
         "/Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >>").encode(),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
        f"<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"\nendstream",
    ]
    data = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(len(data))
        data.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
    start = len(data)
    data.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode())
    for offset in offsets:
        data.extend(f"{offset:010d} 00000 n \n".encode())
    data.extend(f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode())
    path.write_bytes(data)


class Figure:
    """Draw one set of figure primitives into the three output formats."""

    def __init__(self, width, height, title, font_dir):
        self.width, self.height = width, height
        self.font_dir = font_dir
        self.svg = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}pt" height="{height}pt" '
            f'viewBox="0 0 {width} {height}" role="img">',
            f"<title>{escape(title)}</title>", '<g font-family="Arial, Helvetica, sans-serif">',
        ]
        self.pdf = []
        self.image = Image.new("RGB", (width * SCALE, height * SCALE), "white")
        self.draw = ImageDraw.Draw(self.image)
        self.rect(0, 0, width, height, "#FFFFFF")

    def rect(self, x, y, width, height, color):
        self.svg.append(f'<rect x="{x:g}" y="{y:g}" width="{width:g}" height="{height:g}" fill="{color}"/>')
        self.pdf.append(f"{pdf_color(color)} rg {x:g} {self.height - y - height:g} {width:g} {height:g} re f")
        self.draw.rectangle(tuple(v * SCALE for v in (x, y, x + width, y + height)), fill=color)

    def line(self, x, y, end_x, end_y, color=GRID):
        self.svg.append(f'<line x1="{x:g}" y1="{y:g}" x2="{end_x:g}" y2="{end_y:g}" '
                        f'stroke="{color}" stroke-width="0.45"/>')
        self.pdf.append(f"{pdf_color(color)} RG 0.45 w {x:g} {self.height - y:g} m "
                        f"{end_x:g} {self.height - end_y:g} l S")
        self.draw.line(tuple(v * SCALE for v in (x, y, end_x, end_y)), fill=color, width=2)

    def text(self, x, y, text, size=9, *, bold=False, anchor="start", color=INK):
        path = self.font_dir / ("arialbd.ttf" if bold else "arial.ttf")
        font = ImageFont.truetype(str(path), round(size * SCALE))
        adjustment = {"start": 0, "middle": 0.5, "end": 1}[anchor]
        start = x - adjustment * font.getlength(text) / SCALE
        left, top, right, bottom = font.getbbox(text, anchor="ls")
        if not (0 <= start + left / SCALE and start + right / SCALE <= self.width
                and 0 <= y + top / SCALE and y + bottom / SCALE <= self.height):
            raise ValueError(f"Label outside figure: {text}")
        weight = "bold" if bold else "normal"
        self.svg.append(f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" font-weight="{weight}" '
                        f'text-anchor="{anchor}" fill="{color}">{escape(text)}</text>')
        self.pdf.append(f"{pdf_color(color)} rg BT /F{2 if bold else 1} {size:g} Tf "
                        f"1 0 0 1 {start:.3f} {self.height - y:g} Tm <{text.encode('ascii').hex()}> Tj ET")
        self.draw.text((start * SCALE, y * SCALE), text, font=font, fill=color, anchor="ls")

    def heading(self, y, tag, title):
        self.text(12, y, tag, 10, bold=True)
        self.text(36, y, title, 11, bold=True)

    def legend(self, x, y, color, label):
        self.rect(x, y - 7, 9, 7, color)
        self.text(x + 13, y, label, 8.5)

    def axis(self, top, bottom, limit, ticks):
        for tick in ticks:
            x = 154 + 244 * tick / limit
            self.line(x, top, x, bottom)
            self.text(x, bottom + 11, f"{tick}%", 8, anchor="middle", color=MUTED)
        self.line(154, bottom, 398, bottom, "#777777")

    def bar(self, y, pair, color, limit=100):
        count, total = pair
        rate = percent(pair)
        width = 244 * rate / limit
        self.rect(154, y - 4, width, 8, color)
        self.text(159 + width, y + 3, f"{rate:.1f}% ({count}/{total})", 8.5)

    def dataset_legend(self):
        self.legend(154, 32, BLUE, "DisasterVQA")
        self.legend(238, 32, ORANGE, "M3-Bench-Robot")

    def save(self, directory, stem):
        (directory / f"{stem}.svg").write_text("\n".join([*self.svg, "</g></svg>", ""]), encoding="utf-8")
        write_pdf(directory / f"{stem}.pdf", self.width, self.height, self.pdf)
        self.image.save(directory / f"{stem}.png", dpi=(288, 288))


def failure_figure(data, fonts):
    fig = Figure(480, 342, "Failures, supporting source history, and abstention", fonts)
    fig.heading(16, "(a)", "Performance on answerable questions")
    fig.dataset_legend()
    fig.axis(42, 104, 100, (0, 25, 50, 75, 100))
    fig.text(145, 58, "Incorrect abstention", 8.8, anchor="end")
    fig.text(145, 91, "Full correctness among attempts", 8.8, anchor="end")
    for y, value, color in zip((49, 61, 82, 94), data["abstention"] + data["correct"],
                               (BLUE, ORANGE, BLUE, ORANGE), strict=True):
        fig.bar(y, value, color)
    fig.text(154, 128, "Correctness is measured before citation and evidence checks.", 8.3, color=MUTED)
    fig.line(12, 137, 468, 137)

    fig.heading(153, "(b)", "Supporting source history")
    total = data["sources"][0][1]
    fig.text(36, 168, f"M3-Bench-Robot annotated generated-question evaluations (n = {total})",
             8.5, color=MUTED)
    x = 36
    for value, color in zip(data["sources"], (GREEN, GOLD, MAUVE), strict=True):
        width = 428 * percent(value) / 100
        fig.rect(x, 179, width, 21, color)
        fig.text(x + width / 2, 193, f"{value[0]} ({percent(value):.1f}%)", 9, bold=True, anchor="middle")
        x += width
    fig.legend(36, 216, GREEN, "Present at answer")
    fig.legend(147, 216, GOLD, "Seen earlier, absent at answer")
    fig.legend(322, 216, MAUVE, "Never seen through answer")
    fig.line(12, 228, 468, 228)

    fig.heading(244, "(c)", "Abstention by source coverage")
    fig.axis(254, 294, 100, (0, 25, 50, 75, 100))
    fig.text(145, 266, "At least one source ID present", 8.7, anchor="end")
    fig.text(145, 285, "No supporting source ID present", 8.7, anchor="end")
    fig.bar(263, data["conditional"][0], GREEN)
    fig.bar(282, data["conditional"][1], GRAY)
    fig.text(154, 318, "Source IDs track provenance. Notes can omit the detail needed to answer.", 8.1, color=MUTED)
    fig.text(154, 331, "Rates are descriptive and do not estimate a causal effect.", 8.1, color=MUTED)
    return fig


def memory_figure(data, fonts):
    fig = Figure(480, 251, "Memory behavior in fixed baselines and M3-Bench-Robot V2 evolution", fonts)
    fig.heading(16, "(a)", "Memory behavior across fixed baselines")
    fig.dataset_legend()
    fig.axis(42, 104, 50, (0, 10, 20, 30, 40, 50))
    fig.text(145, 58, "Lexical near-duplicate pairs", 8.8, anchor="end")
    fig.text(145, 91, "Steps with logged eviction", 8.8, anchor="end")
    for y, value, color in zip((49, 61, 82, 94), data["near"] + data["eviction"],
                               (BLUE, ORANGE, BLUE, ORANGE), strict=True):
        fig.bar(y, value, color, limit=50)
    fig.text(36, 128, "Near duplicates: nonidentical within-snapshot pairs, word-set Jaccard >= 0.65.",
             8.3, color=MUTED)
    fig.line(12, 138, 468, 138)
    fig.heading(154, "(b)", "Proposed edits in M3-Bench-Robot V2 evolution")
    adds, updates, deletes, steps = data["edits"]
    fig.text(36, 171, f"Last valid proposal per step across {steps} item steps", 8.5, color=MUTED)
    for x, label, value in zip((105, 240, 375), ("Additions", "Updates", "Deletions"),
                               (adds, updates, deletes), strict=True):
        fig.text(x, 199, str(value), 19, bold=True, anchor="middle")
        fig.text(x, 217, label, 9, anchor="middle")
    fig.text(36, 239, "Proposal counts are distinct from committed edits and budget evictions.",
             8.3, color=MUTED)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diagnostics", type=Path, default=ROOT / "outputs/diagnostics/failure_analysis")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "docs/research/final_paper")
    parser.add_argument("--font-dir", type=Path, default=Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts")
    args = parser.parse_args()
    data = load_data(args.diagnostics)
    figures = [
        (failure_figure(data, args.font_dir), "failure_analysis_three_panel"),
        (memory_figure(data, args.font_dir), "failure_analysis_memory_behavior"),
    ]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for figure, name in figures:
        figure.save(args.output_dir, name)


if __name__ == "__main__":
    main()
