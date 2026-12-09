META HARNESS:
Improve the memory strategy:

Memory Strategy:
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

Additionally:  
- **Cross-Disaster Consistency**: When comparing events (e.g., flood + earthquake), explicitly note shared elements like "collapsed structures" but retain event-specific attributes (e.g., floodwater depth vs. seismic cracks).  
- **Token Efficiency**: Use abbreviated syntax (e.g., "3×" for repeated phrases, bullet points instead of prose) while preserving critical details.  
- **Conflict Resolution**: For overlapping disasters (e.g., wildfire causing floods), create hybrid categories (e.g., "smoke-obscured visibility") rather than forcing single-event labels.  

Retention Policies Updated:  
- Allow up to **3 memories per core category** during active processing phases to handle complex overlaps, reducing to 2 post-processing.  
- Permit secondary descriptors (e.g., "red-roofed house" under Visual Context) when resolving ambiguities between identical locations.  

Evaluation Log Adjustments:  
Track unresolved conflicts (e.g., discrepancies in disaster causality) separately for auditing. Include token efficiency metrics (tokens used vs. allocated) in final outputs.
