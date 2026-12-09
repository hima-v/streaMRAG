Optimize memory storage by prioritizing multi-modal evidence with identifiable landmarks/objects and actionable numerical/categorical details. Entries must follow `mX [source]: [Key detail]` format, capped at **strictly <512** total tokens. 

Update rules:  
1. **Duplicate removal**: Use semantic similarity (Jaccard index on keywords) to retain unique entries.  
2. **Eviction hierarchy**: Replace lowest-value entries first, ordered by:  
   a) Generic descriptors (replace "crowds" with "brick debris")  
   b) Text-only records if richer media exists  
   c) Oldest timestamps.  
3. **Contextual priority**: Retain structural collapses > infrastructure impacts > rescue ops during conflicts.  
4. **Validation**: Reject vague terms ("destroyed"), ensure citations match sources, and enforce keyword uniqueness.  

Memory Strategy: Focuses on landmark-rich visuals, numerical data, and structured summaries. Avoids redundant or low-context entries via automated pruning.
