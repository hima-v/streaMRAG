# streaMRAG research handoff

December 9, 2026. This checkpoint preserves the ECS 282 failure analysis, the reproducible diagnostic, and report materials for DisasterVQA and M3-Bench.

## Where to resume

- Use `integrationv3-ketki` in `C:\Users\Ketki\streaMRAG`. The branch started at Shawn's `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5`. The research checkpoint is local. Keep Shawn's `integrationv3` branch separate.
- The diagnostic validated 19 archives, 116 scored nodes, and 3,525 question evaluations, with no saved-score discrepancies. DisasterVQA `qwen_population_v2` node 10 is incomplete and excluded from scored aggregates. The available scored archives use `minimal` or `minimal_v2`.
- The report package contains two figures, LaTeX tables and sections, and an offline feedback preview. The preview does not participate in meta-agent training or evaluation. [Insertion guide](report_insertion_guide.md) · [Feedback preview](generated/feedback_preview.md)

## Findings for the final report

- Across five fixed methods, pooled ESQA was **36.5/125 (29.2%)** on DisasterVQA and **52.5/250 (21.0%)** on M3-Bench. Excluding M3 controls lowers its result to **27.5/225 (12.2%)**.
- Answerable abstention was **22/125 (17.6%)** versus **171/225 (76.0%)**, the largest observed contributor to the gap. M3 scored zero on **26/45** answerable questions across all five fixed methods.
- On 120 annotated M3 generated evaluations, **61** retained an evidence ID at ask time, **41** lost an earlier ID, and **18** never showed one in a saved snapshot. **33/61** retained-ID cases still abstained. Inspect actual note text before claiming semantic retention.
- V2 M3 evolution proposed **827 adds, one update, and zero deletes** across 830 item steps. The best M3 evolutionary node scored **0.19**, below **0.23** for fixed FIFO. Both available ten-node V2 in-domain runs gained **0.04** from root to best.
- Frame-only limitations, different question formats, citation scope, and judge inconsistencies matter when interpreting the gap. The audit identified a dialogue-only original scored as answerable and six M3 questions whose answer snapshot included a post-ask frame.

## Reproduction

From the repository root, using Python 3.12 or later:

```powershell
python -X utf8 -B scripts/analyze_failure_modes.py
python -X utf8 -B scripts/generate_failure_report.py
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
$env:CUDA_VISIBLE_DEVICES = '-1'
python -X utf8 -B -m pytest tests -q -p no:cacheprovider
```

The diagnostic reads `outputs/archive/` and writes `outputs/diagnostics/failure_analysis/`. The report generator reads that directory and writes `docs/research/generated/`. For scratch comparisons, pass `--output-dir` to both scripts, and pass the scratch diagnostic path to `--diagnostics` on the report generator. Compare hashes on the same checkout and plotting backend. The diagnostic metadata includes the absolute archive root, so another checkout can change that field. [Diagnostic metadata](../../outputs/diagnostics/failure_analysis/analysis_metadata.json)

All seven fixed-baseline acceptance checks passed. All 15 generated artifacts reproduced byte-for-byte in scratch directories. The offline CPU suite reported 184 passed, one expected failure, and one failure.

### Verified pre-existing test failure

`tests/test_qwen_runner_config.py::test_new_profile_contains_image_marker` failed identically on Shawn's original base `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5` and on the research checkpoint `6206f5441c57654fb04f2cd4e1167d2d7ee17203`. Both isolated runs used the same Python 3.14.6 interpreter, pytest 9.2.0, installed dependencies, CPU-only and offline settings, and disabled pytest caching. The base run used a detached temporary worktree that was removed after the comparison.

Both runs passed the marker-count checks and raised the same `AssertionError` at [test_qwen_runner_config.py:137](../../tests/test_qwen_runner_config.py#L137).

```python
assert new_frame.replace("<<IMAGE>>\n", "").strip() == old_frame.strip()
```

The assertion assumes that removing the image marker makes the prompts identical. The V2 prompt also rewrites the item header, adds a one-note instruction, and changes the JSON edit example. The research commits changed none of the relevant test, prompt, configuration, or runner files. The diagnostic reads archived results without rendering these prompts, so the failure does not alter the reconstructed scores. V1–V2 performance comparisons reflect the combined prompt changes and cannot isolate image placement.

## Remaining limits and next steps

Raw and processed DisasterVQA inputs and the bedroom and kitchen M3 videos and keyframes were unavailable for visual review. Original M3 questions often lack item-level provenance. The report therefore distinguishes source coverage from semantic evidence and makes no claim that proposed feedback improves ESQA.

Use the preview to define a small manual rubric for the answer-bearing detail in each note. Then compare V3 with and without evidence-aware feedback on matched stream hashes, questions, modality, budget, and judge settings. Track which details are visible, captioned, stored after editing, and still present at the ask before attributing any effect to feedback.
