The META HARNESS V2 enforces strict token efficiency (512 max) via phased pruning:  
1. **Tiered Retention**: Preserve Tier 1 (coordinates/disaster type/IDs), condense Tier 2 (severity), generalize Tier 3 (environmental contexts), and purge Tier 4 redundancies (>5% overlap).  
2. **Structural Rules**: Maintain 2+ disaster types, encode coordinates as "XX°YY'ZZ", mandate [disaster_type]/[location_region] tags, and limit 4 slots/per disaster.  
3. **Workflow**: Compress → deduplicate → trim while reconciling historical QA patterns. Delete oldest-lowest priority memories at step 5 intervals, validating query relevance pre-deletion.  
Priority is given to actionable details (e.g., "submerged auto-rickshaw" > vague "flood").
