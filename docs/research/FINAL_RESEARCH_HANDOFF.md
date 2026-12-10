# Final streaMRAG research handoff

December 9, 2026. **Ketki's contribution is complete.** This is the durable research record for the ECS 282 Fall 2026 project. The paper is *streaMRAG: Self-Improving Memory Strategies for Multimedia Evidence Streams*, by Hima Verma, Ketki Kulkarni, and Shawn Bowser. The [timeline](RESEARCH_TIMELINE.md) records milestones. The [future research plan](FUTURE_RESEARCH_DIRECTIONS.md) lists work that has not been run.

## Project and roles

streaMRAG investigates whether a strategy-driven memory agent can retain sufficient evidence from long multimodal streams under a fixed token budget, and whether a meta agent can improve that strategy from evaluation feedback. The memory agent consumes timestamped items sequentially and proposes add, update, and delete operations. Final memory at each step is saved with source IDs. An answering agent sees retained notes, can abstain, and cites note IDs. The evaluator grades the answer and checks citations. The archive stores strategies, meta harnesses, feedback, and results. Evolution selects a parent from the archive and proposes revised instructions. It uses the evaluation streams for both feedback and selection, so the best archived node does not establish held-out generalization. [Pipeline](../../scripts/run_experiment.py) · [Memory agent](../../src/streamrag/memory/agent.py) · [Answering](../../src/streamrag/qa/answering.py) · [Evaluation](../../src/streamrag/eval/judge.py)

| Contributor | Recorded responsibility |
|---|---|
| Ketki Kulkarni | Curated the living room, study, and office M3 streams and ran the independent December 8–9 retrospective analysis. Produced the diagnostics, tests, figures, offline feedback preview, and paper inserts. Earlier Qwen image-placement and duplicate-add work is retained in the Git history. |
| Hima Verma | Worked with Ketki on M3 curation and integration. Handled bedroom and kitchen curation and coordinated stream packaging. |
| Shawn Bowser | Ran team experiments, published the fixed-baseline archive checkpoint used here, and implemented the two-stage V3 memory architecture. |

Ketki reported that Hima and Shawn will handle the abstract, remaining corrections, final formatting, and submission. This is a record of the roles relevant to this handoff and does not attempt to enumerate all authorship contributions.

## Datasets, models, and configurations

- **DisasterVQA:** The fixed comparison uses five 10-photo streams with five questions each, answered after the stream. The judge uses answer correctness, citation validity, and a separate evidence judgment against the relevant photo and verified reference facts.
- **M3-Bench-Robot:** The fixed comparison uses five frames-only streams of 19, 19, 17, 6, and 22 items, with ten questions per video. Two-minute windows normally supply one midpoint image. The builder also supports dialogue. The historical runs remove it and answer from the snapshot after the window containing the ask time. The evaluator grades correctness and checks citation validity within the delivered scope. It does not run the separate image-evidence judge. Unanswerable controls earn full credit when the answerer abstains.
- **Models and budget:** All scored nodes in the audited snapshot use a 512-token memory budget. The archived answering and judging model is Qwen2-VL-7B. The meta model is Nemotron-12B-VL. The memory model is Qwen2-VL-7B except in the older DisasterVQA `run3` archive, which uses Nemotron. The local registry describes BF16 Qwen and int8 Nemotron. NLI memory uses DeBERTa-v3-large. Its archived time threshold differs by dataset, so the NLI baseline pair reflects the saved dataset-specific configurations. [Model registry](../../configs/models.yaml) · [Evaluation config](../../configs/eval.yaml)
- **Profiles:** V1 here denotes `minimal`, which edits memory in one call using the original prompt and has no inline image marker. `minimal_v2` uses a single call with an explicit image marker, revised metadata layout, and a one-note instruction alongside the edit schema. The audited V2 evolution configurations enable normalized exact duplicate-add rejection. V3 captions each item independently of prior memory in a 96-new-token perception call, then edits memory from the resulting observation, item text, prior notes, and strategy. The editor does not see the original frame. V1–V2 comparisons cannot isolate image placement. The V3 cap is a possible information bottleneck. It was not tested by the earlier archive audit. [V1 prompt](../../configs/memory/frame_minimal.txt) · [V2 prompt](../../configs/memory/frame_minimal_v2.txt) · [V3 perception](../../configs/memory/perceive_minimal_v3.txt) · [V3 editor](../../configs/memory/frame_minimal_v3.txt)

The latest paper includes a `dvqa_evolution_v3` worked example, as reported by Ketki. The audited archive snapshot contains 68 scored `minimal` nodes and 48 scored `minimal_v2` nodes. Its findings do not measure the paper's V3 configuration.

## Questions and methodology

The investigation asked whether the published archive scores could be reproduced, what outcomes explain the observed M3 score gap, how supporting evidence survives or disappears, what dataset construction and judging confounds remain, how much evolution changes edit behavior, what credit-assignment signals the meta agent receives, and which of these failure modes V3 or enriched feedback might address.

The CPU-only diagnostic joins saved answers, judgments, snapshots, and memory logs by dataset, archive, node, stream, question ID, and answer step. It reconstructs node ESQA as the mean of stream scores. The fixed-baseline cohort pools question credit across five named methods per dataset. The named methods are entity index, FIFO, NLI memory, NLI-inspired prompt, and rolling summary. The diagnostic reports both pooled and answerable-only ESQA, outcomes, attempt correctness before citation and evidence checks, per-type results, source histories, proposed and committed edits, budget evictions, lexical near-duplicates, and stable failure examples. It flags duplicate saved payloads, including the legacy DisasterVQA FIFO alias, without adding them to the fixed cohort. [Implementation](../../scripts/analyze_failure_modes.py) · [Archive inventory and acceptance metadata](../../outputs/diagnostics/failure_analysis/analysis_metadata.json)

## Verified results

The audit reconstructed **3,525 question evaluations across 116 scored nodes and 19 archives** with **zero saved ESQA mismatches**. These are repeated evaluations, not independent benchmark questions. DisasterVQA `qwen_population_v2` node 10 is incomplete and excluded from scored aggregates.

| Fixed-baseline measure | DisasterVQA | M3-Bench-Robot |
|---|---:|---:|
| Pooled ESQA | 36.5/125 = 0.292 | 52.5/250 = 0.210 |
| Answerable-only ESQA | 36.5/125 = 0.292 | 27.5/225 = 0.122 |
| Incorrect abstention on answerable labels | 22/125 = 17.6% | 171/225 = 76.0% |
| Total abstention | 22/125 = 17.6% | 196/250 = 78.4% |
| Correct abstention on controls | No controls | 25/25 = 100% |
| Full correctness among attempts before citation and evidence checks | 60/103 = 58.3% | 14/54 = 25.9% |
| Partial correctness among attempts | 5/103 = 4.9% | 27/54 = 50.0% |
| Citation check failures among attempts | 53/103 = 51.5% | 5/54 = 9.3% |
| Zero credit under all five baselines, unique answerable questions | 7/25 | 26/45 |
| Lexical near-duplicate pairs | 293/2463 = 11.9% | 814/3587 = 22.7% |
| Item steps with logged eviction | 76/250 = 30.4% | 161/415 = 38.8% |

The full score pairs (DisasterVQA, M3) are entity index (0.40, 0.20), FIFO (0.28, 0.23), NLI (0.16, 0.19), NLI-inspired prompt (0.32, 0.21), and rolling summary (0.30, 0.22). The five archive names use prefixes `short5_qwen_` and `transfer5_frames_` with the corresponding method suffixes. M3 originals earned 6/105 points. Its answerable generated questions earned 21.5/120. All five M3 citation-check failures were already incorrect answers. Their final outcome was classified as wrong answer. [Outcomes](../../outputs/diagnostics/failure_analysis/abstention_analysis.csv) · [Experiment summary](../../outputs/diagnostics/failure_analysis/experiment_summary.csv) · [Repeated failures](../../outputs/diagnostics/failure_analysis/consistently_failed_questions.csv)

**Source history.** Across 120 M3 generated answerable evaluations with item-level annotations, 61 retained at least one annotated source ID at the answer snapshot, 41 showed one earlier but none remained, and 18 showed none in any saved snapshot through the answer step. There were 33/61 abstentions with at least one ID present and 47/59 without, comprising 32/41 lost-source and 15/18 never-observed cases. A source can be rejected or evicted before any saved snapshot represents it. Source IDs indicate provenance and do not establish that notes preserve the required detail or all necessary observations. [Evidence retention](../../outputs/diagnostics/failure_analysis/evidence_retention_analysis.csv)

**Memory behavior and evolution.** A near duplicate is a nonidentical within-snapshot note pair with word-set Jaccard similarity of at least 0.65. An eviction step is a step with a logged eviction. The `m3_evolution` V2 archive's last valid proposal per step contains 827 additions, one update, and zero deletions over 830 item steps. Proposed operations differ from committed snapshot edits and budget-triggered removals. The saved ten-node V2 in-domain runs gained 0.04 from root to best on both datasets, from 0.15 to 0.19 on M3 and from 0.36 to 0.40 on DisasterVQA. The best M3 evolution node remained below its FIFO baseline at 0.23. `m3_transfer_dvqa_1` rose from 0.21 to 0.22 and `dvqa_transfer_m3_1` from 0.36 to 0.42. They used different parent-selection policies. [Memory statistics](../../outputs/diagnostics/failure_analysis/memory_statistics.csv) · [Node scores](../../outputs/diagnostics/failure_analysis/experiment_summary.csv)

## Case evidence and interpretation

| Case | Verified observation and remaining uncertainty |
|---|---|
| `office_01_G03` | Local runtime frames E03 and E05 show the orange container on the round table and then held by the person in yellow. The question asks which came first. In `m3_evolution` node 6, notes m2 and m4 at step 6 retain both IDs but describe office fixtures and omit the container's position change. The answerer returned `NOT_ENOUGH_EVIDENCE`. This demonstrates semantic omission in memory. It does not locate the omission specifically in perception or edit selection. [Snapshot and outcome](../../outputs/archive/m3bench/m3_evolution/node_0006/runs/m3r-office_01/evaluation.md) |
| `living_room_23_G04` | E08 shows the black ring. `transfer5_frames_fifo` node 0 stored an E08 note at step 8, last showed it at step 11, and lacked it at step 17 when the answerer abstained. The earlier note did not describe the ring. [FIFO snapshots](../../outputs/archive/m3bench/transfer5_frames_fifo/node_0000/runs/m3r-living_room_23/snapshots.json) |
| `study_18_Q07` | The gold describes the second shelf tier. It has no annotated source ID. The sampled E04 and a curation preview did not establish the tier confidently in the visual audit. The case stays uncertain. [Saved evaluation](../../outputs/archive/m3bench/transfer5_frames_fifo/node_0000/runs/m3r-study_18/evaluation.md) |
| `office_01_G01` and `study_18_G06` | The jacket was described as green in an evolved note against a yellow gold, with a plausible yellow-green boundary. For the laptop question, positive credit was recorded with citations outside the annotated set. Alternative evidence and broad citation validation remain possible explanations. [Question records](../../outputs/diagnostics/failure_analysis/question_failures.csv) |

**Observed:** incorrect answerable abstention is the largest component of the saved cross-dataset score gap. The lower correctness conditional on attempting also matters. The ring and orange-container cases separate loss of source coverage from omission of detail. **Associations:** near-duplicate pairs, logged eviction, source coverage, and abstention differ between archived protocols. These results do not identify causal effects. **Untested:** consolidation, strict time alignment, V3, or evidence-aware feedback could help, but the audit establishes no efficacy for those interventions.

### Protocol and feedback limitations

- The fixed comparison has five streams per dataset. Formats, modality, retention annotations, and evaluator rules differ. Most original M3 questions lack supporting item IDs. The lexical screen measures repeated wording rather than semantic equivalence, and no comprehensive independent human adjudication was performed.
- Two-minute keyframes can miss short actions and small objects. In the saved frames-only cohort one dialogue-only original remained labeled answerable. Six of the 50 unique M3 questions received a midpoint frame 3–48 seconds after the ask because QA uses the snapshot after the containing item. Exposure was verified from the archive manifest and frame filenames. Its effect on scores and actual gold leakage are unknown.
- M3 citation validation can accept a source outside the annotated supporting IDs. This can reflect alternate support or permissive grounding. The saved entity-index bedroom clothing answer earned full credit despite a mismatch with the cream hoodie reference. These cases illustrate judge uncertainty without estimating a population error rate.
- DisasterVQA's feedback includes source history and relevant notes for failed cases. The reviewed M3 V2 feedback logs include outcomes, predictions, citations where present, final notes, and per-step memory summaries. They omit annotated source history and relevant note text at the actual ask snapshot. The offline [feedback preview](generated/feedback_preview.md) shows what source histories and note context could expose. It was not added to the experimental pipeline or validated in a matched run. [M3 node 6 feedback](../../outputs/archive/m3bench/m3_evolution/node_0006/meta_log.md) · [Detailed claim provenance](final_paper/claim_provenance.md)

## Reproduction and artifacts

Run from the repository root on the independent branch. The analysis and generators use saved files and require no model loads, downloads, GPU, or raw datasets. Python 3.12+ is required by the project. The diagnostic is standard-library based with optional Matplotlib and a vector SVG fallback. The figure generator uses Pillow and Arial regular and bold font files. Supply `--font-dir` on another platform. The focused tests require pytest. The Windows checkpoint used Python 3.14.6 and pytest 9.2.0.

```powershell
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
$env:CUDA_VISIBLE_DEVICES = '-1'
python -X utf8 -B scripts/analyze_failure_modes.py
python -X utf8 -B scripts/generate_failure_report.py
python -X utf8 -B scripts/generate_publication_figures.py
python -X utf8 -B -m pytest tests/test_analyze_failure_modes.py -q -p no:cacheprovider
# Optional offline suite, using a writable pytest temporary directory.
python -X utf8 -B -m pytest tests -q -p no:cacheprovider --tb=line
```

Use `--output-dir` for scratch reproductions. Pass the new diagnostic directory as `--diagnostics` to the generators. The diagnostic metadata records an absolute archive path, which may differ across machines. Use the same plotting backend and fonts when comparing bytes.

| Created source | Outputs |
|---|---|
| [analyze_failure_modes.py](../../scripts/analyze_failure_modes.py), [diagnostic tests](../../tests/test_analyze_failure_modes.py) | [failure_analysis output directory](../../outputs/diagnostics/failure_analysis): `experiment_summary.csv`, `question_failures.csv`, `abstention_analysis.csv`, `evidence_retention_analysis.csv`, `memory_statistics.csv`, `m3_question_breakdown.csv`, `consistently_failed_questions.csv`, `representative_failure_cases.md`, `summary.md`, `analysis_metadata.json`, and `fixed_baseline_comparison.svg`. |
| [generate_failure_report.py](../../scripts/generate_failure_report.py) | [generated report directory](generated): `baseline_results.tex`, `source_retention.tex`, `source_coverage.svg`, and `feedback_preview.md`. Earlier standalone report sections and PDF conversions are preserved under [latex_ready](latex_ready). |
| [generate_publication_figures.py](../../scripts/generate_publication_figures.py) | `failure_analysis_three_panel.{pdf,png,svg}` and `failure_analysis_memory_behavior.{pdf,png,svg}` in [final_paper](final_paper). Both PDFs contain vector paths and text and were rendered and visually inspected. The six exports reproduced byte-for-byte in the same environment. |

**Seven acceptance checks, all passed:** DisasterVQA pooled ESQA 36.5/125, M3 pooled ESQA 52.5/250, M3 answerable-only ESQA 27.5/225, DisasterVQA incorrect abstentions 22/125, M3 incorrect abstentions 171/225, M3 annotated source coverage 61/120, M3 retained-source abstentions 33/61. All 13 diagnostic tests passed again at final handoff.

**Earlier full CPU suite:** 184 passed, one expected failure, and one failure. `tests/test_qwen_runner_config.py::test_new_profile_contains_image_marker` reproduced an identical assertion on the original base `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5` and checkpoint `6206f5441c57654fb04f2cd4e1167d2d7ee17203` with the same interpreter and dependencies. The marker counts passed. Full text equality after stripping the marker failed because V2 separately changes wording, item layout, and edit examples. We left the test and prompts unchanged to keep the research checkpoint scoped to read-only diagnostics and paper materials. Archive reconstruction does not load these prompts. The full suite was not repeated for this documentation checkpoint. [Test investigation](RESEARCH_HANDOFF.md#verified-pre-existing-test-failure)

**Missing inputs:** Local raw and processed DisasterVQA inputs are absent. M3-Bench-Robot local runtime streams and frames cover living room, study, and office. Bedroom and kitchen runtime artifacts were unavailable locally. Their archived records remain usable. There are no scored V3 nodes in the audited checkout's archive snapshot. Later team branches may contain additional work outside this checkpoint.

## Paper integration and Git state

| Paper location | Repository-verified material |
|---|---|
| Section 3.3, Failure cases | [Integrated prose and main figure caption](final_paper/failure_cases_integrated.tex), including figure label `fig:srmag-publication-failures`. Insert after the teammate paragraph on infeasible meta-agent instructions. |
| Section 3.5, Limitations | [Integrated limitations](final_paper/limitations_integrated.tex). Insert below the existing heading. Compact variants are in the same directory. |
| Figure 6 | [Three-panel failure analysis](final_paper/failure_analysis_three_panel.pdf), referenced in Section 3.3. |
| Appendix A, Additional Failure Analysis, and Figure 7 | [Memory-behavior appendix prose, caption, and label](final_paper/memory_behavior_appendix.tex), with `fig:srmag-publication-memory`, and the [vector figure](final_paper/failure_analysis_memory_behavior.pdf). |
| Section 5, Conclusion | Ketki reports integrating the research takeaway. The repository preserves an [earlier LaTeX conclusion insert](latex_ready/09_conclusion.tex). Exact final Overleaf wording was not available. |

Ketki reported that both figures were uploaded and integrated, the analysis subheadings are numbered, the references and appendix are single-column to improve readability and avoid blank pages, and the main paper remains two-column. These are reported Overleaf changes. The final Overleaf source was unavailable locally and was not independently inspected or compiled. The [insertion guide](final_paper/OVERLEAF_INSERTION_GUIDE.md) preserves the committed two-column starting point, captions, and references. If reconstructing the reported single-column appendix, use an ordinary `figure` float where the class requires it and retain the caption and label. The completion, final team formatting, and submission steps remain with the authors as reported above.

- Repository: [hima-v/streaMRAG](https://github.com/hima-v/streaMRAG). Independent branch: [integrationv3-ketki](https://github.com/hima-v/streaMRAG/tree/integrationv3-ketki), forked at Shawn's `integrationv3` commit `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5`.
- Before this documentation commit, local and remote research HEAD matched `4ddcf68d23fea52d72ffaa8f4b28fe78238457b9`. The handoff commit is the next commit on that branch. Use `git rev-parse HEAD` and `git ls-remote --heads origin refs/heads/integrationv3-ketki` for the live tip rather than embedding a self-referential hash here.
- At handoff, remote `integration` was `4bf025848bb72e34d0518ff578ebb984cdf95b51`, and the independent research commits were outside it. Shawn's `integrationv3` was observed at `2aef62a3633c1348cbdd05f8db81e201fa861eea`. Its newer contents were outside this verification. See the [timeline](RESEARCH_TIMELINE.md) for all research commits.
- Keep `ketki_keyframes.zip` local and untracked. Exclude raw datasets, restricted keyframes, model weights, credentials, external manuscript files, and caches. Two pre-existing pytest cache directories can produce local permission warnings. They are outside this checkpoint.
