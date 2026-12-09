# Overleaf integration guide

The checkout contains earlier report excerpts. The latest manuscript source, document class, compiler setting, and page limit were unavailable. Use these insertion points relative to the manuscript content. The team manuscript was left intact.

| Target | Exact content anchor | Action | Paste | Uploads and packages | Scientific justification | Priority |
|---|---|---|---|---|---|---|
| Abstract | After existing results, before closing takeaway | ADD | `01_abstract.tex` | None | States the strongest audited findings | Essential |
| Introduction | After the contribution list | ADD | `02_introduction.tex` | None | Defines the retrospective contribution | Essential |
| Experimental Setup | After dataset and baseline descriptions | ADD | `03_experimental_setup.tex` | None | Defines the unit, denominator, and checks | Essential |
| Results | After the main baseline comparison | ADD | `04_results.tex` and table 1 in `tables.tex` | `booktabs` | Quantifies the gap and NLI exception | Essential |
| Failure Analysis | After baseline and evolution results | ADD one version | `05_failure_analysis_compact.tex` or `05_failure_analysis_extended.tex` | Extended adds table 2, both PDFs and `booktabs`, `graphicx` | Distinguishes abstention, provenance, and semantic omissions | Essential compact, optional extended |
| Discussion | After the interpretation of the evolution results | ADD | `06_discussion.tex` | None | Relates observed memory behavior to plausible mechanisms | Essential |
| Limitations | After existing evaluation caveats | ADD | `07_limitations.tex` | None | Bounds inference about V2 and dataset differences | Essential |
| Future Work | After existing architecture proposals | ADD | `08_future_work.tex` | None | Specifies a matched test of feedback and grounding | Optional |
| Conclusion | Before the closing sentence | ADD | `09_conclusion.tex` | None | Summarizes the diagnostic contribution | Essential |
| Appendix | After the existing appendix transition | ADD | `10_appendix.tex` | None | Preserves case-level and audit details | Appendix |

## Choose a version

Use compact for a page-limited main paper. Keep the first baseline table and exclude the extended floats. Use extended when space permits two figures and the second table, or place the extended treatment in supplementary material while avoiding duplicated prose and labels. If the paper already states the same result, replace the redundant sentence with the audited wording. Use the manuscript's existing appendix transition, with only one `\appendix` command.

## Figure files and preamble

Upload `fixed_baseline_comparison.pdf` and `source_coverage.pdf` from this directory next to the main `.tex` file. They are vector conversions of [the baseline SVG](../../../outputs/diagnostics/failure_analysis/fixed_baseline_comparison.svg) and [the source-coverage SVG](../generated/source_coverage.svg). PDF graphics are supported by pdfLaTeX, XeLaTeX and LuaLaTeX. A DVI workflow needs EPS conversion or a PDF-capable compiler. The complete manuscript was not compiled here.

Add only missing lines from `required_packages.tex`. Paste each table or figure once. If the conference class uses narrow columns, switch the relevant float to `table*` or `figure*` and use `\textwidth` for a full-width graphic. Retain the caption and label.

## Trace the claims

Use the [archive summary](../../../outputs/diagnostics/failure_analysis/summary.md), [abstention stats](../../../outputs/diagnostics/failure_analysis/abstention_analysis.csv), [source histories](../../../outputs/diagnostics/failure_analysis/evidence_retention_analysis.csv), [memory stats](../../../outputs/diagnostics/failure_analysis/memory_statistics.csv), and [feedback preview](../generated/feedback_preview.md). The figures contain aggregated results without dataset images. The combined source is a paste guide with alternatives and should not be included as a single manuscript input.
