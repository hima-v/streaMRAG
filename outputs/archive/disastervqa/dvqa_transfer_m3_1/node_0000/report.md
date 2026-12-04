# Node 0 (root)

Archive `dvqa_transfer_m3_1` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

Root node transferred from node `m3bench/m3_evolution/6` (score there 0.19, memory agent qwen2-vl-7b): its memory strategy and meta harness, unchanged.

## Memory strategy (`fa57fae6d87b`)

```
Dynamic token allocation weights semantic density (spatial/object interactions) over raw length. Each memory fragment receives priority scores based on spatial specificity (e.g., "on hanger" scores ×2) and object action pairs (e.g., "espresso machine on counter" scores ×1.5). Evictions use a hybrid LRU/content filter: low-score fragments expire first, but high-coherence content overrides until token limit reached. Compression tiers merge spatial duplicates (tier 1), consolidate object lists (tier 2), then strip adjectives (tier 3). Cross-stream validation requires ≥2 frame confirmations for answers about shared spaces. Citations must match query segments exactly. Temporal relevance doubles weight for events ±3min of query time.
```

## Meta harness (`af8d313246b8`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories). Enhance the scoring mechanism by incorporating **semantic coherence checks**: penalize summaries that omit spatially critical elements (e.g., missing "on the hanger" leads to higher abstraction errors) and reward precise object-action pairings (e.g., "espresso machine on counter" vs. vague "appliance"). Add a confidence score threshold (default 0.6) for automatic abstentions—if retrieved fragments lack cross-referenced support (e.g., conflicting timestamps or disjoint spatial descriptions), reject the response despite partial matches. Integrate **temporal anchoring** by weighting recent events (>±3 minutes from query time) twice as heavily in retrieval. Implement **content compression tiers**: 1. **Tier 1**: Merge identical spatial layouts (e.g., repeated "TV on stand" descriptions across frames) 2. **Tier 2**: Consolidate redundant object lists (e.g., "white walls, brown furniture" → "neutral-toned interior") 3. **Tier 3**: Prune non-critical adjectives (e.g., "red counter" → "counter") Add **cross-stream validation**: when answering multi-scene queries (e.g., "What was near the kitchen door?"), cross-check frames from adjacent streams (±5 seconds overlap) to resolve ambiguities. If discrepancies exist (e.g., conflicting object counts), default to abstaining unless corroborated by ≥2 independent sources. Update the **fallback protocol** to log eviction reasons (e.g., "LRU", "token overflow", "low coherence score") for post-hoc analysis, enabling adaptive policy tuning. Finally, enforce **strict timestamp alignment**: require all citations to include either absolute times (e.g., "24:00-26:00") or relative offsets (e.g., "during E17") matching the queried segment. Rationale: Current implementations suffer from oversimplified eviction rules that discard high-detail fragments critical for downstream tasks (e.g., navigation requiring precise locations). Dynamic allocation fails to account for inter-frame dependencies (e.g., sequential actions needing prior context). Semantic coherence checks address this by evaluating summary completeness against ground-truth spatial hierarchies. Temporal anchoring resolves ambiguity in multi-scene queries, while cross-stream validation leverages distributed data redundancy. Token compression tiers ensure minimal loss of unique details under tight budgets. Confidence thresholds reduce hallucinations by enforcing evidentiary rigor.
```

## Score

**Node score (mean over streams): 0.36** · correct 9/25 · evidence retained 0.68 · abstained 0.28 · budget fallbacks 4

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 490 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.4 | 7 lines, 480 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 1.0 | 6 lines, 433 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.8 | 7 lines, 509 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.4 | 2/5 | 0.6 | 6 lines, 416 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with multiple buildings and cars submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
m2 [src E02] A police SUV with its lights on is driving on a flooded road with power lines down and a fence in the background. There is no readable text in the image.
m3 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are trees and a hill in the background, and a few buildings can be seen on the hillside. The scene appears to be in a post-disaster situation, possibly after a hurricane or flood.
m4 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be in a residential area after a storm.
m5 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
m6 [src E08] A flooded area with damaged buildings, fallen trees, and debris on the ground. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
m7 [src E09] A large indoor space filled with numerous cots covered with blankets and other items. The scene appears to be a temporary shelter or relief center, possibly for disaster victims. There is no readable text in the image.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
m2 [src E02] A flooded street with multiple vehicles submerged in water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
m3 [src E04] A flooded street with multiple people walking through the water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.
m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
m7 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m3 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a building that appears to have been damaged by an earthquake. The building has large cracks and debris scattered around it. There is a green container in the trailer.
m4 [src E06] A large crowd of people is gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some workers are wearing helmets and high-visibility vests, while others are in civilian clothes. The building appears to have been damaged by an earthquake.
m5 [src E07] A silver car is partially buried under debris from a collapsed building. The building has large cracks and debris scattered around it. The scene appears to be in a city with a building in the background.
m6 [src E08] A yellow excavator is working on a collapsed building. Debris is scattered around the site, and there are workers wearing helmets and high-visibility vests. The building appears to have been damaged by an earthquake.
m7 [src E09] A large crowd of rescue workers and civilians are gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some workers are wearing helmets and high-visibility vests, while others are in civilian clothes. The building appears to have been damaged by an earthquake.
m8 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is chaotic with debris scattered around.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `invalid_citation` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E04] A firefighter is using a flashlight to illuminate a burning area. The scene is dark and smoky, with bright orange and yellow flames. There is no readable text in the image.
m4 [src E05] A truck with bright lights is driving through a dark, smoky area with a burning forest in the background. The scene is illuminated by the truck's lights, and there is no readable text in the image.
m5 [src E06] A fire is burning in a forested area, with flames consuming tree stumps and branches. The scene is dark and smoky, with bright orange and yellow flames. There is no readable text in the image.
m6 [src E07] A group of people is standing near a truck, observing a large plume of black smoke rising from a burning forest. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
m7 [src E08] A firefighter is using a hose to extinguish a fire in a forested area. The scene is outdoors, with a house and a fence visible in the background. There is no readable text in the image.
m8 [src E09] A large fire is burning in a forested area at night. Several people are standing near a truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
m9 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area at night. Several people are standing near the truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A group of firefighters and paramedics are gathered outside a building. There are multiple fire trucks and ladders set up around the building. An American flag is visible in the background. The scene appears to be a fire emergency.
m2 [src E02] A firefighter is standing on top of a fire truck, looking down at a building on fire. There are multiple fire trucks and a car in the foreground. The scene appears to be a fire emergency.
m3 [src E03] A car is on fire in a parking lot. There are multiple cars and trucks in the scene. The fire is causing a lot of smoke and debris is scattered around the area. The scene appears to be a car accident.
m4 [src E04] A fire is burning on the roof of a building. Firefighters are gathered around a fire truck, and a sign that says 'metroPOS' is visible. The scene appears to be a fire emergency.
m5 [src E08] A military person is standing in the street, looking at a burning building. There are multiple cars and a sign that says 'metroPOS' in the scene. The scene appears to be a fire emergency.
m6 [src E09] A large fire is burning on the roof of a building. The fire is causing a lot of smoke and debris is scattered around the area. The scene appears to be a fire emergency.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.36 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.4
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 490 tokens; budget fallbacks 0).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be in a residential area after a storm.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/141; 3:2/141; 4:3/230; 5:4/287; 6:4/287; 7:5/355; 8:6/421; 9:7/490; 10:7/490
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and cars submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
  m2 [src E02] A police SUV with its lights on is driving on a flooded road with power lines down and a fence in the background. There is no readable text in the image.
  m3 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are trees and a hill in the background, and a few buildings can be seen on the hillside. The scene appears to be in a post-disaster situation, possibly after a hurricane or flood.
  m4 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be in a residential area after a storm.
  m5 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
  m6 [src E08] A flooded area with damaged buildings, fallen trees, and debris on the ground. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
  m7 [src E09] A large indoor space filled with numerous cots covered with blankets and other items. The scene appears to be a temporary shelter or relief center, possibly for disaster victims. There is no readable text in the image.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.4 of the questions; final memory 7 lines / 480 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, correct=1, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/132; 3:2/132; 4:3/195; 5:4/261; 6:4/261; 7:5/330; 8:6/395; 9:7/480; 10:7/480
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m3 [src E04] A flooded street with multiple people walking through the water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  m7 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The water level is high, and the scene is surrounded by trees and vegetation. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 1.0 of the questions; final memory 6 lines / 433 tokens; budget fallbacks 2).
OUTCOMES: correct=2, unnecessary_abstention=3

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a trailer attached, passing by a building that appears to have been damaged by an earthquake. The building has large cracks and debris scattered around it. There is a green container in the trailer.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and civilians are gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some workers are wearing helmets and high-visibility vests, while others are in civilian clothes. The building appears to have been damaged by an earthquake.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is chaotic with debris scattered around.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:0/0; 2:1/80; 3:2/162; 4:3/235; 5:3/235; 6:4/315; 7:5/381; 8:6/452; 9:6/455/budget_evict_oldest; 10:6/433/budget_evict_oldest
FINAL MEMORY:
  m3 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a building that appears to have been damaged by an earthquake. The building has large cracks and debris scattered around it. There is a green container in the trailer.
  m4 [src E06] A large crowd of people is gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some workers are wearing helmets and high-visibility vests, while others are in civilian clothes. The building appears to have been damaged by an earthquake.
  m5 [src E07] A silver car is partially buried under debris from a collapsed building. The building has large cracks and debris scattered around it. The scene appears to be in a city with a building in the background.
  m6 [src E08] A yellow excavator is working on a collapsed building. Debris is scattered around the site, and there are workers wearing helmets and high-visibility vests. The building appears to have been damaged by an earthquake.
  m7 [src E09] A large crowd of rescue workers and civilians are gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some workers are wearing helmets and high-visibility vests, while others are in civilian clothes. The building appears to have been damaged by an earthquake.
  m8 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is chaotic with debris scattered around.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 7 lines / 509 tokens; budget fallbacks 2).
OUTCOMES: correct=2, invalid_citation=1, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* invalid_citation | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
  memory about E07: A group of people is standing near a truck, observing a large plume of black smoke rising from a burning forest. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Fire
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a forested area at night. Several people are standing near a truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/78; 2:1/78; 3:2/149; 4:3/214; 5:4/283; 6:5/353; 7:6/426; 8:7/496; 9:7/493/budget_evict_oldest; 10:7/509/budget_evict_oldest
FINAL MEMORY:
  m3 [src E04] A firefighter is using a flashlight to illuminate a burning area. The scene is dark and smoky, with bright orange and yellow flames. There is no readable text in the image.
  m4 [src E05] A truck with bright lights is driving through a dark, smoky area with a burning forest in the background. The scene is illuminated by the truck's lights, and there is no readable text in the image.
  m5 [src E06] A fire is burning in a forested area, with flames consuming tree stumps and branches. The scene is dark and smoky, with bright orange and yellow flames. There is no readable text in the image.
  m6 [src E07] A group of people is standing near a truck, observing a large plume of black smoke rising from a burning forest. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
  m7 [src E08] A firefighter is using a hose to extinguish a fire in a forested area. The scene is outdoors, with a house and a fence visible in the background. There is no readable text in the image.
  m8 [src E09] A large fire is burning in a forested area at night. Several people are standing near a truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area at night. Several people are standing near the truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 416 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A group of firefighters and paramedics are gathered outside a building. There are multiple fire trucks and ladders set up around the building. An American flag is visible in the background. The scene appears to be a fire emergency.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/143; 3:3/215; 4:4/284; 5:4/284; 6:4/284; 7:4/284; 8:5/352; 9:6/416; 10:6/416
FINAL MEMORY:
  m1 [src E01] A group of firefighters and paramedics are gathered outside a building. There are multiple fire trucks and ladders set up around the building. An American flag is visible in the background. The scene appears to be a fire emergency.
  m2 [src E02] A firefighter is standing on top of a fire truck, looking down at a building on fire. There are multiple fire trucks and a car in the foreground. The scene appears to be a fire emergency.
  m3 [src E03] A car is on fire in a parking lot. There are multiple cars and trucks in the scene. The fire is causing a lot of smoke and debris is scattered around the area. The scene appears to be a car accident.
  m4 [src E04] A fire is burning on the roof of a building. Firefighters are gathered around a fire truck, and a sign that says 'metroPOS' is visible. The scene appears to be a fire emergency.
  m5 [src E08] A military person is standing in the street, looking at a burning building. There are multiple cars and a sign that says 'metroPOS' in the scene. The scene appears to be a fire emergency.
  m6 [src E09] A large fire is burning on the roof of a building. The fire is causing a lot of smoke and debris is scattered around the area. The scene appears to be a fire emergency.
```
