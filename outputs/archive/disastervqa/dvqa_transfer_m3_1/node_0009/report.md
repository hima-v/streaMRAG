# Node 9 (child of node 4)

Archive `dvqa_transfer_m3_1` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 4's strategy, meta harness and evaluation log (`node_0004/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Added features address improvement areas identified in evaluation logs:  
1. **Sequential dependency tracking** enables modeling cause-effect timelines (e.g., fire aftermath > rescue operations).  
2. **Metadata tagging** improves recall efficiency for repetitive environments (e.g., labeling multiple hospital corridors in disaster zones).  
3. Expanded cross-stream validation criteria reduce false abstentions when single-frame evidence suffices despite lacking geometric overlap.  
4. Temporal alignment scoring incentivizes maintaining chronological context during QA, addressing cases where memory compression disrupts event sequences (observed in wildfire/flood streams).  
The 400-word limit permitted minor refinements while preserving structural constraints. Key additions target weaknesses like missing before/after relationships in earthquake/debris analysis and improving temporal reasoning for multi-event queries.
- Strategy rationale: This strategy balances detailed recall with efficient storage by emphasizing actionable details (object-actions like "brewing espresso") and contextual anchors (spatial/temporal markers). Weighted scoring ensures critical information survives compression, while multi-layered validation prevents hallucinations. Fallback mechanisms transparently document trade-offs during evictions caused by capacity limits or coherence issues, aligning with evaluation priorities for precision over volume.
- Change: Added explicit handling of sequential dependencies ("before/after" relationships) and conflict resolution rules for temporal/spatial overlaps. Enhanced compression tier definitions clarify intent behind semantic grouping. Clarified abstention criteria to emphasize evidence-gap penalties rather than general uncertainty.

## Memory strategy (`ef545f19cc52`)

```
Dynamic token allocation optimizes memory for spatial relationships, object-action pairs, and temporal relevance within strict 512-token constraints. Semantic density scores prioritize elements using weighted criteria: spatial specificity (×2), object-action pairs (×1.5), and recency (±3 minutes, ×2). Hybrid eviction combines LRU removal with content-based filtering to retain high-density data and resolve conflicts (e.g., preserving "flooded railway" before generic flood descriptions). Compression tiers reduce redundancy: Tier 1 merges spatial co-occurrences (e.g., "TV on stand" → "entertainment unit"), Tier 2 consolidates repetitive noun groups (e.g., "wooden furniture" → "wooden decor"), Tier 3 strips non-defining adjectives (e.g., "red cup" → "cup"). Citations anchor responses to exact event IDs/timestamps, validated against ≥2 frame overlaps or shared landmarks. Fallback logging records evictions due to token overflow, incoherence, or temporal conflicts. Confidence thresholds (default 0.6) trigger abstentions for ambiguous queries lacking sufficient supporting evidence. Sequential dependency tracking enables "before/after" reasoning via event ID chains. All updates occur post-evidence ingestion but pre-query resolution.
```

## Meta harness (`6d81d29b1111`)

```
Implement dynamic token allocation prioritizing spatial relationships ("on hanger," "near front door"), object-action pairs ("espresso machine brewing coffee"), and temporal proximity (±3 minutes). Hybrid eviction combines LRU with content-based filtering weighted toward critical detail retention. Mandatory citation linkage via exact timestamps/event IDs. Strict <512 token enforcement with three-tier compression:  
1. Spatial layout merging (e.g., "TV on stand" → unified description)  
2. Object list consolidation (e.g., "white walls, brown furniture" → "neutral tones")  
3. Non-critical adjective pruning (e.g., "red counter" → "counter")  
**Enhanced cross-stream validation**: Requires ≥2 overlapping frame confirmations *or* shared semantic context (e.g., recurring landmarks) for location-based answers. Add fallback logging for eviction causes (LRU, token overflow, coherence failure, and now: conflicting temporal dependencies). Maintain confidence threshold default at 0.6 for abstention decisions.  

Scoring evaluates spatial coherence (penalizes omitted relationships), object-action precision (rewards specific pairings), and temporal alignment (bonus for chronological order adherence).  

MEMORY STRATEGY:  
Same core logic, with added support for sequential dependency tracking (e.g., "before/after" relationships via event ID chains) and metadata tagging for recurring spatial patterns (e.g., "kitchen island left side"). Prioritization retains original weights: spatial specificity ×2, object-action pairs ×1.5, recentness ×2.  

EVALUATION CRITERIA:  
Same metrics plus temporal alignment scoring (+/- 0.1 per question based on time-order consistency).
```

## Score

**Node score (mean over streams): 0.32** · correct 8/25 · evidence retained 0.64 · abstained 0.2 · budget fallbacks 9

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.6 | 7 lines, 468 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.6 | 7 lines, 469 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 512 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.8 | 6 lines, 489 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.4 | 2/5 | 0.6 | 6 lines, 417 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with multiple buildings and cars submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
m2 [src E02] A police car with flashing lights is parked on a flooded road with a fallen power pole and wires. The scene is dark and rainy, with a fence and trees in the background. There is no readable text in the image.
m3 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are fallen trees and a fence in the background. The scene appears to be post-disaster recovery.
m4 [src E05] A fallen tree blocks a street, with a house and palm trees visible in the background. The scene appears to be post-disaster recovery.
m5 [src E07] A flooded area with a damaged house, fallen trees, and debris. A yellow barrier is visible in the water. The scene appears to be post-disaster recovery.
m6 [src E08] A flooded area with fallen palm trees and debris. A damaged house and a yellow barrier are visible in the water. The scene appears to be post-disaster recovery.
m7 [src E09] A large indoor shelter with numerous cots covered with Red Cross blankets. People are sitting or lying on the cots, and there are personal belongings scattered around. The scene appears to be a temporary shelter for disaster victims.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | flooded | `invalid_citation` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
m2 [src E02] A flooded street with vehicles, including a minivan, partially submerged in water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
m3 [src E03] A flooded street with a minivan partially submerged in water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
m4 [src E04] A flooded street with people walking through the water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
m5 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and murky, and there is a boat in the background. No readable text in the image.
m6 [src E08] A flooded railway station with multiple train carriages submerged in water. The water level is high, and the railway tracks are partially submerged. No readable text in the image.
m7 [src E09] A group of people are walking through a flooded area, carrying items in buckets. A man is holding a child in a bucket, and another man is carrying a suitcase. The water level is high, and the surroundings are filled with trees and vegetation. No readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m5 [src E05] A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
m6 [src E06] A large crowd of people is gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
m7 [src E07] A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
m8 [src E05] A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background.
m9 [src E09] A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
m10 [src E10] A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest or rural area with trees and vegetation | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m5 [src E05] A social media photo from Twitter, received on 2017-10-17 16:04 UTC. The image shows a night scene with a truck with illuminated lights on a road near a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
m6 [src E06] A social media photo from Twitter, received on 2017-10-18 07:23 UTC. The image shows a night scene with a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
m7 [src E07] A group of people are standing near a truck on a road, observing a large plume of black smoke rising from a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. There is no readable text in the image.
m9 [src E09] A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky. There is no readable text in the image.
m10 [src E10] A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | 1 | `wrong_answer_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_in_memory` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m2 [src E03] A fire scene with a damaged vehicle, smoke, and debris on the ground. There are cars and a truck in the background. The text on the sign reads '12477' and '12477'.
m3 [src E04] A fire scene with a damaged building on fire, smoke, and debris on the ground. There are cars and a truck in the background. The text on the sign reads '12477' and '12477'.
m4 [src E05] A fire scene with smoke rising from a building. The building is a multi-story brick structure with many windows. The sky is visible in the background. There is no readable text in the image.
m5 [src E07] A fire scene with a brick building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.
m6 [src E07] A fire scene with a damaged building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.
m7 [src E09] A fire scene with a large fire consuming a building. The sky is visible in the background. There is no readable text in the image.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.32 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.4
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 468 tokens; budget fallbacks 0).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree blocks a street, with a house and palm trees visible in the background. The scene appears to be post-disaster recovery.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/153; 3:2/153; 4:3/222; 5:4/277; 6:4/277; 7:5/337; 8:6/397; 9:7/468; 10:7/468
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and cars submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
  m2 [src E02] A police car with flashing lights is parked on a flooded road with a fallen power pole and wires. The scene is dark and rainy, with a fence and trees in the background. There is no readable text in the image.
  m3 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are fallen trees and a fence in the background. The scene appears to be post-disaster recovery.
  m4 [src E05] A fallen tree blocks a street, with a house and palm trees visible in the background. The scene appears to be post-disaster recovery.
  m5 [src E07] A flooded area with a damaged house, fallen trees, and debris. A yellow barrier is visible in the water. The scene appears to be post-disaster recovery.
  m6 [src E08] A flooded area with fallen palm trees and debris. A damaged house and a yellow barrier are visible in the water. The scene appears to be post-disaster recovery.
  m7 [src E09] A large indoor shelter with numerous cots covered with Red Cross blankets. People are sitting or lying on the cots, and there are personal belongings scattered around. The scene appears to be a temporary shelter for disaster victims.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 7 lines / 469 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* correct | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: flooded | evidence in memory (stored at step 4)
  cited memory line(s) that do not exist: E04
  memory about E04: A flooded street with people walking through the water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded railway station with multiple train carriages submerged in water. The water level is high, and the railway tracks are partially submerged. No readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/136; 3:3/198; 4:4/258; 5:5/323; 6:5/323; 7:5/323; 8:6/384; 9:7/469; 10:7/469
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
  m2 [src E02] A flooded street with vehicles, including a minivan, partially submerged in water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
  m3 [src E03] A flooded street with a minivan partially submerged in water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
  m4 [src E04] A flooded street with people walking through the water. The street is lined with buildings and shops, and the water level is high. No readable text in the image.
  m5 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and murky, and there is a boat in the background. No readable text in the image.
  m6 [src E08] A flooded railway station with multiple train carriages submerged in water. The water level is high, and the railway tracks are partially submerged. No readable text in the image.
  m7 [src E09] A group of people are walking through a flooded area, carrying items in buckets. A man is holding a child in a bucket, and another man is carrying a suitcase. The water level is high, and the surroundings are filled with trees and vegetation. No readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 6 lines / 512 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:2/160; 3:3/249; 4:4/310; 5:5/397; 6:6/486; 7:6/480/budget_evict_oldest; 8:6/481/budget_evict_oldest; 9:6/484/budget_evict_oldest; 10:6/512/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
  m6 [src E06] A large crowd of people is gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
  m7 [src E07] A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
  m8 [src E05] A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background.
  m9 [src E09] A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
  m10 [src E10] A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 489 tokens; budget fallbacks 4).
OUTCOMES: correct=2, unsupported=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest or rural area with trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/105; 2:2/190; 3:3/295; 4:4/388; 5:5/482; 6:5/462/budget_evict_oldest; 7:5/449/budget_evict_oldest; 8:5/414/budget_evict_oldest; 9:6/502; 10:6/489/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A social media photo from Twitter, received on 2017-10-17 16:04 UTC. The image shows a night scene with a truck with illuminated lights on a road near a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
  m6 [src E06] A social media photo from Twitter, received on 2017-10-18 07:23 UTC. The image shows a night scene with a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
  m7 [src E07] A group of people are standing near a truck on a road, observing a large plume of black smoke rising from a burning area in a forest or rural area with trees and vegetation. There is no readable text in the image.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. There is no readable text in the image.
  m9 [src E09] A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky. There is no readable text in the image.
  m10 [src E10] A large fire is burning in a forest or rural area with trees and vegetation. Flames and smoke are visible. There are people standing near a truck on a road, observing the fire. The fire is intense, with flames and smoke rising into the night sky.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 417 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=2, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 1 | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* wrong_answer_evidence_in_memory | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence in memory (stored at step 4)
  memory about E04: A fire scene with a damaged building on fire, smoke, and debris on the ground. There are cars and a truck in the background. The text on the sign reads '12477' and '12477'.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:1/108; 3:2/182; 4:3/258; 5:4/324; 6:4/324; 7:5/397; 8:6/470; 9:6/417/budget_evict_oldest; 10:6/417
FINAL MEMORY:
  m2 [src E03] A fire scene with a damaged vehicle, smoke, and debris on the ground. There are cars and a truck in the background. The text on the sign reads '12477' and '12477'.
  m3 [src E04] A fire scene with a damaged building on fire, smoke, and debris on the ground. There are cars and a truck in the background. The text on the sign reads '12477' and '12477'.
  m4 [src E05] A fire scene with smoke rising from a building. The building is a multi-story brick structure with many windows. The sky is visible in the background. There is no readable text in the image.
  m5 [src E07] A fire scene with a brick building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.
  m6 [src E07] A fire scene with a damaged building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.
  m7 [src E09] A fire scene with a large fire consuming a building. The sky is visible in the background. There is no readable text in the image.
```
