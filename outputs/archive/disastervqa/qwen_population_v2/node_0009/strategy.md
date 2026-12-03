Enhance memory management through four key mechanisms:  
1. **Adaptive Temporal Decay**: Replace static decay with dynamic λ(t)=0.85+0.15×sigmoid((hour−12)/6) adjusted for daylight saving, preserving relevance during peak engagement hours.  
2. **Semantic Validation**: Enforce pre-storage checks requiring 0.75 BERTScore against recent QA data and temporal clusters, rejecting generic content like unqualified descriptors ("flooded area") unless enriched with spatial/time details (e.g., "Highway 12 at sunset").  
3. **Hierarchical Retention**: Deploy three-tier pruning – immediate discard of low-specificity entries without geotags/dates, confidence-weighted storage above P90 percentile, and eviction decisions combining predicted query relevance (from precomputed vectors) with confidence scores.  
4. **Metadata-Driven Prioritization**: Tag memories with ontology-derived keywords (location types, disaster categories) and use fuzzy decision trees to retain items matching future anticipated queries (similarity >0.7) even beyond token limits.  
Maintain statistical tracking of correlation rates between stored events and subsequent QA outcomes to refine retention thresholds iteratively.
