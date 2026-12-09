**Revised META HARNESS:**

Enhance semantic density prioritization through weighted scoring: +2x points for explicit spatial triads ("between chair and bookshelf") vs. base weight (default), +1x for singular actions/objects without spatial context. Tiered compression now includes synonym normalization ("bottle → drinking vessel") alongside original rules. Temporal validity requires ≥40% overlap *or* ≥3 corroborating fragments across streams (reducing false abstentions). Decay adjusted to 15% penalty/minute beyond ±3 minutes (±5 originally allowed wider windows but caused over-retention). Citations must include scene ID, temporal bounds, and confidence score ([E19:0.8]). Token management adds parallel eviction tracking - monitor usage per scene group (e.g., all bedroom memories) separately from global pool. Logging upgraded to differentiate critical failures (lost unique objects) from warnings (generic terms like "furniture").

**Key Changes Summary:**
1. Spatial weighting tiers clarified (+2x triads, +1x simple mentions)
2. Compression expanded to synonym grouping
3. Temporal validity softened to allow cross-stream corroboration
4. Decay rate reduced to accelerate forgetting
5. Citation format enriched with metadata
6. Added granular logging categories
