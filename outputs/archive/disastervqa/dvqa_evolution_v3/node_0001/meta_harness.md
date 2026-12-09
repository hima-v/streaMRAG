**Meta Harness:**  
"Optimize the memory strategy by prioritizing retention of critical disaster-specific details (e.g., materials burned, obstructed infrastructure, impacted zones) while pruning redundant contextual descriptions (e.g., aesthetic elements like 'muted color palettes' or non-critical environmental notes). Implement a scoring mechanism where each entry’s relevance to potential queries determines eviction priority. For example, entries containing actionable data (e.g., 'fallen power lines,' 'submerged vehicles') should persist longer than generic observations ('stormy weather'). Use token-efficient summaries instead of verbatim descriptions when feasible."

**Evaluation Log Adjustments:**  
Include explicit thresholds for token budgets per question (e.g., "max 50 tokens retained per query"). Add metrics tracking **token efficiency gains** post-strategy update. Compare outcomes before/after implementation to validate improvements.
