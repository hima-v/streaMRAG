Prioritize retaining semantically rich, temporally anchored memories within the 512-token limit using time-decay-weighted eviction. New entries replace lower-relevance historical data based on timestamp proximity to current context windows. For each incoming item:  
1. **Time Decay**: Older entries (>X% of session duration ago) receive reduced weight unless reinforced by semantic repetition.  
2. **Summarization**: Condense verbose/repetitive content (e.g., redundant spatial descriptors) while preserving critical metadata (object IDs, timestamps).  
3. **Budget Enforcement**: If adding an item exceeds limits, iteratively remove oldest/summary-redundant entries until compliant.  
4. **Citation Integrity**: Map condensed summaries to original source identifiers (e.g., `m13[src E13]` retains linkability despite compression).  
Example: A verbose "robot camera keyframe" description becomes "Keyframe capturing kitchen scene at 14:00" if repeated across multiple steps.
