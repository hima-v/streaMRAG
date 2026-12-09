**Revised META HARNESS:**  
Adjust scoring weights to emphasize semantic density via spatial relations: +2× retention priority for explicit prepositions ("on the hanger"), action-context pairs ("espresso machine on counter"), and temporal anchors ("during E17") vs. 1× baseline. Allocate **4× tokens** to fragments with ≥3 spatial descriptors (e.g., "left of the TV, beneath the lamp, adjacent to the wall"). Revise compression tiers:  
Tier 1: Merge *exact* spatial duplicates (e.g., identical fridge contents across timestamps).  
Tier 2: Generalize repetitive lists (≥3 items → "container set").  
Tier 3: Remove incidental details (e.g., "red cord" → "cord", "plastic bag" → "bag").  

Enforce temporal validity checks: abstain if <40% spatial coherence (using normalized Levenshtein distance ≤0.3 against ground-truth layouts). Apply **25% decay per minute** beyond ±5 minutes of query time. Citations must include scene ID, temporal range, AND spatial keywords (e.g., "m3r-kitchen/E19[24:00-26:00]/fridge").  

Retain global token cap at 512 but prioritize eviction of low-density fragments first. Log evictions with severity tags: CRITICAL (lost spatial anchors/actions), WARNING (generic reductions), INFO (temporal decay).  

**Rationale**: This revision sharpens focus on spatially rich contexts through aggressive weighting of relational cues, stricter compression of redundant data, and enhanced temporal grounding requirements. Higher token allocation for complex descriptions ensures critical details persist while maintaining computational efficiency. Severity-based logging enables targeted debugging of retrieval failures.
