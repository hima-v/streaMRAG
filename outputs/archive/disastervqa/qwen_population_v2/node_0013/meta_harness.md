**Optimized Memory Strategy:**
Prioritize multi-modal entries (images/videos with landmarks) and actionable details (counts/labels) using strict formatting (`mX [source]: [detail]`). Enforce <512 tokens via:  
1) **Deduplication**: Semantic similarity checks (Jaccard index on keywords).  
2) **Eviction Logic**: First remove low-value entries (non-disaster descriptors → specific replacements; text-only if multimodal exists; oldest first). Prioritize retention of structural collapses/infrastructure impacts/rescue ops. Ban vague terms ("destroyed" → "steel beams sheared").  
3) **Validation**: Template checks + keyword uniqueness pre-commit.  
Contextual Tiering: Critical infrastructure > rescue operations > general destruction.  

**Enhancements:**  
- Added explicit tier hierarchy for eviction decisions.  
- Clarified substitution rules (e.g., "crowd" → "injured civilian cluster") and specificity thresholds.  
- Emphasized landmark/object identification for multimodal prioritization.  
- Specified fallback triggers (budget overflow, irrelevance flags).  
- Integrated precision metrics into scoring logic.  

**Token Efficiency:**  
Shortened verbose clauses while retaining core constraints. Example: Merged "retain critical infrastructure" and "drop outdated entries" under unified eviction criteria.  

**Outcome Alignment:**  
Matches evaluation log patterns where multimodal entries improved recall (e.g., earthquake debris specifics retained despite token limits).
