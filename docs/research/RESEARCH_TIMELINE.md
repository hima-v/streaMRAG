# streaMRAG research timeline

This timeline distinguishes team curation, the saved experiment checkpoint, Ketki's independent analysis, and the Overleaf integration reported on December 9, 2026. Commit timestamps are recorded in Pacific time. The investigation spans December 8–9, while the research commits below were made on December 9.

## Curation and experiment setup

- Ketki curated `living_room_23`, `study_18`, and `office_01`. Hima handled bedroom and kitchen and coordinated five-video packaging. Shawn handled experiment execution.
- `51393e3` repaired 23 Excel-shifted ask times. `dd71cba` capped retained originals at five each for living room and study and four for office. Office Q02 was dropped because the names came only from dialogue.
- The `m3-transfer-2` curation work was merged into `integration` and the branch retired. `5fe8792` preserved approved generated candidates and refreshed original curation fields. The three local streams rebuilt to ten questions each with no warnings. The local keyframe bundle contains 75 files. Its delivery was not independently verified.
- Shawn added the two-stage perception and edit split in `655899a` and made `minimal_v3` the default in `d46a890`. On December 8 his `integrationv3` checkpoint `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5` added the ten fixed-baseline result archives. Ketki forked `integrationv3-ketki` directly from it for independent, read-only investigation.

## December 8–9 audit and paper deliverables

| Research commit | Work preserved |
|---|---|
| [7371490](https://github.com/hima-v/streaMRAG/commit/737149027bd125cab3e139dd798e52b8e9e2e5d6) | Standalone CPU failure diagnostic and focused tests. |
| [41aedc0](https://github.com/hima-v/streaMRAG/commit/41aedc035705c7af2f06f25f34a009d31b0eaeda) | Reconstructed results, raw denominators, archive provenance, and failure cases. |
| [6206f54](https://github.com/hima-v/streaMRAG/commit/6206f5441c57654fb04f2cd4e1167d2d7ee17203) | Report generator, source-retention table and chart, LaTeX sections, insertion guide, and offline feedback preview. |
| [3cab9cc](https://github.com/hima-v/streaMRAG/commit/3cab9cc34e6c9998f203ae17d00e0f1c7f499cc6) | Reproduction of the same stale prompt-test assertion on the original detached base and research checkpoint. Recorded why V1–V2 changes confound an image-placement-only interpretation. |
| [68c1ad1](https://github.com/hima-v/streaMRAG/commit/68c1ad11827dc6b9b43ffe36678b0311f07b1be7) | Modular Overleaf sections, tables, figures and vector PDF conversions, retained as earlier draft materials. |
| [29f89dc](https://github.com/hima-v/streaMRAG/commit/29f89dcf5989435fd19a1cefdbac3fd4c696c064) | Narrowed the inserts to Failure cases and Limitations in the correct manuscript. Added case and numerical provenance. |
| [d4188d0](https://github.com/hima-v/streaMRAG/commit/d4188d0d01a1e369af3a9392c2227dfcc59eaf2a) | Publication figure generator and both figure sets in PDF, PNG, and SVG. |
| [4ddcf68](https://github.com/hima-v/streaMRAG/commit/4ddcf68d23fea52d72ffaa8f4b28fe78238457b9) | Integrated LaTeX prose, panel references, captions, limits, and optional appendix placement. |
| Final handoff commit on `integrationv3-ketki` | Durable session notes, complete research record, this timeline, and prioritized future work. |

Ketki reported completing her paper contribution on December 9, including Sections 3.3, 3.5, and 5, Figure 6, Appendix A, and Figure 7. Both figures were integrated into Overleaf. The final team source was unavailable locally. Hima and Shawn own the remaining abstract, corrections, formatting, and submission. Refer to the [final handoff](FINAL_RESEARCH_HANDOFF.md) for the distinction between verified repository content and reported Overleaf changes.
