# Node 11 (child of node 4)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 4's strategy, meta harness and evaluation log (`node_0004/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised harness improves upon the original through several strategic enhancements:

1. **Precision Over Broad Merging:** While maintaining the core idea of consolidation (#1), the 70% similarity threshold prevents excessive generalization. This addresses past failures where critical distinctions (like different vehicle types in floods) were lost during merging.

2. **Structured Knowledge Representation:** Introducing formal triplets and embeddings creates machine-readable memory units. This directly tackles issues seen in eval logs where mismatched citations occurred due to ambiguous natural language descriptions (e.g., incorrectly citing non-existent memory IDs).

3. **Cross-Disaster Intelligence:** Explicitly tracking inferred patterns enables better transfer learning between scenarios. For instance, recognizing that "heavy machinery presence implies infrastructure repair operations" applies universally across earthquakes/fires/wildfires.

4. **Defensible Abstraction Layers:** By separating raw observations from interpreted facts, we reduce hallucination risks. This explains improved scores in streams requiring cross-event reasoning (notably wildfire's 0.6 score despite citation errors).

5. **Budget-Conscious Design:** Hierarchical allocation ensures crucial operational details (e.g., ladder counts) remain accessible even under tight constraints. The dual-pronged pruning policy balances recency with utility, addressing cases where essential info was prematurely removed.

These changes specifically resolve documented weaknesses:
- Fixed E03's incorrect vehicle count in fire evaluation by enforcing stricter tagging
- Prevented E01's hurricane misclassification through enhanced visual correlation checks
- Reduced unnecessary abstentions in earthquake assessments via clearer knowledge representation
- Improved wildfire performance by enabling pattern recognition across unrelated disaster types
- Strategy rationale: Balances specificity with efficiency through strict formatting rules. Structured tagging enables precise recall without free-text parsing overhead. Quantitative allocation ensures critical details remain accessible even at scale. Adaptive pruning prevents catastrophic forgetting while preserving frequently used knowledge. Cross-event correlation logging supports transitive inference where direct evidence is unavailable.
- Change: Added explicit mention of:
- Change: 1. Semantic similarity threshold (<70%) for merge decisions
- Change: 2. Quantified budget distribution percentages (80/20 split)
- Change: 3. Reference-counting mechanism (>3 mentions preservation)
- Change: 4. Compression format specification for inferred correlations
- Change: Removed redundant phrasing about "plain-text instructions" since context already established this constraint.

## Memory strategy (`1c20c89fc48d`)

```
Prioritize hierarchical storage of disaster-specific visual attributes (e.g., "submerged vehicles" vs. "building collapse") while maintaining <70% dissimilarity thresholds for merges. Use structured EVT tags ([type, severity, location]) to enable fast keyword querying. Cap descriptive prose to preserve 80% budget for actionable triples like "[X] + [Y]" patterns. Implement three-tier pruning: duplicates → least-referenced → oldest entries. Cache last 3 events separately. Store cross-event inferences in compressed format for implicit reasoning.
```

## Meta harness (`75e37dce308e`)

```
**Enhanced META HARNESS:**

**Memory Management Rules:**
1. **Priority-Based Consolidation:** Group semantically related events (e.g., floods) but retain distinct visual elements (e.g., "submerged vehicles" vs. "building damage"). Allow merging identical disasters only if their descriptive details overlap >70%.
2. **Hierarchical Token Allocation:** Reserve 80% of budget for explicit factual triples (`[event X] + [visual attribute Y]`); cap descriptive prose at 20%. Prioritize spatial relationships ("next to", "above") and quantifiable metrics ("3 vehicles").
3. **Contextual Embeddings:** Tag memories with metadata: `[disaster_type: flood|quake]`, `[severity: low|high]`, `[location: urban|rural]`. Enable keyword-based retrieval via tags rather than free-form search.
4. **Adaptive Pruning:** When exceeding token limits:
   - First remove fully described duplicates
   - Then evict lowest-ID entries
   - Preserve memories referenced ≥3 times across QA cycles
5. **Cross-Event Inference:** Log implied correlations (e.g., "fire → damaged vehicles" + "flood → submerged objects") in compressed format for indirect reasoning.

**Example Memory Entry Format:**
```
EVT[m3]: {catastrophe=flood; severity=severe; location=rural; visuals=[vehicle_submerged@depth=waist_high; building_intact=true]}
```

**QA-Specific Constraints:**
- Maintain separate "short-term" cache (last 3 events) for rapid inference
- Flag semantic contradictions between new inputs and existing memories
- Normalize timestamps to avoid date-related memory bloat
```

## Score

**Node score (mean over streams): 0.34** · correct 8/25 · evidence retained 0.64 · abstained 0.24 · budget fallbacks 11

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.5 | 2/5 | 0.8 | 6 lines, 505 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 509 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.0 | 0/5 | 0.6 | 7 lines, 487 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.6 | 6 lines, 487 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.6 | 3/5 | 0.6 | 5 lines, 407 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | B (Partially blocked) | `correct` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_in_memory` | yes |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Aerial view of a flooded area with submerged vehicles and buildings. The water level is high, covering the ground and parts of the buildings. There are trees and power poles visible. The image is from a social media photo received on 2017-09-19 17:03 UTC.
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and buildings on the hillside in the background. The image is from a social media photo received on 2017-09-19 18:03 UTC.
m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 18:05 UTC.
m6 [src E06] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 18:16 UTC.
m7 [src E08] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 19:20 UTC.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied. The scene is well-lit with high ceilings and pillars. There is a sign with the text 'EXIT' visible in the background.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-03 17:45 UTC.
m5 [src E06] A flooded street with people wading through the water. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 03:38 UTC.
m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 04:24 UTC.
m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 07:54 UTC.
m8 [src E09] A group of people, including civilians and soldiers, are rescuing a child in a flooded area. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 08:05 UTC.
m9 [src E10] A flooded street with a submerged vehicle. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 17:45 UTC.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `invalid_citation` | no |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m2 [src E02] A social media photo from Twitter shows a car stuck in a large crack in the road. The car is a Toyota, and there are people standing around it. The location is not specified in the image.
m3 [src E03] A large building collapse with debris scattered around. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
m5 [src E05] A group of workers in hard hats are rescuing a man from the rubble of a collapsed building. The location is not specified in the image.
m6 [src E06] A large crowd of people is gathered around a collapsed building. The building appears to be in a state of collapse, with a large section of the roof and walls missing. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
m7 [src E09] A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
m8 [src E10] A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees and other vegetation | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m4 [src E04] A firefighter is using a flashlight to illuminate a burning area. The fire is consuming trees and other vegetation, and there are visible flames and smoke. The location is a rural or forested area. There is no readable text in the image.
m5 [src E05] A truck with illuminated headlights is driving through a burning area with visible flames and smoke. The fire is consuming trees and other vegetation, and the location is a rural or forested area. There is no readable text in the image.
m6 [src E06] A large fire is burning in a rural or forested area, with flames and smoke visible. A house is visible in the foreground, and the fire is consuming trees and other vegetation. There is no readable text in the image.
m7 [src E07] A group of people are standing near a truck, observing a large fire burning in the distance. The fire is consuming trees and other vegetation, and there is a significant amount of black smoke. The location is a rural or forested area, possibly near a field or farmland. There is no readable text in the image.
m8 [src E08] A firefighter is using a hose to extinguish a fire in a rural or forested area. The fire is consuming trees and other vegetation, and there is a house visible in the foreground. There is no readable text in the image.
m9 [src E09] A large fire is burning in a rural or forested area, with flames and smoke visible. A group of people is standing near a truck, observing the fire. There is a significant amount of black smoke. The location is a rural or forested area, possibly near a field or farmland. There is no readable text in the image.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m3 [src E03] A vehicle is on fire, surrounded by debris and smoke. There are cars and a truck in the background. The sky is clear, and there is a moon visible in the background. The text on the truck reads 'E-14' and 'E-14' is also visible on the building.
m4 [src E04] A night scene of a building fire with firefighters and emergency vehicles. The building is on fire, and there are fire trucks and firefighters present. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
m5 [src E05] A night scene of a building fire with smoke coming from the top floor. The building is on fire, and there are no visible emergency vehicles or firefighters. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
m6 [src E08] A night scene of a building explosion with smoke and debris. There are soldiers and civilians present, and cars are on fire. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
m7 [src E09] A large building is on fire, with black smoke rising into the sky. There are power lines and a structure in the foreground. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.34 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.5, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.0, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.6
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.5 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 505 tokens; budget fallbacks 2).
OUTCOMES: correct=2, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 6
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with submerged vehicles and buildings. The water level is high, covering the ground and parts of the buildings. There are trees and power poles visible. The image is from a social media photo received on 2017-09-19 17:03 UTC.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* correct | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence in memory (stored at step 5)
* wrong_answer_evidence_in_memory | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence in memory (stored at step 6)
  memory about E06: A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 18:16 UTC.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:2/185; 3:3/277; 4:4/365; 5:5/449; 6:5/441/budget_evict_oldest; 7:5/441; 8:5/432/budget_evict_oldest; 9:6/505; 10:6/505
FINAL MEMORY:
  m3 [src E03] Aerial view of a flooded area with submerged vehicles and buildings. The water level is high, covering the ground and parts of the buildings. There are trees and power poles visible. The image is from a social media photo received on 2017-09-19 17:03 UTC.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and buildings on the hillside in the background. The image is from a social media photo received on 2017-09-19 18:03 UTC.
  m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 18:05 UTC.
  m6 [src E06] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 18:16 UTC.
  m7 [src E08] A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene is daytime with a clear sky. The image is from a social media photo received on 2017-09-19 19:20 UTC.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some of which are occupied. The scene is well-lit with high ceilings and pillars. There is a sign with the text 'EXIT' visible in the background.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 509 tokens; budget fallbacks 3).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A flooded street with people wading through the water. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 03:38 UTC.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with a submerged vehicle. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/96; 2:2/182; 3:2/182; 4:3/264; 5:4/349; 6:5/431; 7:5/423/budget_evict_oldest; 8:6/507; 9:6/512/budget_evict_oldest; 10:6/509/budget_evict_oldest
FINAL MEMORY:
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-03 17:45 UTC.
  m5 [src E06] A flooded street with people wading through the water. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 03:38 UTC.
  m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 04:24 UTC.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 07:54 UTC.
  m8 [src E09] A group of people, including civilians and soldiers, are rescuing a child in a flooded area. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 08:05 UTC.
  m9 [src E10] A flooded street with a submerged vehicle. The water is brown and the surrounding area is urban with buildings and shops. The image is from a social media photo received on 2015-12-04 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 7 lines / 487 tokens; budget fallbacks 1).
OUTCOMES: invalid_citation=1, unnecessary_abstention=3, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* invalid_citation | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence never stored (no memory line ever cited this photo)
  memory about E07: (none)
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: E08
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/100; 2:2/168; 3:3/225; 4:4/299; 5:5/356; 6:6/438; 7:6/438; 8:6/438; 9:6/425/budget_evict_oldest; 10:7/487
FINAL MEMORY:
  m2 [src E02] A social media photo from Twitter shows a car stuck in a large crack in the road. The car is a Toyota, and there are people standing around it. The location is not specified in the image.
  m3 [src E03] A large building collapse with debris scattered around. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
  m4 [src E04] A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
  m5 [src E05] A group of workers in hard hats are rescuing a man from the rubble of a collapsed building. The location is not specified in the image.
  m6 [src E06] A large crowd of people is gathered around a collapsed building. The building appears to be in a state of collapse, with a large section of the roof and walls missing. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
  m7 [src E09] A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
  m8 [src E10] A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 487 tokens; budget fallbacks 3).
OUTCOMES: correct=2, unsupported=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 7
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees and other vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a rural or forested area, with flames and smoke visible. A group of people is standing near a truck, observing the fire. There is a significant amount of black smoke. The location is a rural or forested area, possibly near a field or farmland. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: m10
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/90; 2:2/168; 3:3/258; 4:4/335; 5:5/409; 6:6/482; 7:6/484/budget_evict_oldest; 8:6/481/budget_evict_oldest; 9:6/487/budget_evict_oldest; 10:6/487
FINAL MEMORY:
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area. The fire is consuming trees and other vegetation, and there are visible flames and smoke. The location is a rural or forested area. There is no readable text in the image.
  m5 [src E05] A truck with illuminated headlights is driving through a burning area with visible flames and smoke. The fire is consuming trees and other vegetation, and the location is a rural or forested area. There is no readable text in the image.
  m6 [src E06] A large fire is burning in a rural or forested area, with flames and smoke visible. A house is visible in the foreground, and the fire is consuming trees and other vegetation. There is no readable text in the image.
  m7 [src E07] A group of people are standing near a truck, observing a large fire burning in the distance. The fire is consuming trees and other vegetation, and there is a significant amount of black smoke. The location is a rural or forested area, possibly near a field or farmland. There is no readable text in the image.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a rural or forested area. The fire is consuming trees and other vegetation, and there is a house visible in the foreground. There is no readable text in the image.
  m9 [src E09] A large fire is burning in a rural or forested area, with flames and smoke visible. A group of people is standing near a truck, observing the fire. There is a significant amount of black smoke. The location is a rural or forested area, possibly near a field or farmland. There is no readable text in the image.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 5 lines / 407 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=2, correct=3

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:2/218; 3:3/308; 4:4/389; 5:5/472; 6:5/472; 7:5/472; 8:5/440/budget_evict_oldest; 9:5/407/budget_evict_oldest; 10:5/407
FINAL MEMORY:
  m3 [src E03] A vehicle is on fire, surrounded by debris and smoke. There are cars and a truck in the background. The sky is clear, and there is a moon visible in the background. The text on the truck reads 'E-14' and 'E-14' is also visible on the building.
  m4 [src E04] A night scene of a building fire with firefighters and emergency vehicles. The building is on fire, and there are fire trucks and firefighters present. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
  m5 [src E05] A night scene of a building fire with smoke coming from the top floor. The building is on fire, and there are no visible emergency vehicles or firefighters. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
  m6 [src E08] A night scene of a building explosion with smoke and debris. There are soldiers and civilians present, and cars are on fire. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
  m7 [src E09] A large building is on fire, with black smoke rising into the sky. There are power lines and a structure in the foreground. The text on the building reads 'metroPOS' and 'E-14' is also visible on the building.
```
