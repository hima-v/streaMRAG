Improve the memory strategy.

MEMORY STRATEGY:
Update the memory with the new item, prioritizing retention of details critical for answering potential future questions. When evicting due to token limits, use LRU (Least Recently Used) with semantic similarity scoring to retain information likely relevant to upcoming queries. Track metadata like question types encountered to bias retention toward high-value content.

Add a validation step before storage: discard vague/generic descriptions unless directly tied to observable features (e.g., "fallen tree" without location specificity gets pruned if no spatial context exists).

Include temporal decay for older entries when new data arrives, weighted by relevance confidence scores derived from past question alignment.

EVALUATION LOG:
[Same evaluation log format remains unchanged]
