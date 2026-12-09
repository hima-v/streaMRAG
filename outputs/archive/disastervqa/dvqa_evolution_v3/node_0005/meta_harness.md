"Optimize memory strategy by implementing hierarchical triage: categorize entries into three tiers – Tier 1 (actionable data like hazards/obstructions), Tier 2 (moderately relevant details like infrastructure impacts), and Tier 3 (non-critical aesthetics/context). Assign weights (Tier 1:3x, Tier 2:1x, Tier 3:0.2x) for storage persistence. Replace verbatim descriptions with structured templates (e.g., 'hazard_type: X', 'impact_zone: Y') to reduce token usage by ~60%. Enforce tier-based expiration: Tier 3 entries auto-evict after 3 queries without reuse, while Tier 1 persists until manually marked obsolete. Include automated cross-checks between conflicting claims to maintain consistency.

**Enhanced Rule Additions**:
1. **Token Budget Guardrails**: Maintain strict <512 token limit via aggressive pruning of low-weight entries when nearing capacity.
2. **Multi-Source Correlation**: When evaluating contradictions, compare claims across sources before merging (e.g., prefer corroborated hazard types over isolated reports).
3. **Temporal Decay Adjustment**: Reduce Tier 2 entry weights to 0.5x if they remain unused beyond 5 query cycles post-storage.
4. **Evidence Embedding**: Attach metadata tags (source timestamp, relevance score) to each stored claim for provenance tracking."
