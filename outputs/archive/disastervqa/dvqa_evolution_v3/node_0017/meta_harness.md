**Memory Strategy:**
Implement a triage system for memory retention using weighted criteria: Criticality Score (0–1) = urgency + specificity of detail × recency decay factor. Prioritize entries with:  
1. Actionable data (e.g., hazards, obstructions) → high score  
2. Quantitative specifics (counts, measurements) → moderate score  
3. Descriptive/contextual details (aesthetics, vague observations) → zero score  

**Dynamic Scoring Formula:**  
Score = (Criticality × 0.6) + (Specificity × 0.3) + (Recency Decay × 0.1)  
Where Recency Decay = e^(-λ×t), λ=0.05/hour, t=hours since observation.  

**Token Optimization Rules:**  
- Replace full sentences with structured templates:  
  `"[Source X]: {object} {state}"` → `[X]: {obj}:{stat}`  
- Aggregate similar events under single tokens:  
  `multiple fires→{fires:high}` instead of individual reports.  

**Eviction Protocol:**  
During overflow (>512 tokens):  
1. Evict lowest-scored entries first  
2. Retain ≥10% buffer capacity for urgent updates  
3. Delete conflicting/contradicted citations immediately  

**Validation Metrics:**  
Track:  
- Token Efficiency Ratio: (Tokens Saved)/(Total Tokens)  
- Evidence Recall Rate: % queries answered correctly with available evidence  
- False Negative Rate: % critical info missing despite presence in original data  
- **Added**: Abandonment Prevention Threshold - retain top N% of highest-scored entries during evictions even if below buffer limit when abandonment risk detected via sudden query failure spikes (≥3 consecutive abstentions).  

**Implementation Notes:**  
- Convert timestamps to hours-since-first-observation for consistent decay calculation.  
- Cache frequently referenced objects (e.g., "power lines", "vehicles") under shared IDs to reduce redundancy.
