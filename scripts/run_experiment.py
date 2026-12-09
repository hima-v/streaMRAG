"""Run the self-improving memory-agent experiment (codebase_plan.md §11).

Each dataset has its own setups file, configs/experiments/<dataset>.yaml, with named experiments
(short5, long5, ...); --dataset picks the file and --experiment the setup.

  # build the stream pools once
  python scripts/build_streams.py disastervqa --length 10      # 70 short streams (5 questions each)
  python scripts/build_streams.py disastervqa --length 20      # 34 long streams (10 questions each)

  # new archive from the minimal seeds: 3 iterations -> 3 scored nodes, each on the same 5 short streams
  python scripts/run_experiment.py --dataset disastervqa --experiment short5 --archive run3

  # transfer: root node = an evolved DisasterVQA node's strategy + meta harness, scored on M3-Bench
  python scripts/run_experiment.py --dataset m3bench --experiment transfer5 --archive m3_transfer --transfer-from qwen_population/19

  # continue it (settings and streams are read from the archive)
  python scripts/run_experiment.py --dataset disastervqa --archive run3 --iterations 5

One iteration adds and scores exactly one node:
  - empty archive: create the root node from the profile's seeds (default profile: the experiment config's,
    minimal_v3; archives created before profiles were stored fall back to minimal)
  - otherwise:     parent = best-scoring node; the meta agent (Nemotron, following the parent's
                   meta harness) reads ONLY the parent's strategy, harness and evaluation log and
                   writes a new meta harness H', then, following H', a new memory strategy S' from
                   the parent's strategy -> child node (S', H'). Sampling is seeded by the child's id.
  - score the node on the archive's evaluation streams (the same streams for every node):
      memory pass  (Nemotron + strategy; never sees the questions)  for each stream, from empty memory
      answer pass  (Qwen2-VL-7B, fixed prompt)       only after the LAST item of each stream
      evaluation   (Qwen2-VL-7B + deterministic rules) -> stream score; node score = mean over streams
"""
from __future__ import annotations

import argparse
import datetime as dt
import time
from pathlib import Path

from streamrag.baselines.fifo import run_fifo_pass
from streamrag.baselines.nli_memory import run_nli_pass

import yaml

from streamrag.quiet import quiet

quiet()                                   # silence library logging before any model code is imported

from streamrag.config import CONFIG_DIR, OUTPUT_DIR, load_yaml  # noqa: E402
from streamrag.data.streams import (MODALITIES, list_streams, load_stream, segment_stream,  # noqa: E402
                                    select_streams, stream_dir)
from streamrag.eval.judge import (EVALUATOR_VERSION, Evaluator, answer_text_of, build_meta_log,  # noqa: E402
                                  combine, evaluate, summarize)
from streamrag.memory.agent import run_memory_pass  # noqa: E402
from streamrag.memory.eviction import EVICTION_POLICIES  # noqa: E402
from streamrag.meta.archive import Archive, Node, text_id  # noqa: E402
from streamrag.meta.meta_agent import MetaAgent  # noqa: E402
from streamrag.models import load_model, unload  # noqa: E402
from streamrag.qa.answering import run_answer_pass  # noqa: E402
from streamrag.records import read_records, write_json  # noqa: E402
from streamrag.eval.reports import write_stream_eval_md, write_streams_md  # noqa: E402


class Progress:
    """One line per event: <timestamp> [run | iteration i/n | node k | stream s] +elapsed message."""

    def __init__(self, run: str, n_iter: int):
        self.run, self.n_iter, self.it, self.node, self.stream = run, n_iter, 0, None, None
        self.t0 = time.time()

    def __call__(self, msg: str) -> None:
        parts = [self.run] + ([f"iteration {self.it}/{self.n_iter}"] if self.it else [])
        if self.node is not None:
            parts.append(f"node {self.node}")
        if self.stream:
            parts.append(f"stream {self.stream}")
        m, sec = divmod(int(time.time() - self.t0), 60)
        now = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"{now} [{' | '.join(parts)}] +{m:02d}:{sec:02d}  {msg}", flush=True)


def profile_files(profile: str, dataset: str) -> dict:
    return {k: v.format(dataset=dataset) for k, v in load_yaml("eval")["profiles"][profile].items()}


def seed_files(setup: dict) -> dict:
    """The profile's files, with the seed strategy replaced by the experiment's `seed_strategy` if it sets one.

    With memory_strategy and meta_harness both fixed, this scores a hand-written strategy as a baseline
    (e.g. strategies/seeds/nli_prompt.md) on the same memory-agent harness the evolving archives use.
    """
    pf = profile_files(setup["profile"], setup["dataset"])
    if setup.get("seed_strategy"):
        if not (CONFIG_DIR / setup["seed_strategy"]).is_file():
            raise SystemExit(f"seed_strategy not found: configs/{setup['seed_strategy']}")
        pf["seed_strategy"] = setup["seed_strategy"]
    return pf


def read_cfg(rel: str) -> str:
    return (CONFIG_DIR / rel).read_text()


def prompt_versions(profile: str, dataset: str) -> dict:
    pf = profile_files(profile, dataset)
    files = [pf["memory_frame"], pf["harness_frame"], pf["strategy_frame"],
             "answering/prompt.txt", "judge/answer.txt", "judge/evidence.txt"]
    if pf.get("perception_frame"):                       # two-stage profiles (minimal_v3)
        files.insert(0, pf["perception_frame"])
    if (CONFIG_DIR / "judge" / f"answer_{dataset}.txt").exists():    # dataset-specific judge prompt (M3-Bench)
        files.append(f"judge/answer_{dataset}.txt")
    return {f: text_id(read_cfg(f)) for f in files}


def eval_streams(node: Node) -> list[dict]:
    if node.eval_streams:                               # experiment-config archives: fixed list of stream ids
        d = stream_dir(node.dataset, node.eval_stream)
        modality = (node.models.get("experiment") or {}).get("modality")    # M3-Bench: frames | frames+dialogue
        return [load_stream(d / f"{sid}.json", modality) for sid in node.eval_streams]
    for p in list_streams(node.dataset, "dev"):         # older archives: one base stream, split into segments
        s = load_stream(p)
        if s["stream_id"] == node.eval_stream:
            return segment_stream(s, node.stream_length)
    raise SystemExit(f"stream {node.eval_stream} not found; run: python scripts/build_streams.py {node.dataset} --split dev")


# ----------------------------------------------------------------------------- streams
ROLE_KEYS = ["memory_agent", "meta_agent", "answering_agent", "evaluator"]


def archive_streams(dataset: str, name: str) -> tuple[list[str], int]:
    """Evaluation stream ids and stream length of another archive of the same dataset."""
    d = OUTPUT_DIR / "archive" / dataset / name
    if not (d / "archive.json").exists() and not (d / "archive.jsonl").exists():
        raise SystemExit(f"archive '{name}' not found at {d}")
    root = min(read_records(d / "archive.json"), key=lambda r: r["node_id"])
    if not root.get("eval_streams"):
        raise SystemExit(f"archive '{name}' has no stream list (it predates the experiment configs)")
    return list(root["eval_streams"]), root["stream_length"]


def resolve_transfer(spec: str) -> dict:
    """--transfer-from: '<archive>/<node>' (archive name unique across datasets) or '<dataset>/<archive>/<node>'.
    Returns the source node's memory strategy and meta harness (exact texts) and where they came from."""
    parts = [p for p in str(spec).strip().strip("/").split("/") if p]
    if len(parts) not in (2, 3) or not parts[-1].isdigit():
        raise SystemExit(f"--transfer-from expects <archive>/<node> or <dataset>/<archive>/<node>, not '{spec}'")
    node_id, base = int(parts[-1]), OUTPUT_DIR / "archive"
    has = lambda d: (d / "archive.json").exists() or (d / "archive.jsonl").exists()
    dirs = [base / parts[0] / parts[1]] if len(parts) == 3 else sorted(base.glob(f"*/{parts[0]}"))
    dirs = [d for d in dirs if d.is_dir() and has(d)]
    if not dirs:
        raise SystemExit(f"--transfer-from: archive '{'/'.join(parts[:-1])}' not found under {base}")
    if len(dirs) > 1:
        raise SystemExit(f"--transfer-from: archive '{parts[0]}' exists for several datasets "
                         f"({', '.join(d.parent.name for d in dirs)}); use <dataset>/<archive>/<node>")
    d = dirs[0]
    src = Archive(d.parent.name, d.name)
    if node_id not in src.nodes:
        raise SystemExit(f"--transfer-from: archive {d.parent.name}/{d.name} has no node {node_id} "
                         f"(nodes {sorted(src.nodes)})")
    n = src.nodes[node_id]
    nd = d / f"node_{node_id:04d}"
    if not (nd / "strategy.md").exists() or not (nd / "meta_harness.md").exists():
        raise SystemExit(f"--transfer-from: {nd} lacks strategy.md or meta_harness.md")
    return {"from": f"{d.parent.name}/{d.name}/{node_id}", "strategy": src.strategy(node_id),
            "harness": src.harness(node_id), "source_strategy_id": n.strategy_id,
            "source_harness_id": n.harness_id, "source_score": (n.scores or {}).get("esqa_mean"),
            "source_memory_agent": n.models.get("memory_agent"), "source_profile": n.models.get("profile")}


def resolve_streams(setup: dict, progress: Progress) -> None:
    """Apply streams_from / exclude_streams_from (new archives only) to the setup, in place."""
    if setup.get("streams_from"):
        ids, length = archive_streams(setup["dataset"], setup["streams_from"])
        if length != setup["stream_length"]:
            progress(f"archive {setup['streams_from']} uses streams of {length} photos; using that length")
        setup.update(stream_length=length, stream_selection="list", streams=ids, n_streams=len(ids))
        progress(f"reusing the {len(ids)} evaluation streams of archive {setup['streams_from']}")
    excl = setup.get("exclude_streams_from") or []
    if isinstance(excl, str):
        excl = [excl]
    setup["exclude_streams_from"] = excl
    if excl and setup.get("streams_from"):
        raise SystemExit("use either streams_from or exclude_streams_from, not both")
    setup["excluded_streams"] = sorted({i for name in excl for i in archive_streams(setup["dataset"], name)[0]})


# ----------------------------------------------------------------------------- steps
def create_root(arch: Archive, setup: dict, roles: dict, progress: Progress) -> Node:
    resolve_streams(setup, progress)
    pool = setup.get("pool") or f"len{setup['stream_length']}"     # M3-Bench: pool w<window seconds>
    pool_streams = [load_stream(p, setup.get("modality")) for p in list_streams(setup["dataset"], pool)]
    if not pool_streams:
        raise SystemExit(f"no {pool} streams; run: python scripts/build_streams.py {setup['dataset']}"
                         + ("" if setup.get("pool") else f" --length {setup['stream_length']}"))
    if setup["excluded_streams"]:
        n0 = len(pool_streams)
        pool_streams = [s for s in pool_streams if s["stream_id"] not in set(setup["excluded_streams"])]
        progress(f"excluding the streams of archive(s) {', '.join(setup['exclude_streams_from'])}: "
                 f"{n0 - len(pool_streams)} removed, {len(pool_streams)} {pool} streams left to choose from")
        if setup["n_streams"] not in (None, "all") and int(setup["n_streams"]) > len(pool_streams):
            raise SystemExit(f"only {len(pool_streams)} streams left after exclusion, {setup['n_streams']} requested")
    chosen = select_streams(pool_streams, setup["n_streams"], setup["stream_selection"],
                            setup["selection_seed"], setup.get("streams"))
    pf = seed_files(setup)
    if setup.get("transfer_from"):                      # root = another archive's node (strategy + meta harness)
        t = resolve_transfer(setup["transfer_from"])
        S, H = t["strategy"], t["harness"]
        created = {"kind": "transfer", **{k: v for k, v in t.items() if k not in ("strategy", "harness")}}
        origin = f"node {t['from']} (score {t['source_score']})"
        if t["source_memory_agent"] and t["source_memory_agent"] != roles["memory_agent"]:
            progress(f"warning: node {t['from']} was evolved with memory agent {t['source_memory_agent']}, "
                     f"this archive uses {roles['memory_agent']}")
    else:
        S, H = read_cfg(pf["seed_strategy"]), read_cfg(pf["seed_harness"])
        created = {"kind": "seed", "strategy": f"configs/{pf['seed_strategy']}", "harness": f"configs/{pf['seed_harness']}"}
        origin = f"the {setup['profile']} seeds"
    node = Node(0, None, setup["dataset"], pool, setup["budget"], text_id(S), text_id(H),
                {"memory_strategy": setup["memory_strategy"], "meta_harness": setup["meta_harness"]},
                created,
                models={**roles, "profile": setup["profile"], "prompts": prompt_versions(setup["profile"], setup["dataset"]),
                        "experiment": setup},
                stream_length=setup["stream_length"], eval_streams=[c["stream_id"] for c in chosen])
    arch.save(node, S, H)
    md = write_streams_md(arch.dir, chosen, setup)
    progress.node = 0
    progress(f"created root node 0 from {origin} | memory agent {roles['memory_agent']} | "
             f"experiment {setup['experiment']}: "
             + (f"{len(chosen)} streams of {setup['stream_length']} photos " if setup["stream_length"]
                else f"{len(chosen)} streams of {', '.join(str(c['n_steps']) for c in chosen)} items ")
             + f"({sum(len(c['questions']) for c in chosen)} questions), budget {setup['budget']} tokens | {md.name}")
    return node


def propose_child(arch: Archive, parent: Node, roles: dict, meta_vlm, progress: Progress) -> Node:
    root = arch.nodes[0]
    profile = root.models.get("profile", "minimal")
    pf = profile_files(profile, parent.dataset)
    S, H = arch.strategy(parent.node_id), arch.harness(parent.node_id)
    log = (arch.node_dir(parent.node_id) / "meta_log.md").read_text()   # direct parent only
    meta = MetaAgent(meta_vlm, parent.dataset, read_cfg(pf["harness_frame"]), read_cfg(pf["strategy_frame"]))
    sw = root.switches
    child_id = arch.new_id()
    progress.node, progress.stream = child_id, None
    progress(f"parent = node {parent.node_id} (score {parent.scores['esqa_mean']})")
    siblings = {(k.strategy_id, k.harness_id) for k in arch.children(parent.node_id)}
    for attempt in range(load_yaml("eval")["meta_agent"]["max_resample"] + 1):
        seed = 1000 * child_id + attempt
        if sw["meta_harness"] == "dynamic":
            progress("meta agent: writing the new meta harness")
        h = meta.update_harness(H, S, log, seed) if sw["meta_harness"] == "dynamic" else \
            {"text": H, "rationale": "(meta harness fixed)", "parsed": True, "raw": ""}
        if sw["memory_strategy"] == "dynamic":
            progress("meta agent: writing the new memory strategy (following the new harness)")
        s = meta.update_strategy(h["text"], S, log, parent.budget, seed + 1) if sw["memory_strategy"] == "dynamic" else \
            {"text": S, "rationale": "(memory strategy fixed)", "changes": [], "parsed": True, "raw": ""}
        fixed_both = sw["meta_harness"] == "fixed" and sw["memory_strategy"] == "fixed"
        if fixed_both or (text_id(s["text"]), text_id(h["text"])) not in siblings:
            break
        progress(f"child duplicates a sibling; re-sampling (attempt {attempt + 1})")
    child = Node(child_id, parent.node_id, parent.dataset, parent.eval_stream, parent.budget,
                 text_id(s["text"]), text_id(h["text"]), sw,
                 {"kind": "meta", "harness_rationale": h.get("rationale"), "strategy_rationale": s.get("rationale"),
                  "changes": s.get("changes"), "harness_parsed": h.get("parsed"), "strategy_parsed": s.get("parsed"),
                  "meta_seed": seed},
                 models={**roles, "profile": profile, "prompts": prompt_versions(profile, parent.dataset),
                         "experiment": root.models.get("experiment")},
                 stream_length=parent.stream_length, eval_streams=list(parent.eval_streams))
    arch.save(child, s["text"], h["text"])
    d = arch.node_dir(child.node_id)
    (d / "meta_raw_harness.txt").write_text(h.get("raw", ""))
    (d / "meta_raw_strategy.txt").write_text(s.get("raw", ""))
    progress(f"created child node {child.node_id} (harness {child.harness_id}, strategy {child.strategy_id})")
    return child



def memory_passes(
    arch: Archive,
    node: Node,
    memory_vlm,
    progress: Progress,
    memory_method: str = "agent",
    eviction_policy: str = "oldest",
    reject_duplicates: bool = False,
    nli_settings: dict | None = None,
) -> list[tuple]:
    pf = profile_files(arch.nodes[0].models.get("profile", "minimal"), node.dataset)
    nli_settings = dict(nli_settings or {})
    nli_model = None
    if memory_method == "nli":
        nli_model = load_model(nli_settings.pop("model", "nli-deberta-large"))
    out = []

    for seg in eval_streams(node):
        run_dir = arch.node_dir(node.node_id) / "runs" / seg["stream_id"]
        progress.node, progress.stream = node.node_id, seg["stream_id"]
        progress(f"memory pass: {seg['n_steps']} evidence items ({seg['items'][0]['item_id']}-"
                 f"{seg['items'][-1]['item_id']}), starting from empty memory")
        if memory_method == "nli":
            snaps = run_nli_pass(memory_vlm, nli_model, seg, node.budget, run_dir, progress=progress,
                                 **nli_settings)
        elif memory_method == "fifo":
            snaps = run_fifo_pass(
                memory_vlm,
                seg,
                node.budget,
                run_dir,
                progress=progress,
            )

        else:
            snaps = run_memory_pass(
                memory_vlm,
                arch.strategy(node.node_id),
                seg,
                node.budget,
                run_dir,
                read_cfg(pf["memory_frame"]),
                progress,
                eviction_policy=eviction_policy,
                reject_duplicates=reject_duplicates,
                perception_frame=read_cfg(pf["perception_frame"]) if pf.get("perception_frame") else None,
            )

        out.append((seg, run_dir, snaps))

    return out




def answer_and_evaluate(arch: Archive, node: Node, roles: dict, runs: list[tuple], cfg, progress: Progress):
    progress.stream = None
    progress(f"loading answering agent + evaluator ({roles['answering_agent']})")
    qwen = load_model(roles["answering_agent"])
    ev = Evaluator(load_model(roles["evaluator"]), roles["evaluator"])
    per_stream, results = {}, []
    at_ask = (node.models.get("experiment") or {}).get("answer_at", "end") == "ask_time"
    for seg, run_dir, snaps in runs:
        progress.stream = seg["stream_id"]
        if at_ask:
            progress(f"answer pass: {len(seg['questions'])} questions, each answered from the memory at its ask time")
            answers = run_answer_pass(qwen, seg, snaps, run_dir / "answers.json", lambda m: None, at_ask_time=True)
        else:
            progress(f"answer pass: {len(seg['questions'])} questions asked after the last item ({seg['items'][-1]['item_id']})")
            answers = run_answer_pass(qwen, seg, [snaps[-1]], run_dir / "answers.json", lambda m: None)
        rows = evaluate(seg, snaps, answers, ev, run_dir / "judgments.json", progress)
        mem_logs = read_records(run_dir / "memory_log")
        sc = summarize(seg, rows, mem_logs, snaps)
        write_json(run_dir / "scores.json", sc)
        write_stream_eval_md(run_dir, seg, snaps[-1], answers, rows, sc, node.node_id, node.budget, snaps)
        per_stream[seg["stream_id"]] = sc
        log = build_meta_log(seg, rows, snaps, mem_logs, sc, node.budget, cfg["meta_agent"]["max_failure_cases"])
        results.append((seg, rows, sc, log, snaps))
    scores = combine(per_stream)
    node.scores = scores
    arch.save(node)
    d = arch.node_dir(node.node_id)
    write_json(d / "scores.json", scores)
    header = (f"NODE SCORE: {scores['esqa_mean']} = mean over {len(results)} evidence stream(s): "
              + ", ".join(f"{sid} {s['esqa_mean']}" for sid, s in per_stream.items()) + "\n")
    (d / "meta_log.md").write_text(header + "\n\n".join(r[3] for r in results) + "\n")
    write_report(arch, node, results)
    progress.stream = None
    progress(f"DONE node {node.node_id}: score {scores['esqa_mean']} ("
             + ", ".join(f"{sid.rsplit('-', 1)[-1]} {s['esqa_mean']}" for sid, s in per_stream.items())
             + f") | correct {scores['correct_count']}" + (f" | evidence retained {scores['retention_final']}" if scores['retention_final'] is not None else ""))
    return scores


# ----------------------------------------------------------------------------- reports
def write_report(arch: Archive, node: Node, results: list[tuple]) -> None:
    sc, cb = node.scores, node.created_by
    md = [f"# Node {node.node_id}" + (f" (child of node {node.parent_id})" if node.parent_id is not None else " (root)"),
          "", f"Archive `{arch.dir.name}` · dataset `{node.dataset}` · base stream `{node.eval_stream}` · "
          f"{len(results)} evidence stream(s) of {results[0][0]['n_steps']} items · budget {node.budget} tokens · "
          f"profile `{node.models.get('profile')}` · switches {node.switches}", "",
          f"Memory agent `{node.models.get('memory_agent')}` · meta agent `{node.models.get('meta_agent')}` · "
          f"answering agent `{node.models.get('answering_agent')}` · evaluator `{node.models.get('evaluator')}`",
          "", ("Each question is answered from the memory at its ask time"
               if (node.models.get("experiment") or {}).get("answer_at") == "ask_time"
               else "Questions are asked only after the last item of each stream")
          + "; the memory agent never sees them.", ""]
    if cb.get("kind") == "meta":
        md += ["## How this node was created", "",
               f"The meta agent took parent node {node.parent_id}'s strategy, meta harness and evaluation log "
               f"(`node_{node.parent_id:04d}/meta_log.md`), wrote the new meta harness below, then followed it to "
               f"write the new memory strategy.", "",
               f"- Harness rationale: {cb.get('harness_rationale') or '(none given)'}",
               f"- Strategy rationale: {cb.get('strategy_rationale') or '(none given)'}",
               *[f"- Change: {c}" for c in (cb.get("changes") or [])], ""]
    elif cb.get("kind") == "transfer":
        md += [f"Root node transferred from node `{cb.get('from')}` (score there {cb.get('source_score')}, memory "
               f"agent {cb.get('source_memory_agent')}): its memory strategy and meta harness, unchanged.", ""]
    else:
        md += [f"Root node: seed strategy `{cb.get('strategy')}`, seed meta harness `{cb.get('harness')}`.", ""]
    md += [f"## Memory strategy (`{node.strategy_id}`)", "", "```", arch.strategy(node.node_id).strip(), "```", "",
           f"## Meta harness (`{node.harness_id}`)", "", "```", arch.harness(node.node_id).strip(), "```", "",
           "## Score", "", f"**Node score (mean over streams): {sc['esqa_mean']}** · correct {sc['correct_count']} · "
           f"evidence retained {sc['retention_final']} · abstained {sc['abstained']} · budget fallbacks {sc['budget_fallbacks']}",
           "", "| stream | items | score | correct | evidence retained | final memory |", "|---|---|---|---|---|---|"]
    for seg, rows, s, log, snaps in results:
        md.append(f"| `{seg['stream_id']}` | {seg['items'][0]['item_id']}-{seg['items'][-1]['item_id']} | "
                  f"{s['esqa_mean']} | {s['correct_count']} | {s['retention_final']} | "
                  f"{s['final_memory_lines']} lines, {s['final_memory_tokens']} tok |")
    for seg, rows, s, log, snaps in results:
        qs = {q["qa_id"]: q for q in seg["questions"]}
        md += ["", f"## Stream `{seg['stream_id']}` ([evaluation.md](runs/{seg['stream_id']}/evaluation.md))", "",
               "| item | question | gold | answer | outcome | evidence in memory |", "|---|---|---|---|---|---|"]
        for r in rows:
            q = qs[r["qa_id"]]
            ans = "NOT_ENOUGH_EVIDENCE" if r["abstained"] else answer_text_of(q, r["pred"])
            item = f"{q['ask_item']} @{q['ask_time']}" if q.get("ask_item") else q["evidence_scope"][0]
            kept = "—" if r["retained"] is None else "yes" if r["retained"] else "no"     # None: not measured (M3)
            md.append(f"| {item} | {q['original'].replace('|', '/')} | "
                      f"{answer_text_of(q, q['gold']).replace('|', '/')} | {str(ans).replace('|', '/')} | "
                      f"`{r['category']}` | {kept} |")
        md += ["", "Final memory:", "", "```"] + \
              [f"{l['id']} [src {', '.join(l['sources'])}] {l['text']}" for l in snaps[-1]["lines"]] + ["```"]
    md += ["", "## Evaluation log (fed to the meta agent if this node is chosen as a parent)", "", "```",
           (arch.node_dir(node.node_id) / "meta_log.md").read_text().strip(), "```"]
    (arch.node_dir(node.node_id) / "report.md").write_text("\n".join(md) + "\n")


def write_summary(arch: Archive) -> None:
    md = [f"# Archive `{arch.dir.name}`", "", "| node | parent | score | per stream | correct | strategy | harness |",
          "|---|---|---|---|---|---|---|"]
    for n in sorted(arch.nodes.values(), key=lambda n: n.node_id):
        s = n.scores or {}
        per = ", ".join(f"{v['esqa_mean']}" for v in (s.get("streams") or {}).values())
        md.append(f"| [{n.node_id}](node_{n.node_id:04d}/report.md) | {'—' if n.parent_id is None else n.parent_id} | "
                  f"{s.get('esqa_mean', 'not scored')} | {per} | {s.get('correct_count', '')} | "
                  f"`{n.strategy_id}` | `{n.harness_id}` |")
    (arch.dir / "summary.md").write_text("\n".join(md) + "\n")


# ----------------------------------------------------------------------------- main
MEMORY_METHODS = ["agent", "fifo", "nli"]
FIXED_METHODS = ("fifo", "nli")                       # code baselines (no strategy text, nothing to evolve)
OVERRIDABLE = ["profile", "budget", "memory_strategy", "meta_harness", "parent_selection", "stream_length",
               "n_streams", "stream_selection", "selection_seed", "memory_agent", "streams_from",
               "exclude_streams_from", "seed_strategy", "modality", "transfer_from"]



def load_setup(a) -> dict:
    path = (
        Path(a.config)
        if a.config
        else Path(CONFIG_DIR) / "experiments" / f"{a.dataset}.yaml"
    )

    if not path.exists():
        raise SystemExit(
            f"no experiment config for dataset '{a.dataset}': expected {path} "
            f"(copy configs/experiments/disastervqa.yaml and adapt it; "
            f"the dataset also needs a stream builder in streamrag.data.streams)"
        )

    a.config = str(path)
    cfg = yaml.safe_load(path.read_text())

    if cfg.get("dataset") != a.dataset:
        raise SystemExit(
            f"{path} is for dataset '{cfg.get('dataset')}', "
            f"not '{a.dataset}'"
        )

    name = a.experiment or cfg["default_experiment"]

    if name not in cfg["experiments"]:
        raise SystemExit(
            f"unknown experiment '{name}'; "
            f"choose from {sorted(cfg['experiments'])}"
        )

    setup = {
        **cfg.get("defaults", {}),
        **cfg["experiments"][name],
        "experiment": name,
        "dataset": cfg["dataset"],
        "config": str(a.config),
    }

    for k in OVERRIDABLE:
        if getattr(a, k) is not None:
            setup[k] = getattr(a, k)

    if a.iterations is not None:
        setup["iterations"] = a.iterations

    setup["memory_method"] = (
        a.memory_method or setup.get("memory_method", "agent")
    )
    if setup["memory_method"] not in MEMORY_METHODS:
       raise SystemExit(f"Invalid memory_method: expected one of {MEMORY_METHODS}")

    setup["eviction_policy"] = (
        getattr(a, "eviction_policy", None)
        or setup.get("eviction_policy", "oldest")
    )

    if setup["eviction_policy"] not in EVICTION_POLICIES:
        raise SystemExit(
            "Invalid eviction_policy: expected oldest or source_aware"
        )

    if (
        setup["memory_method"] != "agent"
        and setup["eviction_policy"] != "oldest"
    ):
        raise SystemExit(
            "Source-aware eviction requires memory_method=agent"
        )
    if setup["memory_method"] == "nli":
        setup["nli"] = {"model": "nli-deberta-large", "tau_seconds": 1800.0, "threshold": 0.5, "max_facts": 6,
                        **(setup.get("nli") or {})}

    # Optional duplicate rejection.
    duplicate_override = getattr(a, "reject_duplicates", None)

    setup["reject_duplicates"] = (
        duplicate_override
        if duplicate_override is not None
        else setup.get("reject_duplicates", False)
    )

    if not isinstance(setup["reject_duplicates"], bool):
        raise SystemExit(
            "Invalid reject_duplicates: expected true or false"
        )

    if (
        setup["memory_method"] != "agent"
        and setup["reject_duplicates"]
    ):
        raise SystemExit(
            "Duplicate rejection requires memory_method=agent"
        )
    if setup.get("transfer_from"):
        if setup.get("seed_strategy"):
            raise SystemExit("use either transfer_from or seed_strategy, not both")
        if setup["memory_method"] in FIXED_METHODS:
            raise SystemExit(f"transfer_from needs memory_method=agent (a {setup['memory_method']} baseline has no strategy)")
    if setup.get("modality") and setup["modality"] not in MODALITIES:
        raise SystemExit(f"Invalid modality: expected one of {MODALITIES}")
    if setup.setdefault("answer_at", "end") not in ("end", "ask_time"):
        raise SystemExit("Invalid answer_at: expected end or ask_time")

    return setup


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dataset", required=True, help="dataset / domain, e.g. disastervqa")
    ap.add_argument("--config", help="experiment config file (default: configs/experiments/<dataset>.yaml)")
    ap.add_argument("--experiment", help="experiment name in the dataset's config, e.g. short5 (default: its default_experiment)")
    ap.add_argument("--archive", required=True, help="archive name (outputs/archive/<dataset>/<archive>)")
    ap.add_argument("--iterations", type=int, help="nodes to add and score in this run (default: from config)")

    ap.add_argument(
        "--memory-method",
        choices=MEMORY_METHODS,
        default=None,
        help="Memory method to evaluate",
    )

    g = ap.add_argument_group("overrides (only used when the archive is new, except parent_selection)")
    g.add_argument("--profile")
    g.add_argument(
        "--eviction-policy",
        choices=EVICTION_POLICIES,
        default=None,
        help="Memory agent budget fallback policy",
    )

    g.add_argument(
        "--reject-duplicates",
        action=argparse.BooleanOptionalAction,
        default=None,
        help="Reject duplicate memory additions and retry",
    )

    g.add_argument("--seed-strategy", metavar="PATH",
                   help="root strategy file under configs/, e.g. strategies/seeds/nli_prompt.md")
    g.add_argument("--transfer-from", metavar="ARCHIVE/NODE",
                   help="new archive only: root node = this node's memory strategy + meta harness, e.g. "
                        "qwen_population/19 or disastervqa/qwen_population/19")
    g.add_argument("--budget", type=int)
    g.add_argument("--memory-strategy", choices=["fixed", "dynamic"])
    g.add_argument("--meta-harness", choices=["fixed", "dynamic"])
    g.add_argument("--parent-selection", choices=["best", "score_child_prop"])
    g.add_argument("--stream-length", type=int, choices=[10, 20])
    g.add_argument("--n-streams")
    g.add_argument("--stream-selection", choices=["stratified", "random", "list"])
    g.add_argument("--selection-seed", type=int)
    g.add_argument("--memory-agent", help="model name from configs/models.yaml (default: configs/eval.yaml roles)")
    g.add_argument("--streams-from", metavar="ARCHIVE",
                   help="use exactly the evaluation streams of this archive (same dataset), e.g. run3")
    g.add_argument("--exclude-streams-from", nargs="+", metavar="ARCHIVE",
                   help="choose streams that none of these archives used, e.g. run3")
    g.add_argument("--modality", choices=list(MODALITIES),
                   help="M3-Bench: what the memory agent receives per item (frames drops the dialogue at load time)")
    a = ap.parse_args()
    setup = load_setup(a)
    a.memory_method = setup["memory_method"]
    cfg = load_yaml("eval")
    arch = Archive(a.dataset, a.archive)

    if arch.nodes:
        stored = arch.nodes[0].models.get("experiment") or {}
        stored_method = stored.get("memory_method", "agent")
        stored_policy = stored.get("eviction_policy", "oldest")

        stored_duplicates = stored.get(
            "reject_duplicates", False
        )

        if stored_duplicates != setup["reject_duplicates"]:
            ap.error(
                "Archive uses reject_duplicates="
                f"{stored_duplicates}, but "
                f"{setup['reject_duplicates']} was requested. "
                "Use a new archive for this configuration."
            )


        if stored_policy != setup["eviction_policy"]:
            ap.error(
                f"Archive uses eviction policy '{stored_policy}', "
                f"but '{setup['eviction_policy']}' was requested."
            )

        if stored_method != a.memory_method:
            ap.error(
                f"Archive uses memory method '{stored_method}', "
                f"but '{a.memory_method}' was requested."
            )

        if stored_method in FIXED_METHODS:
            ap.error(f"memory method '{stored_method}' is a fixed baseline and requires a new archive.")

    if a.memory_method in FIXED_METHODS:                 # code baselines: nothing evolves, one node
        setup["iterations"] = 1

    progress = Progress(a.archive, setup["iterations"])
    if arch.nodes:                                        # roles are fixed when the archive is created
        roles = {k: arch.nodes[0].models.get(k) or cfg["roles"][k] for k in ROLE_KEYS}
    else:
        roles = {k: setup.get(k) or cfg["roles"][k] for k in ROLE_KEYS}
    if arch.nodes:
        old = [n.node_id for n in arch.nodes.values()
               if n.scores is not None and n.scores.get("evaluator_version", 1) != EVALUATOR_VERSION]
        if old:
            raise SystemExit(f"nodes {old} were scored with an older evaluator (current version {EVALUATOR_VERSION}); "
                             f"mixing versions would make parent selection compare inconsistent scores. Rescore "
                             f"first: python scripts/rescore_archive.py --dataset {a.dataset} --archive {a.archive}")
        r = arch.nodes[0]
        if a.streams_from or a.exclude_streams_from or a.memory_agent or a.transfer_from:
            progress("note: --streams-from / --exclude-streams-from / --memory-agent / --transfer-from only apply "
                     "to a new archive; ignored")
        stored = r.models.get("experiment") or {}
        parent_sel = a.parent_selection or stored.get("parent_selection", "best")
        progress(f"continuing archive with {len(arch.nodes)} nodes (experiment {stored.get('experiment', '?')}, "
                 f"{len(r.eval_streams) or 'segmented'} streams of {r.stream_length or 'whole'} photos, budget "
                 f"{r.budget}, switches {r.switches}); stored settings are used")
        if r.eval_streams and not (arch.dir / "evaluation_streams.md").exists():
            write_streams_md(arch.dir, eval_streams(r), stored)
    else:
        parent_sel = setup["parent_selection"]
        progress(f"new archive at {arch.dir} (experiment {setup['experiment']} from {setup['config']}; "
                 f"memory agent {roles['memory_agent']}, meta agent {roles['meta_agent']})")

    for it in range(1, setup["iterations"] + 1):
        progress.it, progress.node, progress.stream = it, None, None
        unscored = sorted((n for n in arch.nodes.values() if n.scores is None), key=lambda n: n.node_id)
        if not arch.nodes:
            node = create_root(arch, setup, roles, progress)
        elif unscored:
            node = unscored[0]
            progress.node = node.node_id
            progress(f"resuming previously unscored node {node.node_id}")
        else:
            parent = arch.select_parent(parent_sel)
            progress(f"loading meta agent ({roles['meta_agent']})")
            meta_vlm = load_model(roles["meta_agent"])
            node = propose_child(arch, parent, roles, meta_vlm, progress)
            del meta_vlm
            if roles["meta_agent"] != roles["memory_agent"]:
                unload()                                   # one model on the GPU at a time
        progress.node, progress.stream = node.node_id, None
        progress(f"loading memory agent ({roles['memory_agent']})")
        memory_vlm = load_model(roles["memory_agent"])     # cached: no reload if it is also the meta agent

        runs = memory_passes(
            arch, node, memory_vlm, progress,
            memory_method=a.memory_method,
            eviction_policy=setup["eviction_policy"],
            reject_duplicates=setup["reject_duplicates"],
            nli_settings=setup.get("nli"),
        )

        del memory_vlm
        if roles["memory_agent"] not in (roles["answering_agent"], roles["evaluator"]):
            unload()                                       # a Qwen memory agent stays loaded for answering
        answer_and_evaluate(arch, node, roles, runs, cfg, progress)
        unload()
        write_summary(arch)
        best = arch.select_parent("best")
        progress.node, progress.stream = None, None
        progress(f"best so far: node {best.node_id} with score {best.scores['esqa_mean']} "
                 f"({len(arch.nodes)} nodes in the archive)")
    print(f"\narchive: {arch.dir}\n  evaluation_streams.md, summary.md, node_XXXX/report.md, "
          f"node_XXXX/runs/<stream>/evaluation.md\n  plots: python scripts/visualize_run.py "
          f"--dataset {setup['dataset']} --archive {a.archive}")


if __name__ == "__main__":
    main()
