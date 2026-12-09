# Node 5 (child of node 2)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 2's strategy, meta harness and evaluation log (`node_0002/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: **Revised Meta Harness Enhancements:**  
1. **Prioritized Eviction Criteria Clarity**: Restructured eviction tiers into explicit bullet points (`a`, `b`, `c`) for readability while retaining original intent. Added emphasis on replacing vague terms *and* obsolete descriptors (e.g., “crowds” → specific objects).  
2. **Contextual Priority Tiers Explicitness**: Reordered context-based priorities to highlight critical disaster-related categories (structural/infrastructure/rescue) explicitly, avoiding ambiguity.  
3. **Actionable Detail Mandate**: Strengthened enforcement of numerical/actionable content in summaries (e.g., “three roofs collapsed” vs. “buildings damaged”) to improve utility.  
4. **Token Efficiency Focus**: Maintained `<512` constraint but added pre-validation to reject non-actionable entries early, reducing redundant processing.  

**Impact Analysis**:  
- Addresses weaknesses in prior streams (e.g., `dvqa-wildfire-len10-064`) where vague descriptors (“fire”) lacked specificity.  
- Improves retention of high-value data (e.g., structural collapses in earthquakes) by locking them during eviction.  
- Reduces partial/missing answers via stricter keyword uniqueness and citation alignment checks.  
- Balances brevity with precision, ensuring mission-critical details persist within token limits.  
This revision directly targets evaluation failures tied to missing citations and low-context recall, aligning memory management with downstream task requirements.
- Strategy rationale: Balances memorability efficiency with critical disaster context retention. Multi-modal focus improves visual grounding while structured outputs enable rapid factual retrieval. Tiered eviction preserves high-stakes operational data during overflow scenarios common in disaster documentation workflows where space constraints are unavoidable.
- Change: Adjusted eviction hierarchy emphasis (structural changes prioritized above other categories per original spec) and clarified actionable detail requirements (explicit numerical/actionable mandates added). Removed redundant example phrasing while preserving core technical constraints.

## Memory strategy (`6879a3bf615d`)

```
Prioritizes multi-modal evidence with identifiable landmarks and actionable numerical/categorical details using `mX [source]: [Key detail]` formatting under 512 tokens. Implements duplicate removal via semantic similarity (Jaccard index on keywords), eviction based on relevance tiers (structural collapses > infrastructure impacts > rescue ops), and preemptive replacement of generic descriptions with specific terms (e.g., “crowd”→“brick debris”). Ensures precision by rejecting vague labels (“destroyed”) and validating citation consistency before commits.
```

## Meta harness (`45ef6a73b759`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];` with strict token caps (<512 total). Update logic: 1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., ‘crowds’ → replace with ‘brick debris’), b) Text-only records when richer media exists, c) Older timestamps. Prioritize contextual relevance during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Pre-commit validation ensures template compliance, keyword uniqueness, and explicit inclusion of numerical/actionable details."
```

## Score

**Node score (mean over streams): 0.26** · correct 6/25 · evidence retained 0.64 · abstained 0.16 · budget fallbacks 5

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.1 | 0/5 | 0.8 | 7 lines, 464 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.4 | 7 lines, 474 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 477 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.6 | 8 lines, 512 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 500 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | No | `invalid_citation` | yes |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene is rainy and there is a wooden fence and trees visible in the distance. No readable text in the image.
m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole with wires, and trees visible. There is no readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. No readable text in the image.
m5 [src E05] A fallen tree is blocking a street, with a house and trees visible in the background. The scene is rainy and there is no readable text in the image.
m6 [src E07] Aerial view of a flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water. No readable text in the image.
m7 [src E08] A flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.
m8 [src E06, E07] Aerial view of a flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are white. There are trees and vegetation in the foreground and background. The sky is overcast.
m2 [src E02] A flooded street with a minivan partially submerged in water. The street is lined with buildings and shops, and there are people walking on the sidewalks. The sky is overcast.
m3 [src E04] A flooded street with a crowd of people walking through the water. The street is lined with buildings and shops, and there are trees and vegetation in the background. The sky is overcast.
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. There are no visible buildings or trees in the background.
m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There are trees and vegetation in the background. The sky is overcast.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the train carriages are blue. There are trees and vegetation in the background. The sky is overcast.
m7 [src E09] A group of people, including civilians and soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There are trees and vegetation in the background. The sky is overcast.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a large building that has collapsed. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through a damaged building. The workers are wearing hard hats and safety vests. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
m6 [src E06] A large crowd of people, including rescue workers, is gathered around a damaged building. The building has exposed beams and bricks, and there is debris on the ground. The workers are wearing hard hats and safety vests. The image is from a social media post on Twitter.
m7 [src E07] A car is partially buried under debris from a collapsed building. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
m8 [src E09] A large crowd of rescue workers and civilians are gathered around a damaged building. The building has exposed beams and bricks, and there is debris on the ground. Several workers are using ladders to access the building. The scene is chaotic with people in various positions, some standing, some climbing, and others looking on. The image is from a social media post on Twitter.
m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is chaotic with debris and damaged structures.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `invalid_citation` | no |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m2 [src E02] A burning area with trees and debris on fire is visible in the image. The scene is dark and smoky.
m3 [src E03] Two people are walking through a burnt area with trees and debris on fire. The scene is dark and smoky.
m4 [src E04] A person is standing on a hill with a flashlight, illuminating a burning area with trees and debris on fire. The scene is dark and smoky.
m5 [src E05] A truck with illuminated headlights is driving through a burning area with trees and debris on fire. The scene is dark and smoky.
m6 [src E07] A group of people is standing near a truck on a road, observing a burning area with black smoke in the distance. The scene is outdoors with a field and mountains in the background. The truck has illuminated headlights and is parked on the side of the road. There is no readable text in the image.
m7 [src E08] A person is using a hose to extinguish a fire in a forest. The scene is outdoors with a house and a fence visible. There is no readable text in the image.
m8 [src E09] A large fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible. There is no readable text in the image.
m9 [src E10] A fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible.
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
m2 [src E02] A firefighter is standing on top of a fire truck, observing a large building fire. The fire is consuming the building, and smoke is billowing into the sky. There are cars and a fire truck in the foreground, and the scene is illuminated by the fire's glow and streetlights. The image is taken during the evening or night.
m3 [src E03] A scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime.
m4 [src E05] A night scene of a building fire with smoke. The building is a multi-story brick structure with visible smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the fire's glow and streetlights. The image is taken during the evening or night.
m5 [src E07] A night scene of a building fire with heavy smoke and flames. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
m6 [src E03] A night scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.26 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.1, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.1 (0/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 7 lines / 464 tokens; budget fallbacks 1).
OUTCOMES: invalid_citation=2, partially_correct=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 10
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole with wires, and trees visible. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house and trees visible in the background. The scene is rainy and there is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* invalid_citation | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 10)
  memory about E06: Aerial view of a flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/155; 3:3/231; 4:4/293; 5:5/352; 6:5/352; 7:6/415; 8:7/467; 9:7/467; 10:7/464/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene is rainy and there is a wooden fence and trees visible in the distance. No readable text in the image.
  m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters, a power pole with wires, and trees visible. There is no readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. No readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house and trees visible in the background. The scene is rainy and there is no readable text in the image.
  m6 [src E07] Aerial view of a flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water. No readable text in the image.
  m7 [src E08] A flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.
  m8 [src E06, E07] Aerial view of a flooded area with multiple damaged buildings and debris. A large crane is visible, and a yellow barrier is in the water.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 7 lines / 474 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, wrong_answer_evidence_missing=2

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
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:2/131; 3:2/131; 4:3/196; 5:4/261; 6:4/261; 7:5/333; 8:6/400; 9:7/474; 10:7/474
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are white. There are trees and vegetation in the foreground and background. The sky is overcast.
  m2 [src E02] A flooded street with a minivan partially submerged in water. The street is lined with buildings and shops, and there are people walking on the sidewalks. The sky is overcast.
  m3 [src E04] A flooded street with a crowd of people walking through the water. The street is lined with buildings and shops, and there are trees and vegetation in the background. The sky is overcast.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. There are no visible buildings or trees in the background.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There are trees and vegetation in the background. The sky is overcast.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the train carriages are blue. There are trees and vegetation in the background. The sky is overcast.
  m7 [src E09] A group of people, including civilians and soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There are trees and vegetation in the background. The sky is overcast.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 477 tokens; budget fallbacks 3).
OUTCOMES: correct=2, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a cart attached, passing by a large building that has collapsed. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and civilians are gathered around a damaged building. The building has exposed beams and bricks, and there is debris on the ground. Several workers are using ladders to access the building. The scene is chaotic with people in various positions, some standing, some climbing, and others looking on. The image is from a social media post on Twitter.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/166; 3:3/260; 4:4/335; 5:5/422; 6:6/504; 7:6/487/budget_evict_oldest; 8:6/487; 9:6/506/budget_evict_oldest; 10:6/477/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a large building that has collapsed. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through a damaged building. The workers are wearing hard hats and safety vests. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
  m6 [src E06] A large crowd of people, including rescue workers, is gathered around a damaged building. The building has exposed beams and bricks, and there is debris on the ground. The workers are wearing hard hats and safety vests. The image is from a social media post on Twitter.
  m7 [src E07] A car is partially buried under debris from a collapsed building. The building has exposed beams and bricks, and there is debris on the ground. The image is from a social media post on Twitter.
  m8 [src E09] A large crowd of rescue workers and civilians are gathered around a damaged building. The building has exposed beams and bricks, and there is debris on the ground. Several workers are using ladders to access the building. The scene is chaotic with people in various positions, some standing, some climbing, and others looking on. The image is from a social media post on Twitter.
  m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is chaotic with debris and damaged structures.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 8 lines / 512 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=2, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 10
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* invalid_citation | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: E06
  memory about E06: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  cited memory line(s) that do not exist: E09, E10
  memory about E09: A large fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/50; 2:2/100; 3:3/150; 4:4/208; 5:5/262; 6:5/262; 7:6/351; 8:7/414; 9:8/493; 10:8/512/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A burning area with trees and debris on fire is visible in the image. The scene is dark and smoky.
  m3 [src E03] Two people are walking through a burnt area with trees and debris on fire. The scene is dark and smoky.
  m4 [src E04] A person is standing on a hill with a flashlight, illuminating a burning area with trees and debris on fire. The scene is dark and smoky.
  m5 [src E05] A truck with illuminated headlights is driving through a burning area with trees and debris on fire. The scene is dark and smoky.
  m6 [src E07] A group of people is standing near a truck on a road, observing a burning area with black smoke in the distance. The scene is outdoors with a field and mountains in the background. The truck has illuminated headlights and is parked on the side of the road. There is no readable text in the image.
  m7 [src E08] A person is using a hose to extinguish a fire in a forest. The scene is outdoors with a house and a fence visible. There is no readable text in the image.
  m8 [src E09] A large fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible. There is no readable text in the image.
  m9 [src E10] A fire is burning in a forest at night. Several people are standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The scene is outdoors with trees and smoke visible.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 500 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, wrong_answer_evidence_in_memory=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 1 | evidence in memory (stored at step 1)
  memory about E01: A night scene of a building fire with firefighters and emergency responders. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime. | A night scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime.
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/185; 3:3/256; 4:3/256; 5:4/340; 6:4/340; 7:5/428; 8:6/500; 9:6/500; 10:6/500
FINAL MEMORY:
  m1 [src E01] A night scene of a building fire with firefighters and emergency responders. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  m2 [src E02] A firefighter is standing on top of a fire truck, observing a large building fire. The fire is consuming the building, and smoke is billowing into the sky. There are cars and a fire truck in the foreground, and the scene is illuminated by the fire's glow and streetlights. The image is taken during the evening or night.
  m3 [src E03] A scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime.
  m4 [src E05] A night scene of a building fire with smoke. The building is a multi-story brick structure with visible smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the fire's glow and streetlights. The image is taken during the evening or night.
  m5 [src E07] A night scene of a building fire with heavy smoke and flames. The building is a multi-story brick structure with visible damage. Fire trucks and ladders are present, and there is a crowd of firefighters and paramedics. The scene is illuminated by the fire trucks' lights and streetlights.
  m6 [src E03] A night scene of a building explosion with debris and smoke. There are cars and a fire truck in the foreground, and the scene is illuminated by the explosion's glow and streetlights. The image is taken during the daytime.
```
