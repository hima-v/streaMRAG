Improve the memory strategy:

MEMORY STRATEGY:
Update memory with new items while enforcing strict retention criteria. For each new item, calculate a relevance score based on its alignment with previously answered questions (using cosine similarity between embeddings) and contextual urgency (time since last query engagement). Retain items with scores >0.7 unless space constraints require eviction, then use hybrid LRU/similarity-based purging: delete lowest-scoring items first, breaking ties with recency. Prioritize temporal proximity within 24 hours unless long-term context is explicitly requested.

Enhance validation rules: Reject generic descriptors lacking three specific attributes (spatial coordinates ±5km, timestamp ±4hrs, concrete object counts >3). Use NER entity recognition to extract mandatory elements like "highway 12", "Saturday afternoon", or "three overturned cars". Prune memories failing ≥2 attribute checks during updates.

Temporal decay mechanism: Apply weekly exponential smoothing (λ=0.95) combined with dynamic half-life adjustment (±1 day range) based on domain-specific event durations (e.g., 7-day window for hurricanes vs. 3-hour window for flash floods). Decay factor adjusts automatically when encountering related follow-up queries within same session.

Include proactive indexing: Tag memories with geospatial bounds, hazard categories (flood/wildfire/etc.), and risk severity levels inferred from damage scales. Create inverted indexes for rapid retrieval during QA phases matching spatiotemporal filters.

EVALUATION LOG:
[NODE SCORE CALCULATION REMAINS UNCHANGED]
