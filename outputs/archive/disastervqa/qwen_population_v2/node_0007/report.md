# Node 7 (child of node 1)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised harness explicitly mandates disaster-category tagging and prioritizes retaining disaster-specific features during eviction, addressing gaps in earlier versions where critical details (e.g., railways in floods, structural materials in earthquakes) were lost due to ambiguous guidelines. Adding `[disaster-type]` tags ensures metadata alignment with downstream QA tasks, reducing ambiguity in feature categorization. Restricting summarizations to *actionable* details (e.g., “submerged auto-rickshaw” instead of generic “vehicles”) sharpens relevance. Token limits force deliberate filtering, mitigating redundancy issues observed in fire/flood streams. Testing should validate improved recall rates for disaster-specific queries (e.g., E04’s missing railway data in floods) and reduced invalid citations tied to unstructured abstractions.
- Strategy rationale: This strategy optimizes memory efficiency by focusing on high-value visual data critical for downstream QA tasks. Structured templates ensure clarity and reduce ambiguity, enabling faster retrieval of factual details (e.g., object counts, disaster types). Token constraints force summarization, aligning with real-world edge computing limitations. Eviction policies safeguard disaster-specific clues essential for accurate answers, while keyword-based deduplication minimizes redundancy. Vague abstractions hinder precision, so explicit descriptions improve validation accuracy.
- Change: 1. Clarified "actionable summaries" to include explicit metrics (e.g., object counts, event identifiers) instead of general keywords.
- Change: 2. Emphasized deletion of redundant entries *during updates*, not just post-processing, to enforce proactive maintenance within token budgets.
- Change: 3. Added explicit examples for disaster-critical features (collapses, fires) and contextual landmarks (vehicles, infrastructure) to guide implementation.
- Change: 4. Strengthened emphasis on tagging memories with disaster categories (e.g., `[wildfire]`) to enable filtered analysis later.
- Change: 5. Replaced generic "low-value text-only records" with specific criteria: retain only if paired with actionable metadata (e.g., timestamps linked to event triggers).

## Memory strategy (`e3693a6d7108`)

```
Prioritize storing multi-modal, high-evidence content (images/videos with distinct landmarks/objects) via structured templates (`mX [source]: Key details...`). Retain actionable summaries (object counts, event identifiers) and enforce strict token limits (<512). Discard redundant entries during updates. Preserve disaster-critical features (e.g., structural collapses, fire sources) and contextual landmarks (e.g., vehicle types) during eviction. Tag memories with disaster categories (e.g., `[wildfire]`). Avoid vague terms—replace "chaotic" with specifics like "falling bricks." Validate template consistency pre-commit.
```

## Meta harness (`a012d2e6b872`)

```
"Optimize memory strategy by prioritizing multi-modal, high-evidence content (e.g., images/videos with clear landmarks/objects) and retaining only actionable summaries (e.g., object counts, key events) while enforcing strict token limits (<512). Use structured templates (`mX [source]: Key details...`) to ensure concise storage. For each update, compare new content against existing memory to avoid redundancy. During eviction, **retain disaster-specific features** (structural collapses, fire sources, submerged infrastructure) and **contextual landmarks** (vehicle types, infrastructure damage). Explicitly tag memories with disaster categories (e.g., `mX [wildfire]`). Avoid vague abstractions (e.g., ‘chaotic’ → ‘falling bricks’). Validate template consistency before commits."
```

## Score

**Node score (mean over streams): 0.34** · correct 8/25 · evidence retained 0.72 · abstained 0.2 · budget fallbacks 11

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.3 | 1/5 | 0.6 | 7 lines, 479 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 501 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 501 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 466 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 467 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded street | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and a hillside with houses in the background. The scene is outdoors with trees and a body of water visible.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with trees and a body of water visible.
m6 [src E07] A flooded street with a damaged house, a fallen tree, and debris in the water. A yellow barrier is visible in the water. There is no readable text in the image.
m7 [src E08] A flooded street with multiple fallen palm trees and debris. A damaged house and a fallen tree are visible in the background. There is no readable text in the image.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a cup. The scene is crowded with people, and a sign with the American Red Cross logo is visible. The shelter appears to be a temporary accommodation for displaced individuals.
m9 [src E10] m9 [src E10 @2017-09-19 20:20 UTC] A large building has collapsed, with debris scattered on the ground. People are gathered around the scene, taking photos and observing. There is no readable text in the image.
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
m4 [src E04] A flooded street with people wading through the water. The water level is high, and the street is lined with buildings and shops. No readable text is present in the image.
m5 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is chaotic with debris floating in the water.
m6 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. The scene is chaotic with debris floating in the water.
m7 [src E07] E07: A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the soldiers, and they are using a boat to transport the civilians. The scene is chaotic with debris floating in the water.
m8 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is lined with buildings and trees. No readable text is present in the image.
m9 [src E09] E09: A group of people, including adults and children, are wading through a flooded street. They are carrying items such as a baby in a basin and a suitcase. The water level is high, and the street is lined with trees and buildings. No readable text is present in the image.
m10 [src E10] E10: A flooded street with a car partially submerged in water. People are standing on the bridge, some holding umbrellas. There is readable text on the wall, but it is not legible.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `invalid_citation` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a building that has collapsed. The building has large cracks and debris is scattered around. There are no readable texts in the image.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through the debris of a collapsed building. The workers are wearing helmets and carrying tools. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
m6 [src E06] Aerial view of a building collapse scene with a large crowd of rescue workers and onlookers. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
m7 [src E07] A silver car is partially buried under the rubble of a collapsed building. The building has significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
m8 [src E08] A social media photo from Twitter shows a scene of a building collapse. An excavator is working on the debris, and rescue workers are present. The image is taken during the day, and there are trees visible in the background.
m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red coat on the ground. The scene is illuminated by natural light, and there are trees visible in the background.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Trees and vegetation | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m5 [src E05] A truck with illuminated headlights is driving towards a wildfire. The sky is hazy with smoke, and the fire is burning trees and vegetation. The truck is likely a fire truck or a rescue vehicle.
m6 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and smoke is filling the air. A large house with a dark roof is in the foreground, with a vineyard in the foreground. There is no readable text in the image.
m7 [src E07] A group of people is standing near a truck, observing a wildfire burning in the distance. The sky is hazy with smoke, and a large house with a dark roof is visible in the foreground. A vineyard is in the foreground, and a blue car is parked on the left side of the image. There is no readable text in the image.
m8 [src E08] A firefighter is using a hose to extinguish a wildfire burning in a forest. The fire is consuming trees and vegetation, and smoke is filling the air. A house with a dark roof is visible in the background.
m9 [src E09] A wildfire is burning trees at night, with flames and smoke. People are standing near a police car with lights on, watching the fire. The sky is dark and hazy.
m10 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning in a residential area. Flames are visible, and smoke is filling the air. A house with a dark roof is in the background. There is no readable text in the image.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m2 [src E02] A firefighter stands on top of a fire truck during a building fire. The fire is large and intense, with smoke and flames visible. There are several fire trucks and emergency vehicles present. The text on the fire truck reads 'E-14'.
m3 [src E03] A vehicle is on fire with black smoke rising. There are debris and rubble around, including a white object with a green stripe. A white van is parked nearby. The text on the white van reads '1247 22'.
m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
m5 [src E06] A night scene of a building fire with black smoke rising from the top floor. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
m6 [src E08] A night scene of a building explosion with black smoke rising. There are several vehicles, including a car on fire, and a man in military uniform standing in the foreground. The text on the sign reads '1247' and '1247 22'.
m7 [src E10] A night scene of a building fire with black smoke rising. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.34 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 479 tokens; budget fallbacks 2).
OUTCOMES: correct=1, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded street | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded street with vehicles on it, indicating a residential area affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with trees and a body of water visible.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/158; 3:3/218; 4:4/290; 5:5/347; 6:5/347; 7:6/410; 8:7/470; 9:7/469/budget_evict_oldest; 10:7/479/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and a hillside with houses in the background. The scene is outdoors with trees and a body of water visible.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with trees and a body of water visible.
  m6 [src E07] A flooded street with a damaged house, a fallen tree, and debris in the water. A yellow barrier is visible in the water. There is no readable text in the image.
  m7 [src E08] A flooded street with multiple fallen palm trees and debris. A damaged house and a fallen tree are visible in the background. There is no readable text in the image.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and a cup. The scene is crowded with people, and a sign with the American Red Cross logo is visible. The shelter appears to be a temporary accommodation for displaced individuals.
  m9 [src E10] m9 [src E10 @2017-09-19 20:20 UTC] A large building has collapsed, with debris scattered on the ground. People are gathered around the scene, taking photos and observing. There is no readable text in the image.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 501 tokens; budget fallbacks 2).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 9
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. The scene is chaotic with debris floating in the water.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is lined with buildings and trees. No readable text is present in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: E10: A flooded street with a car partially submerged in water. People are standing on the bridge, some holding umbrellas. There is readable text on the wall, but it is not legible.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/74; 2:2/146; 3:3/244; 4:4/307; 5:5/372; 6:6/437; 7:6/444/budget_evict_oldest; 8:7/509; 9:6/429/budget_evict_oldest; 10:7/501
FINAL MEMORY:
  m4 [src E04] A flooded street with people wading through the water. The water level is high, and the street is lined with buildings and shops. No readable text is present in the image.
  m5 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is chaotic with debris floating in the water.
  m6 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. The scene is chaotic with debris floating in the water.
  m7 [src E07] E07: A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the soldiers, and they are using a boat to transport the civilians. The scene is chaotic with debris floating in the water.
  m8 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is lined with buildings and trees. No readable text is present in the image.
  m9 [src E09] E09: A group of people, including adults and children, are wading through a flooded street. They are carrying items such as a baby in a basin and a suitcase. The water level is high, and the street is lined with trees and buildings. No readable text is present in the image.
  m10 [src E10] E10: A flooded street with a car partially submerged in water. People are standing on the bridge, some holding umbrellas. There is readable text on the wall, but it is not legible.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 501 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a trailer attached, passing by a building that has collapsed. The building has large cracks and debris is scattered around. There are no readable texts in the image.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* invalid_citation | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A social media photo from Twitter shows a scene of a building collapse. An excavator is working on the debris, and rescue workers are present. The image is taken during the day, and there are trees visible in the background.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:2/182; 3:3/263; 4:4/330; 5:5/427; 6:5/426/budget_evict_oldest; 7:5/439/budget_evict_oldest; 8:6/512; 9:6/512; 10:6/501/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a building that has collapsed. The building has large cracks and debris is scattered around. There are no readable texts in the image.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through the debris of a collapsed building. The workers are wearing helmets and carrying tools. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
  m6 [src E06] Aerial view of a building collapse scene with a large crowd of rescue workers and onlookers. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
  m7 [src E07] A silver car is partially buried under the rubble of a collapsed building. The building has significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, and there are power lines visible in the foreground. The image is taken during the day, and there are trees visible in the background.
  m8 [src E08] A social media photo from Twitter shows a scene of a building collapse. An excavator is working on the debris, and rescue workers are present. The image is taken during the day, and there are trees visible in the background.
  m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red coat on the ground. The scene is illuminated by natural light, and there are trees visible in the background.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 466 tokens; budget fallbacks 3).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 8
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  cited memory line(s) that do not exist: E09
  memory about E09: A wildfire is burning trees at night, with flames and smoke. People are standing near a police car with lights on, watching the fire. The sky is dark and hazy.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/88; 2:2/137; 3:3/199; 4:4/256; 5:5/325; 6:6/405; 7:7/504; 8:7/488/budget_evict_oldest; 9:7/503/budget_evict_oldest; 10:6/466/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A truck with illuminated headlights is driving towards a wildfire. The sky is hazy with smoke, and the fire is burning trees and vegetation. The truck is likely a fire truck or a rescue vehicle.
  m6 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and smoke is filling the air. A large house with a dark roof is in the foreground, with a vineyard in the foreground. There is no readable text in the image.
  m7 [src E07] A group of people is standing near a truck, observing a wildfire burning in the distance. The sky is hazy with smoke, and a large house with a dark roof is visible in the foreground. A vineyard is in the foreground, and a blue car is parked on the left side of the image. There is no readable text in the image.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire burning in a forest. The fire is consuming trees and vegetation, and smoke is filling the air. A house with a dark roof is visible in the background.
  m9 [src E09] A wildfire is burning trees at night, with flames and smoke. People are standing near a police car with lights on, watching the fire. The sky is dark and hazy.
  m10 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning in a residential area. Flames are visible, and smoke is filling the air. A house with a dark roof is in the background. There is no readable text in the image.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 467 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 10
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A vehicle is on fire with black smoke rising. There are debris and rubble around, including a white object with a green stripe. A white van is parked nearby. The text on the white van reads '1247 22'.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A night scene of a building fire with black smoke rising from the top floor. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/90; 2:2/168; 3:3/245; 4:3/245; 5:4/322; 6:5/400; 7:5/400; 8:6/483; 9:6/483; 10:6/467/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A firefighter stands on top of a fire truck during a building fire. The fire is large and intense, with smoke and flames visible. There are several fire trucks and emergency vehicles present. The text on the fire truck reads 'E-14'.
  m3 [src E03] A vehicle is on fire with black smoke rising. There are debris and rubble around, including a white object with a green stripe. A white van is parked nearby. The text on the white van reads '1247 22'.
  m4 [src E05] A night scene of a building fire with smoke rising from the top floor. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
  m5 [src E06] A night scene of a building fire with black smoke rising from the top floor. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
  m6 [src E08] A night scene of a building explosion with black smoke rising. There are several vehicles, including a car on fire, and a man in military uniform standing in the foreground. The text on the sign reads '1247' and '1247 22'.
  m7 [src E10] A night scene of a building fire with black smoke rising. The building is a multi-story brick structure with several windows visible. The text on the sign reads '1247' and '1247 22'.
```
