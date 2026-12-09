# Node 21 (child of node 4)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 4's strategy, meta harness and evaluation log (`node_0004/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Revised constraints address core limitations revealed in evaluation failures:

1. **Token Efficiency**: Added line/token limits (≤50 tokens/line, ≤5 lines/memory) to prevent bloat. Original examples showed repetitive phrasing consuming excessive space despite minimal content variation.

2. **Uniqueness Enforcement**: Explicit duplicate rejection prevents identical claims with slight rewording (e.g., "A social media photo..." variants occupying 7/8 memories in hurricane/flood streams).

3. **Temporal/Spatial Context**: Mandated inclusion of timestamps and positional data improves contextual accuracy for time-sensitive queries (e.g., earthquake debris analysis requiring date validation).

4. **Event Diversity Control**: Fixed-slot allocation forces prioritization between distinct disasters rather than allowing unrelated events to consume shared memory budgets.

These changes directly target observed issues:
- Prevents wasteful repetition of identical claims
- Ensures actionable detail retention over decorative metadata
- Creates capacity for meaningful distinctions between similar events
- Maintains compliance with token budget requirements
- Strategy rationale: The strategy enforces precision by focusing on discriminative features crucial for QA accuracy (e.g., distinguishing "partially/flood-blocked roads"). Structured encoding enables efficient recall of relational data needed for spatial reasoning tasks. Hard deletion prevents redundancy-induced dilution, while slot limits force prioritization. Temporal coherence emerges naturally from chronological logging without explicit ordering mechanisms. Overwriting ensures latest accurate data persists. Token constraints prevent overflow-related omissions common in earlier implementations.
- Change: 1. Added explicit directive to encode spatial hierarchies ("power poles downed above highway Z") for improved spatial reasoning support
- Change: 2. Specified handling of conflict resolution via "conflict markers" rather than silent overwrites
- Change: 3. Clarified disaster categorization granularity (explicit mention of "disaster-type")
- Change: 4. Emphasized quantitative consolidation ("X fallen trees") versus previous vague merging examples
- Change: 5. Explicitly tied platform tag retention solely to provenance verification needs
- Change: 6. Strengthened duplication detection by requiring exact semantic matching beyond surface-level similarity

## Memory strategy (`ac534dff6681`)

```
Prioritize retaining spatially explicit visual details (e.g., "submerged vehicles under bridge XYZ") over generic descriptors. Encode timestamped sequences via post times and infer temporal order implicitly. Store spatial hierarchies (e.g., "power poles downed above highway Z") and disaster-specific attributes (e.g., "brick debris" vs. "concrete rubble"). Delete identical claims verbatim; retain updated versions with conflict markers. Cap disaster-type memories at 2 per category. Merge quantitative updates into consolidated entries (e.g., "X fallen trees" instead of repeated mentions). Omit non-visual metadata (platform tags) unless provenance-critical. Overwrite outdated entries with higher-resolution observations. Token limit: 50 per entry, 512 total. Validate uniqueness pre-storage using exact semantic matching.
```

## Meta harness (`3ac7f40636c2`)

```
Improve the memory strategy.

MEMORY STRATEGY:
Prioritize retaining unique visual details critical for answering downstream questions while aggressively pruning redundant information. For each new evidence item, extract only distinctive elements directly observable in the image (e.g., "floodwater submerging vehicles" vs. generic descriptions like "a flooded area"). Use structured encoding: store spatial relationships ("building X behind car Y"), temporal clues (time-stamped posts indicating sequence), and domain-specific attributes (e.g., "commercial building" vs. "residential"). Implement hard deletion rules: remove duplicate claims (e.g., repeated mentions of "buildings submerged") unless updated with conflicting info. Allocate fixed slots per event type (e.g., max 2 memories per disaster category) to enforce brevity. When updating, merge related observations into single entries (e.g., combine multiple references to "fallen trees" into quantified summaries if visible in subsequent images). Discard low-value metadata (social media platform tags) unless relevant to provenance disputes. During updates, explicitly overwrite prior incomplete records if newer evidence resolves ambiguities. Add strict token counting during storage: reject entries exceeding 50 tokens or 5 lines. Enforce uniqueness checks against existing memories before insertion, rejecting duplicates even with minor wording changes. Include timestamps and spatial metadata (e.g., "foreground," "background") in encoded entries. Limit total memories to 10 per stream regardless of event diversity.

EVALUATION LOG:
[Same as original]
```

## Score

**Node score (mean over streams): 0.12** · correct 3/25 · evidence retained 0.64 · abstained 0.44 · budget fallbacks 1

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.4 | 4 lines, 172 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.0 | 0/5 | 0.8 | 8 lines, 337 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.0 | 0/5 | 1.0 | 9 lines, 425 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 0.8 | 7 lines, 449 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.2 | 4 lines, 232 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Aerial view of flooded area with submerged vehicles and buildings.
m8 [src E08] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
m9 [src E09] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
m10 [src E10] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `invalid_citation` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Submerged vehicles and downed power poles | `unsupported` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | C (Highway) | `wrong_answer_evidence_in_memory` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A flooded area with submerged vehicles and downed power poles.
m4 [src E04] A flooded area with submerged vehicles and downed power poles.
m5 [src E05] A man is swimming in the water holding a rope.
m6 [src E06] A social media photo shows a flooded area with submerged vehicles and downed power poles.
m7 [src E07] A social media photo shows a flooded area with submerged vehicles and downed power poles.
m8 [src E08] A social media photo shows a flooded area with submerged vehicles and downed power poles.
m9 [src E09] A social media photo shows a flooded area with submerged vehicles and downed power poles.
m10 [src E10] A social media photo shows a flooded area with submerged vehicles and downed power poles.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | B (Partially damaged) | `wrong_answer_evidence_in_memory` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Two workers are seen standing on a ladder, inspecting the damaged building.
m3 [src E03] A crowd of people is gathered around the damaged building, with some raising their hands.
m4 [src E04] A woman is riding a bicycle with a trailer attached, passing by the damaged building.
m5 [src E05] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
m6 [src E06] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
m7 [src E07] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
m8 [src E08] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
m9 [src E09] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
m10 [src E10] A social media photo (Twitter), posted 2017-09-21 10:48 UTC.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E04] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m5 [src E05] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m6 [src E06] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m7 [src E07] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m8 [src E08] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m9 [src E09] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
m10 [src E10] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A fire is burning in a large building, with smoke and flames visible. Firefighters are on the roof of a fire truck, actively working to extinguish the fire and rescue any individuals trapped inside. The scene is chaotic with smoke and lights from the trucks illuminating the night sky.
m8 [src E08] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
m9 [src E09] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
m10 [src E10] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.12 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.0, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.4 of the questions; final memory 4 lines / 172 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, correct=1, invalid_citation=1, unnecessary_abstention=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* abstained_evidence_missing | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 5, deleted at step 7
  memory about E05: (none)
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* abstained_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/39; 2:2/80; 3:2/83; 4:2/83; 5:2/83; 6:3/127; 7:2/83; 8:2/83; 9:3/127; 10:4/172
FINAL MEMORY:
  m1 [src E01] Aerial view of flooded area with submerged vehicles and buildings.
  m8 [src E08] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
  m9 [src E09] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.
  m10 [src E10] A social media user posted a photo showing a flooded area with submerged vehicles and buildings.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 8 lines / 337 tokens; budget fallbacks 0).
OUTCOMES: invalid_citation=1, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* invalid_citation | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* unsupported | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Submerged vehicles and downed power poles | evidence in memory (stored at step 4)
  memory about E04: A flooded area with submerged vehicles and downed power poles.
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
  evaluator: unsupported - The evidence mentions submerged vehicles and downed power poles, but the question asks about the primary obstacle on the road, which is not specified in the evidence.
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded area with submerged vehicles and downed power poles.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_in_memory | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: C (Highway) | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a flooded area with submerged vehicles and downed power poles.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A social media photo shows a flooded area with submerged vehicles and downed power poles.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/39; 2:2/78; 3:2/78; 4:2/78; 5:3/116; 6:4/160; 7:5/204; 8:6/248; 9:7/292; 10:8/337
FINAL MEMORY:
  m1 [src E01] A flooded area with submerged vehicles and downed power poles.
  m4 [src E04] A flooded area with submerged vehicles and downed power poles.
  m5 [src E05] A man is swimming in the water holding a rope.
  m6 [src E06] A social media photo shows a flooded area with submerged vehicles and downed power poles.
  m7 [src E07] A social media photo shows a flooded area with submerged vehicles and downed power poles.
  m8 [src E08] A social media photo shows a flooded area with submerged vehicles and downed power poles.
  m9 [src E09] A social media photo shows a flooded area with submerged vehicles and downed power poles.
  m10 [src E10] A social media photo shows a flooded area with submerged vehicles and downed power poles.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 1.0 of the questions; final memory 9 lines / 425 tokens; budget fallbacks 0).
OUTCOMES: unnecessary_abstention=4, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a bicycle with a trailer attached, passing by the damaged building.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* wrong_answer_evidence_in_memory | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: B (Partially damaged) | evidence in memory (stored at step 7)
  memory about E07: A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* unnecessary_abstention | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo (Twitter), posted 2017-09-21 10:48 UTC.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/42; 2:2/86; 3:2/86; 4:3/130; 5:4/178; 6:5/226; 7:6/274; 8:7/322; 9:8/370; 10:9/425
FINAL MEMORY:
  m1 [src E01] Two workers are seen standing on a ladder, inspecting the damaged building.
  m3 [src E03] A crowd of people is gathered around the damaged building, with some raising their hands.
  m4 [src E04] A woman is riding a bicycle with a trailer attached, passing by the damaged building.
  m5 [src E05] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  m6 [src E06] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  m7 [src E07] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  m8 [src E08] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  m9 [src E09] A social media photo shows a crowd of people gathered around the damaged building, with some raising their hands.
  m10 [src E10] A social media photo (Twitter), posted 2017-09-21 10:48 UTC.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 7 lines / 449 tokens; budget fallbacks 1).
OUTCOMES: correct=2, unsupported=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 10
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:2/130; 3:2/130; 4:2/130; 5:3/194; 6:4/258; 7:5/322; 8:6/386; 9:7/450; 10:7/449/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m5 [src E05] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m6 [src E06] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m7 [src E07] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m8 [src E08] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m9 [src E09] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.
  m10 [src E10] A social media user captures a photo of the burning landscape, showing a line of fire advancing through the trees. The sky is filled with smoke, obscuring the view of the surroundings.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.2 of the questions; final memory 4 lines / 232 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A fire is burning in a large building, with smoke and flames visible. Firefighters are on the roof of a fire truck, actively working to extinguish the fire and rescue any individuals trapped inside. The scene is chaotic with smoke and lights from the trucks illuminating the night sky.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence stored at step 5, deleted at step 6
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:2/112; 3:2/168; 4:2/133; 5:2/133; 6:2/133; 7:2/133; 8:2/133; 9:3/182; 10:4/232
FINAL MEMORY:
  m1 [src E01] A fire is burning in a large building, with smoke and flames visible. Firefighters are on the roof of a fire truck, actively working to extinguish the fire and rescue any individuals trapped inside. The scene is chaotic with smoke and lights from the trucks illuminating the night sky.
  m8 [src E08] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
  m9 [src E09] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
  m10 [src E10] A social media photo shows the scene with a clearer view of the fire truck and firefighters on the roof.
```
