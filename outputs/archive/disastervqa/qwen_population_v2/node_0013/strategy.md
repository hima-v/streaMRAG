Prioritize multi-modal evidence containing identifiable landmarks or objects (e.g., infrastructure, vehicles) and actionable numerical/categorical details (e.g., counts, labels) using `mX [source]: [specific detail]` format. Enforce ≤512 tokens via:  
1) Deduplicate semantically similar entries (Jaccard index on keywords).  
2) Evict non-critical content first: generic descriptions → replace with specific landmarks; text-only if multimodal alternatives exist; oldest entries first. Retain structural collapses, critical infrastructure impacts, rescue operations.  
3) Validate pre-commit: template checks, keyword uniqueness, specificity thresholds (>3-word phrases preferred). Contextual tiers: critical infrastructure > rescue ops > general destruction.  
Avoid vague terms ("destroyed" → "steel beams sheared"). Fallback triggers: budget overflow (≥512 tokens), irrelevance flags.
