META HARNESS:
Implement dynamic token allocation prioritizing spatial relationships ("on hanger," "near front door"), object-action pairs ("espresso machine brewing coffee"), and temporal proximity (±3 minutes). Hybrid eviction combines LRU with content-based filtering weighted toward critical detail retention. Mandatory citation linkage via exact timestamps/event IDs. Strict <512 token enforcement with three-tier compression:  
1. Spatial layout merging (e.g., "TV on stand" → unified description)  
2. Object list consolidation (e.g., "white walls, brown furniture" → "neutral tones")  
3. Non-critical adjective pruning (e.g., "red counter" → "counter")  
Cross-stream validation requires ≥2 overlapping frame confirmations for location-based answers. Fallback logging tracks eviction causes (LRU, token overflow, coherence failure). Confidence threshold defaults to 0.6 for abstention decisions. Scoring evaluates spatial coherence (penalizes omitted relationships) and object-action precision (rewards specific pairings).

MEMORY STRATEGY:
Prioritization assigns weights: spatial specificity ×2, object-action pairs ×1.5. Recent events (>±3 min) receive double retrieval weight. Hybrid eviction uses LRU for low-priority content but preserves high-semantic-value fragments during budget exhaustion. Tiered compression reduces redundancy without losing unique details. Cross-stream validation resolves ambiguities between adjacent scenes. All citations align strictly with query segments.

EVALUATION CRITERIA:
Measure success via:  
1. Spatial accuracy (missing key relationships → penalty)  
2. Object-action fidelity (vague vs precise descriptions)  
3. Temporal relevance (prioritization of nearby events)  
4. Coherence preservation (summary completeness under compression)  
5. Hallucination reduction (confidence-threshold-driven abstentions)

IMPROVEMENT AREAS:  
Add explicit handling for sequential dependency tracking (e.g., "before/after" relationships) and enhance compression tier granularity for better detail discrimination. Consider adding metadata tagging for recurring spatial patterns (e.g., "kitchen island left side").
