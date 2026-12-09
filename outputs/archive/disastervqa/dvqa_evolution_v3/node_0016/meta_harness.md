**Revised META HARNESS:**

Implement strict memory management prioritizing disaster-specific metadata and factual relationships. For each entry, retain three layers:  
1. **Core Context**: Disaster type, geographic coordinates (if available), severity indicators ("massive," "catastrophic"), and timestamps.  
2. **Key Objects**: Specific entities (buildings, vehicles, landmarks) with attributes (e.g., "collapsed hospital," "submerged train").  
3. **Structural Relationships**: Spatial connections between objects (e.g., "tree falls adjacent to railway crossing").  

Use compressed representations:  
- Replace verbose descriptions with shorthand (e.g., "flooded avenue" vs. full address).  
- Aggregate recurring elements: "3+ fires reported at commercial zones."  
Discard duplicates >5% lexical overlap and non-diagnostic sensory details (e.g., weather remarks absent spatial links).  

Token Budget Protocol:  
1. Compress current memory via keyword substitution before pruning.  
2. Delete oldest entries first if above 512 tokens, favoring recent/high-severity events.  
3. Reserve slots for novel disaster types to maintain ≥3 concurrent threats.  

Validation Checks:  
- Cross-reference all retrieved facts against original image metadata (not user-inputted answers).  
- Flag contradictions (e.g., "flood" vs. "drought" in same region).  

**Pre-Deletion Verification:** Require binary justification for each removed item:  
1. Does deletion violate ≥3-disaster diversity requirement?  
2. Will loss disrupt causal chains (e.g., missing "downed power pole" → obstructed evacuation routes)?  
Only evict if both criteria permit.  

**Dynamic Relevance Scoring:** At 5-step intervals, demote memories lacking:  
- Direct spatial anchors (coordinates < 5km radius)  
- Temporal proximity (<72 hours post-event)  
- Multiple corroborating sources (images/descriptions)
