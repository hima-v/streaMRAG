Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];`. With strict token caps (<512 total). Update logic:  
1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords).  
2) Evict lowest-value entries first, defined as:  
a) Non-disaster-specific descriptors (e.g., “crowds” → replace with “brick debris”),  
b) Text-only records when richer media exists,  
c) Older timestamps.  
Contextual priority tiers during eviction:  
1) Structural integrity changes (collapses/fires),  
2) Infrastructure impacts (railways, roads),  
3) Rescue operations.  
Prohibit vague terms (“destroyed” → “roof caved in”). Pre-commit validation ensures template compliance and keyword uniqueness.  

**New Additions:**  
- Explicitly require *multi-modal verification*: Entries must include at least one visual cue (landmark, timestamped object placement) to reduce hallucination risks.  
- Strengthen contextual priority tiers: Include "Critical resource locations" (water sources, emergency exits) as Tier 1 alongside structural changes.  
- Token efficiency mandate: Penalize entries exceeding 15% of remaining budget during pre-commit validation.  

Memory Strategy remains unchanged but now requires:  
- Visual grounding for all retained facts (e.g., "red fire extinguisher near staircase" instead of "fire equipment").  
- Cross-stream consistency checks: Flag entries conflicting across different spatial contexts (e.g., contradictory furniture arrangements in adjacent rooms).
