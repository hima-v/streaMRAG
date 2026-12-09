**Revised Meta Harness:**

Retain explicit spatial relationships via weighted prioritization: +1.5× retention score for prepositions/object-actions (+2× for combined spatial-temporal elements like "on counter during E17"), +3× for ≥3 distinct spatial descriptors ("left of TV *beneath* lamp *between bookshelves*"). Compression tiers now mandatory:  
Tier 1: Merge spatial duplicates across timestamps (e.g., identical fridge contents → single entry with duration metadata).  
Tier 2: Generalize repetitive object lists (*four mugs* → *"multiple drinkware"*) while preserving count context when critical.  
Tier 3: Remove incidental attributes unless tied to function/distinction (*red chair* → *"chair"* unless color differentiates objects).  

Enhanced citation requirements: Scene ID + **continuous timestamp span** (e.g., `kitchen/E19[24:00-26:00]` rather than discrete intervals). Temporal validity threshold reduced to <30% spatial coherence similarity required to abstain. Decay rate doubled to 40% per minute beyond ±5-minute tolerance.  

Token management: Content-based pruning must remove ≥50 tokens before triggering LRU evictions. Severity logging expanded: CRITICAL for lost spatial anchors/temporal markers, HIGH for compressed details, LOW for redundant mergers. Global token limit hard-capped at 512 with strict enforcement during write operations.  

Add contextual relevance scoring: Prioritize fragments with action-object-preposition chains (>2 elements) and those referenced within 2 queries.
