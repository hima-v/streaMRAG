**Enhanced META HARNESS:**

**Memory Management Rules:**
1. **Priority-Based Consolidation:** Group semantically related events (e.g., floods) but retain distinct visual elements (e.g., "submerged vehicles" vs. "building damage"). Allow merging identical disasters only if their descriptive details overlap >70%.
2. **Hierarchical Token Allocation:** Reserve 80% of budget for explicit factual triples (`[event X] + [visual attribute Y]`); cap descriptive prose at 20%. Prioritize spatial relationships ("next to", "above") and quantifiable metrics ("3 vehicles").
3. **Contextual Embeddings:** Tag memories with metadata: `[disaster_type: flood|quake]`, `[severity: low|high]`, `[location: urban|rural]`. Enable keyword-based retrieval via tags rather than free-form search.
4. **Adaptive Pruning:** When exceeding token limits:
   - First remove fully described duplicates
   - Then evict lowest-ID entries
   - Preserve memories referenced ≥3 times across QA cycles
5. **Cross-Event Inference:** Log implied correlations (e.g., "fire → damaged vehicles" + "flood → submerged objects") in compressed format for indirect reasoning.

**Example Memory Entry Format:**
```
EVT[m3]: {catastrophe=flood; severity=severe; location=rural; visuals=[vehicle_submerged@depth=waist_high; building_intact=true]}
```

**QA-Specific Constraints:**
- Maintain separate "short-term" cache (last 3 events) for rapid inference
- Flag semantic contradictions between new inputs and existing memories
- Normalize timestamps to avoid date-related memory bloat
