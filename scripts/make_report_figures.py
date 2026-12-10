"""Figures, results table and number audit for the streaMRAG report.

Reads outputs/archive/<dataset>/<run>/archive.json (read-only) and writes into outputs/report/:
  figures/fig_{evolution,baselines,transfer,outcomes,m3_sets}.{pdf,png}
  results_table.tex   (booktabs, \\label{tab:main})
  numbers.md          (every plotted / tabulated number with its archive and node)

Run from anywhere:  python scripts/make_report_figures.py   (needs matplotlib + numpy)

Conventions
- Score = scores.esqa_mean; "correct" = scores.correct_count (on M3 this includes correct abstentions).
- Best node = highest esqa_mean, ties broken by more correct answers, then the earlier node.
- Nodes without scores (unfinished iterations) are skipped.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "outputs" / "archive"
OUT = ROOT / "outputs" / "report"
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- style
# Okabe-Ito palette (colorblind safe). One meaning per colour across all figures.
OI = dict(black="#000000", orange="#E69F00", sky="#56B4E9", green="#009E73",
          yellow="#F0E442", blue="#0072B2", vermillion="#D55E00", purple="#CC79A7", grey="#999999")
C_BASE, C_V2, C_V3, C_TR = OI["grey"], OI["blue"], OI["vermillion"], OI["green"]
SEED_ALPHA = 0.45                      # seed bars = same hue, lighter
W1, W2 = 3.3, 6.9                      # single column / full width (inches)

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7, "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "pdf.fonttype": 42, "ps.fonttype": 42,          # embed TrueType: editable text in the PDF
    "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
YLABEL = "ESQA score"

# ---------------------------------------------------------------- data
DS = {"dvqa": ("disastervqa", 25, "DisasterVQA"), "m3": ("m3bench", 50, "M3-Bench")}
RUNS = {
    ("dvqa", "v2"): "disastervqa/qwen_population_v2",
    ("dvqa", "v3"): "disastervqa/dvqa_evolution_v3",
    ("m3", "v2"): "m3bench/m3_evolution",
    ("m3", "v3"): "m3bench/m3_evolution_v3",
    ("dvqa", "transfer"): "disastervqa/dvqa_transfer_m3_1",   # DVQA target, node 0 from M3
    ("m3", "transfer"): "m3bench/m3_transfer_dvqa_1",         # M3 target, node 0 from DVQA
}
# (key, label, frame used by the memory agent; "—" = method has no memory-agent prompt)
BASELINES = [("fifo", "FIFO", "—"), ("nli", "NLI fact memory", "—"),
             ("nli_prompt", "NLI prompt", "v2"), ("entity_index", "Entity index", "v2"),
             ("rolling_summary", "Rolling summary", "v2")]
BASE_PREFIX = {"dvqa": "disastervqa/short5_qwen_", "m3": "m3bench/transfer5_frames_"}


def load(rel: str) -> list[dict]:
    nodes = json.loads((ARCH / rel / "archive.json").read_text(encoding="utf-8"))
    return [n for n in nodes if n.get("scores")]


def score(n):   return n["scores"]["esqa_mean"]
def ncorr(n):   return int(n["scores"]["correct_count"].split("/")[0])
def cc(n):      return n["scores"]["correct_count"]


def best(nodes, upto=None):
    pool = [n for n in nodes if upto is None or n["node_id"] < upto]
    return max(pool, key=lambda n: (score(n), ncorr(n), -n["node_id"]))


def ties(nodes, b):
    return [n["node_id"] for n in nodes if score(n) == score(b)]


arch = {k: load(v) for k, v in RUNS.items()}
base = {(d, k): load(BASE_PREFIX[d] + k)[0] for d in DS for k, _, _ in BASELINES}
for d, (dsdir, nq, _) in DS.items():           # sanity: every node answered the full question set
    for n in [x for (dd, _), v in arch.items() if dd == d for x in v] + [base[(d, k)] for k, _, _ in BASELINES]:
        assert int(cc(n).split("/")[1]) == nq, (d, n["node_id"], cc(n))
        assert sum(n["scores"]["categories"].values()) == nq, (d, n["node_id"])
        assert n["budget"] == 512


def methods(d):
    """Rows shared by the baseline / outcome / M3-set figures: (label, node, colour, alpha, source)."""
    rows = [(lab, base[(d, k)], C_BASE, 1.0, f"{BASE_PREFIX[d]}{k} n0") for k, lab, _ in BASELINES]
    for v, c in (("v2", C_V2), ("v3", C_V3)):
        a, b = arch[(d, v)], best(arch[(d, v)])
        rows.append((f"Evolution {v} seed", a[0], c, SEED_ALPHA, f"{RUNS[(d, v)]} n0"))
        rows.append((f"Evolution {v} best", b, c, 1.0, f"{RUNS[(d, v)]} n{b['node_id']}"))
    return rows


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}")
    plt.close(fig)


def panel_tag(ax, i, d):
    ax.text(0.0, 1.02, f"({'ab'[i]}) {DS[d][2]}", transform=ax.transAxes, ha="left", va="bottom",
            fontsize=8, fontweight="bold")


# ---------------------------------------------------------------- fig 1: evolution curves
fig, axes = plt.subplots(1, 2, figsize=(W2, 2.3))
for i, (ax, d) in enumerate(zip(axes, DS)):
    for v, c in (("v2", C_V2), ("v3", C_V3)):
        a = arch[(d, v)]
        x = np.array([n["node_id"] for n in a]); y = np.array([score(n) for n in a])
        ax.plot(x, y, ls="--", lw=0.7, marker="o", ms=2.8, color=c, alpha=0.55)
        ax.step(x, np.maximum.accumulate(y), where="post", lw=1.6, color=c)
    ax.set_xlabel("Node index"); ax.set_ylabel(YLABEL)
    ax.set_xlim(-0.5, 19.5); ax.set_xticks(range(0, 20, 2))
    ax.set_ylim(0, 0.5 if d == "dvqa" else 0.3)
    panel_tag(ax, i, d)
handles = [plt.Line2D([], [], color=C_V2, ls="--", marker="o", ms=2.8, lw=0.7, alpha=0.55, label="v2 candidate"),
           plt.Line2D([], [], color=C_V2, lw=1.6, label="v2 best so far"),
           plt.Line2D([], [], color=C_V3, ls="--", marker="o", ms=2.8, lw=0.7, alpha=0.55, label="v3 candidate"),
           plt.Line2D([], [], color=C_V3, lw=1.6, label="v3 best so far")]
fig.legend(handles=handles, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.1), frameon=False)
fig.tight_layout()
save(fig, "fig_evolution")

# ---------------------------------------------------------------- fig 2: baselines vs evolution
fig, axes = plt.subplots(1, 2, figsize=(W2, 2.6), sharey=True)
for i, (ax, d) in enumerate(zip(axes, DS)):
    rows = methods(d)[::-1]                                   # first row on top
    nq = DS[d][1]
    ys = np.arange(len(rows))
    for y, (lab, n, c, al, _) in zip(ys, rows):
        ax.barh(y, score(n), color=c, alpha=al, height=0.7, edgecolor=c, lw=0.6)
        node = f" (n{n['node_id']})" if "best" in lab else ""
        ax.text(score(n) + 0.006, y, f"{score(n):.2f} · {cc(n)}{node}", va="center", fontsize=6.5)
    ax.set_yticks(ys, [r[0] for r in rows])
    ax.set_xlim(0, 0.58 if d == "dvqa" else 0.33)
    ax.set_xlabel(YLABEL)
    ax.axhline(len(rows) - len(BASELINES) - 0.5, color="0.75", lw=0.5)   # baselines | evolution
    panel_tag(ax, i, d)
    ax.tick_params(axis="y", length=0)
fig.legend(handles=[Patch(color=C_BASE, label="Fixed baseline"),
                    Patch(color=C_V2, label="Evolution, v2 frame (lighter = seed)"),
                    Patch(color=C_V3, label="Evolution, v3 frame (lighter = seed)")],
           ncol=3, loc="upper center", bbox_to_anchor=(0.55, 1.08), frameon=False)
fig.tight_layout()
save(fig, "fig_baselines")

# ---------------------------------------------------------------- fig 3: transfer
TR_BARS = [("Seed, from scratch", C_V2, SEED_ALPHA, None),
           ("Best from scratch, nodes 0–9", C_V2, 1.0, None),
           ("Best from scratch, nodes 0–19", "white", 1.0, "////"),
           ("Transferred node 0", C_TR, SEED_ALPHA, None),
           ("Best after transfer, nodes 0–9", C_TR, 1.0, None)]


def transfer_nodes(d):
    s, t = arch[(d, "v2")], arch[(d, "transfer")]
    return [s[0], best(s, upto=10), best(s), t[0], best(t)]


fig, ax = plt.subplots(figsize=(W1, 2.5))
w = 0.16
for gi, d in enumerate(DS):
    for bi, (n, (lab, c, al, hatch)) in enumerate(zip(transfer_nodes(d), TR_BARS)):
        x = gi + (bi - 2) * w
        ax.bar(x, score(n), w * 0.92, color=c, alpha=al, hatch=hatch,
               edgecolor=C_V2 if hatch else c, lw=0.6, label=lab if gi == 0 else None)
        ax.text(x, score(n) + 0.008, cc(n).split("/")[0], ha="center", fontsize=6)
ax.set_xticks(range(len(DS)), [f"{DS[d][2]}\n(correct of {DS[d][1]})" for d in DS])
ax.set_ylabel(YLABEL); ax.set_ylim(0, 0.5)
ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.32), frameon=False, fontsize=6,
          handlelength=1.2, columnspacing=0.8)
ax.tick_params(axis="x", length=0)
fig.tight_layout()
save(fig, "fig_transfer")

# ---------------------------------------------------------------- fig 4: outcome categories
GROUPS = [("Correct", ["correct"], OI["green"]),
          ("Correct abstention", ["correct_abstention"], OI["sky"]),
          ("Partially correct", ["partially_correct"], OI["yellow"]),
          ("Wrong answer", ["wrong_answer", "wrong_answer_evidence_in_memory",
                           "wrong_answer_evidence_missing"], OI["vermillion"]),
          ("Invalid citation / unsupported", ["invalid_citation", "unsupported"], OI["purple"]),
          ("Unnecessary abstention", ["unnecessary_abstention"], OI["orange"]),
          ("Abstained", ["abstained", "abstained_evidence_missing"], "#C8C8C8")]
KNOWN = {k for _, ks, _ in GROUPS for k in ks}


def outcome_rows(d):
    t = arch[(d, "transfer")]
    b = best(t)
    return methods(d) + [("Transfer best", b, C_TR, 1.0, f"{RUNS[(d, 'transfer')]} n{b['node_id']}")]


fig, axes = plt.subplots(1, 2, figsize=(W2, 2.9), sharey=True)
for i, (ax, d) in enumerate(zip(axes, DS)):
    rows = outcome_rows(d)[::-1]
    nq = DS[d][1]
    for y, (lab, n, *_rest) in enumerate(rows):
        cats = n["scores"]["categories"]
        assert set(cats) <= KNOWN, set(cats) - KNOWN
        left = 0.0
        for g, ks, c in GROUPS:
            f = sum(cats.get(k, 0) for k in ks) / nq
            if f:
                ax.barh(y, f, left=left, color=c, height=0.72, edgecolor="white", lw=0.4)
                if f >= 0.08:
                    ax.text(left + f / 2, y, f"{f:.2f}".lstrip("0"), ha="center", va="center", fontsize=5.5)
            left += f
        assert abs(left - 1) < 1e-9
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_xlim(0, 1); ax.set_xlabel("Fraction of questions")
    ax.axhline(len(rows) - len(BASELINES) - 0.5, color="black", lw=0.6)   # baselines | evolution
    for y, (lab, n, *_r) in enumerate(rows):
        if "best" in lab:
            ax.text(1.01, y, f"n{n['node_id']}", va="center", fontsize=6, transform=ax.get_yaxis_transform())
    panel_tag(ax, i, d)
    ax.tick_params(axis="y", length=0)
fig.legend(handles=[Patch(color=c, label=g) for g, _, c in GROUPS], ncol=4, loc="upper center",
           bbox_to_anchor=(0.55, 1.12), frameon=False)
fig.tight_layout()
save(fig, "fig_outcomes")

# ---------------------------------------------------------------- fig 5: M3 question sets
SETS = [("m3", "Original M3-Bench", OI["purple"]), ("generated", "Generated", OI["sky"])]
rows = outcome_rows("m3")
rows.insert(-1, ("Transferred node 0", arch[("m3", "transfer")][0], C_TR, SEED_ALPHA,
                 f"{RUNS[('m3', 'transfer')]} n0"))
rows = rows[::-1]
fig, ax = plt.subplots(figsize=(W1, 3.4))
h = 0.38
for y, (lab, n, *_r) in enumerate(rows):
    for si, (sk, slab, c) in enumerate(SETS):
        s = n["scores"]["by_set"][sk]
        yy = y + (0.5 - si) * h
        ax.barh(yy, s["mean"], h * 0.92, color=c, label=slab if y == 0 else None)
        ax.text(s["mean"] + 0.005, yy, f"{s['correct']}/{s['n']}", va="center", fontsize=5.5)
ax.set_yticks(range(len(rows)), [r[0] for r in rows])
ax.set_xlim(0, 0.45); ax.set_xlabel(YLABEL)
ax.tick_params(axis="y", length=0)
hs, ls = ax.get_legend_handles_labels()
ax.legend(hs, ls, ncol=2, loc="upper center", bbox_to_anchor=(0.3, 1.07), frameon=False)
fig.tight_layout()
save(fig, "fig_m3_sets")

# ---------------------------------------------------------------- results_table.tex
def cell(n):
    return f"{score(n):.2f} ({ncorr(n)})"


TAB = [(lab, fr, base[("dvqa", k)], base[("m3", k)]) for k, lab, fr in BASELINES]
TAB += [("Evolution seed", "v2", arch[("dvqa", "v2")][0], arch[("m3", "v2")][0]),
        ("Evolution best", "v2", best(arch[("dvqa", "v2")]), best(arch[("m3", "v2")])),
        ("Evolution best", "v3", best(arch[("dvqa", "v3")]), best(arch[("m3", "v3")])),
        ("Best after transfer", "v2", best(arch[("dvqa", "transfer")]), best(arch[("m3", "transfer")]))]
top = [max(score(r[2 + j]) for r in TAB) for j in (0, 1)]
lines = [r"\begin{table}[t]", r"\centering", r"\small", r"\setlength{\tabcolsep}{4pt}",
         r"\caption{ESQA score (number of correct answers in parentheses) at a 512-token memory budget; single run per entry. "
         r"Frame: prompt frame of the memory agent (--: FIFO and NLI fact memory use no memory-agent prompt). "
         r"Best nodes: DisasterVQA v2 n%d, v3 n%d, transfer n%d; M3-Bench v2 n%d, v3 n%d, transfer n%d. "
         r"Transfer rows: DisasterVQA started from M3-Bench v2 n6, M3-Bench from DisasterVQA v2 n2 (best of its first 10 nodes); both ran 10 nodes. "
         r"One question is 0.04 on DisasterVQA and 0.02 on M3-Bench. Best per column in bold.}" % (
             best(arch[("dvqa", "v2")])["node_id"], best(arch[("dvqa", "v3")])["node_id"],
             best(arch[("dvqa", "transfer")])["node_id"], best(arch[("m3", "v2")])["node_id"],
             best(arch[("m3", "v3")])["node_id"], best(arch[("m3", "transfer")])["node_id"]),
         r"\label{tab:main}", r"\begin{tabular}{llcc}", r"\toprule",
         r"Method & Frame & DisasterVQA & M3-Bench \\", r" & & (of 25) & (of 50) \\", r"\midrule"]
for i, (lab, fr, nd, nm) in enumerate(TAB):
    cs = [(r"\textbf{%s}" if score(n) == t else "%s") % cell(n) for n, t in zip((nd, nm), top)]
    lines.append(f"{lab} & {fr if fr != '—' else '--'} & {cs[0]} & {cs[1]} \\\\")
    if i == len(BASELINES) - 1:
        lines.append(r"\midrule")
lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]
(OUT / "results_table.tex").write_text("\n".join(lines), encoding="utf-8")

# ---------------------------------------------------------------- numbers.md
md = ["# Numbers used in the report figures and table",
      "", "Generated by `scripts/make_report_figures.py` from `outputs/archive/*/*/archive.json`. Score = `esqa_mean`; "
      "correct = `correct_count` (M3: includes correct abstentions). Best node = max score, then max correct, "
      "then earliest node. Transfer node 0 sources are read from `created_by.from`. One question = 0.04 (DVQA, 25 q) / 0.02 (M3, 50 q). Budget 512 everywhere.", ""]
md += ["## Evolution / transfer runs (every scored node; used in fig_evolution, best-so-far is the running max)", ""]
for (d, v), rel in RUNS.items():
    a = arch[(d, v)]
    b = best(a)
    origin = a[0]["created_by"]
    md.append(f"**{rel}** ({v}, frame {a[0]['models'].get('profile')}): {len(a)} scored nodes; "
              f"best n{b['node_id']} = {score(b):.2f} ({cc(b)}); nodes tied on score: {ties(a, b)}; "
              f"best within nodes 0–9: n{best(a, 10)['node_id']} = {score(best(a, 10)):.2f} ({cc(best(a, 10))}); "
              f"node 0 created_by: `{ {k: v_ for k, v_ in origin.items() if k in ('kind', 'source', 'from', 'archive', 'node', 'source_archive', 'source_node')} or origin.get('kind') }`")
    md.append("")
    md.append("| node | parent | score | correct |")
    md.append("|---|---|---|---|")
    md += [f"| {n['node_id']} | {n['parent_id']} | {score(n):.2f} | {cc(n)} |" for n in a]
    md.append("")
md += ["## Baselines (single node each; fig_baselines, fig_outcomes, results_table)", "",
       "| dataset | method | archive | frame | score | correct |", "|---|---|---|---|---|---|"]
for d in DS:
    for k, lab, fr in BASELINES:
        n = base[(d, k)]
        md.append(f"| {d} | {lab} | {BASE_PREFIX[d]}{k} | {fr} | {score(n):.2f} | {cc(n)} |")
md += ["", "## fig_transfer bars", "", "| target | bar | archive / node | score | correct |", "|---|---|---|---|---|"]
for d in DS:
    srcs = [RUNS[(d, "v2")]] * 3 + [RUNS[(d, "transfer")]] * 2
    for (lab, *_), n, s in zip(TR_BARS, transfer_nodes(d), srcs):
        md.append(f"| {DS[d][2]} | {lab} | {s} n{n['node_id']} | {score(n):.2f} | {cc(n)} |")
md += ["", "## fig_outcomes: raw categories (counts) per method", "",
       "Groups: " + "; ".join(f"{g} = {'+'.join(ks)}" for g, ks, _ in GROUPS), ""]
for d in DS:
    md.append(f"**{DS[d][2]}** (n = {DS[d][1]})"); md.append("")
    md.append("| method | archive / node | score | categories |"); md.append("|---|---|---|---|")
    for lab, n, _c, _a, src in outcome_rows(d):
        md.append(f"| {lab} | {src} | {score(n):.2f} | {json.dumps(n['scores']['categories'], sort_keys=True)} |")
    md.append("")
md += ["## fig_m3_sets: scores.by_set (mean, correct/n)", "", "| method | archive / node | original M3 | generated |",
       "|---|---|---|---|"]
for lab, n, _c, _a, src in rows[::-1]:
    bs = n["scores"]["by_set"]
    md.append(f"| {lab} | {src} | {bs['m3']['mean']:.3f} ({bs['m3']['correct']}/{bs['m3']['n']}) | "
              f"{bs['generated']['mean']:.3f} ({bs['generated']['correct']}/{bs['generated']['n']}) |")
md += ["", "## results_table.tex rows", "", "| row | frame | DVQA | M3 |", "|---|---|---|---|"]
md += [f"| {lab} | {fr} | {cell(nd)} n{nd['node_id']} | {cell(nm)} n{nm['node_id']} |" for lab, fr, nd, nm in TAB]
(OUT / "numbers.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("wrote", *sorted(p.name for p in FIG.iterdir()), "results_table.tex numbers.md")
