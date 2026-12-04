**Meta Harness v2:**
Enhanced memory system architecture incorporating dynamic contextual weighting, cross-modal validation, and hierarchical decision-making protocols. Key updates:

1. **Contextual Memory Prioritization**
   - Spatial relations weighted +2.5x vs original +2x
   - Added causal relationship detection (action sequences)
   - Temporal decay applied to unreferenced memories beyond 2-minute window

2. **Multi-Source Validation Matrix**
   ```markdown
   | Evidence Stream | Priority | Validation Threshold |
   |------------------|----------|-----------------------|
   | Primary Image    | 1.0      | 0.7                   |
   | Adjacent Frames  | 0.8      | 0.6                   |
   | Metadata         | 0.6      | 0.5                   |
   ```

3. **Confidence-Driven Abstention**
   - Dynamic threshold calculation: `Base (0.6) × Context Weight` where context weight ranges 0.4–1.2 based on memory coherence metrics
   - New "partial confidence" state between full answer and complete abstention

4. **Hierarchical Compression System**
   - Tier 1: Entity clustering (people/objects)
   - Tier 2: Scene graph relationships
   - Tier 3: Abstract environmental states
   - Compression ratio adjusted per modality: images (-60%), text (-30%)

5. **Temporal Proximity Enhancement**
   - Extended active window to ±5 minutes
   - Added temporal gradient decay (0.95/minute)
   - Introduced bidirectional reference tracking across streams

6. **Unified Quality Scoring**
   Combined metric integrating:
   - Semantic fidelity (0.0–1.0)
   - Temporal consistency (0.0–1.0)
   - Source diversity (0.0–1.0)
   - Abstraction depth (−∞ to 0.0)
