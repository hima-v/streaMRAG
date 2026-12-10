# Future research directions

These proposed studies follow the December 8–9 retrospective analysis. None has demonstrated improved ESQA in this checkpoint. Resume experiments only when authorized. Use the [final research handoff](FINAL_RESEARCH_HANDOFF.md) and the [claim provenance](final_paper/claim_provenance.md) to recover the fixed protocol and known confounds.

## 1. Freeze inputs and audit answer-bearing detail

Record model revisions, seeds, prompt hashes, curated question version, modality, budget, evaluator version, and each processed stream hash. Add held-out videos and disaster streams that are excluded from meta feedback and parent selection. Audit a stratified subset from both datasets, covering retained IDs with abstention, lost IDs, no observed source, attempted incorrect answers, and controls. Include questions with uncertain or alternate visual support. Use reviewer labels for the exact answer-bearing detail and whether each note actually encodes it. Compare independent annotations before assigning causal credit. Obtain missing runtime inputs through the team's approved dataset workflow.

## 2. Separate perception, editing, and answering in a matched V2–V3 comparison

Use the same streams, modality, questions, budget, seeds, model roles, and judge. Record whether the needed detail was visible in the delivered input, appeared in the V3 observation, survived the first edit and later ask-time snapshot, and reached the answer and citations. Separate within-step omissions or evictions from later disappearance. Record caption truncation indicators if available. Compare V3 with V2 and FIFO, and hold the V2 wording and edit instructions fixed in a marker-placement ablation. A V3 score gain alone cannot identify which stage improved.

## 3. Test evidence-aware evolutionary feedback

Use the existing [offline preview](generated/feedback_preview.md) to specify a bounded record with outcome, annotated source IDs when available, history, relevant ask-time notes, and citation status. Mark unsupported questions and semantic sufficiency as uncertain unless reviewed. Keep replay evidence and gold labels confined to retrospective feedback and out of memory or answering prompts for held-out runs. Compare standard feedback against enriched feedback using matched V3 settings, budgets, seeds, and node counts. Add focused ablations for history alone, note text alone, and both. Measure ESQA, answerable abstention, semantic retention, edit behavior, and held-out performance. Report questions and streams as clustered observations.

## 4. Test semantic consolidation and temporal grounding

- **Consolidation:** Compare a simple exact-rejection control with a constrained rewrite or merge that preserves entities, state, time, and provenance. Treat lexical similarity as a screening signal. Check whether temporally distinct observations were wrongly merged. Measure budget usage, evictions, and survival of answer-bearing details per item step.
- **Strict ask-time evaluation:** Compare the existing containing-window protocol against a causal cutoff using only delivered evidence at the question timestamp. Record frame and subtitle availability, and verify that labeled supporting evidence exists under each protocol. Audit whether shorter or adaptive sampling captures transient events without inadvertently changing question sets. Report original-protocol scores separately.
- **Judging:** Blindly adjudicate a sample of questionable correctness and broad-citation cases, including alternate valid sources. Quantify agreement, partial credit, and whether policy differences explain part of the cross-dataset gap. Treat any revised evaluator as a separate experimental condition.

The immediate research priority is a reliable semantic annotation and matched comparison. It supports credit assignment before intervention design and makes held-out improvements interpretable.
