# Node 15 (child of node 14)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 14's strategy, meta harness and evaluation log (`node_0014/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Enhancements focus on three areas:

1. **Temporal Decay & Metadata Scoring**: Added half-life degradation prevents stale data persistence. Geotag/time boost (+1.5x) ensures location-critical info survives longer than generic descriptions.

2. **Eviction Heuristics**: Combined LRU with complexity penalties creates smarter deletions – text-heavy abstract summaries get replaced faster than multi-modal records with coordinates.

3. **Verification Protocol**: Structured flags create audit trails without bloating memory. Phrases like "emergency vehicles reported" remain until verified by subsequent updates.

These changes address original shortcomings where location context was prematurely lost (dvqa-earthquake's missing bricks evidence), temporal patterns weren't reinforced (flood recurrence clues), and ambiguous terms persisted unnecessarily. Token efficiency gains come from both strategic retention and aggressive summarization of repetitive event patterns.
- Strategy rationale: This strategy optimizes memory efficiency by focusing on verifiable, multi-modal content that provides objective, spatially anchored facts. Structured templates force conciseness while ensuring recoverability of critical disaster parameters. Token constraints are managed proactively through quality-based pruning rather than passive expiration, preserving actionable intelligence. Dynamic weighting ensures visually rich inputs dominate memory allocation, aligning with human cognitive biases toward spatial/visual recall. Temporal decay balances recency needs with resource limits, while keyword comparisons prevent wasteful duplication. Unverified claims are tagged but retained until validated, avoiding premature dismissal of potentially useful (if unconfirmed) information.
- Change: Implemented stricter multi-modal prioritization (+3× token allocation) versus initial plan's 2–3× range. Added explicit temporal decay rule (halve relevance/day) missing in original description. Enhanced duplicate detection methodology by formalizing keyword comparison protocol. Refined evaluation criteria focus on evidence presence/correctness rather than generic "score". Introduced LRU metadata scoring system balancing complexity penalties and geo/timestamp bonuses absent in baseline proposal.

## Memory strategy (`0a805bbbe343`)

```
Prioritize multi-modal evidence with explicit landmarks/objects using structured templates `mX[src]: Key details` (e.g., object counts, locations). Retain disaster-critical info (collapses, fire sources, evacuations) and enforce ≤512 tokens via iterative pruning: discard lowest-score text entries first, then oldest. Avoid redundancy by comparing new content against existing memory using keywords (location/disaster type). Allocate 2–3× tokens to multi-modal entries; reduce text summarization length by ~15%. Explicitly flag unverified claims (e.g., "chaotic", "visible risks"). Temporally halve relevance of static memories daily unless refreshed. Geotags/timestamps boost retention priority ×1.5; penalize low-complexity text (-0.5 score) during LRU eviction.
```

## Meta harness (`f1e9605a8ecb`)

```
"Optimize the memory strategy by prioritizing multi-modal, high-evidence content (e.g., images/videos with clear landmarks/objects) and retaining only actionable summaries (e.g., object counts, key events) while enforcing strict token limits. Use structured templates (`mX [source]: Key details...`) to ensure concise storage. For each update, compare new content against existing memory to avoid redundancy. Prioritize retention of disaster-specific context (structural collapses, fire sources, evacuation routes). Implement dynamic token allocation (multi-modal: +3× baseline; text: −15%) and explicitly flag unverified claims (e.g., 'chaotic', 'visible risks') for verification. During evictions, use LRU with metadata scoring: penalize low-complexity text entries (−0.5 score) and elevate scores for geotags/timestamps (×1.5). Add temporal decay (halve relevance every 24h unless updated)."
```

## Score

**Node score (mean over streams): 0.36** · correct 8/25 · evidence retained 0.72 · abstained 0.2 · budget fallbacks 10

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.3 | 1/5 | 0.6 | 6 lines, 430 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 489 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 487 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.3 | 1/5 | 0.6 | 5 lines, 431 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 502 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | flooded street | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires. The scene is rainy and foggy, with a fence and trees in the background. There is no readable text in the image.
m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and damaged trees. The scene is outdoors with a body of water in the background. There is no readable text in the image.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with a body of water in the background. There is no readable text in the image.
m6 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross covers. People are sitting or lying on the cots, and there are personal belongings scattered around. The scene is chaotic with visible risks due to the crowded conditions.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E04] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-03 17:20 UTC.
m5 [src E05] A man is swimming in flood waters, holding onto a rope. The scene is chaotic with visible risks. The timestamp is 2015-12-03 17:45 UTC.
m6 [src E06] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 03:38 UTC.
m7 [src E07] A group of people, including soldiers and civilians, are being transported in a boat through flood waters. The scene is chaotic with visible risks. The timestamp is 2015-12-04 04:24 UTC.
m8 [src E08] A flooded train station with multiple train carriages submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 07:54 UTC.
m9 [src E09] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 08:05 UTC.
m10 [src E10] A flooded street with multiple vehicles submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 17:45 UTC.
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
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a survivor, through a collapsed building. The workers are wearing hard hats and high-visibility vests. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 07:14 UTC.
m6 [src E06] A large crowd of people is gathered around a collapsed building, with rescue workers and debris scattered around. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 07:16 UTC.
m7 [src E07] A silver car is partially buried under debris from a collapsed building. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 08:35 UTC.
m8 [src E08] A large building is being demolished with a yellow excavator. Debris is scattered around, and rescue workers are present. The timestamp is 2017-09-21 08:44 UTC.
m9 [src E09] A large crowd of rescue workers and military personnel are working on a collapsed building. Several ladders are set up, and debris is scattered around. The scene is chaotic with visible risks. The timestamp is 2017-09-21 10:33 UTC.
m10 [src E10] A dog is searching for survivors in a collapsed building, with debris scattered around. Several clothes are visible on the ground, including a red dress. The timestamp is 2017-09-21 10:48 UTC.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest or rural area | `partially_correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m5 [src E05] A truck with illuminated headlights is driving through a burning area in a forest or rural area. The fire is consuming trees and vegetation, with visible flames and smoke. The timestamp is 2017-10-17 16:04 UTC.
m6 [src E06] A large fire is burning in a forest or rural area, with flames visible in the sky and smoke filling the air. A house is visible in the foreground, and a vineyard is in the foreground. The timestamp is 2017-10-18 07:23 UTC.
m7 [src E07] A group of people is standing near a truck, observing a large fire burning in the distance. The fire is producing thick black smoke, and there is a vineyard in the foreground. The timestamp is 2017-10-18 20:21 UTC.
m8 [src E08] A firefighter is using a hose to extinguish a large fire burning in a forest or rural area. The fire is consuming trees and vegetation, with visible flames and smoke. The timestamp is 2017-10-19 07:36 UTC.
m9 [src E09] A large fire is burning in a forest or rural area at night, with flames visible in the sky and smoke filling the air. A group of people is standing near a truck, observing the fire. The timestamp is 2017-10-19 07:36 UTC.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E02] A firefighter is standing on top of a fire truck, observing a large fire in the background. The fire is consuming a building, and there is smoke and flames visible. The scene is illuminated by the fire and the moon in the sky. There are cars and a utility pole in the foreground.
m2 [src E03] A large explosion has occurred, causing a vehicle to be engulfed in flames. Debris is scattered around the scene, and smoke is rising into the sky. There are cars and a utility pole in the foreground.
m3 [src E04] A large fire is burning at night, with flames visible on top of a building. Firefighters are present, and a fire truck is parked nearby. The scene includes a sign for 'EZ Pay' and a 'Check Cashing' service. There is a 'MetroPOS' sign on the building, and a 'We Buy' sign on the fire truck. The area is illuminated by the fire and the moon in the sky.
m4 [src E05] A large fire is burning in a multi-story building. Smoke is rising from the top of the building, and the sky is visible in the background. The building is illuminated by the fire and the moon in the sky.
m5 [src E06] A large fire is burning in a two-story building. Smoke is rising from the top of the building, and the sky is visible in the background. There is a blue car parked in front of the building. The scene is illuminated by the fire and the moon in the sky.
m6 [src E09] A large fire is burning in an industrial area, with smoke rising from the top of the building. The scene includes a factory with pipes and a blue car parked in front of the building. The sky is visible in the background.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.36 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.3, dvqa-fire-len10-066 0.6
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 430 tokens; budget fallbacks 0).
OUTCOMES: correct=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded street | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded street with vehicles on it, indicating that the area affected is a residential area.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with a body of water in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/153; 3:3/213; 4:4/288; 5:5/354; 6:5/354; 7:5/354; 8:5/354; 9:6/430; 10:6/430
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
  m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires. The scene is rainy and foggy, with a fence and trees in the background. There is no readable text in the image.
  m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and damaged trees. The scene is outdoors with a body of water in the background. There is no readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with a body of water in the background. There is no readable text in the image.
  m6 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross covers. People are sitting or lying on the cots, and there are personal belongings scattered around. The scene is chaotic with visible risks due to the crowded conditions.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 489 tokens; budget fallbacks 3).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 10
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 03:38 UTC.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 07:54 UTC.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with multiple vehicles submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/68; 2:2/135; 3:3/202; 4:4/270; 5:5/340; 6:6/408; 7:7/485; 8:7/487/budget_evict_oldest; 9:7/488/budget_evict_oldest; 10:7/489/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-03 17:20 UTC.
  m5 [src E05] A man is swimming in flood waters, holding onto a rope. The scene is chaotic with visible risks. The timestamp is 2015-12-03 17:45 UTC.
  m6 [src E06] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 03:38 UTC.
  m7 [src E07] A group of people, including soldiers and civilians, are being transported in a boat through flood waters. The scene is chaotic with visible risks. The timestamp is 2015-12-04 04:24 UTC.
  m8 [src E08] A flooded train station with multiple train carriages submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 07:54 UTC.
  m9 [src E09] A flooded street with multiple people walking through the water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 08:05 UTC.
  m10 [src E10] A flooded street with multiple vehicles submerged in water. The scene is chaotic with visible risks. The timestamp is 2015-12-04 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 6 lines / 487 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and military personnel are working on a collapsed building. Several ladders are set up, and debris is scattered around. The scene is chaotic with visible risks. The timestamp is 2017-09-21 10:33 UTC.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a collapsed building, with debris scattered around. Several clothes are visible on the ground, including a red dress. The timestamp is 2017-09-21 10:48 UTC.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/103; 2:2/211; 3:3/320; 4:4/399; 5:5/496; 6:5/472/budget_evict_oldest; 7:5/436/budget_evict_oldest; 8:6/509; 9:6/487/budget_evict_oldest; 10:6/487/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a survivor, through a collapsed building. The workers are wearing hard hats and high-visibility vests. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 07:14 UTC.
  m6 [src E06] A large crowd of people is gathered around a collapsed building, with rescue workers and debris scattered around. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 07:16 UTC.
  m7 [src E07] A silver car is partially buried under debris from a collapsed building. The scene is chaotic with visible risks and debris. The timestamp is 2017-09-21 08:35 UTC.
  m8 [src E08] A large building is being demolished with a yellow excavator. Debris is scattered around, and rescue workers are present. The timestamp is 2017-09-21 08:44 UTC.
  m9 [src E09] A large crowd of rescue workers and military personnel are working on a collapsed building. Several ladders are set up, and debris is scattered around. The scene is chaotic with visible risks. The timestamp is 2017-09-21 10:33 UTC.
  m10 [src E10] A dog is searching for survivors in a collapsed building, with debris scattered around. Several clothes are visible on the ground, including a red dress. The timestamp is 2017-09-21 10:48 UTC.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 5 lines / 431 tokens; budget fallbacks 3).
OUTCOMES: correct=1, partially_correct=1, unsupported=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  cited memory line(s) that do not exist: NOT_ENOUGH_EVIDENCE
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* partially_correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest or rural area | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning in a forest or rural area, with flames visible in the sky and smoke filling the air. A house is visible in the foreground, and a vineyard is in the foreground. The timestamp is 2017-10-18 07:23 UTC.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
  evaluator: supported - The evidence states that the primary material burning is trees, which is consistent with the image showing a wildfire burning trees.
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a forest or rural area at night, with flames visible in the sky and smoke filling the air. A group of people is standing near a truck, observing the fire. The timestamp is 2017-10-19 07:36 UTC.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/95; 2:2/181; 3:3/266; 4:4/349; 5:5/431; 6:5/426/budget_evict_oldest; 7:6/512; 8:6/510/budget_evict_oldest; 9:5/431/budget_evict_oldest; 10:5/431
FINAL MEMORY:
  m5 [src E05] A truck with illuminated headlights is driving through a burning area in a forest or rural area. The fire is consuming trees and vegetation, with visible flames and smoke. The timestamp is 2017-10-17 16:04 UTC.
  m6 [src E06] A large fire is burning in a forest or rural area, with flames visible in the sky and smoke filling the air. A house is visible in the foreground, and a vineyard is in the foreground. The timestamp is 2017-10-18 07:23 UTC.
  m7 [src E07] A group of people is standing near a truck, observing a large fire burning in the distance. The fire is producing thick black smoke, and there is a vineyard in the foreground. The timestamp is 2017-10-18 20:21 UTC.
  m8 [src E08] A firefighter is using a hose to extinguish a large fire burning in a forest or rural area. The fire is consuming trees and vegetation, with visible flames and smoke. The timestamp is 2017-10-19 07:36 UTC.
  m9 [src E09] A large fire is burning in a forest or rural area at night, with flames visible in the sky and smoke filling the air. A group of people is standing near a truck, observing the fire. The timestamp is 2017-10-19 07:36 UTC.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 6 lines / 502 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=3, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* wrong_answer_evidence_in_memory | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning in a two-story building. Smoke is rising from the top of the building, and the sky is visible in the background. There is a blue car parked in front of the building. The scene is illuminated by the fire and the moon in the sky.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:0/0; 2:1/87; 3:2/158; 4:3/275; 5:4/346; 6:5/429; 7:5/429; 8:5/429; 9:6/502; 10:6/502
FINAL MEMORY:
  m1 [src E02] A firefighter is standing on top of a fire truck, observing a large fire in the background. The fire is consuming a building, and there is smoke and flames visible. The scene is illuminated by the fire and the moon in the sky. There are cars and a utility pole in the foreground.
  m2 [src E03] A large explosion has occurred, causing a vehicle to be engulfed in flames. Debris is scattered around the scene, and smoke is rising into the sky. There are cars and a utility pole in the foreground.
  m3 [src E04] A large fire is burning at night, with flames visible on top of a building. Firefighters are present, and a fire truck is parked nearby. The scene includes a sign for 'EZ Pay' and a 'Check Cashing' service. There is a 'MetroPOS' sign on the building, and a 'We Buy' sign on the fire truck. The area is illuminated by the fire and the moon in the sky.
  m4 [src E05] A large fire is burning in a multi-story building. Smoke is rising from the top of the building, and the sky is visible in the background. The building is illuminated by the fire and the moon in the sky.
  m5 [src E06] A large fire is burning in a two-story building. Smoke is rising from the top of the building, and the sky is visible in the background. There is a blue car parked in front of the building. The scene is illuminated by the fire and the moon in the sky.
  m6 [src E09] A large fire is burning in an industrial area, with smoke rising from the top of the building. The scene includes a factory with pipes and a blue car parked in front of the building. The sky is visible in the background.
```
