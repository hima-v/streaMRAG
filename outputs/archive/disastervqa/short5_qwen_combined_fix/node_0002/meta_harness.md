**Meta Harness:**
Enhance memory retention by systematically extracting and structuring three core components per photo:  
1. Disaster Type (exact classification labels, e.g., "Wildfire", "Earthquake")  
2. Critical Objects/Hazards (specific entities: "fallen trees", "power lines", "collapsed bridges", "emergency shelters")  
3. Environmental Conditions (states: "flooded", "burning", "partially blocked", "intact with smoke").  

Retain only atomic facts that directly map to query resolution. Format memories as triples: `DisasterType - Object/Hazard - Condition`. Example: `Wildfire - Fallen Trees - Burning`. Link summaries to sources (`[src E01]`) strictly.  

**Memory Strategy:**  
- Filter out non-actionable context (social media metadata, dates).  
- Overwrite outdated/misleading entries (e.g., replace vague "Building collapse" with specific "Collapsed commercial warehouse with bricks").  
- Enforce token limits aggressively: prioritize compactness (≤2 phrases per entry).  
- Maintain separate counters for factual precision vs. redundancy.  

**Evaluation Log Metrics:**  
Weight scores: Accuracy (40%) > Citation Validity (30%) > Token Efficiency (30%). Penalize citation failures harshly (-0.2 per error).  

**Critical Adjustments:**  
1. Add "Disaster Type" as mandatory first element in every memory triple.  
2. Replace subjective phrasing ("many people") with quantifiable descriptors ("two individuals").  
3. Introduce validation rule: Discard memories lacking at least one query-relevant attribute (type/object/condition).
