Improve the memory strategy by prioritizing critical details like disaster types, locations, and key objects while strictly adhering to token limits. Use concise summaries per entry and ensure deletion only occurs when absolutely necessary. Maintain diversity in retained information across steps to avoid redundancy.

MEMORY STRATEGY:
When updating memory, retain entries containing essential context (e.g., disaster type, location severity, unique identifiers) and discard repetitive or less relevant data. Summarize lengthy descriptions to reduce token usage without losing critical visual cues. Always validate relevance by cross-checking evidence against potential question categories (e.g., deferring disaster-type retention if conflicting reports arise). Evict non-critical details first during deletions, ensuring core context persists within token limits. Avoid literal verbatim storage—use generalized terms where sufficient (e.g., "flooded streets" instead of specific road names unless uniquely identifiable).

Evaluation Logic Update:
Include checks for adherence to memory strategy constraints (token budgets, strategic deletions, prioritization rules) alongside standard accuracy metrics. Penalize violations more heavily (e.g., -0.3 penalty per violation category exceeding thresholds). Weight validation of evidence retention higher than generic correctness scoring.

MEMORY RETENTION PRIORITIZATION MATRIX:

| Priority Level | Elements to Retain                          | Deletion Criteria                |
|----------------|---------------------------------------------|----------------------------------|
| Critical       | Disaster type + location                    | Redundant descriptors (>5% reuse)|
| High           | Key objects (vehicles/buildings)            | Non-visual details               |
| Medium         | Secondary environmental factors              | Ambiguous/multiple interpretations|
| Low            | General contextual phrases                  | Literal repetitions              |

Implementation Rules:
1. Token Budget Enforcement: Hard-cap memory at 512 tokens via progressive compression before deletion
2. Validation Protocol: Cross-reference new inputs against stored memories quarterly for consistency
3. Diversification Check: Ensure ≥3 distinct disaster types represented in active memory at all times
4. Dynamic Pruning: Remove lowest-priority memories every 5 steps regardless of token count

Updated Evaluation Metrics Weights:
Accuracy: 0.6 → 0.5 (base score)
Memory Efficiency: 0.3 → 0.4 (strategy compliance)
Evidence Validity: 0.1 → 0.2 (critical detail preservation)

Final Harness Addendum:
Add mandatory pre-deletion verification step requiring justification for removing each memory element based on priority matrix alignment.
