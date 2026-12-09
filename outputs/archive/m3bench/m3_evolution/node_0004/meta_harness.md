**Memory Strategy Overhaul:**

1. **Dynamic Token Allocation System**
   - Weighted scoring function: `Score = α × SpatialRelations + β × ObjectInteractions + γ × TemporalProximity`
     - α/β ∈ [0.4, 0.6], γ ∈ [0.2, 0.4]
     - SpatialRelations count: Distinct prepositional phrases ("on", "under")
     - ObjectInteractions: Binary flag for object-object interactions
     - TemporalProximity: Sigmoid-weighted decay over time windows (±5min)

2. **Hybrid Eviction Protocol**
   - Priority tiers:
     Tier 1: Frames with ≥3 spatial relations OR ≥2 interactions (keep until budget allows)
     Tier 2: High-temporal-proximity frames (<±5min window)
     Tier 3: Standard LRU replacement
   - Compression rules:
     - Merge duplicate spatial layouts (max 3 consecutive similar frames → single entry)
     - Coalesce repeated object descriptions (e.g., "coffee machine" mentioned twice → once)

3. **Enhanced Citation Framework**
   - Mandatory format: `[FrameID@timestamp]` for all factual assertions
   - Validation checks:
     - Cross-reference timestamps with video timeline
     - Verify object existence in cited frames
     - Reject ambiguous references (>2 possible matches)

4. **Token Budget Guardrails**
   - Pre-update validation: `(CurrentTokens + NewEntryTokens ≤ 512)`
   - Fallback mechanism:
     - If exceeded: Evict oldest Tier 3 frame → Repeat until compliant
     - Max fallback attempts: 3 iterations

5. **Temporal Context Buffer**
   - Reserve 10% of tokens (~50 tokens) exclusively for transitional scenes
   - Prioritize intermediate-state preservation during scene changes
