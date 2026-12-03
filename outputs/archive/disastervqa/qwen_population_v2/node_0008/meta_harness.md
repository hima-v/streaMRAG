**Enhanced Meta Harness:**
"Optimize memory efficiency by prioritizing multi-modal, high-evidence content (e.g., images/videos with identifiable landmarks/infrastructure) and retaining only quantifiable actions/events (e.g., 'emergency vehicles evacuating', 'power grid failure'). Enforce **strict token caps** (<512) using hierarchical templates:  
`mX [source]: [Key metric], [Unique identifier]. Example: m3 [E04]: Structural collapse detected, bricks confirmed.`  

For updates:  
1. **Compare new content** against existing entries via semantic similarity checks (avoid duplicates).  
2. **Evict least relevant data first**:  
   - Prefer retaining disaster-specific details (e.g., fire spread rates, collapsed structures) over generic descriptors ('smoke', 'crowds').  
   - Discard text-only summaries when higher-value media exists.  
3. **Token conservation**: Replace repetitive phrases with abbreviated codes (e.g., 'floodwater inundation' → 'INFLOOD') unless specificity is required."  

**New Constraints Added:**  
- Semantic deduplication using TF-IDF/scoring metrics.  
- Token-efficient abbreviations for frequent terms (e.g., 'vehicles→VHCL').  
- Hierarchical categorization (primary: hazard type; secondary: location impact).  

**Testing Focus Areas:**  
1. Reduction in invalid citations during QA (target <1 per 5 trials).  
2. Increased recall of quantitative disaster metrics (>75% accuracy).  
3. Memory footprint stability across iterative updates."
