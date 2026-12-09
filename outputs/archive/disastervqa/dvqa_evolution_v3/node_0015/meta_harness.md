**Meta Harness v2:**

**Enhanced Memory Strategy:**
1. **Strict Keyword Filtering:** Use expanded regex patterns (`\b(flood|fire|collapse|collapse)\b`, `\b(casualty|death|injury|emergency)\b`, `\b(blocked|obstructed|damage|destroyed)\b`) to retain only disaster-relevant content before storage.
2. **Priority Decay Function:** Accelerate degradation with `score_t = score₀ × exp(−λ×Δt)` where λ=ln(0.7)/hour (~25% decay/hour), ensuring rapid prioritization shifts.
3. **Token-Optimized Summarization:** Condense memories into atomic bullet points with citations (e.g., `m7 [src F15]: 3 collapses, 2 injuries`), removing adjectives and redundant descriptors.
4. **Threshold Enforcement:** Retain entries ≥0.2 threshold *and* >5% token savings during eviction, preferring newer higher-scores within tiers.

**Validation & Metrics:**
- Add `"disaster_coverage"` metric tracking % of retained events mentioning ≥2 high-risk keywords.
- Track `"false_negative_rate"` for deleted-but-critical entries identified post-hoc.
- Ablation tests: Compare versions with/without keyword filtering and varying decay rates (λ values).
- Test Suite Expansion: Include adversarial temporal cases (e.g., querying 2hr-apart events with conflicting details).

**Implementation Notes:**
```python
# Pseudocode for decay logic
def update_score(entry, current_time):
    elapsed = current_time - entry.timestamp
    return entry.score * math.exp(-math.log(0.7) * elapsed)

# Priority queue comparator
def compare_entries(a, b):
    # Tier priority: high-score new > low-score old
    tier_a = min(int(a.score // 0.2), 5) if a.score >= 0.2 else 0
    tier_b = min(int(b.score // 0.2), 5) if b.score >= 0.2 else 0
    return (-tier_a, -a.score) < (-tier_b, -b.score)
```
