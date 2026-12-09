# Node 2 (child of node 1)

Archive `short5_qwen_combined_fix` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Original flaws revealed inconsistent handling of disaster taxonomy and hazard granularity. By mandating triples anchored to predefined categories (type-object-condition), we eliminate ambiguity in downstream reasoning. For example, E03's unresolved "Residential" answer failed due to missing spatial context – adding "Power Lines Down - Road Obstruction - Partial" would enable inference. Similarly, E04's brick debris could have been captured via `Earthquake - Structural Debris - Collapsed` rather than generic "Building collapse". Weight adjustments emphasize citation integrity since unverified claims cascade errors (seen in wildfire E09/E10 failures). Token constraints now enforce surgical extraction: "Firefighter using hose" becomes irrelevant without linking to `Wildfire - Personnel Response - Active`.
- Strategy rationale: This strategy enforces specificity and structural clarity to optimize downstream utility. By mandating disaster types and separating objects/hazards from conditions, we create a standardized framework for rapid recall. Atomic formatting minimizes ambiguity, enabling direct mapping to question templates (e.g., "Are X present?" → check for X in memories). Source linking ensures traceability, while token limits force rigor in distillation. Updating rules prevent clutter but require careful pruning to avoid losing critical insights. Validation checks ensure only mission-critical data persists, reducing cognitive load during retrieval.
- Change: 1. Added "Disaster Type" as the first required field in all triples to enforce categorization consistency.
- Change: 2. Replaced generic hazard descriptions (e.g., "damage") with observable nouns (e.g., "fallen trees", "collapsed bridges").
- Change: 3. Implemented source tagging ([src E01]) in every memory line for auditability.
- Change: 4. Refined overwriting criteria to prioritize specificity over recency, avoiding loss of unique details.
- Change: 5. Strengthened validation gatekeeping to discard incomplete triples before storage, even if novel.

## Memory strategy (`e59e532cb37e`)

```
Extract and structure memories around **three core components**:  
1. **Disaster Type** (mandatory, exact labels like "Wildfire", "Earthquake"),  
2. **Critical Objects/Hazards** (specific entities: "fallen trees", "collapsed bridges"),  
3. **Environmental Conditions** (states: "burning", "partially blocked").  
Format memories as triples: `DisasterType - Object/Hazard - Condition`, linked to sources (e.g., `[src E01]`). Prioritize atomic, actionable details over context (omit timestamps/platforms unless relevant). Overwrite vague/generic entries (e.g., replace "Building collapse" with specifics like "Collapsed commercial warehouse with bricks"). Strictly cap memory at ≤512 tokens (prioritize conciseness: ≤2 phrases per entry). Incrementally update memories using "replace" logic to retain high-value data. Discard entries missing at least one query-relevant component (type/object/condition). Use precise terminology (avoid abstractions like "many people"; prefer counts: "two individuals"). Validate each entry: Does it resolve plausible downstream questions? Retain only those that do.
```

## Meta harness (`20f370d7b2d1`)

```
**Meta Harness:**
Enhance memory retention by systematically extracting and structuring three core components per photo:  
1. Disaster Type (exact classification labels, e.g., "Wildfire", "Earthquake")  
2. Critical Objects/Hazards (specific entities: "fallen trees", "power lines", "collapsed bridges", "emergency shelters")  
3. Environmental Conditions (states: "flooded", "burning", "partially blocked", "intact with smoke").  

Retain only atomic facts that directly map to query resolution. Format memories as triples: `DisasterType - Object/Hazard - Condition`. Example: `Wildfire - Fallen Trees - Burning`. Link summaries to sources (`[src E01]`) strictly.  

**Memory Strategy:**  
- Filter out non-actionable context (social media metadata, dates).  
- Overwrite outdated/misleading entries (e.g., replace vague "Building collapse" with specific "Collapsed commercial warehouse with bricks").  
- Enforce token limits aggressively: prioritize compactness (≤2 phrases per entry).  
- Maintain separate counters for factual precision vs. redundancy.  

**Evaluation Log Metrics:**  
Weight scores: Accuracy (40%) > Citation Validity (30%) > Token Efficiency (30%). Penalize citation failures harshly (-0.2 per error).  

**Critical Adjustments:**  
1. Add "Disaster Type" as mandatory first element in every memory triple.  
2. Replace subjective phrasing ("many people") with quantifiable descriptors ("two individuals").  
3. Introduce validation rule: Discard memories lacking at least one query-relevant attribute (type/object/condition).
```

## Score

**Node score (mean over streams): 0.24** · correct 6/25 · evidence retained 0.56 · abstained 0.2 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.6 | 6 lines, 228 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.4 | 6 lines, 209 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.4 | 4 lines, 153 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.8 | 7 lines, 237 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.6 | 3 lines, 108 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | A (Earthquake) | `wrong_answer_evidence_in_memory` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Urban | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m1 [src E01] Earthquake - Fallen trees - Completely blocked
m4 [src E05] Soldiers clearing fallen trees from the road after a hurricane.
m5 [src E07] A damaged house with a broken window and a fallen tree in front of it.
m6 [src E08] Fallen palm trees - Completely blocked
m7 [src E09] Emergency shelter - Cots - Completely occupied
m8 [src E10] Earthquake - Collapsed buildings - Partially damaged
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Street flooding - people carrying children in buckets through water
m3 [src E05] Man in water holding a rope
m4 [src E07] Flooded street with people walking through water
m5 [src E08] Train station flooded - trains stranded
m6 [src E09] People carrying children in buckets through flooded street
m7 [src E10] People standing on a flooded street under a bridge
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | Bricks | `invalid_citation` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `invalid_citation` | no |

Final memory:

```
m1 [src E01] Woman on bicycle - Fallen car - Partially blocked
m4 [src E06] Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
m5 [src E07] Car - Fallen car - Partially blocked
m6 [src E09] Earthquake - Fallen car - Partially blocked
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_in_memory` | yes |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Wildfire | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `invalid_citation` | no |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m1 [src E01] Fallen trees - Burning
m3 [src E04] Firefighter with flashlight - Burning
m4 [src E05] Fire truck with lights on - Burning
m5 [src E06] Wildfire - Burning
m6 [src E08] Firefighter with hose - Burning
m7 [src E09] Firefighters with hose - Burning
m8 [src E10] Firefighters on top of fire truck - Burning
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | A (Collapsed) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] Wildfire - Fallen trees - Burning
m4 [src E04] Explosion - Damaged vehicles - Burning
m5 [src E05] Building collapse - Collapsed commercial warehouse with bricks - Burning
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.24 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 228 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: A (Earthquake) | evidence in memory (stored at step 1)
  memory about E01: Earthquake - Fallen trees - Completely blocked
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Urban | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: Soldiers clearing fallen trees from the road after a hurricane.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/39; 2:2/78; 3:1/37; 4:2/74; 5:2/74; 6:2/74; 7:3/117; 8:4/152; 9:5/188; 10:6/228
FINAL MEMORY:
  m1 [src E01] Earthquake - Fallen trees - Completely blocked
  m4 [src E05] Soldiers clearing fallen trees from the road after a hurricane.
  m5 [src E07] A damaged house with a broken window and a fallen tree in front of it.
  m6 [src E08] Fallen palm trees - Completely blocked
  m7 [src E09] Emergency shelter - Cots - Completely occupied
  m8 [src E10] Earthquake - Collapsed buildings - Partially damaged

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.4 of the questions; final memory 6 lines / 209 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, correct=1, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* unnecessary_abstention | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: People standing on a flooded street under a bridge
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/34; 2:2/64; 3:1/35; 4:1/35; 5:2/72; 6:2/67; 7:3/102; 8:4/135; 9:5/173; 10:6/209
FINAL MEMORY:
  m1 [src E01] Street flooding - people carrying children in buckets through water
  m3 [src E05] Man in water holding a rope
  m4 [src E07] Flooded street with people walking through water
  m5 [src E08] Train station flooded - trains stranded
  m6 [src E09] People carrying children in buckets through flooded street
  m7 [src E10] People standing on a flooded street under a bridge

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.4 of the questions; final memory 4 lines / 153 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=2, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: Bricks | evidence stored at step 4, deleted at step 6
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* wrong_answer_evidence_in_memory | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 9)
  memory about E09: Earthquake - Fallen car - Partially blocked
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/41; 2:2/79; 3:1/38; 4:2/68; 5:2/68; 6:2/79; 7:3/115; 8:3/115; 9:4/153; 10:4/153
FINAL MEMORY:
  m1 [src E01] Woman on bicycle - Fallen car - Partially blocked
  m4 [src E06] Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
  m5 [src E07] Car - Fallen car - Partially blocked
  m6 [src E09] Earthquake - Fallen car - Partially blocked

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 7 lines / 237 tokens; budget fallbacks 0).
OUTCOMES: correct=2, invalid_citation=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence in memory (stored at step 1)
  memory about E01: Fallen trees - Burning
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Wildfire | evidence in memory (stored at step 6)
* invalid_citation | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence never stored (no memory line ever cited this photo)
  memory about E07: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Fire
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: Firefighters with hose - Burning
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/35; 2:2/62; 3:1/32; 4:2/67; 5:3/101; 6:4/132; 7:4/132; 8:5/166; 9:6/200; 10:7/237
FINAL MEMORY:
  m1 [src E01] Fallen trees - Burning
  m3 [src E04] Firefighter with flashlight - Burning
  m4 [src E05] Fire truck with lights on - Burning
  m5 [src E06] Wildfire - Burning
  m6 [src E08] Firefighter with hose - Burning
  m7 [src E09] Firefighters with hose - Burning
  m8 [src E10] Firefighters on top of fire truck - Burning

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 3 lines / 108 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: Wildfire - Fallen trees - Burning
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* wrong_answer_evidence_in_memory | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: A (Collapsed) | evidence in memory (stored at step 5)
  memory about E05: Building collapse - Collapsed commercial warehouse with bricks - Burning
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/35; 2:2/72; 3:2/70; 4:2/70; 5:3/108; 6:3/108; 7:3/108; 8:3/108; 9:3/108; 10:3/108
FINAL MEMORY:
  m1 [src E01] Wildfire - Fallen trees - Burning
  m4 [src E04] Explosion - Damaged vehicles - Burning
  m5 [src E05] Building collapse - Collapsed commercial warehouse with bricks - Burning
```
