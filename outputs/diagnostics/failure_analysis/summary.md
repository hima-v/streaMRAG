# streaMRAG failure diagnostics

Scored evaluations — 3525. Node status — {'scored': 116, 'incomplete': 1}.
Score mismatches — 0. Nodes with metadata issues — 0.
Plot status — created_svg_fallback.

## Fixed-baseline acceptance checks

| Metric | Observed | Expected | Status |
|---|---:|---:|---|
| DisasterVQA pooled ESQA | 36.5/125 | 36.5/125 | pass |
| M3 pooled ESQA | 52.5/250 | 52.5/250 | pass |
| M3 answerable-only ESQA | 27.5/225 | 27.5/225 | pass |
| DisasterVQA answerable abstentions | 22/125 | 22/125 | pass |
| M3 answerable abstentions | 171/225 | 171/225 | pass |
| M3 annotated source coverage | 61/120 | 61/120 | pass |
| M3 retained-source abstentions | 33/61 | 33/61 | pass |

## Interpretation

The pooled baseline figures count repeated evaluations of each unique question. Source retention is based on source IDs, not semantic evidence. Original M3 questions generally lack item-level annotations. The question CSV includes successful evaluations so denominators can be reconstructed.

## Comparative outcomes

| Dataset | Answerable attempts | Fully correct before citation | Partial before citation | Failed citation checks |
|---|---:|---:|---:|---:|
| disastervqa | 103 | 60/103 | 5/103 | 53/103 |
| m3bench | 54 | 14/54 | 27/54 | 5/54 |

## Archive nodes

| Dataset / archive | Node | Status | Saved ESQA | Reconstructed ESQA |
|---|---:|---|---:|---:|
| disastervqa/dvqa_transfer_m3_1 | 0 | scored | 0.36 | 0.36 |
| disastervqa/dvqa_transfer_m3_1 | 1 | scored | 0.22 | 0.22 |
| disastervqa/dvqa_transfer_m3_1 | 2 | scored | 0.26 | 0.26 |
| disastervqa/dvqa_transfer_m3_1 | 3 | scored | 0.32 | 0.32 |
| disastervqa/dvqa_transfer_m3_1 | 4 | scored | 0.3 | 0.3 |
| disastervqa/dvqa_transfer_m3_1 | 5 | scored | 0.42 | 0.42 |
| disastervqa/dvqa_transfer_m3_1 | 6 | scored | 0.2 | 0.2 |
| disastervqa/dvqa_transfer_m3_1 | 7 | scored | 0.28 | 0.28 |
| disastervqa/dvqa_transfer_m3_1 | 8 | scored | 0.28 | 0.28 |
| disastervqa/dvqa_transfer_m3_1 | 9 | scored | 0.32 | 0.32 |
| disastervqa/fifo_baseline | 0 | scored | 0.28 | 0.28 |
| disastervqa/qwen_population | 0 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 1 | scored | 0.12 | 0.12 |
| disastervqa/qwen_population | 2 | scored | 0.12 | 0.12 |
| disastervqa/qwen_population | 3 | scored | 0.16 | 0.16 |
| disastervqa/qwen_population | 4 | scored | 0.24 | 0.24 |
| disastervqa/qwen_population | 5 | scored | 0.26 | 0.26 |
| disastervqa/qwen_population | 6 | scored | 0.16 | 0.16 |
| disastervqa/qwen_population | 7 | scored | 0.16 | 0.16 |
| disastervqa/qwen_population | 8 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 9 | scored | 0.16 | 0.16 |
| disastervqa/qwen_population | 10 | scored | 0.24 | 0.24 |
| disastervqa/qwen_population | 11 | scored | 0.22 | 0.22 |
| disastervqa/qwen_population | 12 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 13 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 14 | scored | 0.08 | 0.08 |
| disastervqa/qwen_population | 15 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 16 | scored | 0.24 | 0.24 |
| disastervqa/qwen_population | 17 | scored | 0.2 | 0.2 |
| disastervqa/qwen_population | 18 | scored | 0.16 | 0.16 |
| disastervqa/qwen_population | 19 | scored | 0.28 | 0.28 |
| disastervqa/qwen_population_v2 | 0 | scored | 0.36 | 0.36 |
| disastervqa/qwen_population_v2 | 1 | scored | 0.34 | 0.34 |
| disastervqa/qwen_population_v2 | 2 | scored | 0.4 | 0.4 |
| disastervqa/qwen_population_v2 | 3 | scored | 0.34 | 0.34 |
| disastervqa/qwen_population_v2 | 4 | scored | 0.24 | 0.24 |
| disastervqa/qwen_population_v2 | 5 | scored | 0.26 | 0.26 |
| disastervqa/qwen_population_v2 | 6 | scored | 0.28 | 0.28 |
| disastervqa/qwen_population_v2 | 7 | scored | 0.34 | 0.34 |
| disastervqa/qwen_population_v2 | 8 | scored | 0.28 | 0.28 |
| disastervqa/qwen_population_v2 | 9 | scored | 0.32 | 0.32 |
| disastervqa/qwen_population_v2 | 10 | incomplete | — | — |
| disastervqa/qwen_run1 | 0 | scored | 0.2 | 0.2 |
| disastervqa/qwen_run1 | 1 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 2 | scored | 0.18 | 0.18 |
| disastervqa/qwen_run1 | 3 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 4 | scored | 0.24 | 0.24 |
| disastervqa/qwen_run1 | 5 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 6 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 7 | scored | 0.2 | 0.2 |
| disastervqa/qwen_run1 | 8 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 9 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 10 | scored | 0.24 | 0.24 |
| disastervqa/qwen_run1 | 11 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 12 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 13 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 14 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 15 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 16 | scored | 0.12 | 0.12 |
| disastervqa/qwen_run1 | 17 | scored | 0.16 | 0.16 |
| disastervqa/qwen_run1 | 18 | scored | 0.2 | 0.2 |
| disastervqa/qwen_run1 | 19 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 0 | scored | 0.2 | 0.2 |
| disastervqa/qwen_source_aware | 1 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 2 | scored | 0.18 | 0.18 |
| disastervqa/qwen_source_aware | 3 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 4 | scored | 0.24 | 0.24 |
| disastervqa/qwen_source_aware | 5 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 6 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 7 | scored | 0.2 | 0.2 |
| disastervqa/qwen_source_aware | 8 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 9 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 10 | scored | 0.24 | 0.24 |
| disastervqa/qwen_source_aware | 11 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 12 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 13 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 14 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 15 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 16 | scored | 0.12 | 0.12 |
| disastervqa/qwen_source_aware | 17 | scored | 0.16 | 0.16 |
| disastervqa/qwen_source_aware | 18 | scored | 0.2 | 0.2 |
| disastervqa/qwen_source_aware | 19 | scored | 0.16 | 0.16 |
| disastervqa/run3 | 0 | scored | 0.12 | 0.12 |
| disastervqa/run3 | 1 | scored | 0.16 | 0.16 |
| disastervqa/run3 | 2 | scored | 0.12 | 0.12 |
| disastervqa/run3 | 3 | scored | 0.08 | 0.08 |
| disastervqa/run3 | 4 | scored | 0.18 | 0.18 |
| disastervqa/short5_qwen_entity_index | 0 | scored | 0.4 | 0.4 |
| disastervqa/short5_qwen_fifo | 0 | scored | 0.28 | 0.28 |
| disastervqa/short5_qwen_nli | 0 | scored | 0.16 | 0.16 |
| disastervqa/short5_qwen_nli_prompt | 0 | scored | 0.32 | 0.32 |
| disastervqa/short5_qwen_rolling_summary | 0 | scored | 0.3 | 0.3 |
| m3bench/m3_evolution | 0 | scored | 0.15 | 0.15 |
| m3bench/m3_evolution | 1 | scored | 0.19 | 0.19 |
| m3bench/m3_evolution | 2 | scored | 0.16 | 0.16 |
| m3bench/m3_evolution | 3 | scored | 0.18 | 0.18 |
| m3bench/m3_evolution | 4 | scored | 0.16 | 0.16 |
| m3bench/m3_evolution | 5 | scored | 0.18 | 0.18 |
| m3bench/m3_evolution | 6 | scored | 0.19 | 0.19 |
| m3bench/m3_evolution | 7 | scored | 0.16 | 0.16 |
| m3bench/m3_evolution | 8 | scored | 0.17 | 0.17 |
| m3bench/m3_evolution | 9 | scored | 0.18 | 0.18 |
| m3bench/m3_transfer_dvqa_1 | 0 | scored | 0.21 | 0.21 |
| m3bench/m3_transfer_dvqa_1 | 1 | scored | 0.18 | 0.18 |
| m3bench/m3_transfer_dvqa_1 | 2 | scored | 0.17 | 0.17 |
| m3bench/m3_transfer_dvqa_1 | 3 | scored | 0.22 | 0.22 |
| m3bench/m3_transfer_dvqa_1 | 4 | scored | 0.18 | 0.18 |
| m3bench/m3_transfer_dvqa_1 | 5 | scored | 0.16 | 0.16 |
| m3bench/m3_transfer_dvqa_1 | 6 | scored | 0.21 | 0.21 |
| m3bench/m3_transfer_dvqa_1 | 7 | scored | 0.17 | 0.17 |
| m3bench/m3_transfer_dvqa_1 | 8 | scored | 0.17 | 0.17 |
| m3bench/m3_transfer_dvqa_1 | 9 | scored | 0.14 | 0.14 |
| m3bench/transfer5_frames_entity_index | 0 | scored | 0.2 | 0.2 |
| m3bench/transfer5_frames_fifo | 0 | scored | 0.23 | 0.23 |
| m3bench/transfer5_frames_nli | 0 | scored | 0.19 | 0.19 |
| m3bench/transfer5_frames_nli_prompt | 0 | scored | 0.21 | 0.21 |
| m3bench/transfer5_frames_rolling_summary | 0 | scored | 0.22 | 0.22 |
