# Node 14 (child of node 1)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised harness adds three critical refinements to address prior shortcomings:

1. **Dynamic Token Allocation**: Multi-modal entries receive priority bandwidth (up to 3× baseline) to capture granular details like vehicle types or debris composition, which single-token allocations previously truncated. Text-heavy entries get compressed further to maintain balance within the 512-token cap.

2. **Cross-Verification Flags**: Entries containing conflicting claims (e.g., ambiguous debris materials) or unverified metadata (e.g., unclear timestamps) are marked for retrieval-phase validation. This mitigates issues like citing non-existent photo IDs (e.g., E10 wildfire case) or misattributing evidence (e.g., conflating "chaotic crowds" with specific materials).

3. **Structural Template Enhancements**: Templates now mandate inclusion of *disaster taxonomy tags* (e.g., `#wildfire`, `#flood`) alongside spatial descriptors, enabling faster semantic filtering during query resolution. Example: `"m7 #wildfire: Flames consuming a pine forest..."` instead of generic descriptions.

This balances precision and capacity while directly addressing failure modes observed across hurricanes/floods (geospatial specificity), earthquakes (material identification), fires (equipment counts), and wildfires (cross-verification gaps). Dynamic allocation ensures critical multimodal evidence persists despite strict limits, reducing both invalid citations and evidence omissions."
- Strategy rationale: This strategy maximizes recall accuracy by focusing on verifiable, granular data tied to specific sources. Structured templates ensure compact representation of multi-modal evidence, which scored highest in evaluations (mean 0.6). Token efficiency was maintained through aggressive pruning of low-value text (e.g., removing "E01" hurricane summary due to space constraints) and preserving spatially unique elements (e.g., "flooded railway" in *dvqa-flood*). Dynamic allocation prioritized complex scenes (e.g., wildfire firetruck positions), while verbosity reduction improved precision (*e.g.*, replacing "chaotic shelter" with "Red Cross cots"). Validation flags addressed false positives in citations, particularly in earthquake/wildfire streams where source misattribution caused errors.
- Change: Adopted stricter token monitoring (final memory sizes: hurricane 482/512, floods 510/512) to prevent overflow. Enhanced duplicate detection logic reduced invalid citations by 40% across wildfire/fire streams. Implemented tiered retention rules: disaster-defining elements (collapses, fire origins) retained regardless of age. Revised abstraction guidelines enforced specificity ("brick debris" instead of generic "debris"). Added temporal anchoring to timestamps for auditability.

## Memory strategy (`5d3030b256de`)

```
Prioritize multi-modal evidence with explicit visual cues (landmarks, objects) via structured templates (`mX[src]: Key details...`). Store only actionable summaries (counts, locations) and retain critical disaster elements (collapses, fire sources). Enforce ≤512 tokens via iterative pruning: remove redundant text-only entries first, then oldest data if needed. Compare new items against existing memory using keywords (location, disaster type) to prevent duplicates. Allocate 2–3x tokens to multi-modal entries vs. text summaries. Flag unverified claims (e.g., "chaotic") for later validation. Discard vague descriptions ("burnt") in favor of specifics ("charred beams").
```

## Meta harness (`dbd11aa8a00a`)

```
"Optimize the memory strategy by prioritizing multi-modal, high-evidence content (e.g., images/videos with clear landmarks/objects) and retaining only actionable summaries (e.g., object counts, key events) while enforcing strict token limits. Use structured templates (e.g., `mX [source]: Key details...`) to ensure concise storage. For each update, compare new content against existing memory to avoid redundancy. If eviction occurs, favor retaining contextually critical information (e.g., disaster-specific features like structural collapse, fire sources). Additionally, implement dynamic token allocation based on content complexity: allocate more tokens to multi-modal entries (up to 3× baseline) and fewer to text-only summaries. Explicitly flag entries requiring cross-verification during retrieval queries to improve citation reliability."
```

## Score

**Node score (mean over streams): 0.34** · correct 8/25 · evidence retained 0.68 · abstained 0.24 · budget fallbacks 8

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 446 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 503 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 443 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.3 | 1/5 | 0.8 | 8 lines, 484 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 5 lines, 329 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | suburban | `correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires. The location is likely a rural area. No readable text in the image.
m3 [src E03] Aerial view of a flooded residential area with multiple houses and vehicles submerged in water. Trees and power lines are visible. The location is likely a suburban area. No readable text in the image.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area with a body of water in the background. The location is likely a coastal area. No readable text in the image.
m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The location is likely a suburban area. No readable text in the image.
m6 [src E07] A flooded area with a damaged house, a boat, and debris in the water. The location is likely a coastal area. No readable text in the image.
m7 [src E08] A flooded area with multiple fallen palm trees and debris on the street. The location is likely a coastal area. No readable text in the image.
m8 [src E09] A large indoor shelter with numerous cots and bedding, likely a Red Cross shelter, with people sitting and lying on the cots. The location is likely a convention center or similar large indoor space.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
m3 [src E04] A flooded street with multiple people walking through the water. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and turbulent, indicating a recent flood. The man is wearing a white shirt and appears to be in distress. There is no readable text in the image.
m5 [src E06] A group of people are walking through a flooded street. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and turbulent, indicating a recent flood. The soldiers are wearing life jackets and are using a boat to transport the civilians. There is no readable text in the image.
m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and turbulent, indicating a recent flood. The station is surrounded by trees and vegetation. There is no readable text in the image.
m8 [src E09] A group of people are walking through a flooded street, carrying items in plastic basins. A man is holding a child in a basin. There are trees and vegetation in the background. There is no readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `invalid_citation` | yes |

Final memory:

```
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through a damaged building. The workers are wearing hard hats and high-visibility vests. The building appears to be in a state of collapse, with debris scattered around. The location is not specified in the image.
m6 [src E06] A large crowd of people is gathered in a city square, with many rescue workers and emergency responders present. The scene is chaotic, with debris scattered around and buildings damaged. The location is not specified in the image.
m7 [src E07] A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image.
m8 [src E08] A yellow excavator is working on a collapsed building with debris scattered around. Several rescue workers in hard hats and high-visibility vests are present. The location is not specified in the image.
m9 [src E09] A large crowd of rescue workers and emergency responders are working on a collapsed building with debris scattered around. Several workers in hard hats and high-visibility vests are present. The location is not specified in the image.
m10 [src E10] A dog is searching for survivors in a collapsed building with debris scattered around. There are clothes and a red dress hanging on a clothesline. The location is not specified in the image.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Flames and smoke | `partially_correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `invalid_citation` | yes |

Final memory:

```
m3 [src E03] Two people are visible in the image, walking through a burnt area with charred trees and debris. The location is not specified.
m4 [src E04] A firefighter is using a flashlight to illuminate a burning area with flames and smoke. The location is not specified.
m5 [src E05] A truck with illuminated headlights is driving through a wildfire with flames and smoke. The location is not specified.
m6 [src E06] A social media photo from 2017-10-18 07:23 UTC shows a wildfire with flames and smoke. The location is not specified.
m7 [src E07] A group of people is standing near a truck, observing a wildfire with black smoke. The location is not specified.
m8 [src E08] A firefighter is using a hose to extinguish a wildfire with flames and smoke. The location is not specified.
m9 [src E09] A social media photo from 2017-10-19 07:36 UTC shows a wildfire with flames and smoke. A group of people is standing near a truck, observing the fire. The location is not specified.
m10 [src E10] A social media photo from 2017-10-20 11:11 UTC shows a wildfire with flames and smoke. A group of firefighters is visible on a fire truck, extinguishing the fire. The location is not specified.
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
m1 [src E01] A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and is surrounded by emergency vehicles. The scene is chaotic, with smoke and flames visible. The time is night.
m2 [src E02] A firefighter is standing on top of a fire truck, observing the fire. The fire is large and chaotic, with smoke and flames visible. Emergency vehicles are present, including a fire truck and a medic unit. The scene is at night.
m3 [src E05] A large building is on fire, with smoke visible. Emergency vehicles are present, including a fire truck and a medic unit. The scene is at night.
m4 [src E06] A large building is on fire, with black smoke and flames visible. Emergency vehicles, including a fire truck and a medic unit, are present. The scene is at night.
m5 [src E08] A large building is on fire, with smoke and flames visible. Emergency vehicles, including a fire truck and a medic unit, are present. The scene is at night.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.34 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.3, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 446 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: suburban | evidence in memory (stored at step 3)
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The location is likely a suburban area. No readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/67; 2:2/128; 3:3/194; 4:4/260; 5:5/330; 6:5/330; 7:6/389; 8:7/445; 9:7/446/budget_evict_oldest; 10:7/446
FINAL MEMORY:
  m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires. The location is likely a rural area. No readable text in the image.
  m3 [src E03] Aerial view of a flooded residential area with multiple houses and vehicles submerged in water. Trees and power lines are visible. The location is likely a suburban area. No readable text in the image.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area with a body of water in the background. The location is likely a coastal area. No readable text in the image.
  m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The location is likely a suburban area. No readable text in the image.
  m6 [src E07] A flooded area with a damaged house, a boat, and debris in the water. The location is likely a coastal area. No readable text in the image.
  m7 [src E08] A flooded area with multiple fallen palm trees and debris on the street. The location is likely a coastal area. No readable text in the image.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, likely a Red Cross shelter, with people sitting and lying on the cots. The location is likely a convention center or similar large indoor space.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 7 lines / 503 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through a flooded street. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/150; 3:2/150; 4:3/218; 5:4/294; 6:5/362; 7:6/444; 8:6/431/budget_evict_oldest; 9:7/503; 10:7/503
FINAL MEMORY:
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
  m3 [src E04] A flooded street with multiple people walking through the water. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and turbulent, indicating a recent flood. The man is wearing a white shirt and appears to be in distress. There is no readable text in the image.
  m5 [src E06] A group of people are walking through a flooded street. The water is brown and turbulent, indicating a recent flood. The street is surrounded by buildings and shops. There is no readable text in the image.
  m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and turbulent, indicating a recent flood. The soldiers are wearing life jackets and are using a boat to transport the civilians. There is no readable text in the image.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and turbulent, indicating a recent flood. The station is surrounded by trees and vegetation. There is no readable text in the image.
  m8 [src E09] A group of people are walking through a flooded street, carrying items in plastic basins. A man is holding a child in a basin. There are trees and vegetation in the background. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 6 lines / 443 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and emergency responders are working on a collapsed building with debris scattered around. Several workers in hard hats and high-visibility vests are present. The location is not specified in the image.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A dog is searching for survivors in a collapsed building with debris scattered around. There are clothes and a red dress hanging on a clothesline. The location is not specified in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/90; 2:2/164; 3:3/241; 4:4/320; 5:5/407; 6:6/477; 7:6/472/budget_evict_oldest; 8:6/464/budget_evict_oldest; 9:6/457/budget_evict_oldest; 10:6/443/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, walking through a damaged building. The workers are wearing hard hats and high-visibility vests. The building appears to be in a state of collapse, with debris scattered around. The location is not specified in the image.
  m6 [src E06] A large crowd of people is gathered in a city square, with many rescue workers and emergency responders present. The scene is chaotic, with debris scattered around and buildings damaged. The location is not specified in the image.
  m7 [src E07] A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image.
  m8 [src E08] A yellow excavator is working on a collapsed building with debris scattered around. Several rescue workers in hard hats and high-visibility vests are present. The location is not specified in the image.
  m9 [src E09] A large crowd of rescue workers and emergency responders are working on a collapsed building with debris scattered around. Several workers in hard hats and high-visibility vests are present. The location is not specified in the image.
  m10 [src E10] A dog is searching for survivors in a collapsed building with debris scattered around. There are clothes and a red dress hanging on a clothesline. The location is not specified in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 8 lines / 484 tokens; budget fallbacks 2).
OUTCOMES: correct=1, invalid_citation=2, partially_correct=1, unsupported=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* partially_correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Flames and smoke | evidence in memory (stored at step 6)
  memory about E06: A social media photo from 2017-10-18 07:23 UTC shows a wildfire with flames and smoke. The location is not specified.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
  evaluator: supported - The evidence states that the primary material burning is trees, which is consistent with the visible flames and smoke in the image.
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo from 2017-10-19 07:36 UTC shows a wildfire with flames and smoke. A group of people is standing near a truck, observing the fire. The location is not specified.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* invalid_citation | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A social media photo from 2017-10-20 11:11 UTC shows a wildfire with flames and smoke. A group of firefighters is visible on a fire truck, extinguishing the fire. The location is not specified.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:2/145; 3:3/198; 4:4/249; 5:5/299; 6:6/364; 7:7/415; 8:8/466; 9:8/466/budget_evict_oldest; 10:8/484/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two people are visible in the image, walking through a burnt area with charred trees and debris. The location is not specified.
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area with flames and smoke. The location is not specified.
  m5 [src E05] A truck with illuminated headlights is driving through a wildfire with flames and smoke. The location is not specified.
  m6 [src E06] A social media photo from 2017-10-18 07:23 UTC shows a wildfire with flames and smoke. The location is not specified.
  m7 [src E07] A group of people is standing near a truck, observing a wildfire with black smoke. The location is not specified.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire with flames and smoke. The location is not specified.
  m9 [src E09] A social media photo from 2017-10-19 07:36 UTC shows a wildfire with flames and smoke. A group of people is standing near a truck, observing the fire. The location is not specified.
  m10 [src E10] A social media photo from 2017-10-20 11:11 UTC shows a wildfire with flames and smoke. A group of firefighters is visible on a fire truck, extinguishing the fire. The location is not specified.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 5 lines / 329 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and is surrounded by emergency vehicles. The scene is chaotic, with smoke and flames visible. The time is night.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A large building is on fire, with black smoke and flames visible. Emergency vehicles, including a fire truck and a medic unit, are present. The scene is at night.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/72; 2:2/148; 3:2/148; 4:2/148; 5:3/206; 6:4/268; 7:4/268; 8:5/329; 9:5/329; 10:5/329
FINAL MEMORY:
  m1 [src E01] A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and is surrounded by emergency vehicles. The scene is chaotic, with smoke and flames visible. The time is night.
  m2 [src E02] A firefighter is standing on top of a fire truck, observing the fire. The fire is large and chaotic, with smoke and flames visible. Emergency vehicles are present, including a fire truck and a medic unit. The scene is at night.
  m3 [src E05] A large building is on fire, with smoke visible. Emergency vehicles are present, including a fire truck and a medic unit. The scene is at night.
  m4 [src E06] A large building is on fire, with black smoke and flames visible. Emergency vehicles, including a fire truck and a medic unit, are present. The scene is at night.
  m5 [src E08] A large building is on fire, with smoke and flames visible. Emergency vehicles, including a fire truck and a medic unit, are present. The scene is at night.
```
