# Node 7 (child of node 2)

Archive `dvqa_transfer_m3_1` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 2's strategy, meta harness and evaluation log (`node_0002/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: These modifications address systemic issues observed in evaluation logs:
1. Strict token enforcement prevents overflow-related deletions seen in earthquake/wildfire tests where critical evidence was prematurely evicted despite limited alternatives.
2. Co-occurrence validation would have captured missing flood vehicle details (dvqa-flood-len10-024 Q3) by requiring corroborating elements.
3. Temporal proximity scoring improves recall of sequential disasters (hurricane/flood cases) where related events occurred within tight windows.
4. Tagging preserves essential context like the fire ladder count (Q1 in dvqa-fire-len10-066) that gets lost during routine compression cycles.
The changes add <100 words while directly targeting failure modes involving evidence loss due to insufficient weighting, temporal fragmentation, and arbitrary evictions under budget constraints.
- Strategy rationale: The strategy optimizes memory reliability by emphasizing actionable details (spatial/object-action pairs) and recent events while preventing information gaps. Priority-based weighting ensures critical context survives deletions, while co-occurrence validation reduces fragmented recall errors. Temporal proximity scoring enhances retrieval relevance for time-sensitive queries. Decay-resistant tags safeguard unique/high-stakes data, and adaptive compression mitigates redundancy within constraints. Hybrid evaluation metrics balance operational performance (token usage) with cognitive outcomes (accuracy/validity), enabling continuous improvement under fixed budgets.
- Change: 1. Added explicit temporal proximity scoring (weights increase by 0.3× for fragments within ±1 hour of query time)
- Change: 2. Modified conflict detection parameters: lowered abstention threshold to C=0.5 for urgent scenarios
- Change: 3. Enhanced compression logic to cluster spatial redundancies more aggressively
- Change: 4. Introduced multi-source verification requiring ≥2 independent confirmations of geospatial claims
- Change: 5. Updated tagging system to include risk-level indicators (SECURE/RISK/PRIORITY)

## Memory strategy (`925edd232242`)

```
Prioritizes memory retention via priority-based weighting (+2x for spatial relations, +1.5x for object-action pairs) and temporal proximity scoring (±1h boosts fragment weight). Implements dynamic eviction: deletes lowest-weighted fragments only when exceeding 512-token budget, preserving high-priority content. Ensures semantic validity through co-occurrence requirements (≥3 linked fragments per event) and contradiction checks. Maintains context via adaptive compression (clustering spatial redundancies) and decay-resistant tags (`CRITICAL`, `RARE`). Abstains when confidence <0.6 or conflicts >20%. Stores citations with exact timestamps (e.g., `24:00–26:00`) and merges hourly segments. Balances precision/efficiency through iterative evaluation metrics tracking accuracy, citation validity, and evidence retention rates.
```

## Meta harness (`a21982bb4e28`)

```
1. **Token Budget Safeguards**  
   - Enforce strict 512-token limit: Evict oldest entries *only* when exceeding budget during insertion. Retain highest-priority fragments even if full.  
   - Add *priority-based pruning*: If budget allows ≤50 tokens free, delete lowest-weighted fragments until sufficient space remains.  

2. **Evidence Integrity Enhancements**  
   - Implement *co-occurrence validation*: Require ≥3 semantically linked fragments before storing complex events (e.g., "floodwater" + "submerged cars" + "emergency vehicles").  
   - Expand *cross-reference checks*: Compare new snippets against existing memories for contradictions (e.g., conflicting timelines or locations).  

3. **Contextual Relevance Optimization**  
   - Add *temporal proximity scoring*: Fragments from same event (same timestamp ±1h) gain +0.3× weight when queried together.  
   - Modify *confidence thresholds*: Lower abstention threshold to C=0.5 for time-critical answers; maintain C=0.6 otherwise.  

4. **Memory Consolidation Protocol**  
   - After every 3 insertions, perform *semantic clustering*: Merge fragments describing similar scenes (e.g., combine duplicate wildfire descriptions).  
   - Apply *decay-resistant tagging*: Attach immutable tags like `CRITICAL` (for high-stakes events) or `RARE` (for unique observations) to prevent accidental deletion.
```

## Score

**Node score (mean over streams): 0.28** · correct 7/25 · evidence retained 0.64 · abstained 0.28 · budget fallbacks 12

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 435 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.4 | 6 lines, 450 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 6 lines, 462 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.8 | 6 lines, 474 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 7 lines, 506 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_in_memory` | yes |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:05 UTC.
m6 [src E06] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:16 UTC.
m7 [src E07] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:40 UTC.
m8 [src E08] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 19:20 UTC.
m9 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross markings, and people sitting or lying on the cots. The timestamp is 2017-09-19 19:51 UTC.
m10 [src E10] A social media photo from Twitter received at 20:20 UTC shows a scene with a damaged building, people standing and taking photos, and a tree in the background. The timestamp is 2017-09-19 20:20 UTC.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with several campers partially submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are in a forested area. There is no readable text in the image.
m2 [src E02] A flooded street with vehicles partially submerged in water. The scene is surrounded by buildings and shops. The water level is high, and the street is in an urban area.
m3 [src E04] A group of people are walking through a flooded street. The water level is high, and the street is in an urban area. The scene is surrounded by buildings and shops. There is no readable text in the image.
m4 [src E05] A man is swimming in a flooded river, holding onto a rope. The water is brown and murky, and there is a boat in the background. The scene is in an urban area with buildings and shops visible in the background.
m5 [src E07] A group of people, including soldiers, are rescuing civilians from a flooded area. The water is up to the waist of the people in the boat. There is readable text in the image: 'Sri Lanka Army' and 'Sri Lanka Navy'. The scene is in a flooded area with trees and vegetation in the background.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The station is surrounded by trees and vegetation. There is readable text in the image: 'Indian Railways'. The scene is in a flooded area with trees and vegetation in the background.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `invalid_citation` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `invalid_citation` | yes |

Final memory:

```
m5 [src E05] A group of rescue workers are carrying a stretcher with a patient on it, walking through the debris of a collapsed building. The workers are wearing hard hats and safety gear. The scene is taking place in a parking garage.
m6 [src E06] A large crowd of people, including rescue workers and civilians, is gathered around the debris of a collapsed building. The scene is taking place in a parking garage. There is no readable text in the image.
m7 [src E07] A social media photo from Twitter, received on 2017-09-21 08:35 UTC. The image shows a scene of a building collapse with a car stuck in a crack in the road. There are piles of debris around the car and the building appears to be in a state of collapse. The sky is clear and blue.
m8 [src E08] A social media photo from Twitter, received on 2017-09-21 08:44 UTC. The image shows a scene of a building collapse with a yellow excavator and piles of debris. There are rescue workers wearing hard hats and safety gear visible in the foreground. The sky is cloudy.
m9 [src E09] A large crowd of rescue workers and civilians are gathered around a building in a state of collapse. There are piles of debris and a ladder visible. The sky is cloudy.
m10 [src E10] A dog is searching for survivors in the debris of a collapsed building. There are piles of clothes and a red dress hanging on a hanger. The sky is cloudy.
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
m5 [src E05] A social media photo from Twitter, received on 2017-10-17 16:04 UTC. The image shows a night scene with a truck with illuminated headlights and a large fire in the background. The environment appears to be a forest or a similar natural setting.
m6 [src E06] A social media photo from Twitter, received on 2017-10-18 07:23 UTC. The image shows a night scene with a large fire burning in the distance, surrounded by smoke and trees. The environment appears to be a forest or a similar natural setting.
m7 [src E07] A group of people are gathered near a truck, observing a large fire burning in the distance. The fire is surrounded by smoke and is located in a rural area with fields and mountains in the background.
m8 [src E08] A firefighter is using a hose to extinguish a large fire in a forested area. The fire is surrounded by smoke and is located near a building with a metal fence. The environment appears to be a rural area with fields and mountains in the background.
m9 [src E09] A large fire is burning in a forested area, surrounded by smoke and trees. People are gathered near a truck, observing the fire. A police car with flashing lights is present in the foreground.
m10 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area. The fire is surrounded by smoke and trees. People are gathered near the truck, observing the fire. A police car with flashing lights is present in the foreground.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_in_memory` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m2 [src E02] A firefighter is standing on top of a fire truck, looking at a large fire in a building. The fire truck has the text 'E-14' on it. The time is 19:00 UTC on May 13, 2017.
m3 [src E03] A large explosion has occurred, with a vehicle on fire and debris scattered around. There is a black smoke plume rising into the sky. The time is 13:57 UTC on June 1, 2017.
m4 [src E04] A large fire is burning on the roof of a building, with flames visible. Firefighters are standing in front of a fire truck with the text 'E-17' on it. The time is 00:20 UTC on June 25, 2017.
m5 [src E06] A large fire is burning on the roof of a building, with flames visible. The time is 00:43 UTC on July 21, 2017.
m6 [src E07] A large fire is burning on the roof of a building, with flames visible. The time is 00:46 UTC on August 23, 2017.
m7 [src E09] A large fire is burning on the roof of a building, with flames visible. The time is 09:22 UTC on September 6, 2017.
m8 [src E10] A large fire is burning on the roof of a building, with flames visible. The time is 03:41 UTC on September 8, 2017.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.28 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 435 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=2, correct=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* abstained_evidence_missing | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 10
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:05 UTC.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_in_memory | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence in memory (stored at step 6)
  memory about E06: A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:16 UTC.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/147; 3:3/222; 4:4/301; 5:5/369; 6:6/437; 7:7/505; 8:7/498/budget_evict_oldest; 9:7/503/budget_evict_oldest; 10:6/435/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:05 UTC.
  m6 [src E06] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:16 UTC.
  m7 [src E07] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:40 UTC.
  m8 [src E08] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 19:20 UTC.
  m9 [src E09] A large indoor shelter with numerous cots and bedding, some with Red Cross markings, and people sitting or lying on the cots. The timestamp is 2017-09-19 19:51 UTC.
  m10 [src E10] A social media photo from Twitter received at 20:20 UTC shows a scene with a damaged building, people standing and taking photos, and a tree in the background. The timestamp is 2017-09-19 20:20 UTC.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 6 lines / 450 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, wrong_answer_evidence_missing=2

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
  memory about E08: A flooded train station with multiple train carriages submerged in water. The station is surrounded by trees and vegetation. There is readable text in the image: 'Indian Railways'. The scene is in a flooded area with trees and vegetation in the background.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/74; 2:2/135; 3:2/135; 4:3/206; 5:4/280; 6:4/280; 7:5/374; 8:6/450; 9:6/450; 10:6/450
FINAL MEMORY:
  m1 [src E01] A flooded area with several campers partially submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are in a forested area. There is no readable text in the image.
  m2 [src E02] A flooded street with vehicles partially submerged in water. The scene is surrounded by buildings and shops. The water level is high, and the street is in an urban area.
  m3 [src E04] A group of people are walking through a flooded street. The water level is high, and the street is in an urban area. The scene is surrounded by buildings and shops. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded river, holding onto a rope. The water is brown and murky, and there is a boat in the background. The scene is in an urban area with buildings and shops visible in the background.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians from a flooded area. The water is up to the waist of the people in the boat. There is readable text in the image: 'Sri Lanka Army' and 'Sri Lanka Navy'. The scene is in a flooded area with trees and vegetation in the background.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The station is surrounded by trees and vegetation. There is readable text in the image: 'Indian Railways'. The scene is in a flooded area with trees and vegetation in the background.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 462 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* invalid_citation | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A social media photo from Twitter, received on 2017-09-21 08:44 UTC. The image shows a scene of a building collapse with a yellow excavator and piles of debris. There are rescue workers wearing hard hats and safety gear visible in the foreground. The sky is cloudy.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and civilians are gathered around a building in a state of collapse. There are piles of debris and a ladder visible. The sky is cloudy.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A dog is searching for survivors in the debris of a collapsed building. There are piles of clothes and a red dress hanging on a hanger. The sky is cloudy.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/131; 2:2/267; 3:3/376; 4:4/450; 5:4/391/budget_evict_oldest; 6:5/459; 7:5/425/budget_evict_oldest; 8:5/411/budget_evict_oldest; 9:6/473; 10:6/462/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A group of rescue workers are carrying a stretcher with a patient on it, walking through the debris of a collapsed building. The workers are wearing hard hats and safety gear. The scene is taking place in a parking garage.
  m6 [src E06] A large crowd of people, including rescue workers and civilians, is gathered around the debris of a collapsed building. The scene is taking place in a parking garage. There is no readable text in the image.
  m7 [src E07] A social media photo from Twitter, received on 2017-09-21 08:35 UTC. The image shows a scene of a building collapse with a car stuck in a crack in the road. There are piles of debris around the car and the building appears to be in a state of collapse. The sky is clear and blue.
  m8 [src E08] A social media photo from Twitter, received on 2017-09-21 08:44 UTC. The image shows a scene of a building collapse with a yellow excavator and piles of debris. There are rescue workers wearing hard hats and safety gear visible in the foreground. The sky is cloudy.
  m9 [src E09] A large crowd of rescue workers and civilians are gathered around a building in a state of collapse. There are piles of debris and a ladder visible. The sky is cloudy.
  m10 [src E10] A dog is searching for survivors in the debris of a collapsed building. There are piles of clothes and a red dress hanging on a hanger. The sky is cloudy.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 474 tokens; budget fallbacks 4).
OUTCOMES: correct=3, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a forested area, surrounded by smoke and trees. People are gathered near a truck, observing the fire. A police car with flashing lights is present in the foreground.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/98; 2:2/187; 3:3/276; 4:4/370; 5:5/459; 6:5/450/budget_evict_oldest; 7:5/428/budget_evict_oldest; 8:6/507; 9:6/485/budget_evict_oldest; 10:6/474/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A social media photo from Twitter, received on 2017-10-17 16:04 UTC. The image shows a night scene with a truck with illuminated headlights and a large fire in the background. The environment appears to be a forest or a similar natural setting.
  m6 [src E06] A social media photo from Twitter, received on 2017-10-18 07:23 UTC. The image shows a night scene with a large fire burning in the distance, surrounded by smoke and trees. The environment appears to be a forest or a similar natural setting.
  m7 [src E07] A group of people are gathered near a truck, observing a large fire burning in the distance. The fire is surrounded by smoke and is located in a rural area with fields and mountains in the background.
  m8 [src E08] A firefighter is using a hose to extinguish a large fire in a forested area. The fire is surrounded by smoke and is located near a building with a metal fence. The environment appears to be a rural area with fields and mountains in the background.
  m9 [src E09] A large fire is burning in a forested area, surrounded by smoke and trees. People are gathered near a truck, observing the fire. A police car with flashing lights is present in the foreground.
  m10 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area. The fire is surrounded by smoke and trees. People are gathered near the truck, observing the fire. A police car with flashing lights is present in the foreground.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 7 lines / 506 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* wrong_answer_evidence_in_memory | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence in memory (stored at step 4)
  memory about E04: A large fire is burning on the roof of a building, with flames visible. Firefighters are standing in front of a fire truck with the text 'E-17' on it. The time is 00:20 UTC on June 25, 2017.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning on the roof of a building, with flames visible. The time is 00:43 UTC on July 21, 2017.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/192; 3:3/267; 4:4/355; 5:4/355; 6:5/420; 7:6/485; 8:6/485; 9:6/442/budget_evict_oldest; 10:7/506
FINAL MEMORY:
  m2 [src E02] A firefighter is standing on top of a fire truck, looking at a large fire in a building. The fire truck has the text 'E-14' on it. The time is 19:00 UTC on May 13, 2017.
  m3 [src E03] A large explosion has occurred, with a vehicle on fire and debris scattered around. There is a black smoke plume rising into the sky. The time is 13:57 UTC on June 1, 2017.
  m4 [src E04] A large fire is burning on the roof of a building, with flames visible. Firefighters are standing in front of a fire truck with the text 'E-17' on it. The time is 00:20 UTC on June 25, 2017.
  m5 [src E06] A large fire is burning on the roof of a building, with flames visible. The time is 00:43 UTC on July 21, 2017.
  m6 [src E07] A large fire is burning on the roof of a building, with flames visible. The time is 00:46 UTC on August 23, 2017.
  m7 [src E09] A large fire is burning on the roof of a building, with flames visible. The time is 09:22 UTC on September 6, 2017.
  m8 [src E10] A large fire is burning on the roof of a building, with flames visible. The time is 03:41 UTC on September 8, 2017.
```
