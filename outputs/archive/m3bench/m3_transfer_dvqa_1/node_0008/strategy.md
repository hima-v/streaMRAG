Prioritize multi-modal evidence (images/videos with identifiable objects/landmarks) and structured numerical/categorical details via strict formatting:  
`mX[source]: Key detail;`  
Use Jaccard index on keywords to detect/suppress duplicates. Encode spatial relationships ("left of," "above") and object interactions ("holding," "on top of"). Temporal grounding requires timestamp ranges. During eviction:  
1. Replace non-descriptive terms (e.g., "crowds" → "brick debris");  
2. Discard text-only records if richer media exists;  
3. Remove oldest entries last. Prioritize retention of:  
 a) Structural integrity changes (collapses/fires)  
 b) Infrastructure impacts (railways/roads)  
 c) Rescue operations. Aggressively prune to maintain ≤512 tokens via invalidation of outdated/low-value data.
