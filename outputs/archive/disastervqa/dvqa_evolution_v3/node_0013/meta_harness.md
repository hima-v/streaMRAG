**Improved Memory Strategy:**
1. **Eviction Priority:** First remove redundant/irrelevant content (abstract descriptions, non-critical details) before evicting potentially useful data. Prioritize retention of high-frequency topics (infrastructure, casualties, hazards).
2. **Metadata-Driven Retention:** Use timestamps to prefer newer evidence; tag entries by topic for quick filtering.
3. **Conflict Resolution:** If new evidence contradicts older claims, update the summary but retain timestamps to preserve provenance.
4. **Capacity Optimization:** Enforce strict ≤4-line summaries to reduce token usage while preserving core details (location, hazard types, human impact).
5. **Deletion Tracking:** Log eviction reasons (redundancy/budget) to refine future strategies via feedback loops.

**Meta Harness Adjustments:**
- Add explicit priority rules for eviction order (redundant > less frequent > outdated).
- Emphasize tracking deletion reasons to enable adaptive learning.
- Strengthen conflict resolution logic to prevent overwriting without audit trails.
- Refine "concise summaries" requirement to explicitly protect structured fields (date/time, location).

**Revised Meta Harness Text:**
```
META HARNESS:
Enhance memory management for disaster response scenarios. Implement tiered eviction where redundant/low-value content (e.g., aesthetic descriptions) is removed first. Retain event-specific metadata (timestamps, geographic coordinates, hazard categories) to assess temporal relevance and contextual importance. For conflicting updates, preserve historical records with version markers rather than full replacement. Enforce rigid summarization limits (<4 lines per entry) to optimize storage efficiency. Track all deletions to identify systemic weaknesses in recall priorities. Update policies iteratively using performance metrics from failed retrieval attempts.
```
