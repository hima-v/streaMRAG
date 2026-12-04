# Node 4 (child of node 0)

Archive `dvqa_transfer_m3_1` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision sharpens focus on spatial/object priorities while maintaining core principles from the original proposal. Key improvements include:

1. Explicit Sequential Dependency Handling: Added requirements for tracking before/after relationships through timestamp sequencing and narrative continuity checks.

2. Enhanced Compression Granularity: Introduced sub-tier distinctions within each compression layer to preserve more nuanced details.

3. Metadata Tagging System: Proposed labeling recurring spatial patterns enables faster recognition/retrieval of common configurations.

4. Temporal Weighting Calibration: Specified how recency affects both storage duration and retrieval prominence.

5. Validation Stringency: Increased requirement for cross-stream confirmation levels (from "independent sources" to explicit frame overlaps).

Maintained essential elements from original plan while addressing identified weaknesses in evidence linking and temporal coherence. Added measurable criteria for evaluation consistency. Word count preserved at ~390.
- Strategy rationale: This approach balances recall and efficiency by emphasizing actionable context (object interactions, locations) and recency. Weighted scoring prevents loss of mission-critical details (e.g., "fallen tree blocking road" retains higher value than generic descriptors like "damaged building"). Compression tiers progressively remove redundant phrasing while preserving unique identifiers (e.g., retaining "forest" over vague terms). Validation mechanisms reduce hallucinations by cross-referencing adjacent frames. However, improvements could include explicit sequence tracking for before/after dependencies and finer-grained compression rules to discriminate between essential and peripheral details (e.g., differentiating "rescue operation" from incidental elements). Metadata tagging for recurring patterns would further optimize storage.
- Change: **Key Updates:**
- Change: 1. **Priority Scoring Refinement**: Explicitly define how spatial/object/action/temporal features contribute to memory value calculations.
- Change: 2. **Enhanced Compression Granularity**: Introduce sub-tiers within existing layers to differentiate between functionally identical vs. uniquely descriptive phrases.
- Change: 3. **Sequential Dependency Handling**: Add logic to retain "causal bridges" (e.g., pre/post-event relationships affecting narrative flow).
- Change: 4. **Metadata Tagging**: Propose schema for categorizing persistent spatial configurations (e.g., "workshop right zone") to accelerate pattern recognition.
- Change: 5. **Validation Rule Adjustment**: Clarify whether cross-stream overlap applies *only* to adjacent scenes or extends to temporally proximate ones.

## Memory strategy (`11c9ec683192`)

```
The memory strategy dynamically allocates tokens to preserve critical spatial, temporal, and causal relationships while adhering to strict 512-token limits. Semantic density—defined by spatial specificity (×2 weighting), object-action pairs (×1.5 weighting), and recentness (×2 for ±3-minute proximity)—drives prioritization. Hybrid eviction merges LRU principles with content-based filtering: low-scoring memories expire first unless overriding coherence requirements justify retention. Three-tier compression minimizes redundancy without eroding contextual integrity:  
1. **Tier 1**: Merge spatially collocated objects into singular descriptors (e.g., "TV on stand" → "entertainment unit").  
2. **Tier 2**: Consolidate repeated object lists (e.g., "wooden shelves, wooden table" → "wood furnishings").  
3. **Tier 3**: Strip non-defining adjectives (e.g., "blue sofa" → "sofa").  
Citations link answers to exact timestamps/event IDs. Cross-stream validation (≥2 frame overlaps) ensures spatial consistency across adjacent scenes. Abstention occurs below confidence thresholds (default 0.6), penalized only if critical evidence gaps exist. Logging captures eviction triggers (token overflows, incoherence failures).
```

## Meta harness (`652a915698da`)

```
META HARNESS:
Implement dynamic token allocation prioritizing spatial relationships ("on hanger," "near front door"), object-action pairs ("espresso machine brewing coffee"), and temporal proximity (±3 minutes). Hybrid eviction combines LRU with content-based filtering weighted toward critical detail retention. Mandatory citation linkage via exact timestamps/event IDs. Strict <512 token enforcement with three-tier compression:  
1. Spatial layout merging (e.g., "TV on stand" → unified description)  
2. Object list consolidation (e.g., "white walls, brown furniture" → "neutral tones")  
3. Non-critical adjective pruning (e.g., "red counter" → "counter")  
Cross-stream validation requires ≥2 overlapping frame confirmations for location-based answers. Fallback logging tracks eviction causes (LRU, token overflow, coherence failure). Confidence threshold defaults to 0.6 for abstention decisions. Scoring evaluates spatial coherence (penalizes omitted relationships) and object-action precision (rewards specific pairings).

MEMORY STRATEGY:
Prioritization assigns weights: spatial specificity ×2, object-action pairs ×1.5. Recent events (>±3 min) receive double retrieval weight. Hybrid eviction uses LRU for low-priority content but preserves high-semantic-value fragments during budget exhaustion. Tiered compression reduces redundancy without losing unique details. Cross-stream validation resolves ambiguities between adjacent scenes. All citations align strictly with query segments.

EVALUATION CRITERIA:
Measure success via:  
1. Spatial accuracy (missing key relationships → penalty)  
2. Object-action fidelity (vague vs precise descriptions)  
3. Temporal relevance (prioritization of nearby events)  
4. Coherence preservation (summary completeness under compression)  
5. Hallucination reduction (confidence-threshold-driven abstentions)

IMPROVEMENT AREAS:  
Add explicit handling for sequential dependency tracking (e.g., "before/after" relationships) and enhance compression tier granularity for better detail discrimination. Consider adding metadata tagging for recurring spatial patterns (e.g., "kitchen island left side").
```

## Score

**Node score (mean over streams): 0.3** · correct 7/25 · evidence retained 0.72 · abstained 0.12 · budget fallbacks 7

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.3 | 1/5 | 0.6 | 7 lines, 498 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.0 | 0/5 | 0.8 | 7 lines, 500 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.6 | 3/5 | 1.0 | 6 lines, 488 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 479 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 480 tok |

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
m2 [src E02] A police SUV with flashing lights is parked on a flooded road with power lines down and a fallen utility pole. The scene is rainy and the road is wet.
m3 [src E03] Aerial view of a flooded area with cars driving through the water. The scene includes a road with power lines and a fallen utility pole. The text '2017-09-19 17:03 UTC' indicates the timestamp of the image.
m4 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The text '2017-09-19 18:03 UTC' indicates the timestamp of the image.
m5 [src E05] A fallen tree blocks a street, with a house and palm trees visible in the background. The scene is wet and cloudy.
m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. The text '2017-09-19 18:40 UTC' indicates the timestamp of the image.
m7 [src E08] A flooded area with damaged buildings, fallen palm trees, and debris on the ground. The scene includes a streetlight and a body of water in the background.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied by people. The scene is crowded with individuals and supplies, and there is a sign indicating 'No smoking' in the background.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m3 [src E04] A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and murky, and there is a boat in the background. There is no readable text in the image.
m5 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the people in the boat. There is a cow in the boat with the civilians. The soldiers are wearing life jackets and are using a boat to transport the people. There is no readable text in the image.
m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
m8 [src E09] A group of people are walking through a flooded street. They are carrying items in plastic buckets and basins. There are soldiers in the background. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
m9 [src E10] A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is a black and white striped bridge in the background.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | Concrete and brick | `correct` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `invalid_citation` | yes |

Final memory:

```
m4 [src E04] A woman is riding a yellow tricycle with a cart attached, passing by a partially destroyed building with debris scattered around. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. The scene suggests a recent disaster or accident.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a survivor, through a partially destroyed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
m6 [src E07] A car is partially buried under debris from a collapsed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
m7 [src E08] A yellow excavator is working on a partially destroyed building, with debris scattered around. Rescue workers are present, and a power line is visible in the foreground. The scene suggests a recent disaster or accident.
m8 [src E09] E09: A large crowd of rescue workers and civilians are gathered around a partially destroyed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
m9 [src E10] A dog is searching for survivors in a partially destroyed building. There are clothes and a red coat on the ground. The scene suggests a recent disaster or accident.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `invalid_citation` | no |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Two people are walking through a burnt area with trees and grass on fire. The scene is dark and smoky.
m4 [src E04] A firefighter is using a flashlight to illuminate a burning area with trees and grass on fire. The scene is dark and smoky.
m5 [src E05] A truck with illuminated headlights is driving through a burning area with trees and grass on fire. The scene is dark and smoky.
m6 [src E07] A group of people is standing near a truck on a road, observing a large plume of black smoke rising from a burning area in the distance. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
m7 [src E08] A firefighter is using a hose to extinguish a fire in a forest. The scene is outdoors with a house and a fence visible in the background. There is no readable text in the image.
m8 [src E09] A large fire is burning in a forest at night, with trees and flames visible. There are people standing on a bridge watching the fire, and a police car with lights on is present. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
m9 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forest at night. Trees and flames are visible, and there are people standing nearby. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m3 [src E03] A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
m4 [src E04] A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
m5 [src E06] A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
m6 [src E08] A large explosion has occurred, with smoke and debris visible. There are soldiers and civilians present, with cars and a damaged building in the background. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
m7 [src E06] A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
m8 [src E10] A large fire is burning in an industrial area, with black smoke and flames visible. There are buildings and a damaged structure in the foreground. The scene is at night.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.3 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.6, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 498 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with cars driving through the water. The scene includes a road with power lines and a fallen utility pole. The text '2017-09-19 17:03 UTC' indicates the timestamp of the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree blocks a street, with a house and palm trees visible in the background. The scene is wet and cloudy.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/150; 3:3/233; 4:4/320; 5:5/373; 6:5/373; 7:6/460; 8:6/428/budget_evict_oldest; 9:7/498; 10:7/498
FINAL MEMORY:
  m2 [src E02] A police SUV with flashing lights is parked on a flooded road with power lines down and a fallen utility pole. The scene is rainy and the road is wet.
  m3 [src E03] Aerial view of a flooded area with cars driving through the water. The scene includes a road with power lines and a fallen utility pole. The text '2017-09-19 17:03 UTC' indicates the timestamp of the image.
  m4 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The text '2017-09-19 18:03 UTC' indicates the timestamp of the image.
  m5 [src E05] A fallen tree blocks a street, with a house and palm trees visible in the background. The scene is wet and cloudy.
  m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. The text '2017-09-19 18:40 UTC' indicates the timestamp of the image.
  m7 [src E08] A flooded area with damaged buildings, fallen palm trees, and debris on the ground. The scene includes a streetlight and a body of water in the background.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied by people. The scene is crowded with individuals and supplies, and there is a sign indicating 'No smoking' in the background.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 7 lines / 500 tokens; budget fallbacks 1).
OUTCOMES: invalid_citation=2, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
  memory about E04: A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* unnecessary_abstention | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is a black and white striped bridge in the background.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/159; 3:2/159; 4:3/222; 5:4/289; 6:5/352; 7:6/447; 8:7/512; 9:6/433/budget_evict_oldest; 10:7/500
FINAL MEMORY:
  m3 [src E04] A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and murky, and there is a boat in the background. There is no readable text in the image.
  m5 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
  m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the people in the boat. There is a cow in the boat with the civilians. The soldiers are wearing life jackets and are using a boat to transport the people. There is no readable text in the image.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  m8 [src E09] A group of people are walking through a flooded street. They are carrying items in plastic buckets and basins. There are soldiers in the background. The water level is high, and the street is lined with buildings and shops. There is no readable text in the image.
  m9 [src E10] A flooded street with multiple people walking through the water. The water level is high, and the street is lined with buildings and shops. There is a black and white striped bridge in the background.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 1.0 of the questions; final memory 6 lines / 488 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: Concrete and brick | evidence in memory (stored at step 4)
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 9)
  memory about E09: E09: A large crowd of rescue workers and civilians are gathered around a partially destroyed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: m10
  memory about E10: A dog is searching for survivors in a partially destroyed building. There are clothes and a red coat on the ground. The scene suggests a recent disaster or accident.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/96; 2:2/168; 3:3/270; 4:4/351; 5:5/451; 6:5/451; 7:5/441/budget_evict_oldest; 8:6/509; 9:5/429/budget_evict_oldest; 10:6/488
FINAL MEMORY:
  m4 [src E04] A woman is riding a yellow tricycle with a cart attached, passing by a partially destroyed building with debris scattered around. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. The scene suggests a recent disaster or accident.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a survivor, through a partially destroyed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
  m6 [src E07] A car is partially buried under debris from a collapsed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
  m7 [src E08] A yellow excavator is working on a partially destroyed building, with debris scattered around. Rescue workers are present, and a power line is visible in the foreground. The scene suggests a recent disaster or accident.
  m8 [src E09] E09: A large crowd of rescue workers and civilians are gathered around a partially destroyed building. The building appears to be made of concrete and brick, with large sections of the roof and walls collapsed. Debris is scattered around the area, and power lines are visible in the foreground. The scene suggests a recent disaster or accident.
  m9 [src E10] A dog is searching for survivors in a partially destroyed building. There are clothes and a red coat on the ground. The scene suggests a recent disaster or accident.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 479 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=3

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 10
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
  cited memory line(s) that do not exist: E09
  memory about E09: A large fire is burning in a forest at night, with trees and flames visible. There are people standing on a bridge watching the fire, and a police car with lights on is present. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/50; 2:2/102; 3:3/152; 4:4/207; 5:5/261; 6:5/261; 7:6/340; 8:7/407; 9:8/495; 10:7/479/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two people are walking through a burnt area with trees and grass on fire. The scene is dark and smoky.
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area with trees and grass on fire. The scene is dark and smoky.
  m5 [src E05] A truck with illuminated headlights is driving through a burning area with trees and grass on fire. The scene is dark and smoky.
  m6 [src E07] A group of people is standing near a truck on a road, observing a large plume of black smoke rising from a burning area in the distance. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
  m7 [src E08] A firefighter is using a hose to extinguish a fire in a forest. The scene is outdoors with a house and a fence visible in the background. There is no readable text in the image.
  m8 [src E09] A large fire is burning in a forest at night, with trees and flames visible. There are people standing on a bridge watching the fire, and a police car with lights on is present. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forest at night. Trees and flames are visible, and there are people standing nearby. The scene is outdoors with a clear sky and mountains in the background. There is no readable text in the image.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 480 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_in_memory | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night. | A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:2/178; 3:3/252; 4:4/357; 5:4/357; 6:5/438; 7:5/438; 8:5/426/budget_evict_oldest; 9:6/505; 10:6/480/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
  m4 [src E04] A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
  m5 [src E06] A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
  m6 [src E08] A large explosion has occurred, with smoke and debris visible. There are soldiers and civilians present, with cars and a damaged building in the background. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
  m7 [src E06] A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
  m8 [src E10] A large fire is burning in an industrial area, with black smoke and flames visible. There are buildings and a damaged structure in the foreground. The scene is at night.
```
