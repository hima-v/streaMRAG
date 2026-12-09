"Optimize memory strategy via hierarchical triage:  
1. Categorize memories into Tier 1 (actionable critical info: disasters/hazards, **weight 3x**), Tier 2 (moderate relevance: infrastructure impact zones, **weight 1x**), and Tier 3 (low priority: context/aesthetics, **weight 0.2x**).  
2. Reduce redundancy by replacing verbose descriptions with atomic tags (e.g., *hazard_type: earthquake*, *affected_area: commercial*). Achieve ~60% token savings via schema enforcement.  
3. Implement dynamic eviction: Tier 3 entries auto-purge if unused for 3 consecutive queries; Tier 1 remains permanent unless explicitly deprecated. During cache overflow (>512 tokens), delete oldest Tier 3 first, then Tier 2 before retaining newer entries.  
4. Add contradiction resolution: Flag conflicts (e.g., simultaneous intact/damaged infrastructure states) and resolve via timestamp-weighted voting (newer data overrides unless Tier 1 conflict requires human review).  
5. Preserve temporal metadata: Embed timestamps in metadata fields (*@timestamp*) to enable time-based validation checks."
