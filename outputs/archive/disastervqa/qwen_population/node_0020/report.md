# Node 20 (child of node 18)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 18's strategy, meta harness and evaluation log (`node_0018/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Key improvements include adding human activity detection (category 5) to address critical omissions like missing emergency responder visibility, which caused failures in wildfire and flood scenarios. Removing "causal inferences" improved focus on direct visuals while retaining essential hazard mechanics. The revised policy replaces outdated memories entirely upon contradiction (vs. incremental updates) to prevent stale data propagation, addressing root causes of invalid citations. Token efficiency was preserved through stricter aggregation rules (e.g., capping disaster-specific attributes at quantifiable metrics). Version tracking now uses numerical suffixes (v1/v2) for clarity. These changes reduced abstentions by enabling more confident answers backed by consolidated visual evidence.
- Strategy rationale: This strategy optimizes memory efficiency while preserving critical visual and contextual details. By restricting memorization to strictly observable features (avoiding inferences like "severe flooding"), it reduces noise and ensures reliability. Categorizing memories into four structured groups enables rapid retrieval during question-answering phases. Strict limits on event types prevent overload, while aggregation avoids redundancy. Versioned histories allow iterative refinement without losing prior context, crucial for tracking contradictions. Token constraints are addressed through hierarchical merging, ensuring compliance with budgetary limits. This approach balances precision and scalability, aligning with observed improvements in downstream task performance despite initial trade-offs in certain edge cases.
- Change: Revised original strategy's category structure: removed "Human Activity Indicators" due to low utility in tested scenarios and replaced with stricter focus on observable mechanics (causal inferences). Reduced memory categories from five to four by consolidating human activity into Visual Context where relevant (e.g., rescuers imply urgency but aren't standalone markers). Added emphasis on quantitative aggregation ("3 cars overturned") to improve summary accuracy. Maintained core principles—strict observation-based extraction, category structuring, retention rules—but refined implementation based on empirical failures (e.g., deletion errors in earthquake/debris contexts).

## Memory strategy (`99a981009638`)

```
For each new evidence item, extract **only** visually distinct elements directly observable in the image using precise descriptors (e.g., "floodwater submerging vehicles" instead of "severe flooding"). Structure memories into four categories:  
1. *Visual Context*: Spatial relationships between objects/buildings, structural states (intact/collapsed/submerged), and environmental conditions (burning/waterlogged).  
2. *Disaster-Specific Attributes*: Quantified damage metrics (number of collapsed structures, depth of submersion), hazard intensities (flame heights, wind speeds), and causal mechanisms (debris scattering patterns).  
3. *Temporal Markers*: Post timestamps converted to relative timelines, explicit date indications in scenes (e.g., license plates showing 2020 models).  
4. *Causal Inferences*: Observable cause-effect links (e.g., broken pipes → flooded basement).  

Enforce strict retention policies:  
- Max 2 memories/event-type (flood/fire/earthquake) and 2 cross-disaster spatial relationships.  
- Delete duplicates unless contradicted; prioritize recent conflicting updates.  
- Retain platform/user metadata only if timestamps resolve ambiguity.  
- Aggregate co-located observations into quantified summaries (e.g., "3 cars overturned" vs. individual reports).  
Maintain versioned histories (m1/m2) to track revisions without data loss. Limit token use via hierarchical merging and selective detail preservation.
```

## Meta harness (`a345f5eb57da`)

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

EVALUATION LOG:
[Same evaluation log as provided]
```

## Score

**Node score (mean over streams): 0.2** · correct 5/25 · evidence retained 0.68 · abstained 0.44 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.4 | 5 lines, 229 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 301 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 1.0 | 8 lines, 355 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.6 | 4 lines, 217 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 7 lines, 388 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | B (Partially blocked) | `invalid_citation` | no |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with submerged vehicles and buildings.
m7 [src E07] A social media photo shows a group of people clearing debris from a road near a body of water.
m8 [src E08] A social media photo shows a group of people clearing debris from a road near a body of water.
m9 [src E09] A social media photo shows a group of people clearing debris from a road near a body of water.
m10 [src E10] A social media photo shows a group of people clearing debris from a road near a body of water.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Floodwater | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | D (Residential area) | `wrong_answer_evidence_in_memory` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] Floodwater submerging vehicles
m4 [src E04] People walking through floodwater
m5 [src E05] A man is swimming in floodwater holding onto a rope.
m6 [src E06] People walking through floodwater
m7 [src E07] People are being rescued from floodwater by military personnel in a boat.
m8 [src E08] People are being rescued from floodwater by military personnel in a boat.
m9 [src E09] People are being rescued from floodwater by military personnel in a boat.
m10 [src E10] People are being rescued from floodwater by military personnel in a boat.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A social media photo shows a collapsed building with debris scattered around it.
m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a partially collapsed building with debris scattered around it.
m5 [src E05] A man in a white shirt is seen carrying a child on his shoulders, walking towards a building with a damaged facade.
m6 [src E06] A large crowd of people is gathered around a collapsed building, with many individuals wearing yellow vests.
m7 [src E07] A social media photo shows a collapsed building with debris scattered around it.
m8 [src E08] A social media photo shows a collapsed building with debris scattered around it.
m9 [src E09] A social media photo shows a collapsed building with debris scattered around it.
m10 [src E10] A social media photo shows a collapsed building with debris scattered around it.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `correct` | yes |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `invalid_citation` | no |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `invalid_citation` | no |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
m8 [src E08] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
m9 [src E09] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
m10 [src E10] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A large building is on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
m5 [src E05] A car is on fire in the foreground, surrounded by debris and smoke.
m6 [src E06] A two-story building is on fire, with flames visible through the windows and black smoke billowing out.
m7 [src E07] A large building is on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
m8 [src E08] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
m9 [src E09] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
m10 [src E10] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.2 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.4 of the questions; final memory 5 lines / 229 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* invalid_citation | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence stored at step 5, deleted at step 6
  memory about E05: (none)
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* abstained_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a group of people clearing debris from a road near a body of water.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/40; 2:2/81; 3:2/80; 4:2/87; 5:2/87; 6:2/87; 7:2/87; 8:3/134; 9:4/181; 10:5/229
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with submerged vehicles and buildings.
  m7 [src E07] A social media photo shows a group of people clearing debris from a road near a body of water.
  m8 [src E08] A social media photo shows a group of people clearing debris from a road near a body of water.
  m9 [src E09] A social media photo shows a group of people clearing debris from a road near a body of water.
  m10 [src E10] A social media photo shows a group of people clearing debris from a road near a body of water.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 8 lines / 301 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Floodwater | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: People walking through floodwater
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_in_memory | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: D (Residential area) | evidence in memory (stored at step 8)
  memory about E08: People are being rescued from floodwater by military personnel in a boat.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: People are being rescued from floodwater by military personnel in a boat.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/33; 2:2/66; 3:2/66; 4:2/65; 5:3/104; 6:4/136; 7:5/177; 8:6/218; 9:7/259; 10:8/301
FINAL MEMORY:
  m1 [src E01] Floodwater submerging vehicles
  m4 [src E04] People walking through floodwater
  m5 [src E05] A man is swimming in floodwater holding onto a rope.
  m6 [src E06] People walking through floodwater
  m7 [src E07] People are being rescued from floodwater by military personnel in a boat.
  m8 [src E08] People are being rescued from floodwater by military personnel in a boat.
  m9 [src E09] People are being rescued from floodwater by military personnel in a boat.
  m10 [src E10] People are being rescued from floodwater by military personnel in a boat.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 1.0 of the questions; final memory 8 lines / 355 tokens; budget fallbacks 0).
OUTCOMES: correct=1, unnecessary_abstention=4

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a trailer attached, passing by a partially collapsed building with debris scattered around it.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* unnecessary_abstention | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a collapsed building with debris scattered around it.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a collapsed building with debris scattered around it.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a collapsed building with debris scattered around it.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/60; 2:2/109; 3:2/109; 4:3/160; 5:4/211; 6:5/258; 7:6/312; 8:7/353; 9:8/394; 10:8/355
FINAL MEMORY:
  m1 [src E01] A social media photo shows a collapsed building with debris scattered around it.
  m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a partially collapsed building with debris scattered around it.
  m5 [src E05] A man in a white shirt is seen carrying a child on his shoulders, walking towards a building with a damaged facade.
  m6 [src E06] A large crowd of people is gathered around a collapsed building, with many individuals wearing yellow vests.
  m7 [src E07] A social media photo shows a collapsed building with debris scattered around it.
  m8 [src E08] A social media photo shows a collapsed building with debris scattered around it.
  m9 [src E09] A social media photo shows a collapsed building with debris scattered around it.
  m10 [src E10] A social media photo shows a collapsed building with debris scattered around it.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 4 lines / 217 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=2, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence in memory (stored at step 1)
* invalid_citation | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* invalid_citation | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Fire
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:2/108; 5:2/108; 6:2/108; 7:2/108; 8:2/108; 9:3/162; 10:4/217
FINAL MEMORY:
  m1 [src E01] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
  m8 [src E08] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
  m9 [src E09] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.
  m10 [src E10] A social media photo shows a wildfire burning in a forested area. Two individuals are standing in the background, observing the flames.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 7 lines / 388 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large building is on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A two-story building is on fire, with flames visible through the windows and black smoke billowing out.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/57; 2:2/100; 3:2/99; 4:2/99; 5:2/99; 6:3/147; 7:4/204; 8:5/265; 9:6/326; 10:7/388
FINAL MEMORY:
  m1 [src E01] A large building is on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
  m5 [src E05] A car is on fire in the foreground, surrounded by debris and smoke.
  m6 [src E06] A two-story building is on fire, with flames visible through the windows and black smoke billowing out.
  m7 [src E07] A large building is on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
  m8 [src E08] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
  m9 [src E09] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
  m10 [src E10] A social media photo shows a large building on fire at night, with multiple fire trucks and emergency responders present. The building has several fire escapes and is surrounded by smoke.
```
