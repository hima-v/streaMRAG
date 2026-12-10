"""Reconstruct streaMRAG failure diagnostics from saved artifacts only."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
METHODS = ("entity_index", "fifo", "nli", "nli_prompt", "rolling_summary")
BASELINES = {
    "disastervqa": {f"short5_qwen_{method}" for method in METHODS},
    "m3bench": {f"transfer5_frames_{method}" for method in METHODS},
}
ARTIFACTS = ("answers", "judgments", "snapshots", "memory_log", "scores")
ORIGIN = ("dataset", "archive", "node", "stream")


def read_json(path):
    with path.open(encoding="utf-8-sig") as handle:
        return json.load(handle)


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def digest(payload):
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def answer_key(row):
    return row["qa_id"], row["step"]


def unique_index(rows, key):
    indexed = {}
    for row in rows:
        ident = key(row)
        if ident in indexed:
            raise ValueError(f"Duplicate record key: {ident}")
        indexed[ident] = row
    return indexed


def cells(line):
    return [cell.strip().replace(r"\|", "|")
            for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def archived_questions(path, dataset):
    """Read the historical stream manifest report, including evidence annotations."""
    streams = defaultdict(list)
    stream = None
    if not path.is_file():
        return streams
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("## "):
            stream = line[3:].strip()
        if stream is None or not line.startswith("| "):
            continue
        c = cells(line)
        if dataset == "m3bench" and len(c) == 8 and c[2] in {"m3", "generated"}:
            age = re.search(r"\(([\d.]+) min\)", c[7])
            streams[stream].append(dict(ask_time=c[0], ask_item=c[1], question_set=c[2],
                                        question_type=c[3], question=c[4], gold=c[5],
                                        evidence_source=c[6], supporting_sources=re.findall(r"\bE\d+\b", c[7]),
                                        evidence_age_min=float(age[1]) if age else None))
        elif dataset == "disastervqa" and len(c) == 5 and c[1] in {"mc", "mc_multi", "yesno", "open"}:
            streams[stream].append(dict(question_set="original", question_type=c[1], question=c[2],
                                        gold=c[4], supporting_sources=[c[0]]))
    return streams


def evaluation_question_rows(path, dataset):
    """Extract the per-run question table, written in answer-record order."""
    if not path.is_file():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("| "):
            continue
        c = cells(line)
        if not c or not c[0].isdigit():
            continue
        if dataset == "m3bench" and len(c) == 9 and c[2] in {"m3", "generated"}:
            rows.append((c[3], c[4]))
        elif dataset == "disastervqa" and len(c) == 8 and re.fullmatch(r"E\d+", c[1]):
            rows.append((c[2], c[3]))
    return rows


def align_questions(metadata, evaluation_rows, answers, dataset):
    """Bind report metadata to IDs using saved answer order and the evaluation table."""
    if len(metadata) != len(answers):
        raise ValueError(f"Archive question table has {len(metadata)} rows for {len(answers)} answers")
    if dataset == "m3bench":
        # Ask-time answering sorts groups by step and preserves their input order.
        metadata = sorted(metadata, key=lambda row: int(row["ask_item"][1:]))
        for row, answer in zip(metadata, answers, strict=True):
            if int(row["ask_item"][1:]) != answer["step"]:
                raise ValueError(f"Archived ask step differs for {answer['qa_id']}")
    if evaluation_rows and evaluation_rows != [(row["question"], row["gold"]) for row in metadata]:
        raise ValueError("Archive and per-run evaluation question tables disagree")
    return dict(zip(map(answer_key, answers), metadata, strict=True))


def source_timeline(snapshots):
    return {
        step: {source for line in snapshot["lines"] for source in line["sources"]}
        for step, snapshot in unique_index(snapshots, lambda row: row["step"]).items()
    }


def trace_evidence(supporting_sources, timeline, ask_step):
    supporting = set(supporting_sources)
    current = supporting & timeline[ask_step]
    history = sorted((step, sources & supporting) for step, sources in timeline.items() if step <= ask_step)
    ever = set().union(*(sources for _, sources in history))
    source_history = {}
    for source in sorted(supporting):
        appearances = [step for step, sources in history if source in sources]
        losses = [step for (_, before), (step, after) in itertools.pairwise(history)
                  if source in before and source not in after]
        source_history[source] = {
            "first_seen": appearances[0] if appearances else None,
            "last_seen": appearances[-1] if appearances else None,
            "loss_steps": losses,
            "state": "retained" if source in current else "lost" if appearances else "never_observed",
        }
    state = ("unannotated" if not supporting else "retained" if current
             else "lost" if ever else "never_observed")
    return dict(evidence_state=state, sources_at_ask=sorted(current), sources_ever_seen=sorted(ever),
                all_sources_at_ask=bool(supporting) and current == supporting,
                source_history=source_history)


def question_stats(rows):
    answerable = [r for r in rows if r["label"] == "answerable"]
    controls = [r for r in rows if r["label"] == "unanswerable"]
    attempts = [r for r in answerable if not r["abstained"]]
    adjudicated = [r for r in attempts if r.get("correctness") is not None]
    cited = [r for r in attempts if r.get("citation_valid") is not None]
    count = Counter(r["category"] for r in rows)
    points = sum(r["score"] for r in rows)
    answerable_points = sum(r["score"] for r in answerable)
    abstentions = sum(r["abstained"] for r in rows)
    wrong_abstentions = sum(r["abstained"] for r in answerable)
    correct_abstentions = sum(r["abstained"] for r in controls)
    full = sum(r["correctness"] == 1 for r in adjudicated)
    partial = sum(r["correctness"] == 0.5 for r in adjudicated)
    invalid = sum(r["citation_valid"] is False for r in cited)
    return dict(
        questions=len(rows), points=points, esqa=ratio(points, len(rows)),
        answerable=len(answerable), answerable_points=answerable_points,
        answerable_esqa=ratio(answerable_points, len(answerable)), abstentions=abstentions,
        abstention_rate=ratio(abstentions, len(rows)), incorrect_abstentions=wrong_abstentions,
        incorrect_abstention_rate=ratio(wrong_abstentions, len(answerable)), controls=len(controls),
        correct_control_abstentions=correct_abstentions,
        correct_control_abstention_rate=ratio(correct_abstentions, len(controls)),
        not_yet=sum(r["label"] == "not_yet" for r in rows),
        correct_premature_abstentions=sum(r["label"] == "not_yet" and r["abstained"] for r in rows),
        attempts=len(attempts), adjudicated_attempts=len(adjudicated),
        correct_attempts=full, full_correctness_given_attempt=ratio(full, len(attempts)),
        partial_attempts=partial, partial_given_attempt=ratio(partial, len(attempts)),
        wrong_attempts=sum(r["correctness"] == 0 for r in adjudicated),
        malformed_answers=sum(r.get("parsed") is False for r in rows),
        malformed_attempts=sum(r.get("parsed") is False for r in attempts),
        citation_checks=len(cited), failed_citation_checks=invalid,
        failed_citation_rate=ratio(invalid, len(cited)), scored_invalid_citations=count["invalid_citation"],
        evaluator_errors=count["evaluator_error"], categories=dict(count),
    )


def evidence_stats(rows):
    annotated = [r for r in rows if r["evidence_state"] != "unannotated"]
    retained = [r for r in annotated if r["evidence_state"] == "retained"]
    lost = [r for r in annotated if r["evidence_state"] == "lost"]
    never = [r for r in annotated if r["evidence_state"] == "never_observed"]
    return dict(questions=len(rows), annotated=len(annotated), unannotated=len(rows) - len(annotated),
                retained=len(retained), source_coverage=ratio(len(retained), len(annotated)),
                all_sources_retained=sum(r["all_sources_at_ask"] for r in annotated),
                lost=len(lost), never_observed=len(never),
                retained_abstentions=sum(r["abstained"] for r in retained),
                lost_abstentions=sum(r["abstained"] for r in lost),
                never_observed_abstentions=sum(r["abstained"] for r in never),
                retained_abstention_rate=ratio(sum(r["abstained"] for r in retained), len(retained)),
                saved_retention_disagreements=sum(
                    r.get("saved_retained") is not None
                    and r["saved_retained"] != (r["evidence_state"] == "retained") for r in annotated))


def memory_stats(snapshots, logs, answers, budget, threshold):
    counts = Counter(dict.fromkeys((
        "items", "line_instances", "exact_duplicate_excess", "line_pairs", "near_duplicate_pairs",
        "committed_adds", "committed_updates", "committed_removals", "logged_steps", "eviction_steps",
        "evicted_entries", "budget_fallback_steps", "valid_edit_steps", "proposed_adds",
        "proposed_updates", "proposed_deletes", "duplicate_rejections_all_attempts"), 0))
    previous = {}
    tokens = {}
    for snap in sorted(snapshots, key=lambda row: row["step"]):
        counts["items"] += 1
        tokens[snap["step"]] = snap["tokens"]
        current = {line["id"]: (line["text"], sorted(line["sources"])) for line in snap["lines"]}
        counts["committed_adds"] += len(current.keys() - previous.keys())
        counts["committed_removals"] += len(previous.keys() - current.keys())
        counts["committed_updates"] += sum(current[i] != previous[i] for i in current.keys() & previous.keys())
        previous = current
        texts = [tuple(re.findall(r"\w+", text.casefold())) for text, _ in current.values()]
        counts["line_instances"] += len(texts)
        counts["exact_duplicate_excess"] += len(texts) - len(set(texts))
        for (left, a), (right, b) in itertools.combinations([(t, set(t)) for t in texts], 2):
            counts["line_pairs"] += 1
            counts["near_duplicate_pairs"] += left != right and (ratio(len(a & b), len(a | b)) or 0) >= threshold
    for log in logs:
        counts["logged_steps"] += 1
        evicted = log.get("evicted") or []
        counts["eviction_steps"] += bool(evicted)
        counts["evicted_entries"] += len(evicted)
        counts["budget_fallback_steps"] += str(log.get("fallback")).startswith("budget")
        attempts = log.get("attempts", [])
        counts["duplicate_rejections_all_attempts"] += sum(a.get("duplicates_rejected", 0) for a in attempts)
        proposals = [a["edits"] for a in attempts if isinstance(a.get("edits"), dict)]
        if proposals:
            counts["valid_edit_steps"] += 1
            for operation, column in (("add", "adds"), ("update", "updates"), ("delete", "deletes")):
                entries = proposals[-1].get(operation)
                counts[f"proposed_{column}"] += len(entries) if isinstance(entries, list) else 0
    ask_tokens = [tokens[a["step"]] for a in answers]
    return dict(counts, budget=budget, snapshot_token_sum=sum(tokens.values()), qa_snapshots=len(ask_tokens),
                qa_token_sum=sum(ask_tokens), mean_snapshot_tokens=ratio(sum(tokens.values()), len(tokens)),
                mean_qa_tokens=ratio(sum(ask_tokens), len(ask_tokens)),
                snapshot_utilization=ratio(sum(tokens.values()), len(tokens) * budget),
                qa_utilization=ratio(sum(ask_tokens), len(ask_tokens) * budget),
                eviction_step_rate=ratio(counts["eviction_steps"], counts["logged_steps"]),
                exact_duplicate_rate=ratio(counts["exact_duplicate_excess"], counts["line_instances"]),
                near_duplicate_rate=ratio(counts["near_duplicate_pairs"], counts["line_pairs"]),
                **{f"{k}_per_100_items": ratio(100 * counts[k], counts["items"])
                   for k in ("committed_adds", "committed_updates", "committed_removals",
                             "proposed_adds", "proposed_updates", "proposed_deletes", "eviction_steps")})


def inspect_stream(run, origin, metadata, budget, threshold):
    files = {name: read_json(run / f"{name}.json") for name in ARTIFACTS}
    answers, judgments, snapshots, logs, saved = (files[name] for name in ARTIFACTS)
    by_key = unique_index(answers, answer_key)
    judged = unique_index(judgments, answer_key)
    if by_key.keys() != judged.keys() or not judged:
        raise ValueError("Answer and judgment keys disagree, or no evaluations were saved")
    timeline = source_timeline(snapshots)
    snap_at = unique_index(snapshots, lambda row: row["step"])
    log_at = unique_index(logs, lambda row: row["step"])
    if set(snap_at) != set(log_at) or set(snap_at) != set(range(1, len(snap_at) + 1)):
        raise ValueError("Snapshot and memory-log steps disagree or are not contiguous")
    if saved.get("n_items", len(snap_at)) != len(snap_at):
        raise ValueError("Saved item count differs from snapshot count")
    report = evaluation_question_rows(run / "evaluation.md", origin["dataset"])
    meta_error = None
    try:
        info = align_questions(metadata, report, answers, origin["dataset"])
    except ValueError as error:
        info = {}
        meta_error = str(error)

    questions = []
    for key, judgment in judged.items():
        answer = by_key[key]
        if answer["label"] != judgment["label"] or answer["abstained"] != judgment["abstained"]:
            raise ValueError(f"Answer and judgment labels disagree for {key}")
        question = info.get(key, {})
        evaluated = dict(origin, **judgment, **question)
        evaluated["metadata_provenance"] = (
            "archive_report+evaluation_table" if info and report else "archive_report_order" if info
            else "evaluation_table_only" if len(report) == len(answers) else "missing"
        )
        if not info and len(report) == len(answers):
            position = list(by_key).index(key)
            evaluated["question"], evaluated["gold"] = report[position]
        evaluated.update(parsed=answer.get("parsed"), cited_lines=answer.get("cited_lines", []),
                         saved_retained=judgment.get("retained"), raw_answer=answer.get("raw"))
        sources = question.get("supporting_sources", [])
        evaluated["supporting_sources"] = sources
        evaluated.update(trace_evidence(sources, timeline, judgment["step"]))
        notes = snap_at[judgment["step"]]["lines"]
        relevant = [line for line in notes if set(line["sources"]) & set(sources)
                    or line["id"] in evaluated["cited_lines"]]
        evaluated["relevant_notes"] = relevant or notes
        evaluated["note_selection"] = "annotated_or_cited" if relevant else "full_ask_snapshot_fallback"
        evaluated["last_notes_for_lost_sources"] = {
            source: {"step": history["last_seen"],
                     "lines": [line for line in snap_at[history["last_seen"]]["lines"]
                               if source in line["sources"]]}
            for source, history in evaluated["source_history"].items() if history["state"] == "lost"
        }
        questions.append(evaluated)

    reconstructed = round(mean(row["score"] for row in judgments), 4)
    valid = (saved.get("esqa_mean") is not None and abs(reconstructed - saved["esqa_mean"]) <= 0.00005
             and saved.get("n_questions", len(judgments)) == len(judgments))
    payload = {name: sorted(files[name], key=answer_key if name != "snapshots" else lambda row: row["step"])
               for name in ("answers", "judgments", "snapshots")}
    return questions, dict(origin, **memory_stats(snapshots, logs, answers, budget, threshold)), dict(
        stream=origin["stream"], saved_esqa=saved.get("esqa_mean"), reconstructed_esqa=reconstructed,
        score_matches=valid, metadata_issue=meta_error, digest=digest(payload))


def expected_streams(node):
    return sorted(set(node.get("eval_streams") or ()) | set((node.get("scores") or {}).get("streams", {})))


def inspect_node(archive, dataset, node, metadata, threshold):
    identity = dict(dataset=dataset, archive=archive.name, node=node["node_id"])
    run_root = archive / f"node_{node['node_id']:04d}" / "runs"
    saved = node.get("scores") or {}
    expected = expected_streams(node)
    present = {entry.name for entry in run_root.iterdir() if entry.is_dir()} if run_root.is_dir() else set()
    questions, memory, streams, errors = [], [], [], []
    for sid in sorted(present | set(expected)):
        run = run_root / sid
        absent = [f"{name}.json" for name in ARTIFACTS if not (run / f"{name}.json").is_file()]
        if absent:
            errors.append(f"{sid} missing {', '.join(absent)}")
            continue
        try:
            q, m, info = inspect_stream(run, dict(identity, stream=sid), metadata.get(sid, []),
                                        node["budget"], threshold)
        except (OSError, ValueError, KeyError, TypeError) as error:
            errors.append(f"{sid}: {error}")
            continue
        questions.extend(q)
        memory.append(m)
        streams.append(info)
    if expected and present - set(expected):
        errors.append(f"Unexpected streams: {', '.join(sorted(present - set(expected)))}")
    archived_score = saved.get("esqa_mean")
    if archived_score is not None and streams and not errors:
        status = "scored"
    elif archived_score is not None or present:
        status = "incomplete"
    else:
        status = "unscored"
    reconstructed = round(mean(s["reconstructed_esqa"] for s in streams), 4) if streams else None
    score_matches = None
    if status == "scored":
        archive_stream_scores = saved.get("streams") or {}
        score_matches = (abs(archived_score - reconstructed) <= 0.00005
                         and all(s["score_matches"] and (
                             s["stream"] not in archive_stream_scores
                             or abs(s["reconstructed_esqa"]
                                    - archive_stream_scores[s["stream"]]["esqa_mean"]) <= 0.00005)
                                 for s in streams))
    models = node.get("models") or {}
    exp = models.get("experiment") or {}
    fixed = archive.name in BASELINES.get(dataset, set()) and node["node_id"] == 0
    summary = dict(identity, status=status, parent=node.get("parent_id"), fixed_baseline=fixed,
                   archived_esqa=archived_score, reconstructed_esqa=reconstructed, score_matches=score_matches,
                   expected_streams=len(expected) if expected else None, complete_streams=len(streams),
                   observed_streams=len(present), budget=node["budget"], profile=models.get("profile"),
                   modality=exp.get("modality"), answer_at=exp.get("answer_at"), method=exp.get("memory_method"),
                   parent_selection=exp.get("parent_selection"), evaluator_version=saved.get("evaluator_version", 1)
                   if archived_score is not None else None, model_configuration=models,
                   experiment_settings=exp, strategy_id=node.get("strategy_id"), harness_id=node.get("harness_id"),
                   errors=errors, metadata_issues=[f"{s['stream']}: {s['metadata_issue']}"
                                                  for s in streams if s["metadata_issue"]],
                   stream_validation=streams, **question_stats(questions))
    summary["payload_sha256"] = digest([(s["stream"], s["digest"]) for s in streams]) if status == "scored" else None
    return summary, questions, memory


def mark_duplicate_payloads(nodes):
    """Flag identical answer/judgment/snapshot payloads, ignoring log timings."""
    groups = defaultdict(list)
    for node in nodes:
        if node["payload_sha256"]:
            groups[node["dataset"], node["payload_sha256"]].append(node)
    for group in groups.values():
        group.sort(key=lambda row: (not row.get("fixed_baseline"), row["archive"], row["node"]))
        canonical = group[0]
        for node in group[1:]:
            node["duplicate_of"] = f"{canonical['dataset']}/{canonical['archive']}/{canonical['node']}"
    return [group for group in groups.values() if len(group) > 1]


def identifiers(rows):
    return {tuple(row[key] for key in ORIGIN[:3]) for row in rows}


def provenance(rows):
    return ["/".join(map(str, key)) for key in sorted(identifiers(rows))]


def group_rows(rows, fields):
    groups = defaultdict(list)
    for row in rows:
        groups[tuple(row.get(field) for field in fields)].append(row)
    for key, group in sorted(groups.items(), key=lambda item: str(item[0])):
        yield dict(zip(fields, key, strict=True)), group


def consistent_failures(rows, cohort, node_count):
    findings = []
    for fields, group in group_rows(rows, ("dataset", "stream", "qa_id")):
        evaluated = identifiers(group)
        if node_count < 2 or len(evaluated) != node_count or any(row["score"] > 0 for row in group):
            continue
        first = group[0]
        findings.append(dict(cohort=cohort, **fields, question=first.get("question"), gold=first.get("gold"),
                             tests=len(group), expected_nodes=node_count, zero_score=len(group),
                             abstentions=sum(row["abstained"] for row in group), provenance=provenance(group),
                             outcomes=dict(Counter(row["category"] for row in group))))
    return findings


def run_analysis(archive_root, archive_filters, threshold):
    nodes, all_questions, memory = [], [], []
    archive_ids = []
    for index in sorted(archive_root.glob("*/*/archive.json")):
        archive, dataset = index.parent, index.parent.parent.name
        archive_id = f"{dataset}/{archive.name}"
        if archive_filters and archive_id not in archive_filters and archive.name not in archive_filters:
            continue
        archive_ids.append(archive_id)
        metadata = archived_questions(archive / "evaluation_streams.md", dataset)
        for _, node in sorted(unique_index(read_json(index), lambda row: row["node_id"]).items()):
            result, questions, stats = inspect_node(archive, dataset, node, metadata, threshold)
            nodes.append(result)
            all_questions.extend(questions)
            memory.extend(stats)
    missing = set(archive_filters) - {part for a in archive_ids for part in (a, a.split("/")[-1])}
    if missing or not nodes:
        raise ValueError(f"No nodes for requested archive selection. Missing: {sorted(missing)}")
    duplicate_groups = mark_duplicate_payloads(nodes)
    node_by_id = {tuple(n[k] for k in ORIGIN[:3]): n for n in nodes}
    for row in itertools.chain(all_questions, memory):
        node = node_by_id[tuple(row[k] for k in ORIGIN[:3])]
        row.update(node_status=node["status"], duplicate_of=node.get("duplicate_of"))
    scored = [row for row in all_questions if row["node_status"] == "scored"]
    baselines = {ds: [row for row in scored if row["dataset"] == ds
                      and row["archive"] in names and row["node"] == 0]
                 for ds, names in BASELINES.items()}
    cohorts = dict(baselines)
    for ds, archive in sorted({(n["dataset"], n["archive"]) for n in nodes}):
        cohort = [row for row in scored if row["dataset"] == ds and row["archive"] == archive]
        if cohort:
            cohorts[f"{ds}/{archive}"] = cohort
    abstention, retention, breakdown, consistently_failed = [], [], [], []
    for cohort, rows in cohorts.items():
        if not rows:
            continue
        groups = [("cohort", {}, rows)]
        for scope, fields in (
            ("node", ORIGIN[:3]),
            ("video_or_stream", ("dataset", "stream")),
            ("question_type", ("dataset", "question_type")),
            ("question", ("dataset", "stream", "qa_id")),
        ):
            groups.extend((scope, keys, group) for keys, group in group_rows(rows, fields))
        for scope, keys, group in groups:
            common = dict(cohort=cohort, scope=scope, **keys, provenance=provenance(group))
            outcome = question_stats(group)
            if scope == "question":
                outcome.update(question=group[0].get("question"), gold=group[0].get("gold"),
                               zero_score=sum(row["score"] == 0 for row in group))
            abstention.append(dict(common, **outcome))
            retention.append(dict(common, **evidence_stats(group)))
        consistently_failed.extend(consistent_failures(rows, cohort, len(identifiers(rows))))
        m3 = [row for row in rows if row["dataset"] == "m3bench"]
        for field in ("stream", "question_type", "question_set", "evidence_source"):
            for keys, group in group_rows(m3, (field,)):
                breakdown.append(dict(cohort=cohort, dimension=field, value=keys[field],
                                      provenance=provenance(group), **question_stats(group)))
    summaries = {ds: question_stats(rows) for ds, rows in baselines.items()}
    evidence = {ds: evidence_stats(rows) for ds, rows in baselines.items()}
    checks = acceptance_checks(summaries, evidence, baselines, allow_partial=bool(archive_filters))
    metadata = dict(archive_root=str(archive_root), archives=archive_ids, node_statuses=dict(
        Counter(n["status"] for n in nodes)), scored_evaluations=len(scored),
        duplicate_payload_groups=[[f"{n['dataset']}/{n['archive']}/{n['node']}" for n in g] for g in duplicate_groups],
        near_duplicate_threshold=threshold, fixed_baseline_archives={k: sorted(v) for k, v in BASELINES.items()},
        acceptance_checks=checks, metadata_issue_nodes=sum(bool(n["metadata_issues"]) for n in nodes),
        ESQA="Mean of stream means for nodes; pooled question credit divided by question count for aggregates.",
        evidence="Source ID coverage only. Never observed includes same-step omission or eviction.",
        duplicates="Canonical SHA-256 of saved answers, judgments and snapshots, excluding timings. "
                   "Known legacy aliases are excluded from the fixed-baseline manifest.",
        proposed_edits="Count edit entries from the last valid proposal per step; counts do not imply execution.",
        attempts="Answerable, non-abstained records, including malformed outputs.",
        metadata_join="Archive question table ordered by ask step for M3 and report order for DisasterVQA. "
                      "Cross-checked against per-run evaluation tables when available.")
    return (nodes, all_questions, memory, abstention, retention, breakdown, consistently_failed,
            summaries, evidence, checks, metadata)


def acceptance_checks(summaries, evidence, baselines, *, allow_partial=False):
    dv, m3 = summaries["disastervqa"], summaries["m3bench"]
    ret = evidence["m3bench"]
    cases = [
        ("DisasterVQA pooled ESQA", "disastervqa", (dv["points"], dv["questions"]), (36.5, 125)),
        ("M3 pooled ESQA", "m3bench", (m3["points"], m3["questions"]), (52.5, 250)),
        ("M3 answerable-only ESQA", "m3bench", (m3["answerable_points"], m3["answerable"]), (27.5, 225)),
        ("DisasterVQA answerable abstentions", "disastervqa",
         (dv["incorrect_abstentions"], dv["answerable"]), (22, 125)),
        ("M3 answerable abstentions", "m3bench", (m3["incorrect_abstentions"], m3["answerable"]), (171, 225)),
        ("M3 annotated source coverage", "m3bench", (ret["retained"], ret["annotated"]), (61, 120)),
        ("M3 retained-source abstentions", "m3bench",
         (ret["retained_abstentions"], ret["retained"]), (33, 61)),
    ]
    checks = []
    for name, dataset, observed, expected in cases:
        found = {row["archive"] for row in baselines[dataset]}
        missing = BASELINES[dataset] - found
        if missing:
            status = "not_checked_partial_cohort" if allow_partial else "fail"
        else:
            status = "pass" if observed == expected else "fail"
        checks.append(dict(name=name, observed=observed, expected=expected, status=status,
                           missing_archives=sorted(missing)))
    return checks


def csv_value(value):
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    if isinstance(value, float):
        return round(value, 8)
    return value


def write_csv(path, rows, first_fields=()):
    fields = list(dict.fromkeys([*first_fields, *(key for row in rows for key in row)]))
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows({k: csv_value(v) for k, v in row.items()} for row in rows)


def representative_cases(rows):
    preferred = {"office_01_G03", "office_01_G01", "living_room_23_G04", "study_18_Q07", "imgq-932"}
    chosen = []
    seen = set()
    for identity, group in group_rows(
        [r for r in rows if r["node_status"] == "scored" and r["label"] == "answerable" and r["score"] < 1],
        ("dataset", "category", "evidence_state"),
    ):
        group.sort(key=lambda r: (not bool(r.get("question")), r["qa_id"] not in preferred,
                                  r["archive"], r["node"], r["qa_id"]))
        row = group[0]
        key = tuple(row[k] for k in ORIGIN) + (row["qa_id"], row["step"])
        if key not in seen:
            chosen.append((identity, row))
            seen.add(key)
    out = ["# Representative failure cases", "",
           "One deterministic example per dataset, scoring category, and source-coverage state. "
           "Notes are from the actual answer snapshot. Source IDs do not establish semantic support.", ""]
    for identity, r in chosen:
        out.extend([
            f"## {r['qa_id']} — {identity['category']} / {identity['evidence_state']}", "",
            f"- Run — `{r['dataset']}/{r['archive']}/node_{r['node']:04}/runs/{r['stream']}`, step {r['step']}",
            f"- Question — {r.get('question') or 'Unavailable'}",
            f"- Gold — {r.get('gold') or 'Unavailable'}",
            f"- Prediction — {r.get('pred') if not r['abstained'] else 'NOT_ENOUGH_EVIDENCE'}",
            f"- Score — {r['score']}",
            f"- Annotated sources — {', '.join(r.get('supporting_sources', [])) or 'Unannotated'}",
            f"- Sources at ask — {', '.join(r['sources_at_ask']) or 'None'}",
            f"- Cited items — {', '.join(r.get('cited_items', [])) or 'None'}",
            f"- Note selection — `{r['note_selection']}`", "",
        ])
        out.extend(f"- `{n['id']}` [{', '.join(n['sources'])}] {n['text']}" for n in r["relevant_notes"])
        for source, history in r["last_notes_for_lost_sources"].items():
            out.extend(["", f"Last saved notes for lost source `{source}` at step {history['step']}", ""])
            out.extend(f"- `{n['id']}` [{', '.join(n['sources'])}] {n['text']}" for n in history["lines"])
        out.append("")
    return "\n".join(out)


def comparison_values(summaries):
    columns = ("esqa", "answerable_esqa", "incorrect_abstention_rate")
    return [[100 * summaries[ds][key] for key in columns] for ds in ("disastervqa", "m3bench")]


def write_comparison_svg(path, labels, series):
    """Produce a deterministic vector chart when no plotting package is installed."""
    colors = ("#205468", "#a34723")
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="440" '
             'viewBox="0 0 840 440" role="img" aria-labelledby="title description">',
             '<title id="title">Fixed memory baselines by dataset</title>',
             '<desc id="description">Pooled percentages for all five fixed methods per dataset. '
             'Values are labeled above their bars.</desc>',
             '<rect width="840" height="440" fill="white"/>']

    def label(x, y, content, size=14, anchor="start", weight="normal"):
        return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                f'font-weight="{weight}" fill="#202a32">{escape(content)}</text>')

    parts += ['<g font-family="Arial, sans-serif">',
              label(55, 33, "Fixed memory baselines by dataset", 22, weight="bold"),
              label(55, 57, "Pooled across five methods per dataset"),
              label(65, 95, "Percent")]
    for offset, (name, color) in enumerate(zip(("DisasterVQA", "M3-Bench"), colors, strict=True)):
        x = 540 + offset * 140
        parts += [f'<rect x="{x}" y="68" width="14" height="14" fill="{color}"/>',
                  label(x + 20, 80, name)]
    bottom, scale = 353, 2.4
    for tick in range(0, 101, 20):
        y = bottom - tick * scale
        parts += [f'<line x1="72" x2="807" y1="{y}" y2="{y}" stroke="#d4dce0"/>',
                  label(63, y + 5, str(tick), anchor="end")]
    for index, category in enumerate(labels):
        center = 194 + index * 244
        for offset, values in enumerate(series):
            left = center - 57 + 61 * offset
            height = values[index] * scale
            parts += [f'<rect x="{left}" y="{bottom - height:.2f}" width="53" '
                      f'height="{height:.2f}" fill="{colors[offset]}"/>',
                      label(left + 26.5, f"{bottom - height - 8:.2f}", f"{values[index]:.1f}%", anchor="middle")]
        parts.append(label(center, 383, category, anchor="middle"))
    parts += [label(55, 420, "Answerable rates exclude M3-Bench abstention controls."), "</g></svg>"]
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def plot_comparison(out, summaries):
    """Use the available plotting backend, with a dependency-free SVG fallback."""
    if not all(s["answerable"] for s in summaries.values()):
        return "partial_cohort", []
    labels = ("ESQA", "Answerable-only ESQA", "Answerable abstention")
    series = comparison_values(summaries)
    file = "fixed_baseline_comparison.svg"
    try:
        from matplotlib import rc_context
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        from matplotlib.figure import Figure
    except ImportError:
        write_comparison_svg(out / file, labels, series)
        return "created_svg_fallback", [file]
    fig = Figure(figsize=(8, 4.5), layout="constrained")
    FigureCanvasAgg(fig)
    ax = fig.subplots()
    for pos, (label, values) in enumerate(zip(("DisasterVQA", "M3-Bench"), series, strict=True)):
        bars = ax.bar([x + (pos - 0.5) * 0.35 for x in range(3)], values, width=0.35,
                      label=label)
        ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set(xticks=range(3), xticklabels=labels,
           ylabel="Percent", ylim=(0, 100), title="Fixed memory baselines by dataset")
    ax.legend(frameon=False)
    with rc_context({"svg.hashsalt": "streamrag-failure-analysis"}):
        fig.savefig(out / file, metadata={"Date": None})
    return "created", [file]


def write_outputs(out, analysis, plots):
    (nodes, questions, memory, abstention, retention, breakdown, failed, summaries, evidence,
     checks, metadata) = analysis
    files = {
        "experiment_summary": (nodes, ORIGIN[:3]),
        "question_failures": (questions, (*ORIGIN, "qa_id", "step", "score", "category")),
        "abstention_analysis": (abstention, ("cohort", "scope", "questions")),
        "evidence_retention_analysis": (retention, ("cohort", "scope", "annotated")),
        "memory_statistics": (memory, ORIGIN),
        "m3_question_breakdown": (breakdown, ("cohort", "dimension", "value", "questions")),
        "consistently_failed_questions": (failed, ("cohort", "dataset", "stream", "qa_id")),
    }
    out.mkdir(parents=True, exist_ok=True)
    for name, (rows, fields) in files.items():
        write_csv(out / f"{name}.csv", rows, fields)
    (out / "representative_failure_cases.md").write_text(representative_cases(questions), encoding="utf-8")
    if not plots:
        plot_status, plot_files = "disabled", []
    elif any(check["missing_archives"] for check in checks):
        plot_status, plot_files = "partial_cohort", []
    else:
        plot_status, plot_files = plot_comparison(out, summaries)
    score_mismatches = [f"{n['dataset']}/{n['archive']}/{n['node']}" for n in nodes if n["score_matches"] is False]
    metadata.update(plot_status=plot_status, plots=plot_files, score_mismatches=score_mismatches)
    (out / "analysis_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    lines = ["# streaMRAG failure diagnostics", "",
             f"Scored evaluations — {metadata['scored_evaluations']}. Node status — {metadata['node_statuses']}.",
             f"Score mismatches — {len(score_mismatches)}. Nodes with metadata issues — {metadata['metadata_issue_nodes']}.",
             f"Plot status — {plot_status}.", "", "## Fixed-baseline acceptance checks", "",
             "| Metric | Observed | Expected | Status |", "|---|---:|---:|---|"]
    for check in checks:
        observed, denominator = check["observed"]
        target, target_denominator = check["expected"]
        lines.append(f"| {check['name']} | {observed:g}/{denominator} | {target:g}/{target_denominator} | {check['status']} |")
    lines += ["", "## Interpretation", "",
              "The pooled baseline figures count repeated evaluations of each unique question. "
              "Source retention is based on source IDs, not semantic evidence. "
              "Original M3 questions generally lack item-level annotations. "
              "The question CSV includes successful evaluations so denominators can be reconstructed.", "",
              "## Comparative outcomes", "",
              "| Dataset | Answerable attempts | Fully correct before citation | Partial before citation | Failed citation checks |",
              "|---|---:|---:|---:|---:|"]
    for dataset, stats in summaries.items():
        lines.append(f"| {dataset} | {stats['attempts']} | {stats['correct_attempts']}/{stats['attempts']} | "
                     f"{stats['partial_attempts']}/{stats['attempts']} | "
                     f"{stats['failed_citation_checks']}/{stats['citation_checks']} |")
    lines += ["",
              "## Archive nodes", "", "| Dataset / archive | Node | Status | Saved ESQA | Reconstructed ESQA |",
              "|---|---:|---|---:|---:|"]
    for n in nodes:
        lines.append(f"| {n['dataset']}/{n['archive']} | {n['node']} | {n['status']} | "
                     f"{n['archived_esqa'] if n['archived_esqa'] is not None else '—'} | "
                     f"{n['reconstructed_esqa'] if n['reconstructed_esqa'] is not None else '—'} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return int(bool(score_mismatches) or any(check["status"] == "fail" for check in checks))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-root", type=Path, default=ROOT / "outputs/archive")
    parser.add_argument("--archive", action="append", default=[], help="Archive name or dataset/archive. Repeatable.")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs/diagnostics/failure_analysis")
    parser.add_argument("--near-duplicate-threshold", type=float, default=0.65)
    parser.add_argument("--no-plots", action="store_true")
    args = parser.parse_args()
    source, output = args.archive_root.resolve(), args.output_dir.resolve()
    if any(output.is_relative_to(protected) or protected.is_relative_to(output)
           for protected in (source, ROOT / "outputs/archive", ROOT / "data")):
        parser.error("Choose an output directory separate from archives and data.")
    if not 0 <= args.near_duplicate_threshold <= 1:
        parser.error("The near-duplicate threshold must be between zero and one.")
    try:
        analysis = run_analysis(source, args.archive, args.near_duplicate_threshold)
        result = write_outputs(output, analysis, not args.no_plots)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Diagnostic error: {error}\n")
    for check in analysis[-2]:
        print(f"{check['status']}: {check['name']} {check['observed'][0]:g}/{check['observed'][1]}")
    print(f"Reports written to {output}")
    return result


if __name__ == "__main__":
    raise SystemExit(main())
