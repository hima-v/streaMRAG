# Node 23 (child of node 20)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 20's strategy, meta harness and evaluation log (`node_0020/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised harness addresses key weaknesses identified in the original strategy. First, adding a fifth category (*Human Activity Indicators*) ensures critical behavioral context isn't overlooked—previous failures stemmed partly from missing responder/rescue activity recognition. Second, expanding cross-disaster handling rules prevents conflation of distinct events (e.g., distinguishing flood-driven debris from earthquake rubble). Third, stricter token controls (abbreviations, bulk deletions) mitigate past issues where memory bloated despite budget limits. Finally, conflict resolution protocols clarify ambiguous scenarios (e.g., fires causing secondary floods) that previously led to invalid citations. These changes align with observed errors in the evaluation log, particularly improving consistency across disaster types while maintaining auditability through enhanced categorization.
- Strategy rationale: This strategy enforces granular, observable data extraction while balancing retention limits. Structuring memories into specialized categories ensures clarity for downstream question-answering. Strict aggregation reduces redundancy, while conflict resolution protocols preserve accuracy. Versioning allows revision tracking without data loss. Token constraints are addressed via hierarchical merging and syntactic abbreviations. Cross-disaster comparisons highlight shared/generalized features versus unique attributes, improving contextual understanding.
- Change: Revised to include revised retention policies allowing up to 3 memories per category during active processing (reducing to 2 post-processing). Added explicit handling of hybrid categories for overlapping disasters (e.g., "smoke-obscured visibility"). Emphasized conflict tracking for auditing and expanded evaluation log requirements to include token efficiency metrics. Clarified deletion rules for ambiguous user/platform metadata. Enhanced cross-disaster consistency guidelines to avoid mislabeling while retaining specificity.

## Memory strategy (`3fb67410df91`)

```
For each evidence item, extract precise visual elements (e.g., "submerged vehicles," "collapsed walls") into five structured categories: Visual Context (spatial relations/states), Disaster-Specific Attributes (quantified metrics), Temporal Markers (timestamps/dates), Causal Inferences (cause-effect links), and Human Activity Indicators. Enforce max 2 memories/event-type (flood/fire/earthquake) and 2 cross-disaster spatial relationships. Prioritize recent updates, delete duplicates unless contradicted, and aggregate co-located observations (e.g., "3× destroyed buildings"). Maintain versioned histories (m1/m2) for tracking changes. Use abbreviated syntax (e.g., "3×") and bullet points to limit tokens. Merge similar reports hierarchically, retaining event-specific attributes when comparing disasters. Track unresolved conflicts separately for auditing. Token efficiency metrics must be included in outputs.
```

## Meta harness (`9b8b02f76daa`)

```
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
```

## Score

**Node score (mean over streams): 0.12** · correct 3/25 · evidence retained 0.48 · abstained 0.52 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.4 | 4 lines, 168 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.0 | 0/5 | 0.2 | 2 lines, 97 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.0 | 0/5 | 0.6 | 4 lines, 233 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 1.0 | 8 lines, 378 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.2 | 5 lines, 264 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with submerged vehicles and damaged buildings.
m8 [src E08] A social media photo shows a flooded area with submerged vehicles and damaged buildings.
m9 [src E09] A social media photo shows a flooded area with submerged vehicles and damaged buildings.
m10 [src E10] A social media photo shows a flooded area with submerged vehicles and damaged buildings.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `invalid_citation` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | C (Highway) | `wrong_answer_evidence_missing` | no |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] Flooded vehicles in a forested area with muddy water. Several RVs are submerged, and one appears to be collapsed.
m10 [src E10] A social media photo shows a flooded street with muddy water and submerged vehicles.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
m8 [src E08] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
m9 [src E09] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
m10 [src E10] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `correct` | yes |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] Two people are seen walking through a burning landscape with multiple small fires and charred tree stumps.
m4 [src E04] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m5 [src E05] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m6 [src E06] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m7 [src E07] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m8 [src E08] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m9 [src E09] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
m10 [src E10] A social media photo (Twitter), posted 2017-10-20 11:11 UTC.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A large building fire is under control at night with multiple fire trucks and emergency responders on the scene.
m7 [src E07] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
m8 [src E08] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
m9 [src E09] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
m10 [src E10] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.12 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.0, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.4 of the questions; final memory 4 lines / 168 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, correct=1, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* abstained_evidence_missing | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 5, deleted at step 6
  memory about E05: (none)
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* abstained_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a flooded area with submerged vehicles and damaged buildings.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/41; 2:2/83; 3:2/83; 4:2/83; 5:2/83; 6:2/83; 7:2/83; 8:2/83; 9:3/125; 10:4/168
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with submerged vehicles and damaged buildings.
  m8 [src E08] A social media photo shows a flooded area with submerged vehicles and damaged buildings.
  m9 [src E09] A social media photo shows a flooded area with submerged vehicles and damaged buildings.
  m10 [src E10] A social media photo shows a flooded area with submerged vehicles and damaged buildings.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.2 of the questions; final memory 2 lines / 97 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=2, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence stored at step 4, deleted at step 6
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_missing | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: C (Highway) | evidence stored at step 8, deleted at step 10
  memory about E08: (none)
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a flooded street with muddy water and submerged vehicles.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/53; 2:2/99; 3:2/99; 4:2/99; 5:3/140; 6:2/96; 7:2/96; 8:3/139; 9:4/182; 10:2/97
FINAL MEMORY:
  m1 [src E01] Flooded vehicles in a forested area with muddy water. Several RVs are submerged, and one appears to be collapsed.
  m10 [src E10] A social media photo shows a flooded street with muddy water and submerged vehicles.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 0.6 of the questions; final memory 4 lines / 233 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 7
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* abstained_evidence_missing | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/60; 2:2/83; 3:2/86; 4:3/144; 5:4/232; 6:5/290; 7:2/116; 8:2/116; 9:3/174; 10:4/233
FINAL MEMORY:
  m1 [src E01] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  m8 [src E08] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  m9 [src E09] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.
  m10 [src E10] A social media photo shows a black car stuck in a large crack in the road, with several people gathered around it. A police officer is directing traffic.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 1.0 of the questions; final memory 8 lines / 378 tokens; budget fallbacks 0).
OUTCOMES: correct=2, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence in memory (stored at step 1)
* unnecessary_abstention | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media photo (Twitter), posted 2017-10-20 11:11 UTC.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/47; 2:2/93; 3:2/93; 4:2/93; 5:3/139; 6:4/185; 7:5/231; 8:6/277; 9:7/323; 10:8/378
FINAL MEMORY:
  m1 [src E01] Two people are seen walking through a burning landscape with multiple small fires and charred tree stumps.
  m4 [src E04] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m5 [src E05] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m6 [src E06] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m7 [src E07] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m8 [src E08] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m9 [src E09] A social media photo shows a burning landscape with multiple small fires and charred tree stumps.
  m10 [src E10] A social media photo (Twitter), posted 2017-10-20 11:11 UTC.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 0.2 of the questions; final memory 5 lines / 264 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=3, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large building fire is under control at night with multiple fire trucks and emergency responders on the scene.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* abstained_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence stored at step 5, deleted at step 6
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/47; 2:2/90; 3:2/101; 4:2/101; 5:2/101; 6:2/101; 7:2/101; 8:3/155; 9:4/209; 10:5/264
FINAL MEMORY:
  m1 [src E01] A large building fire is under control at night with multiple fire trucks and emergency responders on the scene.
  m7 [src E07] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
  m8 [src E08] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
  m9 [src E09] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
  m10 [src E10] A social media photo shows a large building fire with black smoke rising into the sky. The area is filled with debris and rubble.
```
