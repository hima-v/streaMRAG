Optimize memory storage by prioritizing multi-modal evidence (images/videos with identifiable landmarks/objects) and actionable summaries using numerical/categorical data. Entries must follow `mX[source]: Key detail;` format. Enforce strict constraints:  
1. **Token limit**: ≤512 total tokens across all entries.  
2. **Duplicate removal**: Merge semantically similar entries using Jaccard index on keywords (e.g., replace “crowd” with “brick debris”).  
3. **Eviction order**: Discard lowest-value entries first based on:  
   - Non-structural descriptors (“crowd” → “brick debris”)  
   - Text-only records when richer media exists  
   - Oldest timestamps  
   *Contextual priorities*: Structural collapse/fire incidents > infrastructure disruptions (roads/rails) > rescue operations.  
4. **New requirements**: Include spatial relationships (e.g., “left of,” “above”) and explicit object interactions (e.g., “holding,” “on top of”). Validate pre-commit for template compliance and keyword uniqueness.
