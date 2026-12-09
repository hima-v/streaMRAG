Prioritize multi-modal verified details (landmarks, objects) in `mX[source]: [specific detail]` format. Strictly cap memory at 512 tokens via:  
1) Duplicate elimination using semantic similarity (keywords/Jaccard index).  
2) Eviction order: text-only > generic descriptors (e.g., "crowds") > oldest entries. Contextual tiers during eviction: critical infrastructure (Tier 1: structural damage/resource sites like water sources/exits) > rescue ops > others.  
Reject vague terms (e.g., "destroyed" → "ceiling collapsed"). Mandate visual grounding (e.g., "blue binder on desk" vs. "document"). Pre-commit validation blocks entries exceeding 15% of remaining token budget or lacking unique identifiers.
