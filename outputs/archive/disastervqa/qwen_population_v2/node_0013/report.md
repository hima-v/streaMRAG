# Node 13 (child of node 2)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 2's strategy, meta harness and evaluation log (`node_0002/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision sharpens eviction priorities to better match observed failures (e.g., retaining high-tier structural events reduced irrelevant abstractions like "crowds" in favor of precise descriptors). Explicit landmark emphasis improves geospatial context retention seen in successful cases (e.g., flood imagery tied to railways). Token savings (~3% per entry) enable stricter adherence to budget without compromising quality filters. Validation steps now explicitly reject synonym clusters, addressing partial correctness issues caused by ambiguous terminology. Fallback triggers clarify edge-case handling during sequential updates, aligning with memory decay patterns noted in logs.
- Strategy rationale: Aligns with observed performance gaps in handling ambiguous queries (e.g., Q01 hurricane mislabeling due to missing citations). Explicit landmark prioritization improves recall for location-based questions (Q04 earthquake debris materials), while numeric/actionable details enhance supportability (Q06 fire responder presence). Token efficiency prevents overflow-induced data loss (e.g., Q05 fire vehicle types dropped without landmarks). Strict formatting ensures compatibility with downstream analysis tools requiring structured metadata.
- Change: 1) Added contextual tier hierarchy for eviction decisions (critical infrastructure/rescue ops).
- Change: 2) Clarified substitution rules (e.g., "crowd" → "injured civilian cluster", "vague" → "specific landmark/object").
- Change: 3) Specified fallback triggers (budget overflow ≥512 tokens, irrelevance flags).
- Change: 4) Integrated precision metrics (3+ word phrases required) into deduplication/scoring.
- Change: 5) Removed redundant phrasing while preserving token constraints (<512 tokens enforced via merged eviction criteria).

## Memory strategy (`cbfb34a18a94`)

```
Prioritize multi-modal evidence containing identifiable landmarks or objects (e.g., infrastructure, vehicles) and actionable numerical/categorical details (e.g., counts, labels) using `mX [source]: [specific detail]` format. Enforce ≤512 tokens via:  
1) Deduplicate semantically similar entries (Jaccard index on keywords).  
2) Evict non-critical content first: generic descriptions → replace with specific landmarks; text-only if multimodal alternatives exist; oldest entries first. Retain structural collapses, critical infrastructure impacts, rescue operations.  
3) Validate pre-commit: template checks, keyword uniqueness, specificity thresholds (>3-word phrases preferred). Contextual tiers: critical infrastructure > rescue ops > general destruction.  
Avoid vague terms ("destroyed" → "steel beams sheared"). Fallback triggers: budget overflow (≥512 tokens), irrelevance flags.
```

## Meta harness (`db63070ce29d`)

```
**Optimized Memory Strategy:**
Prioritize multi-modal entries (images/videos with landmarks) and actionable details (counts/labels) using strict formatting (`mX [source]: [detail]`). Enforce <512 tokens via:  
1) **Deduplication**: Semantic similarity checks (Jaccard index on keywords).  
2) **Eviction Logic**: First remove low-value entries (non-disaster descriptors → specific replacements; text-only if multimodal exists; oldest first). Prioritize retention of structural collapses/infrastructure impacts/rescue ops. Ban vague terms ("destroyed" → "steel beams sheared").  
3) **Validation**: Template checks + keyword uniqueness pre-commit.  
Contextual Tiering: Critical infrastructure > rescue operations > general destruction.  

**Enhancements:**  
- Added explicit tier hierarchy for eviction decisions.  
- Clarified substitution rules (e.g., "crowd" → "injured civilian cluster") and specificity thresholds.  
- Emphasized landmark/object identification for multimodal prioritization.  
- Specified fallback triggers (budget overflow, irrelevance flags).  
- Integrated precision metrics into scoring logic.  

**Token Efficiency:**  
Shortened verbose clauses while retaining core constraints. Example: Merged "retain critical infrastructure" and "drop outdated entries" under unified eviction criteria.  

**Outcome Alignment:**  
Matches evaluation log patterns where multimodal entries improved recall (e.g., earthquake debris specifics retained despite token limits).
```

## Score

**Node score (mean over streams): 0.38** · correct 9/25 · evidence retained 0.64 · abstained 0.04 · budget fallbacks 7

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.5 | 2/5 | 0.6 | 6 lines, 472 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.6 | 6 lines, 483 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 487 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.6 | 7 lines, 480 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 5 lines, 384 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | B (Partially blocked) | `correct` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the flood, a house with a green roof, and a structure with a white roof. Trees and power lines are also visible. The water level is high, covering most of the ground and infrastructure.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and a hillside with houses in the background. The scene is outdoors with trees and a body of water visible.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible behind it. The scene is outdoors with trees and a body of water in the background. The sky is cloudy.
m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris on the ground. A yellow barrier is visible in the water. The scene is outdoors with palm trees and a body of water in the background. The sky is clear.
m7 [src E08] A flooded area with multiple palm trees fallen and debris on the ground. A streetlight is visible, and a damaged house is partially visible in the background. The scene is outdoors with palm trees and a body of water in the background. The sky is clear.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross covers, scattered around. People are sitting or lying on the cots, and a few are standing. The scene is well-lit with high ceilings and pillars. The Red Cross logo is visible on some of the bedding.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | No | `correct` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The man is wearing a white shirt and has a smile on his face.
m4 [src E06] A flooded street with multiple people walking through the water. The water is brown and flowing rapidly. There are buildings and shops visible in the background. The people are wearing various clothing and carrying items. There is a guardrail in the foreground.
m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The soldiers are wearing life jackets and carrying equipment. The civilians are in a boat, and one of them is wearing a purple turban. There is a guardrail in the foreground.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The train carriages are blue and white and have some damage, with one carriage partially submerged and another tilted. There is a guardrail in the foreground.
m7 [src E07] A group of people, including civilians and soldiers, are rescuing civilians in a flooded area. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The civilians are in a boat, and one of them is wearing a purple turban. There is a guardrail in the foreground.
m8 [src E10] A flooded street with multiple vehicles submerged in water. The water is brown and flowing rapidly. There is a guardrail in the foreground.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | wood | `unsupported` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | A (Wood) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m2 [src E02] A black car is parked on a cracked road, with a police officer in a high-visibility vest standing next to it. The road appears to have been damaged by an earthquake, with visible cracks and debris. The scene is illuminated by natural light.
m3 [src E03] A group of rescue workers are working on a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The workers are wearing helmets and vests. The scene is illuminated by natural light.
m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a collapsed building with debris and wooden planks. The scene is illuminated by natural light.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, exiting a collapsed building. The workers are wearing helmets and vests. The scene is illuminated by natural light.
m6 [src E07] A silver car is partially buried under debris from a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The scene is illuminated by natural light.
m7 [src E09] A large group of rescue workers and soldiers are working on a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The workers are wearing helmets and vests. The scene is illuminated by artificial light.
m8 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is illuminated by natural light.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees and vegetation | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Two people are visible in the background, walking away from the fire. The image shows a wildfire with burning tree stumps and flames. The scene is filled with smoke and debris.
m4 [src E04] A firefighter is using a flashlight to illuminate the scene of a wildfire. The fire is burning trees and vegetation, and smoke is rising into the air. The image is taken at night.
m5 [src E05] A truck with illuminated headlights is driving towards a wildfire. The fire is burning trees and vegetation, and smoke is rising into the air. The scene is taken at night.
m6 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and smoke is rising into the air. A large, dark-colored house with a black roof is visible in the foreground, with a vineyard in the foreground. The image is taken at night.
m7 [src E07] A group of people is standing near a truck, observing a wildfire burning in the distance. The fire is producing black smoke, and there is a vineyard in the foreground. The image is taken during the day.
m8 [src E08] A firefighter is using a hose to extinguish a wildfire burning in a forest. Flames are visible, and smoke is rising into the air. The scene is taken at night.
m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning in a forest. Flames are visible, and smoke is rising into the air. The scene is taken at night.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | 1 | `wrong_answer_evidence_in_memory` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | A (Collapsed) | `wrong_answer_evidence_missing` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A fire scene with multiple fire trucks and firefighters. The building is partially collapsed, with ladders and equipment set up for rescue operations. There is an American flag and a sign indicating '1247' on the street. The time is night.
m2 [src E04] A fire scene with multiple fire trucks and firefighters. The building is on fire, with flames visible. There is a sign indicating 'metroPOS' and 'check cashing' on the building. The time is night.
m3 [src E06] A fire scene with a building on fire, flames visible through the windows. There is a car parked in front of the building, and a sign indicating 'metroPOS' and 'check cashing' on the building. The time is daytime.
m4 [src E08] A military scene with smoke and fire, showing a building in ruins, cars, and people in uniform. The time is daytime. There is a sign indicating 'metroPOS' and 'check cashing' on the building. The text mentions 'metroPOS' and 'check cashing' on the building.
m5 [src E09] A fire scene with a large fire consuming a building, surrounded by industrial infrastructure. The time is daytime. There is a sign indicating 'metroPOS' and 'check cashing' on the building.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.38 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.5, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.5 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 472 tokens; budget fallbacks 2).
OUTCOMES: correct=2, invalid_citation=1, partially_correct=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the flood, a house with a green roof, and a structure with a white roof. Trees and power lines are also visible. The water level is high, covering most of the ground and infrastructure.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* correct | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/168; 3:3/260; 4:4/332; 5:5/396; 6:5/396; 7:6/471; 8:6/461/budget_evict_oldest; 9:6/472/budget_evict_oldest; 10:6/472
FINAL MEMORY:
  m3 [src E03] Aerial view of a flooded area with multiple houses and vehicles submerged in water. The scene includes a road with cars driving through the flood, a house with a green roof, and a structure with a white roof. Trees and power lines are also visible. The water level is high, covering most of the ground and infrastructure.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and a hillside with houses in the background. The scene is outdoors with trees and a body of water visible.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible behind it. The scene is outdoors with trees and a body of water in the background. The sky is cloudy.
  m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris on the ground. A yellow barrier is visible in the water. The scene is outdoors with palm trees and a body of water in the background. The sky is clear.
  m7 [src E08] A flooded area with multiple palm trees fallen and debris on the ground. A streetlight is visible, and a damaged house is partially visible in the background. The scene is outdoors with palm trees and a body of water in the background. The sky is clear.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross covers, scattered around. People are sitting or lying on the cots, and a few are standing. The scene is well-lit with high ceilings and pillars. The Red Cross logo is visible on some of the bedding.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 483 tokens; budget fallbacks 2).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* correct | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 6)
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A flooded street with multiple vehicles submerged in water. The water is brown and flowing rapidly. There is a guardrail in the foreground.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/85; 2:2/167; 3:2/167; 4:2/167; 5:3/241; 6:4/316; 7:5/416; 8:6/505; 9:6/511/budget_evict_oldest; 10:6/483/budget_evict_oldest
FINAL MEMORY:
  m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The man is wearing a white shirt and has a smile on his face.
  m4 [src E06] A flooded street with multiple people walking through the water. The water is brown and flowing rapidly. There are buildings and shops visible in the background. The people are wearing various clothing and carrying items. There is a guardrail in the foreground.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The soldiers are wearing life jackets and carrying equipment. The civilians are in a boat, and one of them is wearing a purple turban. There is a guardrail in the foreground.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The train carriages are blue and white and have some damage, with one carriage partially submerged and another tilted. There is a guardrail in the foreground.
  m7 [src E07] A group of people, including civilians and soldiers, are rescuing civilians in a flooded area. The water is brown and flowing rapidly. There are trees and vegetation visible in the background. The civilians are in a boat, and one of them is wearing a purple turban. There is a guardrail in the foreground.
  m8 [src E10] A flooded street with multiple vehicles submerged in water. The water is brown and flowing rapidly. There is a guardrail in the foreground.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 487 tokens; budget fallbacks 1).
OUTCOMES: correct=1, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unsupported | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: wood | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a cart attached, passing by a collapsed building with debris and wooden planks. The scene is illuminated by natural light.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
  evaluator: unsupported - The evidence states that the primary material of the debris is bricks, not wood.
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: E08
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large group of rescue workers and soldiers are working on a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The workers are wearing helmets and vests. The scene is illuminated by artificial light.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* wrong_answer_evidence_in_memory | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: A (Wood) | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is illuminated by natural light.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/158; 3:3/234; 4:4/293; 5:5/359; 6:5/359; 7:6/426; 8:6/426; 9:7/505; 10:7/487/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A black car is parked on a cracked road, with a police officer in a high-visibility vest standing next to it. The road appears to have been damaged by an earthquake, with visible cracks and debris. The scene is illuminated by natural light.
  m3 [src E03] A group of rescue workers are working on a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The workers are wearing helmets and vests. The scene is illuminated by natural light.
  m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a collapsed building with debris and wooden planks. The scene is illuminated by natural light.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, exiting a collapsed building. The workers are wearing helmets and vests. The scene is illuminated by natural light.
  m6 [src E07] A silver car is partially buried under debris from a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The scene is illuminated by natural light.
  m7 [src E09] A large group of rescue workers and soldiers are working on a collapsed building. The building has a large section of its roof collapsed, and there are steel beams sheared. The workers are wearing helmets and vests. The scene is illuminated by artificial light.
  m8 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The scene is illuminated by natural light.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 480 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/154; 3:3/218; 4:4/285; 5:5/348; 6:6/431; 7:7/502; 8:7/483/budget_evict_oldest; 9:7/483; 10:7/480/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two people are visible in the background, walking away from the fire. The image shows a wildfire with burning tree stumps and flames. The scene is filled with smoke and debris.
  m4 [src E04] A firefighter is using a flashlight to illuminate the scene of a wildfire. The fire is burning trees and vegetation, and smoke is rising into the air. The image is taken at night.
  m5 [src E05] A truck with illuminated headlights is driving towards a wildfire. The fire is burning trees and vegetation, and smoke is rising into the air. The scene is taken at night.
  m6 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and smoke is rising into the air. A large, dark-colored house with a black roof is visible in the foreground, with a vineyard in the foreground. The image is taken at night.
  m7 [src E07] A group of people is standing near a truck, observing a wildfire burning in the distance. The fire is producing black smoke, and there is a vineyard in the foreground. The image is taken during the day.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire burning in a forest. Flames are visible, and smoke is rising into the air. The scene is taken at night.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning in a forest. Flames are visible, and smoke is rising into the air. The scene is taken at night.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 5 lines / 384 tokens; budget fallbacks 0).
OUTCOMES: correct=1, wrong_answer_evidence_in_memory=2, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 1 | evidence in memory (stored at step 1)
  memory about E01: A fire scene with multiple fire trucks and firefighters. The building is partially collapsed, with ladders and equipment set up for rescue operations. There is an American flag and a sign indicating '1247' on the street. The time is night.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* wrong_answer_evidence_missing | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: A (Collapsed) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_in_memory | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 6)
  memory about E06: A fire scene with a building on fire, flames visible through the windows. There is a car parked in front of the building, and a sign indicating 'metroPOS' and 'check cashing' on the building. The time is daytime.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:1/80; 3:1/80; 4:2/152; 5:2/152; 6:3/228; 7:3/228; 8:4/317; 9:5/384; 10:5/384
FINAL MEMORY:
  m1 [src E01] A fire scene with multiple fire trucks and firefighters. The building is partially collapsed, with ladders and equipment set up for rescue operations. There is an American flag and a sign indicating '1247' on the street. The time is night.
  m2 [src E04] A fire scene with multiple fire trucks and firefighters. The building is on fire, with flames visible. There is a sign indicating 'metroPOS' and 'check cashing' on the building. The time is night.
  m3 [src E06] A fire scene with a building on fire, flames visible through the windows. There is a car parked in front of the building, and a sign indicating 'metroPOS' and 'check cashing' on the building. The time is daytime.
  m4 [src E08] A military scene with smoke and fire, showing a building in ruins, cars, and people in uniform. The time is daytime. There is a sign indicating 'metroPOS' and 'check cashing' on the building. The text mentions 'metroPOS' and 'check cashing' on the building.
  m5 [src E09] A fire scene with a large fire consuming a building, surrounded by industrial infrastructure. The time is daytime. There is a sign indicating 'metroPOS' and 'check cashing' on the building.
```
