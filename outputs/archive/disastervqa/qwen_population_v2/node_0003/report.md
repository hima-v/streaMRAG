# Node 3 (child of node 0)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised strategy addresses key failures observed:

1. **LRU + Semantic Similarity**: Prevents arbitrary evictions while focusing on actionable details (e.g., retaining "flooded railway" over generic "urban street" when earthquakes/wildfires might follow floods)

2. **Pre-storage Validation**: Eliminates low-informational-content entries ("scene appears..." phrases without unique identifiers) that consume capacity unproductively

3. **Temporal Decay Mechanism**: Allows adaptation to changing contexts - e.g., dropping early hurricane debris descriptions when later scenes show different phases

Metrics improvements expected via:
- Reduced "wrong answer evidence missing" errors from better recall of time-sensitive details
- Increased "correct" answers through more accurate citations
- Fewer unnecessary abstentions by maintaining sufficient contextual depth

Token usage optimization comes from discarding redundant/vague content rather than forced compression, preserving retrieval accuracy.
- Strategy rationale: Current strategy focuses on proactive memory management rather than reactive eviction. By validating incoming data quality first ("fell tree" → rejected vs "fallen palm tree between coordinates"), we reduce noise early. Temporal decay parameters should correlate with observed question half-life periods across topics (e.g., earthquake debris lasts longer post-event than hurricane debris). Semantic similarity checks prevent redundant storage - e.g., three nearly identical fire truck scenes would compress to one representative entry. Metrics tracking helps identify underrepresented disaster types requiring better preservation.
- Change: 1. Added pre-storage validation filter rejecting generic descriptors
- Change: 2. Implemented dynamic semantic similarity thresholding during updates
- Change: 3. Introduced topic-specific temporal decay weights (default λ=0.9 weekly)
- Change: 4. Added metadata collection for question alignment analysis
- Change: 5. Modified LRU to consider both recency AND predictive relevance scores

## Memory strategy (`1d5df20dbf8e`)

```
Update memory with new items while enforcing strict retention criteria. For each new item, evaluate against existing memories using semantic similarity thresholds (>0.7 retained only if newer items show lower relevance confidence). Implement LRU eviction policy prioritizing high-confidence content based on historical query patterns. Validate new additions: reject descriptions lacking spatial/temporal specificity (e.g., "burning trees" becomes "burning oak trees along Highway 12 at sunset"). Apply temporal decay weighting via exponential smoothing (λ=0.9 per week) adjusted by relevance persistence metrics. Maintain auxiliary statistics tracking question correlation rates for topic clusters.
```

## Meta harness (`d64937c884be`)

```
Improve the memory strategy.

MEMORY STRATEGY:
Update the memory with the new item, prioritizing retention of details critical for answering potential future questions. When evicting due to token limits, use LRU (Least Recently Used) with semantic similarity scoring to retain information likely relevant to upcoming queries. Track metadata like question types encountered to bias retention toward high-value content.

Add a validation step before storage: discard vague/generic descriptions unless directly tied to observable features (e.g., "fallen tree" without location specificity gets pruned if no spatial context exists).

Include temporal decay for older entries when new data arrives, weighted by relevance confidence scores derived from past question alignment.

EVALUATION LOG:
[Same evaluation log format remains unchanged]
```

## Score

**Node score (mean over streams): 0.34** · correct 8/25 · evidence retained 0.6 · abstained 0.24 · budget fallbacks 7

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.1 | 0/5 | 0.4 | 6 lines, 473 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.4 | 5 lines, 440 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 6 lines, 446 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.6 | 5 lines, 446 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 472 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m2 [src E02] A police car with flashing lights is parked on a flooded road. A fallen power pole and wires are visible in the background. The scene is from a social media photo on Twitter received on 2017-09-19 16:51 UTC.
m3 [src E03] Aerial view of a flooded area with buildings and cars submerged in water. Trees and power poles are visible. The scene is from a social media photo on Twitter received on 2017-09-19 17:03 UTC.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. The scene includes a body of water and a hillside with buildings in the background. The image was received on 2017-09-19 18:03 UTC from a social media photo on Twitter.
m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. There are no visible people or vehicles in the image.
m6 [src E07] A flooded area with damaged buildings and a large fallen tree blocking a street. The street is wet, indicating recent rain or flooding. There are no visible people or vehicles in the image.
m7 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied by people. The scene is from a social media photo on Twitter received on 2017-09-19 19:51 UTC.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | No | `correct` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is surrounded by trees and vegetation. The image was taken on December 3, 2015, on Twitter.
m5 [src E06] A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The water level is high, and the people are located near a road barrier. The image was taken on December 4, 2015, on Twitter.
m6 [src E07] A group of people, including soldiers, are rescuing civilians from a flooded area. The soldiers are wearing life jackets and carrying equipment. The water level is high, and the scene is surrounded by trees and vegetation. The image was taken on December 4, 2015, on Twitter.
m7 [src E08] A flooded train station with several train carriages partially submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the train carriages are located near a road barrier. The image was taken on December 4, 2015, on Twitter.
m8 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The scene is surrounded by trees and vegetation. The water level is high, and the people are located near a road barrier. The image was taken on December 4, 2015, on Twitter.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m2 [src E04] A woman is riding a tricycle with a trailer attached, passing by a building in a state of collapse. The building has a yellow exterior with visible cracks and debris scattered around. There is no readable text in the image.
m3 [src E05] A group of emergency responders are working to rescue a person from the rubble of a collapsed building. The responders are wearing helmets and carrying equipment. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
m4 [src E06] A large crowd of people is gathered around a collapsed building. Emergency responders are working to rescue a person from the rubble. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
m5 [src E07] A car is partially buried under the rubble of a collapsed building. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
m6 [src E09] Emergency responders are working to rescue a person from the rubble of a collapsed building. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
m7 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m4 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area. The image is labeled as 'burning trees' but lacks spatial and temporal specificity.
m5 [src E07] A group of people is standing near a truck, observing a wildfire burning trees and vegetation on a hillside. Black smoke is rising into the sky, and a house with illuminated headlights is visible in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area. The image is labeled as 'burning trees' but lacks spatial and temporal specificity.
m6 [src E08] A firefighter is using a hose to extinguish a wildfire burning trees and vegetation in a forest. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.
m7 [src E07] A group of people is standing near a truck, observing a wildfire burning trees and vegetation on a hillside. Black smoke is rising into the sky, and a house with illuminated headlights is visible in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.
m8 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning trees and vegetation. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | 1 | `wrong_answer_evidence_in_memory` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A night scene of a fire incident with multiple fire trucks and firefighters. The building is on fire, and there are ladders and emergency vehicles present. The text on the sign reads '1247' and '1247' is visible on the ladder. The firefighters are wearing yellow and orange uniforms and helmets. There is an American flag visible in the scene.
m2 [src E02] A firefighter is standing on top of a fire truck, looking down at a large fire in a building. The fire truck has the number 'E-14' on it. There are cars and a tree visible in the foreground. The sky is blue with some clouds.
m3 [src E03] A scene of a large explosion with debris scattered around. There is a burning vehicle and smoke in the background. A street sign is visible in the foreground.
m4 [src E04] A night scene of a fire incident with multiple fire trucks and firefighters. The building is on fire, and there are ladders and emergency vehicles present. The text on the sign reads 'metroPOS' and 'Authorized Dealer'. The firefighters are wearing black uniforms and helmets. There is an American flag visible in the scene.
m5 [src E06] A fire incident with a building on fire, black smoke, and a car parked in front of a garage. The text '@oaklandfirelive' is visible in the image.
m6 [src E09] A large fire incident with a building on fire, black smoke, and a car parked in front of a garage. The text '@oaklandfirelive' is visible in the image.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.34 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.1, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.4
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.1 (0/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.4 of the questions; final memory 6 lines / 473 tokens; budget fallbacks 1).
OUTCOMES: invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with buildings and cars submerged in water. Trees and power poles are visible. The scene is from a social media photo on Twitter received on 2017-09-19 17:03 UTC.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. There are no visible people or vehicles in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:2/163; 3:3/243; 4:4/334; 5:5/411; 6:5/411; 7:6/475; 8:6/475; 9:6/473/budget_evict_oldest; 10:6/473
FINAL MEMORY:
  m2 [src E02] A police car with flashing lights is parked on a flooded road. A fallen power pole and wires are visible in the background. The scene is from a social media photo on Twitter received on 2017-09-19 16:51 UTC.
  m3 [src E03] Aerial view of a flooded area with buildings and cars submerged in water. Trees and power poles are visible. The scene is from a social media photo on Twitter received on 2017-09-19 17:03 UTC.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. The scene includes a body of water and a hillside with buildings in the background. The image was received on 2017-09-19 18:03 UTC from a social media photo on Twitter.
  m5 [src E05] A fallen tree is blocking a street in a residential area. The tree is large and has fallen across the road, causing a blockage. The street is wet, indicating recent rain or flooding. There are no visible people or vehicles in the image.
  m6 [src E07] A flooded area with damaged buildings and a large fallen tree blocking a street. The street is wet, indicating recent rain or flooding. There are no visible people or vehicles in the image.
  m7 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied by people. The scene is from a social media photo on Twitter received on 2017-09-19 19:51 UTC.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.4 of the questions; final memory 5 lines / 440 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=2, correct=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* abstained_evidence_missing | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 9
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* correct | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 6)
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/164; 3:2/164; 4:3/245; 5:4/326; 6:5/407; 7:6/496; 8:6/499/budget_evict_oldest; 9:5/440/budget_evict_oldest; 10:5/440
FINAL MEMORY:
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is surrounded by trees and vegetation. The image was taken on December 3, 2015, on Twitter.
  m5 [src E06] A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The water level is high, and the people are located near a road barrier. The image was taken on December 4, 2015, on Twitter.
  m6 [src E07] A group of people, including soldiers, are rescuing civilians from a flooded area. The soldiers are wearing life jackets and carrying equipment. The water level is high, and the scene is surrounded by trees and vegetation. The image was taken on December 4, 2015, on Twitter.
  m7 [src E08] A flooded train station with several train carriages partially submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the train carriages are located near a road barrier. The image was taken on December 4, 2015, on Twitter.
  m8 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The scene is surrounded by trees and vegetation. The water level is high, and the people are located near a road barrier. The image was taken on December 4, 2015, on Twitter.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 6 lines / 446 tokens; budget fallbacks 1).
OUTCOMES: correct=1, unnecessary_abstention=3, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a tricycle with a trailer attached, passing by a building in a state of collapse. The building has a yellow exterior with visible cracks and debris scattered around. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: Emergency responders are working to rescue a person from the rubble of a collapsed building. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:1/97; 3:1/97; 4:2/169; 5:3/251; 6:4/328; 7:5/394; 8:5/394; 9:6/463; 10:6/446/budget_evict_oldest
FINAL MEMORY:
  m2 [src E04] A woman is riding a tricycle with a trailer attached, passing by a building in a state of collapse. The building has a yellow exterior with visible cracks and debris scattered around. There is no readable text in the image.
  m3 [src E05] A group of emergency responders are working to rescue a person from the rubble of a collapsed building. The responders are wearing helmets and carrying equipment. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  m4 [src E06] A large crowd of people is gathered around a collapsed building. Emergency responders are working to rescue a person from the rubble. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  m5 [src E07] A car is partially buried under the rubble of a collapsed building. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  m6 [src E09] Emergency responders are working to rescue a person from the rubble of a collapsed building. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.
  m7 [src E10] A dog is searching for survivors in the rubble of a collapsed building. There are clothes and a red dress hanging on a clothesline. The building appears to be in a state of collapse, with debris scattered around. There is no readable text in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 5 lines / 446 tokens; budget fallbacks 3).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 8
  cited memory line(s) that do not exist: NOT_ENOUGH_EVIDENCE
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:1/92; 3:1/92; 4:2/173; 5:3/253; 6:4/343; 7:5/448; 8:5/437/budget_evict_oldest; 9:5/444/budget_evict_oldest; 10:5/446/budget_evict_oldest
FINAL MEMORY:
  m4 [src E06] A wildfire is burning trees and vegetation on a hillside. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area. The image is labeled as 'burning trees' but lacks spatial and temporal specificity.
  m5 [src E07] A group of people is standing near a truck, observing a wildfire burning trees and vegetation on a hillside. Black smoke is rising into the sky, and a house with illuminated headlights is visible in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area. The image is labeled as 'burning trees' but lacks spatial and temporal specificity.
  m6 [src E08] A firefighter is using a hose to extinguish a wildfire burning trees and vegetation in a forest. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.
  m7 [src E07] A group of people is standing near a truck, observing a wildfire burning trees and vegetation on a hillside. Black smoke is rising into the sky, and a house with illuminated headlights is visible in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.
  m8 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire burning trees and vegetation. Flames are visible, and a house with illuminated headlights is in the foreground. The scene is illuminated by the flames, casting a reddish glow over the area.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 6 lines / 472 tokens; budget fallbacks 0).
OUTCOMES: correct=2, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 1 | evidence in memory (stored at step 1)
  memory about E01: A night scene of a fire incident with multiple fire trucks and firefighters. The building is on fire, and there are ladders and emergency vehicles present. The text on the sign reads '1247' and '1247' is visible on the ladder. The firefighters are wearing yellow and orange uniforms and helmets. There is an American flag visible in the scene.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A fire incident with a building on fire, black smoke, and a car parked in front of a garage. The text '@oaklandfirelive' is visible in the image.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/190; 3:3/248; 4:4/345; 5:4/345; 6:5/408; 7:5/408; 8:5/408; 9:6/472; 10:6/472
FINAL MEMORY:
  m1 [src E01] A night scene of a fire incident with multiple fire trucks and firefighters. The building is on fire, and there are ladders and emergency vehicles present. The text on the sign reads '1247' and '1247' is visible on the ladder. The firefighters are wearing yellow and orange uniforms and helmets. There is an American flag visible in the scene.
  m2 [src E02] A firefighter is standing on top of a fire truck, looking down at a large fire in a building. The fire truck has the number 'E-14' on it. There are cars and a tree visible in the foreground. The sky is blue with some clouds.
  m3 [src E03] A scene of a large explosion with debris scattered around. There is a burning vehicle and smoke in the background. A street sign is visible in the foreground.
  m4 [src E04] A night scene of a fire incident with multiple fire trucks and firefighters. The building is on fire, and there are ladders and emergency vehicles present. The text on the sign reads 'metroPOS' and 'Authorized Dealer'. The firefighters are wearing black uniforms and helmets. There is an American flag visible in the scene.
  m5 [src E06] A fire incident with a building on fire, black smoke, and a car parked in front of a garage. The text '@oaklandfirelive' is visible in the image.
  m6 [src E09] A large fire incident with a building on fire, black smoke, and a car parked in front of a garage. The text '@oaklandfirelive' is visible in the image.
```
