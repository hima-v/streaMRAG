# Report insertion guide

## Results and failure analysis

1. Insert the fixed-baseline table beside the first cross-dataset result. It keeps the pooled and answerable-only denominators visible. [Baseline table](generated/baseline_results.tex)
2. Insert the source-retention table next to the memory analysis. Its M3-Bench cohort is the annotated generated subset. [Source-retention table](generated/source_retention.tex)
3. Use the comparative ESQA and abstention chart in the main results or the source-coverage chart in the failure analysis. Both are vector SVGs with labeled quantities and contain no dataset images. Export to PDF with the team's LaTeX build tooling if it does not accept SVG. [ESQA and abstention](../../outputs/diagnostics/failure_analysis/fixed_baseline_comparison.svg) · [Source coverage](generated/source_coverage.svg)
4. Insert the LaTeX sections in the body, preserving the caveats on historical archives, repeated evaluations, frames-only inputs, and inference about causes. The two table labels are already referenced by the sections. [Research sections](failure_analysis_sections.tex)

When describing V1–V2 results, state that V2 changes prompt wording, structure, and memory-editing instructions along with image-marker placement. The observed performance differences cannot be attributed exclusively to image placement. [Limitations](failure_analysis_sections.tex) · [Verified test investigation](RESEARCH_HANDOFF.md#verified-pre-existing-test-failure)

With paths relative to the repository root, the LaTeX inputs are:

```latex
\input{docs/research/generated/baseline_results.tex}
\input{docs/research/generated/source_retention.tex}
\input{docs/research/failure_analysis_sections.tex}
```

The tables use standard LaTeX environments with no additional package dependencies. Use a double-column float if the venue's single-column width is too narrow. The snippets have been checked against their source counts. A LaTeX compiler was unavailable in the checkpoint environment.

## Qualitative evidence

The feedback preview contrasts two evolution nodes and a FIFO case. The orange-container example shows a semantic omission despite source coverage. The ring example shows source loss under FIFO and no observed source under the two selected evolution nodes. The printing-paper question lacks item-level evidence annotation, so mark its provenance diagnosis as uncertain. These examples illustrate mechanisms and do not estimate their frequency. [Feedback preview](generated/feedback_preview.md) · [Representative failures](../../outputs/diagnostics/failure_analysis/representative_failure_cases.md)
