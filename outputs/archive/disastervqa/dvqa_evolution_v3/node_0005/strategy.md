Implement a hierarchical triage system prioritizing Tier 1 (critical hazards/obstructions, weight 3x), Tier 2 (infrastructure impacts, weight 1x), and Tier 3 (aesthetics/context, weight 0.2x). Use structured templates (e.g., "hazard_type: X", "impact_zone: Y") to minimize token usage (~60% reduction vs. verbatim text). For example:  
- Tier 1: `{"type": "hazard", "value": "flood", "location": "street"}`  
- Tier 2: `{"type": "road_condition", "value": "partially_blocked"}`  
- Tier 3: `{"type": "scenic_feature", "value": "lake_with_hills"}`.  

Automate expiration: Tier 3 entries evict after 3 unreferenced queries; Tier 1 persists until manual obsolescence flags. During overflow (>512 tokens), aggressively purge oldest Tier 3 → Tier 2 entries first. Enforce consistency checks to resolve conflicts (e.g., prioritize corroborated hazard types across sources). Append metadata tags (`source_timestamp`, `relevance_score`) to claims for auditability. Strictly cap memory at 512 tokens via preemptive pruning.
