# Node 2 (child of node 1)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision tightens three critical gaps in the original strategy:  
1) **Precision in Multi-Modal Prioritization**: Explicitly mandates favoring images/videos with identifiable objects (e.g., "submerged railcars" vs. "vehicles"), reducing ambiguity in downstream QA.  
2) **Dynamic Token Optimization**: Introduces algorithmic criteria for evictions (Jaccard similarity for duplicates, tiered value scoring) rather than relying on arbitrary recency/timestamp order, ensuring critical disaster metadata survives purging.  
3) **Context-Aware Abstraction Replacement**: Forces specificity in retained details (e.g., mapping "chaotic" → "exposed rebar," "smoke" → "blackened timber"), directly addressing past failures in fire/wildfire and hurricane evaluations.  

By codifying these rules, the system now systematically filters noise while preserving forensic-level evidence required for accurate disaster analysis, aligning memory management with real-world operational needs.
- Strategy rationale: The strategy optimizes recall of verifiable, actionable disaster intelligence by favoring sensory-rich inputs (landmarks, object counts) over abstract descriptions. Token constraints force conciseness, ensuring critical details (structural collapses, evacuation sites) dominate memory. Duplicate elimination reduces noise, while eviction rules protect contextually vital information despite limited capacity. Validation steps minimize errors by enforcing specificity and citation accuracy, directly addressing failure modes observed in prior evaluations (e.g., missing evidence citations). This balances efficiency with precision, critical for downstream QA tasks reliant on curated multimodal summaries.
- Change: 1) Added explicit enforcement of `<512 tokens` constraint via pre-commit validation.
- Change: 2) Strengthened duplicate detection criteria (semantic similarity thresholds).
- Change: 3) Clarified eviction tier priorities (structural > infrastructure > rescue ops).
- Change: 4) Revised examples to eliminate ambiguity (e.g., "flooded area" → specific landmark references).
- Change: 5) Integrated stricter keyword uniqueness checks to prevent paraphrased redundancies.

## Memory strategy (`aed8a9b85c25`)

```
Strictly prioritize multi-modal evidence (images/videos with identifiable landmarks/objects) and actionable summaries (numerical counts, categorical labels) using `mX [source]: [Key detail]` format. Enforce <512 tokens via:  
1) **Duplicate removal**: Semantic similarity checks (Jaccard index on keywords) to avoid redundancy.  
2) **Eviction logic**: Replace non-disaster-specific descriptors (e.g., "crowds" → "brick debris"), retain structural/critical infrastructure data, and drop older/contextually lower-priority entries.  
3) **Precision mandates**: Reject vague terms ("destroyed" → "roof caved in"); ensure citations align with stored memory.  
Pre-commit validation enforces template compliance and keyword uniqueness.
```

## Meta harness (`533cdd4a0645`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];` with strict token caps (<512 total). Update logic: 1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., ‘crowds’ → replace with ‘brick debris’), b) Text-only records when richer media exists, c) Older timestamps. Contextual priority tiers during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Prohibit vague terms (‘destroyed’ → ‘roof caved in’). Pre-commit validation ensures template compliance and keyword uniqueness."
```

## Score

**Node score (mean over streams): 0.4** · correct 9/25 · evidence retained 0.64 · abstained 0.24 · budget fallbacks 8

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.3 | 1/5 | 0.6 | 8 lines, 506 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.4 | 6 lines, 494 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.5 | 2/5 | 0.8 | 6 lines, 491 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 494 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 497 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene appears to be affected by a storm or natural disaster.
m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters and a power pole with wires in the background. There is no readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene appears to be affected by a natural disaster.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be affected by a natural disaster.
m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes a body of water and a yellow barrier. There is no readable text in the image.
m7 [src E08] A flooded area with multiple palm trees fallen over, debris on the ground, and a damaged building in the background. The scene appears to be affected by a natural disaster.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a yellow barrier. The scene appears to be a temporary shelter for displaced individuals.
m9 [src E10] A crowd of people is gathered on a street near a damaged building with a fallen roof and debris. The scene appears to be affected by a natural disaster.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are white. The scene is surrounded by trees and vegetation. There is a guardrail in the foreground.
m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and the street is surrounded by buildings and shops. There is a minivan with a yellow stripe on the side parked on the right side of the street.
m3 [src E04] A flooded street with multiple people walking through the water. The water is brown and the street is surrounded by buildings and shops. There is a minivan with a yellow stripe on the side parked on the right side of the street.
m4 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the scene is surrounded by trees and vegetation. There is a boat with a green cover and a group of people in it. The soldiers are wearing life jackets and carrying equipment. The text mentions 'soldiers' and 'rescue' but no readable text is provided.
m5 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the station is surrounded by trees and vegetation. There is a train with a blue and white roof parked on the right side of the station.
m6 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a bucket and a suitcase. The water is brown and the scene is surrounded by trees and vegetation. There is a building with a yellow sign in the background. The text mentions 'flooded area' and 'rescue' but no readable text is provided.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | Rubble | `partially_correct` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m4 [src E04] A woman is riding a tricycle with a cart attached, passing by a large pile of rubble from a collapsed building. The building has a yellow facade with visible cracks and damage. There are no readable texts in the image.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, through a damaged building. The building has a white facade and debris is scattered around. The workers are wearing hard hats and safety gear. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
m6 [src E06] A large crowd of people is gathered in a city square, with debris scattered around. The scene is chaotic, with smoke and dust in the air. The image is taken from an aerial perspective, showing multiple buildings and a tree in the foreground. The crowd appears to be rescue workers and civilians working together to clear the debris and search for survivors.
m7 [src E07] A car is parked in front of a heavily damaged building, with debris surrounding it. The building has a yellow facade and visible cracks. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
m8 [src E08] A large building is being demolished, with a yellow excavator and debris scattered around. There are rescue workers wearing hard hats and safety gear, including a firefighter. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
m9 [src E10] A dog is searching for survivors in a collapsed building, with debris scattered around. There are clothes and a red coat on the ground. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees and vegetation | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m5 [src E05] A truck with illuminated headlights is driving through a burning area with a mountain in the background. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
m6 [src E06] A large fire is burning in the distance, with flames visible against a dark sky. The fire is consuming trees and vegetation, and there is smoke in the air. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
m7 [src E07] A group of people is standing near a truck, observing a large fire burning in the distance. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
m9 [src E09] A large fire is burning in the forest at night, with flames visible against a dark sky. There are people standing near a truck, observing the fire. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
m10 [src E10] A firefighter is on top of a fire engine, extinguishing a large fire in the forest at night. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A night scene of a building fire with firefighters and emergency vehicles. The building has multiple fire escapes and a sign indicating '1247' and '1248' streets. There are several firefighters in yellow helmets and reflective vests, and an American flag is visible. The scene is chaotic with smoke and lights from the fire trucks.
m2 [src E02] A firefighter is standing on top of a fire truck, looking at a building on fire. The scene includes a fire truck, a car, and a tree. The sky is visible with a moon. There is readable text on the fire truck that says 'E-14'.
m3 [src E03] A scene of a vehicle explosion with debris scattered around. There is a fire burning in the background, and smoke is rising. A sign with the text 'E-14' is visible on a fire truck. The sky is visible with a moon.
m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building has multiple windows and a sign with the text 'E-14' on a fire truck. The sky is visible with a moon.
m5 [src E07] A night scene of a building fire with black smoke and flames. The building has a sign with the text 'E-14' on a fire truck. There is a fire hose on the ground and a yellow tape around the area. The sky is visible with a moon.
m6 [src E08] A night scene of a building explosion with black smoke and debris. There are several people in military uniforms, a fire burning in the background, and a sign with the text 'E-14' on a fire truck. The sky is visible with a moon.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.4 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.5, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 8 lines / 506 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters and a power pole with wires in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be affected by a natural disaster.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/144; 3:3/219; 4:4/285; 5:5/340; 6:5/340; 7:6/406; 8:7/467; 9:7/448/budget_evict_oldest; 10:8/506
FINAL MEMORY:
  m2 [src E02] A police car with its lights on is parked on a road with a fallen power pole and wires in the background. The scene appears to be affected by a storm or natural disaster.
  m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the floodwaters and a power pole with wires in the background. There is no readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene appears to be affected by a natural disaster.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be affected by a natural disaster.
  m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes a body of water and a yellow barrier. There is no readable text in the image.
  m7 [src E08] A flooded area with multiple palm trees fallen over, debris on the ground, and a damaged building in the background. The scene appears to be affected by a natural disaster.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a yellow barrier. The scene appears to be a temporary shelter for displaced individuals.
  m9 [src E10] A crowd of people is gathered on a street near a damaged building with a fallen roof and debris. The scene appears to be affected by a natural disaster.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 6 lines / 494 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: flooded | evidence in memory (stored at step 4)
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/67; 2:2/139; 3:2/139; 4:3/212; 5:3/212; 6:3/212; 7:4/317; 8:5/390; 9:6/494; 10:6/494
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are white. The scene is surrounded by trees and vegetation. There is a guardrail in the foreground.
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and the street is surrounded by buildings and shops. There is a minivan with a yellow stripe on the side parked on the right side of the street.
  m3 [src E04] A flooded street with multiple people walking through the water. The water is brown and the street is surrounded by buildings and shops. There is a minivan with a yellow stripe on the side parked on the right side of the street.
  m4 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the scene is surrounded by trees and vegetation. There is a boat with a green cover and a group of people in it. The soldiers are wearing life jackets and carrying equipment. The text mentions 'soldiers' and 'rescue' but no readable text is provided.
  m5 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the station is surrounded by trees and vegetation. There is a train with a blue and white roof parked on the right side of the station.
  m6 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a bucket and a suitcase. The water is brown and the scene is surrounded by trees and vegetation. There is a building with a yellow sign in the background. The text mentions 'flooded area' and 'rescue' but no readable text is provided.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.5 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 491 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=1, correct=2, partially_correct=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* partially_correct | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: Rubble | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a tricycle with a cart attached, passing by a large pile of rubble from a collapsed building. The building has a yellow facade with visible cracks and damage. There are no readable texts in the image.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
  evaluator: supported - The evidence states that the primary material of the debris is bricks, which is consistent with the answer given.
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a collapsed building, with debris scattered around. There are clothes and a red coat on the ground. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/95; 2:2/183; 3:3/272; 4:4/345; 5:5/436; 6:5/437/budget_evict_oldest; 7:6/512; 8:6/505/budget_evict_oldest; 9:6/505; 10:6/491/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A woman is riding a tricycle with a cart attached, passing by a large pile of rubble from a collapsed building. The building has a yellow facade with visible cracks and damage. There are no readable texts in the image.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, through a damaged building. The building has a white facade and debris is scattered around. The workers are wearing hard hats and safety gear. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
  m6 [src E06] A large crowd of people is gathered in a city square, with debris scattered around. The scene is chaotic, with smoke and dust in the air. The image is taken from an aerial perspective, showing multiple buildings and a tree in the foreground. The crowd appears to be rescue workers and civilians working together to clear the debris and search for survivors.
  m7 [src E07] A car is parked in front of a heavily damaged building, with debris surrounding it. The building has a yellow facade and visible cracks. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
  m8 [src E08] A large building is being demolished, with a yellow excavator and debris scattered around. There are rescue workers wearing hard hats and safety gear, including a firefighter. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.
  m9 [src E10] A dog is searching for survivors in a collapsed building, with debris scattered around. There are clothes and a red coat on the ground. The scene is chaotic, with smoke and dust in the air. The image is taken during the day.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 494 tokens; budget fallbacks 4).
OUTCOMES: correct=3, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 7
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in the forest at night, with flames visible against a dark sky. There are people standing near a truck, observing the fire. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/149; 3:3/219; 4:4/300; 5:5/372; 6:6/458; 7:6/483/budget_evict_oldest; 8:6/480/budget_evict_oldest; 9:6/496/budget_evict_oldest; 10:6/494/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A truck with illuminated headlights is driving through a burning area with a mountain in the background. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
  m6 [src E06] A large fire is burning in the distance, with flames visible against a dark sky. The fire is consuming trees and vegetation, and there is smoke in the air. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
  m7 [src E07] A group of people is standing near a truck, observing a large fire burning in the distance. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke. The sky is hazy, and there is smoke in the air. The image is labeled as a social media photo from Twitter.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
  m9 [src E09] A large fire is burning in the forest at night, with flames visible against a dark sky. There are people standing near a truck, observing the fire. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.
  m10 [src E10] A firefighter is on top of a fire engine, extinguishing a large fire in the forest at night. The sky is hazy, and there is smoke in the air. The fire is consuming trees and vegetation, with visible flames and smoke.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 6 lines / 497 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A night scene of a building fire with firefighters and emergency vehicles. The building has multiple fire escapes and a sign indicating '1247' and '1248' streets. There are several firefighters in yellow helmets and reflective vests, and an American flag is visible. The scene is chaotic with smoke and lights from the fire trucks.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* unnecessary_abstention | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 3)
  memory about E03: A scene of a vehicle explosion with debris scattered around. There is a fire burning in the background, and smoke is rising. A sign with the text 'E-14' is visible on a fire truck. The sky is visible with a moon.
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/100; 2:2/184; 3:3/262; 4:3/262; 5:4/334; 6:4/334; 7:5/417; 8:6/497; 9:6/497; 10:6/497
FINAL MEMORY:
  m1 [src E01] A night scene of a building fire with firefighters and emergency vehicles. The building has multiple fire escapes and a sign indicating '1247' and '1248' streets. There are several firefighters in yellow helmets and reflective vests, and an American flag is visible. The scene is chaotic with smoke and lights from the fire trucks.
  m2 [src E02] A firefighter is standing on top of a fire truck, looking at a building on fire. The scene includes a fire truck, a car, and a tree. The sky is visible with a moon. There is readable text on the fire truck that says 'E-14'.
  m3 [src E03] A scene of a vehicle explosion with debris scattered around. There is a fire burning in the background, and smoke is rising. A sign with the text 'E-14' is visible on a fire truck. The sky is visible with a moon.
  m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building has multiple windows and a sign with the text 'E-14' on a fire truck. The sky is visible with a moon.
  m5 [src E07] A night scene of a building fire with black smoke and flames. The building has a sign with the text 'E-14' on a fire truck. There is a fire hose on the ground and a yellow tape around the area. The sky is visible with a moon.
  m6 [src E08] A night scene of a building explosion with black smoke and debris. There are several people in military uniforms, a fire burning in the background, and a sign with the text 'E-14' on a fire truck. The sky is visible with a moon.
```
