# Node 17 (child of node 10)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 10's strategy, meta harness and evaluation log (`node_0010/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: **Enhancements:**  
1. **Clarified priority hierarchy**: Explicitly ranked eviction criteria (structural disasters > infrastructure > operations) to reduce ambiguity in retention decisions.  
2. **Improved specificity**: Replaced broad categories like "generic descriptions" with examples (e.g., "crowds" → "rescue workers") to align with dataset patterns.  
3. **Simplified redundancy removal**: Streamlined duplicate detection logic to focus on keyword-level semantics rather than overly technical methods (Jaccard index remains implicit).  
4. **Token efficiency**: Removed redundant phrasing while retaining critical constraints (<512 tokens, structured templates).  

This revision sharpens decision-making during updates and better matches observed failure modes (e.g., missing landmark-specific details, misprioritized evictions).
- Strategy rationale: This strategy optimizes recall of critical disaster elements while maintaining compact representation. Multi-modal focus ensures actionable insights (landmarks, responder actions), while numerical/actionable summaries enable quantitative analysis. Structured deletions prevent redundancy, and pre-validation reduces noise. Token constraints force precision, though may risk oversimplification - balanced here by allowing partial retention (fallback budgets).
- Change: Modified deletion hierarchy weights towards disaster events vs transportation impacts; Added explicit token tracking guidance; Clarified fallback conditions during eviction steps; Strengthened example specificity for landmark identification criteria.

## Memory strategy (`8a3eb2a56f71`)

```
Enforce multi-modal preference by prioritizing detailed visual descriptions over textual vagueness. Use actionable summaries with numbers/categories. Strictly follow entry format `mX[source]: Key detail`. Token limit: 512. Deletion policy: Evict duplicates (semantic similarity), then low-value entries (text-first, oldest). Maintain event priority order: disasters > infrastructure > response ops. Pre-validation prevents vague phrases, ensures keyword uniqueness, and validates context.
```

## Meta harness (`5a484e8306a2`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];` with strict token caps (<512 total). Update logic:  
1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords);  
2) Evict lowest-value entries first, defined as: a) Generic descriptions lacking location specificity (e.g., 'crowds' → replace with 'rescue workers'); b) Text-only records when richer media exists; c) Older timestamps.  
Prioritize contextual relevance during eviction: 1) Structural collapse/fire events > 2) Infrastructure impact (transportation networks) > 3) Operational responses. Pre-commit validation ensures template compliance, keyword uniqueness, and explicit inclusion of numerical/actionable details."
```

## Score

**Node score (mean over streams): 0.36** · correct 9/25 · evidence retained 0.56 · abstained 0.2 · budget fallbacks 6

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 481 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.4 | 7 lines, 465 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 448 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 463 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.2 | 3 lines, 230 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Residential area | `correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires in the background. The scene appears to be affected by a storm or natural disaster.
m3 [src E03] Aerial view of a flooded residential area with multiple houses and vehicles submerged in water. A road is partially submerged with cars driving through the floodwaters. A power pole and wires are visible in the background.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area with houses and boats visible in the background. The scene appears to be affected by a natural disaster.
m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. A house is visible in the background, and the scene appears to be affected by a natural disaster.
m6 [src E07] Aerial view of a flooded residential area with a damaged house, a fallen tree, and debris on the ground. A boat is partially submerged in the water. The scene appears to be affected by a natural disaster.
m7 [src E08] A residential area with multiple palm trees fallen over, debris on the ground, and a damaged building. The scene appears to be affected by a natural disaster.
m8 [src E09] A large indoor facility with numerous cots set up, each covered with a blanket and a pillow. The cots are arranged in rows, and some are occupied by people. The scene appears to be a temporary shelter for displaced individuals.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | No | `correct` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are scattered throughout the scene. The trees in the background are partially submerged as well. There is no readable text in the image.
m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and the street is lined with buildings and shops. There is no readable text in the image.
m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. There is no readable text in the image.
m4 [src E06] A flooded street with multiple people walking through the water. The water is brown and the street is lined with buildings and shops. There is no readable text in the image.
m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There is no readable text in the image.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the station is lined with buildings and trees. There is no readable text in the image.
m7 [src E09] A group of people, including civilians and soldiers, are walking through a flooded area. They are carrying items and rescuing a child in a bucket. The water is brown and the scene is lined with trees and buildings. There is no readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a building with a partially collapsed roof and debris on the ground. The scene appears to be in a city with trees in the background.
m5 [src E05] A group of workers in high-visibility vests are carrying a stretcher with a person on it, with a partially collapsed roof and debris in the background. The scene appears to be in a city with a building in the background.
m6 [src E06] A large crowd of people, including many in high-visibility vests, are gathered around a collapsed building. Debris is scattered on the ground, and a group of workers in high-visibility vests are working on the site. The scene appears to be in a city with buildings in the background.
m7 [src E07] A car is partially buried under debris from a collapsed building. The building has a partially collapsed roof and exposed beams. There is a group of workers in high-visibility vests working on the site. The scene appears to be in a city with buildings in the background.
m8 [src E08] A yellow excavator is working on a collapsed building with debris scattered around. Several workers in high-visibility vests are working on the site. The scene appears to be in a city with buildings in the background.
m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red coat on the ground. The scene appears to be in a city with trees in the background.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m4 [src E05] A truck with illuminated lights is driving through a burning area with a mountain in the background. The fire is intense, with flames and smoke visible. The location appears to be a forest or rural area. There is no readable text in the image.
m5 [src E06] A social media photo from Twitter shows a night scene with a burning area in the background. Flames and smoke are visible, and a house is visible in the foreground. There is no readable text in the image.
m6 [src E07] A group of people are standing near a truck, observing a large plume of black smoke in the distance. The location appears to be a rural area with a field and mountains in the background. There is no readable text in the image.
m7 [src E08] A firefighter is using a hose to extinguish a fire in a forested area. Flames and smoke are visible, and a house is visible in the foreground. There is no readable text in the image.
m8 [src E09] A social media photo from Twitter shows a night scene with a large fire burning in a forested area. Flames and smoke are visible, and a group of people is standing near a truck, observing the fire. There is no readable text in the image.
m9 [src E10] A firefighter is on top of a fire engine, extinguishing a large fire in a forested area. Flames and smoke are visible, and a group of people is standing near a truck, observing the fire. The location appears to be a rural area with a field and mountains in the background. There is no readable text in the image.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and a sign that says '1247'. There are also some emergency vehicles and a crowd of onlookers. The scene is at night.
m2 [src E02] A fire is burning in a large building, with multiple fire trucks and firefighters present. A firefighter is standing on top of a fire truck, and there are emergency vehicles and a crowd of onlookers. The scene is at night.
m3 [src E08] A large building is on fire, with multiple fire trucks and firefighters present. A firefighter is standing on top of a fire truck, and there are emergency vehicles and a crowd of onlookers. The scene is at night.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.36 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.6, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 481 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Residential area | evidence in memory (stored at step 3)
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. A house is visible in the background, and the scene appears to be affected by a natural disaster.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/72; 2:2/134; 3:3/203; 4:4/265; 5:5/351; 6:5/351; 7:6/421; 8:7/479; 9:7/481/budget_evict_oldest; 10:7/481
FINAL MEMORY:
  m2 [src E02] A police car with flashing lights is parked on a road with a fallen power pole and wires in the background. The scene appears to be affected by a storm or natural disaster.
  m3 [src E03] Aerial view of a flooded residential area with multiple houses and vehicles submerged in water. A road is partially submerged with cars driving through the floodwaters. A power pole and wires are visible in the background.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area with houses and boats visible in the background. The scene appears to be affected by a natural disaster.
  m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. A house is visible in the background, and the scene appears to be affected by a natural disaster.
  m6 [src E07] Aerial view of a flooded residential area with a damaged house, a fallen tree, and debris on the ground. A boat is partially submerged in the water. The scene appears to be affected by a natural disaster.
  m7 [src E08] A residential area with multiple palm trees fallen over, debris on the ground, and a damaged building. The scene appears to be affected by a natural disaster.
  m8 [src E09] A large indoor facility with numerous cots set up, each covered with a blanket and a pillow. The cots are arranged in rows, and some are occupied by people. The scene appears to be a temporary shelter for displaced individuals.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 7 lines / 465 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, wrong_answer_evidence_missing=1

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
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water is brown and the station is lined with buildings and trees. There is no readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/72; 2:2/132; 3:2/132; 4:2/132; 5:3/195; 6:4/256; 7:5/322; 8:6/385; 9:7/465; 10:7/465
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The water is brown and the campers are scattered throughout the scene. The trees in the background are partially submerged as well. There is no readable text in the image.
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water is brown and the street is lined with buildings and shops. There is no readable text in the image.
  m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. There is no readable text in the image.
  m4 [src E06] A flooded street with multiple people walking through the water. The water is brown and the street is lined with buildings and shops. There is no readable text in the image.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the soldiers are wearing life jackets. There is no readable text in the image.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the station is lined with buildings and trees. There is no readable text in the image.
  m7 [src E09] A group of people, including civilians and soldiers, are walking through a flooded area. They are carrying items and rescuing a child in a bucket. The water is brown and the scene is lined with trees and buildings. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 448 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=1, correct=3, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a cart attached, passing by a building with a partially collapsed roof and debris on the ground. The scene appears to be in a city with trees in the background.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:2/183; 3:3/274; 4:4/342; 5:5/416; 6:6/504; 7:6/493/budget_evict_oldest; 8:6/472/budget_evict_oldest; 9:6/472; 10:6/448/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A woman is riding a yellow bicycle with a cart attached, passing by a building with a partially collapsed roof and debris on the ground. The scene appears to be in a city with trees in the background.
  m5 [src E05] A group of workers in high-visibility vests are carrying a stretcher with a person on it, with a partially collapsed roof and debris in the background. The scene appears to be in a city with a building in the background.
  m6 [src E06] A large crowd of people, including many in high-visibility vests, are gathered around a collapsed building. Debris is scattered on the ground, and a group of workers in high-visibility vests are working on the site. The scene appears to be in a city with buildings in the background.
  m7 [src E07] A car is partially buried under debris from a collapsed building. The building has a partially collapsed roof and exposed beams. There is a group of workers in high-visibility vests working on the site. The scene appears to be in a city with buildings in the background.
  m8 [src E08] A yellow excavator is working on a collapsed building with debris scattered around. Several workers in high-visibility vests are working on the site. The scene appears to be in a city with buildings in the background.
  m9 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red coat on the ground. The scene appears to be in a city with trees in the background.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 463 tokens; budget fallbacks 2).
OUTCOMES: correct=3, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 9
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo from Twitter shows a night scene with a large fire burning in a forested area. Flames and smoke are visible, and a group of people is standing near a truck, observing the fire. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/77; 2:1/77; 3:2/141; 4:3/213; 5:4/289; 6:5/358; 7:6/432; 8:7/501; 9:7/502/budget_evict_oldest; 10:6/463/budget_evict_oldest
FINAL MEMORY:
  m4 [src E05] A truck with illuminated lights is driving through a burning area with a mountain in the background. The fire is intense, with flames and smoke visible. The location appears to be a forest or rural area. There is no readable text in the image.
  m5 [src E06] A social media photo from Twitter shows a night scene with a burning area in the background. Flames and smoke are visible, and a house is visible in the foreground. There is no readable text in the image.
  m6 [src E07] A group of people are standing near a truck, observing a large plume of black smoke in the distance. The location appears to be a rural area with a field and mountains in the background. There is no readable text in the image.
  m7 [src E08] A firefighter is using a hose to extinguish a fire in a forested area. Flames and smoke are visible, and a house is visible in the foreground. There is no readable text in the image.
  m8 [src E09] A social media photo from Twitter shows a night scene with a large fire burning in a forested area. Flames and smoke are visible, and a group of people is standing near a truck, observing the fire. There is no readable text in the image.
  m9 [src E10] A firefighter is on top of a fire engine, extinguishing a large fire in a forested area. Flames and smoke are visible, and a group of people is standing near a truck, observing the fire. The location appears to be a rural area with a field and mountains in the background. There is no readable text in the image.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.2 of the questions; final memory 3 lines / 230 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and a sign that says '1247'. There are also some emergency vehicles and a crowd of onlookers. The scene is at night.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:2/156; 3:2/156; 4:2/156; 5:2/156; 6:2/156; 7:2/156; 8:3/230; 9:3/230; 10:3/230
FINAL MEMORY:
  m1 [src E01] A large building is on fire, with multiple fire trucks and firefighters present. The building has several fire escapes and a sign that says '1247'. There are also some emergency vehicles and a crowd of onlookers. The scene is at night.
  m2 [src E02] A fire is burning in a large building, with multiple fire trucks and firefighters present. A firefighter is standing on top of a fire truck, and there are emergency vehicles and a crowd of onlookers. The scene is at night.
  m3 [src E08] A large building is on fire, with multiple fire trucks and firefighters present. A firefighter is standing on top of a fire truck, and there are emergency vehicles and a crowd of onlookers. The scene is at night.
```
