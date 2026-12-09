# Node 12 (child of node 5)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 5's strategy, meta harness and evaluation log (`node_0005/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Tightened token limits to `<512` (from ≤512) to enforce stricter brevity. Added specificity to eviction criteria (e.g., replacing "crowds" explicitly). Clarified contextual priorities for disaster types (collapses > infrastructure > rescues). Streamlined validation steps to reject vagueness upfront. Removed redundancy while preserving core logic for efficient memory management within constraints.
- Strategy rationale: This strategy emphasizes specificity and reliability. By prioritizing identifiable landmarks and numerical data, the system retains high-value information for accurate QA. Deduplication via Jaccard indexing prevents redundancy while ensuring only the best version survives. Contextual tiering aligns with domain knowledge—structural collapse details often answer more complex questions than generic observations. Token limits force concise encoding, pushing agents toward salient details. Validation steps reduce hallucination risks (e.g., requiring explicit citations). Trade-offs include potential loss of low-priority but occasionally useful edge cases, though empirical scores suggest gains outweigh costs in typical scenarios.
- Change: Adjusted token limit enforcement to prevent overflow during mass deletions/additions. Added explicit validation rule for timestamp ordering during evictions. Refined contextual priority wording to emphasize hierarchical decision-making clarity. Explicitly tied keyword uniqueness checks to both deduplication and entry creation phases.

## Memory strategy (`523caa9303a1`)

```
Prioritizes multi-modal evidence with identifiable landmarks and actionable numerical/categorical details using `mX [source]: [Key detail]` formatting under 512 tokens. Applies semantic similarity (Jaccard index on keywords) for deduplication, replacing duplicates with higher-quality entries. Eviction follows strict hierarchy: replace generic descriptors first (e.g., "crowds" → "brick debris"), then remove text-only entries if richer media exists, finally evict oldest items. Maintains contextual priorities—structural collapses > infrastructure impacts > rescue ops—to preserve critical event context. Validates entries against source metadata, rejects vague terms like "destroyed," ensures keyword uniqueness, and enforces precise citations. Memory focuses on dense, multimodal snapshots of events to maximize retrieval accuracy.
```

## Meta harness (`22b1bfd9b7d9`)

```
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
```

## Score

**Node score (mean over streams): 0.38** · correct 9/25 · evidence retained 0.68 · abstained 0.2 · budget fallbacks 11

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.5 | 2/5 | 0.6 | 7 lines, 512 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 508 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 5 lines, 451 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.6 | 6 lines, 483 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 465 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | B (Partially blocked) | `correct` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene is rainy and foggy, with a fence and trees visible in the distance. There is no readable text in the image.
m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole, and trees visible. There is no readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene is outdoors, and there is no readable text in the image.
m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is outdoors, and there is no readable text in the image.
m6 [src E07] A flooded area with multiple damaged buildings, including a house with a broken wall and a fallen tree. A boat is partially submerged in the water, and a yellow barrier is visible in the background. The scene is outdoors, and there is no readable text in the image.
m7 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a yellow barrier in the background. The scene is indoors, and there is no readable text in the image.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Floodwaters | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E04] A flooded street with people walking through the water. The street is surrounded by buildings and shops. The water level is high, and the people are moving through the floodwaters. There is no readable text in the image.
m5 [src E05] A man is swimming in flood waters, holding onto a rope. He is partially submerged, and the water level is high. The street is surrounded by buildings and shops. There is no readable text in the image.
m6 [src E06] A flooded street with people walking through the water. The street is surrounded by buildings and shops. The water level is high, and the people are moving through the floodwaters.
m7 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The soldiers are using a boat to transport the civilians. The water level is high, and the soldiers are wearing life jackets. There is no readable text in the image.
m8 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
m9 [src E09] A group of people, including adults and children, are walking through flood waters. They are carrying items such as a baby in a basin and a suitcase. The street is surrounded by trees and vegetation. There is no readable text in the image.
m10 [src E10] A flooded street with a car partially submerged in water. There is a bridge with a black and white striped pattern in the background. People are standing on the right side of the street, some holding umbrellas. There is no readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m6 [src E06] A large crowd of people is gathered at a building entrance, possibly a parking garage, with debris scattered around. Several rescue workers in helmets and vests are working on the site. The scene appears to be at night, as the lighting is dim and there are no visible windows or doors. The workers are focused on their task, and there is no readable text in the image.
m7 [src E07] A car is partially buried under debris from a collapsed building. The building has significant structural damage, with a large section of the roof collapsed and debris scattered around. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
m8 [src E08] A large building is being demolished with a yellow excavator. Debris is scattered around the site, and several rescue workers in helmets and vests are working on the site. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
m9 [src E09] A large crowd of rescue workers in helmets and vests are working on a damaged building. The building has significant structural damage, with a large section of the roof collapsed and debris scattered around. Several rescue workers are using ladders to access the building. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
m10 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and a red coat on the ground. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m4 [src E04] A firefighter is using a flashlight to illuminate a burning area in the night. Flames and smoke are visible, with charred trees and debris on the ground. The scene appears to be a forest fire with a firefighter possibly trying to assess the situation.
m5 [src E05] A truck with illuminated headlights is driving through a burning area with a mountain in the background. Flames and smoke are visible, and the scene appears to be a forest fire.
m6 [src E06] A social media photo from Twitter on October 18, 2017, shows a night scene with a burning area in the background. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.
m7 [src E07] A group of people is standing near a truck, observing a large plume of black smoke in the distance. The scene appears to be a forest fire with a burning area in the background. The truck has illuminated headlights and is driving through a burning area with a mountain in the background. Flames and smoke are visible, and the scene appears to be a forest fire with a house possibly in danger.
m8 [src E08] A firefighter is using a hose to extinguish a forest fire. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.
m9 [src E10] A firefighter is on top of a fire truck, using a hose to extinguish a forest fire. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | 1 | `wrong_answer_evidence_in_memory` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A night scene of a building fire with firefighters and emergency responders. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
m2 [src E02] A firefighter stands on top of a fire truck, observing a large building fire. The fire is consuming the building, and smoke is billowing into the sky. There are no visible crowds or emergency responders in the image. The scene is illuminated by the fire truck's lights and the moon.
m3 [src E03] A scene of a building explosion with debris and smoke. A car is on fire, and there are no visible crowds or emergency responders. The scene is illuminated by the fire's glow and natural light.
m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building is a multi-story brick structure with visible damage. The scene is illuminated by the fire's glow and natural light.
m5 [src E07] A night scene of a building fire with heavy smoke and flames. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
m6 [src E08] A night scene of a building explosion with debris and smoke. A car is on fire, and there are no visible crowds or emergency responders. The scene is illuminated by the fire's glow and natural light.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.38 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.5, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.5 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 512 tokens; budget fallbacks 0).
OUTCOMES: correct=2, partially_correct=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole, and trees visible. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* correct | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: m8, m9, m10
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/158; 3:3/232; 4:4/302; 5:5/363; 6:5/363; 7:6/444; 8:6/444; 9:7/512; 10:7/512
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
  m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene is rainy and foggy, with a fence and trees visible in the distance. There is no readable text in the image.
  m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole, and trees visible. There is no readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene is outdoors, and there is no readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is outdoors, and there is no readable text in the image.
  m6 [src E07] A flooded area with multiple damaged buildings, including a house with a broken wall and a fallen tree. A boat is partially submerged in the water, and a yellow barrier is visible in the background. The scene is outdoors, and there is no readable text in the image.
  m7 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a yellow barrier in the background. The scene is indoors, and there is no readable text in the image.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 508 tokens; budget fallbacks 3).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 10
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Floodwaters | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A flooded street with people walking through the water. The street is surrounded by buildings and shops. The water level is high, and the people are moving through the floodwaters.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A flooded street with a car partially submerged in water. There is a bridge with a black and white striped pattern in the background. People are standing on the right side of the street, some holding umbrellas. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/142; 3:3/205; 4:4/277; 5:5/347; 6:6/410; 7:7/489; 8:7/484/budget_evict_oldest; 9:7/489/budget_evict_oldest; 10:7/508/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A flooded street with people walking through the water. The street is surrounded by buildings and shops. The water level is high, and the people are moving through the floodwaters. There is no readable text in the image.
  m5 [src E05] A man is swimming in flood waters, holding onto a rope. He is partially submerged, and the water level is high. The street is surrounded by buildings and shops. There is no readable text in the image.
  m6 [src E06] A flooded street with people walking through the water. The street is surrounded by buildings and shops. The water level is high, and the people are moving through the floodwaters.
  m7 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The soldiers are using a boat to transport the civilians. The water level is high, and the soldiers are wearing life jackets. There is no readable text in the image.
  m8 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  m9 [src E09] A group of people, including adults and children, are walking through flood waters. They are carrying items such as a baby in a basin and a suitcase. The street is surrounded by trees and vegetation. There is no readable text in the image.
  m10 [src E10] A flooded street with a car partially submerged in water. There is a bridge with a black and white striped pattern in the background. People are standing on the right side of the street, some holding umbrellas. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 5 lines / 451 tokens; budget fallbacks 5).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 9
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers in helmets and vests are working on a damaged building. The building has significant structural damage, with a large section of the roof collapsed and debris scattered around. Several rescue workers are using ladders to access the building. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a collapsed building. There are clothes and a red coat on the ground. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/122; 2:2/207; 3:3/302; 4:4/393; 5:4/400/budget_evict_oldest; 6:5/504; 7:5/502/budget_evict_oldest; 8:5/494/budget_evict_oldest; 9:5/506/budget_evict_oldest; 10:5/451/budget_evict_oldest
FINAL MEMORY:
  m6 [src E06] A large crowd of people is gathered at a building entrance, possibly a parking garage, with debris scattered around. Several rescue workers in helmets and vests are working on the site. The scene appears to be at night, as the lighting is dim and there are no visible windows or doors. The workers are focused on their task, and there is no readable text in the image.
  m7 [src E07] A car is partially buried under debris from a collapsed building. The building has significant structural damage, with a large section of the roof collapsed and debris scattered around. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
  m8 [src E08] A large building is being demolished with a yellow excavator. Debris is scattered around the site, and several rescue workers in helmets and vests are working on the site. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
  m9 [src E09] A large crowd of rescue workers in helmets and vests are working on a damaged building. The building has significant structural damage, with a large section of the roof collapsed and debris scattered around. Several rescue workers are using ladders to access the building. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.
  m10 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and a red coat on the ground. The scene appears to be at a building entrance, possibly a parking garage. There is no readable text in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 483 tokens; budget fallbacks 3).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/101; 2:2/177; 3:3/251; 4:4/330; 5:5/392; 6:6/479; 7:6/484/budget_evict_oldest; 8:6/479/budget_evict_oldest; 9:6/479; 10:6/483/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area in the night. Flames and smoke are visible, with charred trees and debris on the ground. The scene appears to be a forest fire with a firefighter possibly trying to assess the situation.
  m5 [src E05] A truck with illuminated headlights is driving through a burning area with a mountain in the background. Flames and smoke are visible, and the scene appears to be a forest fire.
  m6 [src E06] A social media photo from Twitter on October 18, 2017, shows a night scene with a burning area in the background. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.
  m7 [src E07] A group of people is standing near a truck, observing a large plume of black smoke in the distance. The scene appears to be a forest fire with a burning area in the background. The truck has illuminated headlights and is driving through a burning area with a mountain in the background. Flames and smoke are visible, and the scene appears to be a forest fire with a house possibly in danger.
  m8 [src E08] A firefighter is using a hose to extinguish a forest fire. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.
  m9 [src E10] A firefighter is on top of a fire truck, using a hose to extinguish a forest fire. Flames and smoke are visible, with a house and trees in the foreground. The scene appears to be a forest fire with a house possibly in danger.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 465 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, wrong_answer_evidence_in_memory=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 1 | evidence in memory (stored at step 1)
  memory about E01: A night scene of a building fire with firefighters and emergency responders. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A scene of a building explosion with debris and smoke. A car is on fire, and there are no visible crowds or emergency responders. The scene is illuminated by the fire's glow and natural light.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/175; 3:3/242; 4:3/242; 5:4/309; 6:4/309; 7:5/397; 8:6/465; 9:6/465; 10:6/465
FINAL MEMORY:
  m1 [src E01] A night scene of a building fire with firefighters and emergency responders. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  m2 [src E02] A firefighter stands on top of a fire truck, observing a large building fire. The fire is consuming the building, and smoke is billowing into the sky. There are no visible crowds or emergency responders in the image. The scene is illuminated by the fire truck's lights and the moon.
  m3 [src E03] A scene of a building explosion with debris and smoke. A car is on fire, and there are no visible crowds or emergency responders. The scene is illuminated by the fire's glow and natural light.
  m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building is a multi-story brick structure with visible damage. The scene is illuminated by the fire's glow and natural light.
  m5 [src E07] A night scene of a building fire with heavy smoke and flames. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  m6 [src E08] A night scene of a building explosion with debris and smoke. A car is on fire, and there are no visible crowds or emergency responders. The scene is illuminated by the fire's glow and natural light.
```
