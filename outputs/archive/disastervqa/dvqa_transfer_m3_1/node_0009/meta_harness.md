Implement dynamic token allocation prioritizing spatial relationships ("on hanger," "near front door"), object-action pairs ("espresso machine brewing coffee"), and temporal proximity (±3 minutes). Hybrid eviction combines LRU with content-based filtering weighted toward critical detail retention. Mandatory citation linkage via exact timestamps/event IDs. Strict <512 token enforcement with three-tier compression:  
1. Spatial layout merging (e.g., "TV on stand" → unified description)  
2. Object list consolidation (e.g., "white walls, brown furniture" → "neutral tones")  
3. Non-critical adjective pruning (e.g., "red counter" → "counter")  
**Enhanced cross-stream validation**: Requires ≥2 overlapping frame confirmations *or* shared semantic context (e.g., recurring landmarks) for location-based answers. Add fallback logging for eviction causes (LRU, token overflow, coherence failure, and now: conflicting temporal dependencies). Maintain confidence threshold default at 0.6 for abstention decisions.  

Scoring evaluates spatial coherence (penalizes omitted relationships), object-action precision (rewards specific pairings), and temporal alignment (bonus for chronological order adherence).  

MEMORY STRATEGY:  
Same core logic, with added support for sequential dependency tracking (e.g., "before/after" relationships via event ID chains) and metadata tagging for recurring spatial patterns (e.g., "kitchen island left side"). Prioritization retains original weights: spatial specificity ×2, object-action pairs ×1.5, recentness ×2.  

EVALUATION CRITERIA:  
Same metrics plus temporal alignment scoring (+/- 0.1 per question based on time-order consistency).
