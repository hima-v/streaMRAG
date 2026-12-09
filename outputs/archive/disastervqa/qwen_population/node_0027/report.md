# Node 27 (child of node 17)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 17's strategy, meta harness and evaluation log (`node_0017/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision strengthens redundancy elimination by enforcing stricter lexical matching criteria and adding fallback mechanisms for token limits. It enhances spatial awareness through implicit anchor preservation and cross-references geospatial data with OpenStreetMap. The hierarchical temporal chaining now includes corroboration requirements to reduce false links, while temporal decay uses exponential functions for smoother degradation. Semantic consistency checks prevent contradictory merges (critical in disaster contexts), and structured formatting enables machine-readable validation. Token optimizations include hash-based templating and triplet standardization to better control output size. These changes address observed failures (e.g., premature deletions in flood streams) while maintaining computational efficiency within the 512-token cap.
- Strategy rationale: This strategy optimizes memory efficiency by focusing on verifiable spatial-temporal relationships and structured facts. Merging criteria prevent redundancy without losing contextually unique events, while triple storage minimizes token waste. High-confidence filters ensure reliability, and hierarchical chaining enables inferential reasoning. Geofencing aligns with real-world constraints, and template caching addresses verbosity from repetitive patterns. The approach balances precision (via confidence thresholds) and coverage (through temporal links), adapting dynamically to evidence validity—critical when questions test specific factual accuracy rather than general comprehension.
- Change: Added geofence validation to enforce spatial relevance
- Change: Refined conflict resolution rules (spatial priority over temporal)
- Change: Emphasized atomic triples for granular fact retention
- Change: Introduced explicit decay mechanisms for outdated information
- Change: Clarified cache implementation for recurring structures
- Change: Strengthened deletion logic for low-confidence/misaligned entries

## Memory strategy (`154b7a517e77`)

```
Prioritize retaining spatially explicit details (coordinates, landmarks), temporally linked events, and high-confidence domain-specific attributes. Merge duplicates via ≥70% lexical overlap + spatial-temporal proximity (±10m/±1h). Store atomic subject-predicate-object triples to reduce redundancy. Apply confidence thresholds (≥0.8) for retention; discard unverified claims. Maintain hierarchical chains linking overlapping location-duration intervals. Cache repetitive structures (e.g., timestamps) as reusable templates. Enforce ≤512-token limit, favoring concise summaries. Update memories hierarchically: spatial > temporal > confidence > recency. Enable geofence validation to discard irrelevant spatial data.
```

## Meta harness (`574af50b2087`)

```
**Revised Meta Harness:** **Core Memory Constraints:** 1. **Strict Redundancy Elimination:** Merge entries only if ≥70% lexical overlap *and* spatial/temporal alignment exists (e.g., same geolocation ±10m, same time window ±1h). Use Jaccard index on noun phrases (building names, disaster types) for critical matches. Prioritize merging semantically identical repetitive descriptions (e.g., "A social media photo..."). 2. **Spatial Explicitness Mandate:** Prefer verbatim coordinates ("X.Y Z St.") over vague terms ("near downtown") when available. Geotags must map to OpenStreetMap features (road IDs, landmarks) for indexing. Include structural descriptors (e.g., "hospital", "commercial building") as implicit spatial anchors. 3. **Hierarchical Temporal Chains:** Link events via `(location, duration)` overlaps. For example, connect E05→E06 if both occur at "downtown intersection" between 15:00–16:00. Discard isolated timestamps lacking spatial anchors unless corroborated by ≥2 other events within ±2h. 4. **Confidence-Driven Updates:** Replace prior memories only if new claim has ≥80% confidence AND contradicts existing data (e.g., conflicting disaster timelines). Log updates with confidence scores (e.g., `Updated E03@14:00 → Confidence: 0.85`). 5. **Structured Attribute Preservation:** Retain top-3 entity-value pairs per event (e.g., `"building_class: hospital"`, `"damage_level: partial"`). Enforce atomicity: split compound sentences into triples (subject-predicate-object). Tag entities with semantic labels (e.g., `[DISASTER_TYPE]`). --- **Token Efficiency Optimization:** - Cap descriptive clauses at 12 words/event. Prune adjectives violating >50% repetition rate. - Cache repeated structures (e.g., "social media post dated [timestamp]") as reusable templates using hash keys (e.g., `PHOTO_TEMPLATE_12345`). - Aggregate similar disasters under shared metadata tags (e.g., `#Wildfire` instead of full descriptions). --- **Dynamic Evaluation Protocol:** ```python def calculate_score(correct_count, abstained_count, contradiction_penalty): recall = correct_count / len(questions) if questions else 0 precision = correct_count / (correct_count + abs(wrong_answers)) if (correct_count + abs(wrong_answers)) > 0 else 0 # Precision-recall harmonic mean f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0 return { 'f1': round(f1, 2), 'penalty_adjustment': max(-contradiction_penalty * len(contradictions), 0), 'efficiency_ratio': sum(answer_lengths)/sum(token_counts) } ``` --- **Critical Failures Mitigation:** - Add **geofence-based filtering**: Discard memories outside predefined regions (e.g., hurricane zones vs. earthquake faults). Cross-reference geolocation against OSM datasets during retrieval. - Implement **conflict resolution hierarchy**: Spatial > temporal > confidence > recency. In case of ties, prioritize higher-confidence sources. - Introduce **temporal decay**: Halve memory relevance every 6 hours absent reinforcement. Decay function: $ \text{relevance} = e^{-k\Delta t} $, where $ k = \ln(2)/6 \, \text{hours}^{-1} $.
```

## Score

**Node score (mean over streams): 0.16** · correct 4/25 · evidence retained 0.72 · abstained 0.44 · budget fallbacks 1

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 388 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.0 | 0/5 | 0.4 | 5 lines, 276 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 367 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 470 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 462 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Aerial view of a flooded area with buildings and vehicles submerged in water.
m4 [src E04] A social media photo shows a flooded area with buildings and vehicles submerged in water.
m5 [src E05] A social media photo shows a flooded area with buildings and vehicles submerged in water.
m6 [src E06] A social media photo shows a flooded area with buildings and vehicles submerged in water.
m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with buildings and vehicles submerged in water.
m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with buildings and vehicles submerged in water.
m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with buildings and vehicles submerged in water.
m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with buildings and vehicles submerged in water.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | C (Highway) | `wrong_answer_evidence_in_memory` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A social media photo was posted on Twitter on December 4, 2015, at 17:45 UTC.
m7 [src E07] A social media photo was posted on Twitter on December 4, 2015, at 04:24 UTC.
m8 [src E08] A social media photo was posted on Twitter on December 4, 2015, at 07:54 UTC.
m9 [src E09] A social media photo was posted on Twitter on December 4, 2015, at 08:05 UTC.
m10 [src E10] A social media photo was posted on Twitter on December 4, 2015, at 17:45 UTC.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | B (Partially damaged) | `wrong_answer_evidence_in_memory` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m1 [src E01] Two workers are seen standing on a ladder, inspecting the damaged building.
m5 [src E05] A social media photo (Twitter), posted 2017-09-21 07:14 UTC.
m6 [src E06] A social media photo (Twitter), posted 2017-09-21 07:16 UTC.
m7 [src E07] A social media photo (Twitter), posted 2017-09-21 08:35 UTC.
m8 [src E08] A social media photo (Twitter), posted 2017-09-21 08:44 UTC.
m9 [src E09] A social media photo (Twitter), posted 2017-09-21 10:33 UTC.
m10 [src E10] A social media photo (Twitter), posted 2017-09-21 10:48 UTC.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E04] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m5 [src E05] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m6 [src E06] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m7 [src E07] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m8 [src E08] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m9 [src E09] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
m10 [src E10] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_in_memory` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A large fire has broken out in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m4 [src E04] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m5 [src E05] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m6 [src E06] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m7 [src E07] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m8 [src E08] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m9 [src E09] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
m10 [src E10] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 8 lines / 388 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A social media photo shows a flooded area with buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* unnecessary_abstention | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded area with buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo posted on Twitter at 19:20 UTC shows a flooded area with buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/42; 2:2/88; 3:2/85; 4:2/85; 5:3/128; 6:4/171; 7:5/225; 8:6/279; 9:7/333; 10:8/388
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with buildings and vehicles submerged in water.
  m4 [src E04] A social media photo shows a flooded area with buildings and vehicles submerged in water.
  m5 [src E05] A social media photo shows a flooded area with buildings and vehicles submerged in water.
  m6 [src E06] A social media photo shows a flooded area with buildings and vehicles submerged in water.
  m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with buildings and vehicles submerged in water.
  m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with buildings and vehicles submerged in water.
  m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with buildings and vehicles submerged in water.
  m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with buildings and vehicles submerged in water.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.4 of the questions; final memory 5 lines / 276 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=3, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* abstained_evidence_missing | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_in_memory | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: C (Highway) | evidence in memory (stored at step 8)
  memory about E08: A social media photo was posted on Twitter on December 4, 2015, at 07:54 UTC.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A social media photo was posted on Twitter on December 4, 2015, at 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/55; 2:2/110; 3:2/110; 4:2/110; 5:2/110; 6:2/110; 7:2/110; 8:3/165; 9:4/220; 10:5/276
FINAL MEMORY:
  m1 [src E01] A social media photo was posted on Twitter on December 4, 2015, at 17:45 UTC.
  m7 [src E07] A social media photo was posted on Twitter on December 4, 2015, at 04:24 UTC.
  m8 [src E08] A social media photo was posted on Twitter on December 4, 2015, at 07:54 UTC.
  m9 [src E09] A social media photo was posted on Twitter on December 4, 2015, at 08:05 UTC.
  m10 [src E10] A social media photo was posted on Twitter on December 4, 2015, at 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 7 lines / 367 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* wrong_answer_evidence_in_memory | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: B (Partially damaged) | evidence in memory (stored at step 7)
  memory about E07: A social media photo (Twitter), posted 2017-09-21 08:35 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A social media photo (Twitter), posted 2017-09-21 08:44 UTC.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo (Twitter), posted 2017-09-21 10:33 UTC.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/42; 2:2/86; 3:2/87; 4:3/132; 5:2/96; 6:3/150; 7:4/204; 8:5/258; 9:6/312; 10:7/367
FINAL MEMORY:
  m1 [src E01] Two workers are seen standing on a ladder, inspecting the damaged building.
  m5 [src E05] A social media photo (Twitter), posted 2017-09-21 07:14 UTC.
  m6 [src E06] A social media photo (Twitter), posted 2017-09-21 07:16 UTC.
  m7 [src E07] A social media photo (Twitter), posted 2017-09-21 08:35 UTC.
  m8 [src E08] A social media photo (Twitter), posted 2017-09-21 08:44 UTC.
  m9 [src E09] A social media photo (Twitter), posted 2017-09-21 10:33 UTC.
  m10 [src E10] A social media photo (Twitter), posted 2017-09-21 10:48 UTC.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 470 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 10
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* unnecessary_abstention | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/62; 2:2/129; 3:2/129; 4:2/129; 5:3/196; 6:4/263; 7:5/330; 8:6/397; 9:7/464; 10:7/470/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m5 [src E05] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m6 [src E06] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m7 [src E07] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m8 [src E08] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m9 [src E09] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.
  m10 [src E10] A social media photo from Twitter shows two people standing amidst a burning landscape, with flames engulfing the ground and charred tree stumps. The scene is illuminated by the intense heat and smoke.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 8 lines / 462 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large fire has broken out in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_in_memory | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence in memory (stored at step 4)
  memory about E04: A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/41; 2:2/97; 3:2/113; 4:2/113; 5:3/171; 6:4/229; 7:5/287; 8:6/345; 9:7/403; 10:8/462
FINAL MEMORY:
  m1 [src E01] A large fire has broken out in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m4 [src E04] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m5 [src E05] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m6 [src E06] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m7 [src E07] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m8 [src E08] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m9 [src E09] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
  m10 [src E10] A social media photo shows a large fire burning in a multi-story building at night, with a firefighter on top of a fire truck monitoring the situation.
```
