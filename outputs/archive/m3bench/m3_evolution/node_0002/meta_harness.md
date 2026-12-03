Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories).

**Enhancements:**  
1. Add **semantic weighting** to token allocation: assign higher weights to frames with complex spatial relations (>3 relations) or multi-object interactions (>2 entities). Example: a frame describing "coffee machine on counter near door" receives 3x weight vs. a generic "person walking."  
2. Implement **temporal decay**: reduce token retention for older entries beyond ±10 minutes of active queries unless re-referenced.  
3. Introduce **cross-frame deduplication**: merge identical spatial configurations (e.g., repeated fridge contents) to save tokens.  
4. Require **minimum citation depth**: answers must cite at least two overlapping frames for factual claims (e.g., object positions).  
5. Cap fallback usage: limit budget-evict triggers to <10% of total steps to avoid catastrophic forgetting.
