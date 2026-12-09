# Overleaf insertion guide

For *streaMRAG: Self-Improving Memory Strategies for Multimedia Evidence Streams* by Hima Verma, Ketki Kulkarni, and Shawn Bowser. The intended anchors are based on the supplied manuscript structure and paragraph. The latest manuscript source and compiler settings were unavailable for a full compatibility check.

## Recommended main-paper version

- **Section 3.3, ADD.** Paste [failure_cases_compact.tex](failure_cases_compact.tex) immediately after the existing paragraph ending “Harnesses grow towards the 400-word cap and sometimes contain Python or diagram code.” Keep that paragraph. The abstention comparison and source-coverage example are essential. Keep the short feedback paragraph if space allows.
- **Section 3.5, ADD.** Paste [limitations_compact.tex](limitations_compact.tex) directly below the existing Limitations heading. All three paragraphs qualify the claims in the main text.
- **Main figure.** After the source-coverage and answer-bearing-detail paragraph in Section 3.3, paste the in-text reference and first float from [publication_figures.tex](publication_figures.tex). Upload [failure_analysis_three_panel.pdf](failure_analysis_three_panel.pdf) beside the main TeX file. The figure summarizes the retrospective quantitative comparisons. It uses no worked-example images. If needed, shorten adjacent prose that repeats its numbers.
- **Optional appendix figure.** After discussing redundancy and eviction in the appendix, paste the second reference and float from [publication_figures.tex](publication_figures.tex). Upload [failure_analysis_memory_behavior.pdf](failure_analysis_memory_behavior.pdf) beside the main TeX file.
- Both floats use `graphicx` and span the two-column text width. Add the package only if missing. In a single-column manuscript, use `figure` in place of `figure*`. PNG files are for visual review and SVG files for editing. For Overleaf, use the two vector PDFs.

## Extended alternatives

- Replace the inserted compact blocks with [extended Failure cases](failure_cases_extended.tex) and [extended Limitations](limitations_extended.tex), or move the additional redundancy, edit, and evaluator details to an appendix. Keep the most important confounds in the main Limitations section even if the longer examples move to the appendix.
- The [diagnostic table](failure_analysis_table.tex) is useful if the appendix needs a single reference for audit counts. Add `booktabs` only if the manuscript does not already load it. In the body, avoid restating the full table in adjacent prose.
- If only the source-history panel fits, use the earlier [source-retention figure](source_retention_figure.tex) in place of the three-panel figure. Upload [source_coverage.pdf](../latex_ready/source_coverage.pdf) for that alternative. PDF inclusion is supported by pdfLaTeX, XeLaTeX, and LuaLaTeX. A DVI-only workflow requires conversion to EPS or a PDF-capable compiler.
- These files are section bodies with unique float labels. Keep the manuscript's existing headings and paste each float once.

See [claim provenance](claim_provenance.md) for denominators and archive paths. The feedback preview is offline and the cited diagnostics use earlier archives, separate from the manuscript's `dvqa_evolution_v3` example.
