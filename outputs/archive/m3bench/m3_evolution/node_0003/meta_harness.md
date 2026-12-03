Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction *and* content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories).

Implement a weighted scoring system that evaluates each memory entry using three metrics:  
1) **Semantic Density Score**: Number of distinct entities/actions/spatial relations divided by description length (higher score for compact, richly descriptive frames).  
2) **Temporal Proximity Weight**: Multiplier based on time since last access (decays exponentially every 1 hour).  
3) **Query Relevance Match**: Cosine similarity between embedded descriptions and incoming question embeddings (precomputed offline).  

During eviction:  
- First attempt content-based pruning: Remove entries with lowest combined score (>threshold: 0.3) until <50% buffer remains.  
- Then apply LRU eviction to remaining entries if still over capacity.  

For storage: Compress spatially repetitive descriptions using layout templates (e.g., "Table with X on left/Y on right/Z center" → "Layout template T3: [X,Y,Z]"). Maintain original full-text citations separately.  

Add validation checks: If a question cites N≥3 entries but <60% have sufficient detail, trigger conservative answering mode (avoid guesses). Require at least 2 supporting citations for factual claims about object states.  

Revised evaluation protocol: Test against 20+ diverse queries spanning different rooms and complexity levels. Measure precision@k (correct answers in top k retrieved memories) alongside existing metrics.
