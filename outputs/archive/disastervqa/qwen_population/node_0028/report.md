# Node 28 (child of node 4)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 4's strategy, meta harness and evaluation log (`node_0004/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Key improvements address observed failures:
1. **Stricter Merging Thresholds**: Prevents premature consolidation of ambiguous reports (e.g., differentiating "partially blocked roads" from "fully blocked")
2. **Hierarchical Indexing**: Reduces redundancy in multi-event streams by enabling efficient cross-category retrieval
3. **Probabilistic Confidence Scoring**: Explicitly flags uncertain observations for abstention rather than storing unreliable data
4. **Atomic Event Splitting**: Mitigates errors from conflated reports (e.g., separating structural materials from disaster types)

These changes maintain token efficiency (<512 limit) while improving accuracy. For example, in earthquake debris analysis, splitting "concrete" from broader destruction context would resolve material queries without losing spatial awareness. Temporal indexing helps distinguish sequential events where initial floods later transform into landslides.
- Strategy rationale: This strategy optimizes recall quality and efficiency by focusing on actionable, specific details rather than vague generalizations. Structured encoding enables precise retrieval through spatial/temporal/domestic hierarchies. Hard deletions prevent noise accumulation, while splitting complex events reduces ambiguity during question interpretation. Confidence scoring ensures answers reflect reliable data, and token constraints force prioritization of high-value information. Provenance tracking supports fact-checking discrepancies inherent in crowdsourced content.
- Change: Added:
- Change: Probabilistic confidence scoring system (≤70% triggers abstention)
- Change: Explicit merging thresholds (≥20% change required for updates)
- Change: Atomic decomposition of composite events before storage
- Change: Expanded hierarchical indexing framework
- Change: Clarified retention logic for disputed metadata
- Change: Revised:
- Change: Strengthened duplicate removal conditions
- Change: Added explicit handling for unresolved ambiguities
- Change: Enhanced precision requirements for extracted details

## Memory strategy (`1763e6444cbb`)

```
Prioritize retaining distinct visual details critical for answering downstream questions while pruning redundancy via strict criteria. Extract granular, observable features (e.g., "floodwater submerging vehicles" > "flooded area") and encode spatially ("building X behind car Y"), temporally (timestamps), and contextually (domain labels like "commercial building"). Apply hard deletion for duplicates without conflict updates. Split composite events into atomic units (e.g., separating "fallen trees" from "power line damage"). Assign probabilistic confidence scores (≤70% → abstention) for uncertain observations. Retain timestamps for verification but discard non-spatial metadata unless provenance disputes arise. Enforce hierarchical indexing by event type (disaster, location, severity) with cross-referencing. Maintain ≤512-token memory via aggressive merging (quantitative threshold ≥20%) and overwrite outdated records.
```

## Meta harness (`a03ea3229f10`)

```
Improve the memory strategy:

Prioritize retaining unique visual details critical for answering downstream questions while aggressively pruning redundant information. For each new evidence item, extract only distinctive elements directly observable in the image (e.g., "floodwater submerging vehicles" vs. generic descriptions like "a flooded area"). Use structured encoding: store spatial relationships ("building X behind car Y"), temporal clues (time-stamped posts indicating sequence), and domain-specific attributes (e.g., "commercial building" vs. "residential"). Implement hard deletion rules: remove duplicate claims (e.g., repeated mentions of "buildings submerged") unless updated with conflicting info. Enforce stricter merging thresholds: update existing memories only when new evidence provides quantitative changes (>20% difference in descriptive metrics) or explicit contradictions. Retain timestamps for dispute resolution but discard non-spatial metadata (platform tags) unless provenance conflicts arise. Add hierarchical indexing: categorize memories by event type (disaster, location, severity) with cross-references. When updating, split composite events into atomic components (e.g., separate "fallen trees" from "power line damage") to reduce ambiguity. Introduce probabilistic confidence scores for uncertain observations (≤70% confidence triggers abstention during QA).

EVALUATION LOG: Same format as original.
MEMORY STRATEGY: Same core principles with added technical specifications above.
```

## Score

**Node score (mean over streams): 0.2** · correct 5/25 · evidence retained 0.76 · abstained 0.44 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 372 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 324 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.0 | 0/5 | 0.2 | 2 lines, 181 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 1.0 | 9 lines, 443 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 1.0 | 9 lines, 486 tok |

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
m1 [src E01] Aerial view of a flooded area with submerged vehicles and buildings.
m4 [src E04] A social media photo shows a flooded area with submerged vehicles and buildings.
m5 [src E05] A social media photo shows a flooded area with submerged vehicles and buildings.
m6 [src E06] A social media photo shows a flooded area with submerged vehicles and buildings.
m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with submerged vehicles and buildings.
m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with submerged vehicles and buildings.
m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with submerged vehicles and buildings.
m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with submerged vehicles and buildings.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `invalid_citation` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Floodwater | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | C (Highway) | `wrong_answer_evidence_in_memory` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A flooded street with vehicles partially submerged in water.
m4 [src E04] A flooded street with vehicles partially submerged in water.
m5 [src E05] A man is swimming in floodwater holding onto a rope.
m6 [src E06] A social media photo shows a flooded street with vehicles partially submerged in water.
m7 [src E07] A social media photo shows a flooded street with vehicles partially submerged in water.
m8 [src E08] A social media photo shows a flooded street with vehicles partially submerged in water.
m9 [src E09] A social media photo shows a flooded street with vehicles partially submerged in water.
m10 [src E10] A social media photo shows a flooded street with vehicles partially submerged in water.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
m10 [src E10] A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `correct` | yes |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] Two people are seen running through a burning landscape with flames engulfing the ground and charred tree stumps.
m3 [src E03] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m4 [src E04] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m5 [src E05] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m6 [src E06] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m7 [src E07] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m8 [src E08] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m9 [src E09] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
m10 [src E10] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_in_memory` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A large fire has broken out in a multi-story building, with a firefighter on top of a fire truck monitoring the situation.
m3 [src E03] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m4 [src E04] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m5 [src E05] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m6 [src E06] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m7 [src E07] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m8 [src E08] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m9 [src E09] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
m10 [src E10] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.2 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.0, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 8 lines / 372 tokens; budget fallbacks 0).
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
  memory about E05: A social media photo shows a flooded area with submerged vehicles and buildings.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* unnecessary_abstention | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded area with submerged vehicles and buildings.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo posted on Twitter at 19:20 UTC shows a flooded area with submerged vehicles and buildings.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/40; 2:2/81; 3:2/81; 4:2/81; 5:3/122; 6:4/163; 7:5/215; 8:6/267; 9:7/319; 10:8/372
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with submerged vehicles and buildings.
  m4 [src E04] A social media photo shows a flooded area with submerged vehicles and buildings.
  m5 [src E05] A social media photo shows a flooded area with submerged vehicles and buildings.
  m6 [src E06] A social media photo shows a flooded area with submerged vehicles and buildings.
  m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with submerged vehicles and buildings.
  m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with submerged vehicles and buildings.
  m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with submerged vehicles and buildings.
  m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with submerged vehicles and buildings.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 8 lines / 324 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* invalid_citation | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Floodwater | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded street with vehicles partially submerged in water.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_in_memory | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: C (Highway) | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a flooded street with vehicles partially submerged in water.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a flooded street with vehicles partially submerged in water.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/35; 2:2/74; 3:2/74; 4:2/74; 5:3/113; 6:4/155; 7:5/197; 8:6/239; 9:7/281; 10:8/324
FINAL MEMORY:
  m1 [src E01] A flooded street with vehicles partially submerged in water.
  m4 [src E04] A flooded street with vehicles partially submerged in water.
  m5 [src E05] A man is swimming in floodwater holding onto a rope.
  m6 [src E06] A social media photo shows a flooded street with vehicles partially submerged in water.
  m7 [src E07] A social media photo shows a flooded street with vehicles partially submerged in water.
  m8 [src E08] A social media photo shows a flooded street with vehicles partially submerged in water.
  m9 [src E09] A social media photo shows a flooded street with vehicles partially submerged in water.
  m10 [src E10] A social media photo shows a flooded street with vehicles partially submerged in water.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 0.2 of the questions; final memory 2 lines / 181 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=3, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* abstained_evidence_missing | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 8, deleted at step 9
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 9, deleted at step 10
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/57; 2:2/109; 3:2/180; 4:2/180; 5:2/180; 6:2/180; 7:2/180; 8:2/180; 9:2/180; 10:2/181
FINAL MEMORY:
  m1 [src E01] A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
  m10 [src E10] A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 1.0 of the questions; final memory 9 lines / 443 tokens; budget fallbacks 0).
OUTCOMES: correct=2, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence in memory (stored at step 1)
* unnecessary_abstention | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/50; 2:2/99; 3:2/99; 4:3/148; 5:4/197; 6:5/246; 7:6/295; 8:7/344; 9:8/393; 10:9/443
FINAL MEMORY:
  m1 [src E01] Two people are seen running through a burning landscape with flames engulfing the ground and charred tree stumps.
  m3 [src E03] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m4 [src E04] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m5 [src E05] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m6 [src E06] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m7 [src E07] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m8 [src E08] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m9 [src E09] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.
  m10 [src E10] A social media photo shows a burning landscape with flames engulfing the ground and charred tree stumps.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 1.0 of the questions; final memory 9 lines / 486 tokens; budget fallbacks 0).
OUTCOMES: correct=1, unnecessary_abstention=3, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large fire has broken out in a multi-story building, with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* unnecessary_abstention | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 3)
  memory about E03: A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_in_memory | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence in memory (stored at step 4)
  memory about E04: A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/39; 2:2/95; 3:2/107; 4:3/161; 5:4/215; 6:5/269; 7:6/323; 8:7/377; 9:8/431; 10:9/486
FINAL MEMORY:
  m1 [src E01] A large fire has broken out in a multi-story building, with a firefighter on top of a fire truck monitoring the situation.
  m3 [src E03] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m4 [src E04] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m5 [src E05] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m6 [src E06] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m7 [src E07] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m8 [src E08] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m9 [src E09] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
  m10 [src E10] A social media photo shows a large fire in a multi-story building with a firefighter on top of a fire truck monitoring the situation.
```
