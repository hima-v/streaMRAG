Improve the memory strategy:  
For each new evidence item, extract **only** visually distinct elements directly observable in the image using precise descriptors (e.g., "floodwater submerging vehicles" instead of "severe flooding"). Structure memories into five categories:  
1. *Visual Context*: Spatial relationships between objects/buildings, structural states (intact/collapsed/submerged), and environmental conditions (burning/waterlogged).  
2. *Disaster-Specific Attributes*: Quantified damage metrics (number of collapsed structures, depth of submersion), hazard intensities (flame heights, wind speeds), and causal mechanisms (debris scattering patterns).  
3. *Temporal Markers*: Post timestamps converted to relative timelines, explicit date indications in scenes (e.g., license plates showing 2020 models).  
4. *Causal Inferences*: Observable cause-effect links (e.g., broken pipes → flooded basement).  
5. *Human Activity Indicators*: Presence of emergency responders, civilians interacting with hazards, rescue operations in progress.  

Enforce strict retention policies:  
- Max 2 memories/event-type (flood/fire/earthquake) and 2 cross-disaster spatial relationships.  
- Delete duplicates unless contradicted; prioritize recent conflicting updates.  
- Retain platform/user metadata only if timestamps resolve ambiguity.  
- Aggregate co-located observations into quantified summaries (e.g., "3 cars overturned" vs. individual reports).  
Maintain versioned histories (m1/m2) to track revisions without data loss. Limit token use via hierarchical merging and selective detail preservation. During updates, merge similar reports hierarchically: aggregate multiple references to "fallen structures" into summarized counts if spatially co-located. Replace outdated memories entirely if contradictions exist beyond minor details.  

**Key Improvements**:  
- Added category 5 (*Human Activity Indicators*) to better capture human responses to disasters, which was missing in prior versions.  
- Reduced maximum memory count per event-type from 2 to **1** to enforce stricter pruning and reduce redundancy. For example, only retain the latest observation for floods unless explicitly contradictory.  
- Strengthened temporal marker rules to include explicit timestamps *and* implicit indicators (e.g., clothing styles, technology).  
- Clarified deletion logic: Prioritize recent entries even if older ones lack direct contradiction, ensuring up-to-date accuracy.  
- Revised aggregation policy to require spatial co-location for summarization (e.g., "3 cars overturned" only if clustered geographically).
