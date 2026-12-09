# Overleaf insertion guide

For *streaMRAG: Self-Improving Memory Strategies for Multimedia Evidence Streams* by Hima Verma, Ketki Kulkarni, and Shawn Bowser. The latest manuscript TeX source and compiler settings were unavailable, so the anchors below use the supplied section structure and paragraph text. Full compilation compatibility has not been verified.

## Recommended placement

1. **Section 3.3, Failure cases.** Leave the team's existing paragraph intact, including its final sentence, “Harnesses grow towards the 400-word cap and sometimes contain Python or diagram code.” Paste [the integrated Failure cases block](failure_cases_integrated.tex) immediately after it. It includes the three-panel figure and its caption and explains each panel. Upload [failure_analysis_three_panel.pdf](failure_analysis_three_panel.pdf) beside the main TeX file.
2. **Section 3.5, Limitations.** Paste [the integrated Limitations block](limitations_integrated.tex) directly below the existing heading. Keep that heading.
3. **Optional appendix.** Paste [the memory-behavior block](memory_behavior_appendix.tex) under the manuscript's existing appendix heading or after its paragraph on redundancy and eviction. Upload [failure_analysis_memory_behavior.pdf](failure_analysis_memory_behavior.pdf). Section 3.3 links to it when the appendix label is present after compilation.

To put the memory-behavior figure in Section 3.3, change the marked `\iffalse` immediately after the Memory consolidation paragraph in the full Failure cases block to `\iftrue`. That activates the main-paper interpretation and the figure. Use this placement once and omit the appendix block. The compact version supports the appendix placement.

For a strict page limit, substitute [compact integrated Failure cases](failure_cases_integrated_compact.tex) and [compact integrated Limitations](limitations_integrated_compact.tex) for the full blocks. Both keep the main figure and the optional appendix reference. The diagnostic table is unnecessary in Section 3.3 because the figures already give the plotted counts and denominators.

## Replacements, labels, and packages

- These files supersede the earlier `failure_cases_compact.tex`, `failure_cases_extended.tex`, `limitations_compact.tex`, `limitations_extended.tex`, and standalone `publication_figures.tex` insertions. Replace any already-pasted copies of those blocks. Keep the manuscript's subsection headings, teammate paragraph, and V3 worked example. The source-coverage-only float is also superseded when using the new main figure.
- The integrated blocks retain the publication labels `fig:srmag-publication-failures` and `fig:srmag-publication-memory`. If the manuscript already refers to the earlier source-only float as `fig:srmag-final-source`, update that reference to `fig:srmag-publication-failures` and add the panel letter as appropriate. Keep each label defined once.
- Add `\usepackage{graphicx}` only if the manuscript does not already load it. No other package is required. The floats use `figure*` and `\textwidth` for the two-column layout. Compile twice to resolve references and the optional appendix link.

See [claim provenance](claim_provenance.md) for the verified denominators and archive references. These figures use earlier archives. They do not evaluate the V3 worked example or measure the effect of the proposed feedback.
