# Node 1 (child of node 0)

Archive `short5_qwen_combined_fix` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: **Key Improvements:**  
1. **Explicit Detail Extraction:** Forces the model to identify *specific*, actionable data points (e.g., "fallen trees" instead of vague descriptors like "damaged area") that align with common query categories (disaster types, obstacles, materials). This reduces ambiguity in retrieval.  
2. **Query-Specific Storage:** By mandating storage only for details likely to answer future questions (e.g., "floodwater" as an obstacle rather than generic timestamps), it minimizes irrelevant context while maximizing utility.  
3. **Structured Summaries:** Encourages bullet-point-like precision (e.g., "Four emergency ladders deployed" vs. "Ladders visible"), improving recall performance without exceeding token limits.  
4. **Token Efficiency:** Reduces redundant metadata (dates/poster names) unless directly tied to answers, freeing capacity for substantive content. For example, in wildfire/flood streams, focusing on hazards ("downed power lines," "bricks") prevents unnecessary abstentions.  

**Expected Outcomes:**  
- Fewer `invalid_citation` errors by anchoring answers to exact stored memories.  
- Reduced `wrong_answer_evidence_in_memory` via stricter relevance filtering.  
- Better use of token budgets by prioritizing high-value information over filler text.  
This approach addresses root issues observed in prior failures (e.g., missing brick/concrete details in earthquake/dvqa-streams) while maintaining adaptability across diverse scenarios.
- Strategy rationale: Previous failures stemmed from insufficient specificity (e.g., storing generic date mentions instead of hazards) and poor prioritization (retaining timestamps over actionable features). Structured extraction forces models to surface decision-critical data first. Weighted penalties for missing citations incentivize precision—each memory entry must unambiguously map to at least one evaluable question. Token limits demand compression, so eliminating redundancy (e.g., merging duplicate disaster-type entries) becomes essential. This approach balances recall breadth with retrieval reliability.
- Change: 1. Replace free-form descriptions with bullet-style checklists emphasizing hazards/materials/disasters.
- Change: 2. Add mandatory `[src X]` tags to anchor memories to specific images.
- Change: 3. Implement "replace-if-obsolete" updates (e.g., overwriting vague "flooded area" with "fallen tree obstructing flooded road").
- Change: 4. Enforce hard caps: max 8 entries, <512 tokens total. Delete lowest-value memories preemptively.
- Change: 5. Introduce validation filter: Before storage, ask *"Could this detail answer QA tasks?"* Reject answers lacking clear utility.

## Memory strategy (`3c185553628a`)

```
Prioritize extracting and retaining explicit critical details (disaster type, obstructions, materials, hazards) via structured summaries that directly answer likely downstream queries. For each photo, distill key attributes into bullet-point format within strict space constraints. Update memory incrementally using "replace" logic to overwrite vague prior entries while preserving high-value data. Explicitly link summaries to their sources (e.g., `[src E01]` tags). Avoid abstract phrasing; use precise terms like "collapsed," "burning," or "submerged." Abandon low-priority contextual noise (dates, platforms) unless tied to query relevance. Cap entries at ~8 items total, favoring granularity over verbosity. Validate against a checklist: *Does this detail resolve plausible questions?* If yes, store—even if redundant.
```

## Meta harness (`630c0ec52dc2`)

```
**Meta Harness:**
Improve the memory strategy by ensuring critical visual details (e.g., disaster types, obstructions, materials) are explicitly extracted and retained per photo, even when initial descriptions lack specificity. Prioritize storing structured summaries that directly answer potential questions during evaluation. Limit verbose contextual additions unless necessary.

**Memory Strategy:**
For each photo, generate a concise summary containing **all key elements relevant to possible downstream queries**, including disaster type, location, objects (vehicles, trees, buildings), conditions (flooded, collapsed, burning), and hazards (downed wires, debris). Store only summaries that unambiguously address at least one potential question. Retain multi-line entries if needed but compress redundancies.

**Evaluation Log Metrics:**  
Track accuracy, citation validity, and token efficiency separately for clarity. Use weighted scoring to penalize missing citations more heavily than token overflows.
```

## Score

**Node score (mean over streams): 0.32** · correct 8/25 · evidence retained 0.68 · abstained 0.32 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.8 | 8 lines, 264 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 1.0 | 9 lines, 377 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.6 | 3/5 | 0.8 | 7 lines, 268 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.4 | 2 lines, 75 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.4 | 2 lines, 58 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m1 [src E01] Flooded area with power lines down and palm trees down on road
m3 [src E03] Power lines down
m4 [src E04] Soldiers clearing debris from road
m5 [src E05] Tree down on road
m6 [src E07] Collapsed building with debris
m7 [src E08] Palm trees down on street
m8 [src E09] Emergency shelter with cots and Red Cross blankets
m9 [src E10] Building collapse with debris
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Floodwater | `correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `invalid_citation` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Flooded campsite with submerged RVs and trees
m3 [src E03] Flooded street with submerged vehicles and debris
m4 [src E04] People wading through floodwater
m5 [src E05] Man wading through floodwater, holding a rope
m6 [src E06] People wading through floodwater, social media photo (Twitter), posted 2015-12-04 03:38 UTC
m7 [src E07] People wading through floodwater, social media photo (Twitter), posted 2015-12-04 04:24 UTC.
m8 [src E08] Train station flooded with submerged trains and debris
m9 [src E09] People wading through floodwater, carrying children and personal belongings in buckets
m10 [src E10] People wading through floodwater, carrying personal belongings in buckets
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m1 [src E01] Building collapse
m3 [src E05] Rescue workers are seen carrying a person on a stretcher from the rubble of a collapsed building.
m4 [src E06] Aerial view of a collapsed building with rescue workers and onlookers
m5 [src E07] A car is partially buried under rubble.
m6 [src E08] A yellow excavator is present at the scene.
m7 [src E09] Rescue workers are using ladders to access the rubble.
m8 [src E10] A dog is searching for survivors in the rubble.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | B (One) | `wrong_answer_evidence_in_memory` | yes |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] Firefighter using a flashlight and a hose to fight the fire.
m4 [src E07] Fire burning in the hills.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | A (Collapsed) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m1 [src E01] Building collapse
m4 [src E05] Explosion
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.32 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.6, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 8 lines / 264 tokens; budget fallbacks 0).
OUTCOMES: correct=2, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* unnecessary_abstention | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 3)
  memory about E03: Power lines down
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: Tree down on road
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/30; 2:2/64; 3:2/64; 4:3/96; 5:4/132; 6:4/132; 7:5/164; 8:6/197; 9:7/233; 10:8/264
FINAL MEMORY:
  m1 [src E01] Flooded area with power lines down and palm trees down on road
  m3 [src E03] Power lines down
  m4 [src E04] Soldiers clearing debris from road
  m5 [src E05] Tree down on road
  m6 [src E07] Collapsed building with debris
  m7 [src E08] Palm trees down on street
  m8 [src E09] Emergency shelter with cots and Red Cross blankets
  m9 [src E10] Building collapse with debris

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 1.0 of the questions; final memory 9 lines / 377 tokens; budget fallbacks 0).
OUTCOMES: correct=2, invalid_citation=1, unnecessary_abstention=2

PER QUESTION (asked after the last photo):
* correct | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Floodwater | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: People wading through floodwater, social media photo (Twitter), posted 2015-12-04 03:38 UTC
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: Train station flooded with submerged trains and debris
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* unnecessary_abstention | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: People wading through floodwater, carrying personal belongings in buckets
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/38; 2:2/69; 3:2/72; 4:3/105; 5:4/142; 6:5/227; 7:6/288; 8:7/296; 9:8/337; 10:9/377
FINAL MEMORY:
  m1 [src E01] Flooded campsite with submerged RVs and trees
  m3 [src E03] Flooded street with submerged vehicles and debris
  m4 [src E04] People wading through floodwater
  m5 [src E05] Man wading through floodwater, holding a rope
  m6 [src E06] People wading through floodwater, social media photo (Twitter), posted 2015-12-04 03:38 UTC
  m7 [src E07] People wading through floodwater, social media photo (Twitter), posted 2015-12-04 04:24 UTC.
  m8 [src E08] Train station flooded with submerged trains and debris
  m9 [src E09] People wading through floodwater, carrying children and personal belongings in buckets
  m10 [src E10] People wading through floodwater, carrying personal belongings in buckets

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 7 lines / 268 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=3, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: Rescue workers are using ladders to access the rubble.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/29; 2:2/59; 3:1/29; 4:1/29; 5:2/76; 6:3/117; 7:4/153; 8:5/190; 9:6/230; 10:7/268
FINAL MEMORY:
  m1 [src E01] Building collapse
  m3 [src E05] Rescue workers are seen carrying a person on a stretcher from the rubble of a collapsed building.
  m4 [src E06] Aerial view of a collapsed building with rescue workers and onlookers
  m5 [src E07] A car is partially buried under rubble.
  m6 [src E08] A yellow excavator is present at the scene.
  m7 [src E09] Rescue workers are using ladders to access the rubble.
  m8 [src E10] A dog is searching for survivors in the rubble.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 2 lines / 75 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: B (One) | evidence in memory (stored at step 1)
  memory about E01: Firefighter using a flashlight and a hose to fight the fire.
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* abstained_evidence_missing | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* wrong_answer_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/28; 2:1/28; 3:1/28; 4:1/42; 5:2/79; 6:2/75; 7:2/75; 8:2/75; 9:2/75; 10:2/75
FINAL MEMORY:
  m1 [src E01] Firefighter using a flashlight and a hose to fight the fire.
  m4 [src E07] Fire burning in the hills.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.4 of the questions; final memory 2 lines / 58 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: Building collapse
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 5
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* abstained_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* wrong_answer_evidence_in_memory | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: A (Collapsed) | evidence in memory (stored at step 5)
  memory about E05: Explosion
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/29; 2:2/57; 3:2/58; 4:2/58; 5:2/58; 6:2/58; 7:2/58; 8:2/58; 9:2/58; 10:2/58
FINAL MEMORY:
  m1 [src E01] Building collapse
  m4 [src E05] Explosion
```
