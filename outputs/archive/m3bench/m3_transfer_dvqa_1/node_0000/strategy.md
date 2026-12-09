Strictly prioritize multi-modal evidence (images/videos with identifiable landmarks/objects) and actionable summaries (numerical counts, categorical labels) using `mX [source]: [Key detail]` format. Enforce <512 tokens via:  
1) **Duplicate removal**: Semantic similarity checks (Jaccard index on keywords) to avoid redundancy.  
2) **Eviction logic**: Replace non-disaster-specific descriptors (e.g., "crowds" → "brick debris"), retain structural/critical infrastructure data, and drop older/contextually lower-priority entries.  
3) **Precision mandates**: Reject vague terms ("destroyed" → "roof caved in"); ensure citations align with stored memory.  
Pre-commit validation enforces template compliance and keyword uniqueness.
