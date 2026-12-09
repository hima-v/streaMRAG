# Node 18 (child of node 3)

Archive `dvqa_evolution_v3` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v3` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 3's strategy, meta harness and evaluation log (`node_0003/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised harness tightens focus on disaster-critical details through explicit prioritization rules tied to real-world utility (infrastructure/casualties/hazards). It strengthens temporal logic via timestamp/tag usage for freshness checks and introduces conflict resolution between old/new memories. The "abstract description" eviction criterion addresses root causes of errors where vague recollections override concrete facts. Maintaining strict line limits ensures granular detail preservation despite token constraints, reducing abstraction-induced hallucinations seen in original failures (e.g., misclassifying "flooded" vs "partially blocked"). Deletion logging enables adaptive strategy refinement - crucial since current performance varies wildly across disaster types (scoring 0.0-0.4). This approach directly targets weaknesses shown in outcomes like missing critical post-disaster details (abstained evidence) and contradictory recollections causing incorrect answers.
- Strategy rationale: Current strategy failed to distinguish between factual observation (critical) and speculative interpretation (ephemeral). Abstract phrases ("dark and gloomy") conflicted with later evidence despite timestamp proximity. Metadata tracking enabled temporal analysis but lacked explicit version control for conflicting claims. Strict token limits forced oversimplification, losing spatial relationships crucial for multi-element queries. Deletion rationale logging remains valuable but requires integration with active contradiction detection during writes.
- Change: 1. Add "conflict resolution" rule: Cross-reference timestamps + geospatial coordinates before merging/evicting similar events
- Change: 2. Implement layered retention: Core context (location/time/infrastructure) always preserved, sensory details subject to periodic review
- Change: 3. Introduce metadata weighting system favoring verified sources/timestamps within 24h windows
- Change: 4. Expand deletion criteria to include spatial irrelevance relative to current query clusters
- Change: 5. Add automated summary validation against source metadata before final storage

## Memory strategy (`d4eb9dd857b9`)

```
Retain disaster-critical details (locations, hazards, impacts) via structured metadata (timestamps, tags). Summarize events concisely (<4 lines) prioritizing observable facts over interpretations. During eviction: remove contradictory abstractions first (older conflicting reports), then purge low-frequency/historical data. Update entries only when new data unequivocally overrides prior claims. Log deletions (redundancy/budget) to optimize retention policies. Maintain 512-token limit using hierarchical summarization - store core context separately from ephemeral observations.
```

## Meta harness (`47a4d83606e1`)

```
Improve the memory strategy:

Memory Strategy:
When updating memory, retain details critical for answering disaster-related queries (infrastructure status, casualties, hazards). Prioritize updates using metadata like timestamps and tags to preserve temporally relevant information. Evict entries starting with abstract descriptions conflicting with newer evidence, then low-relevance content based on historical question patterns. Keep entries ≤4 lines to ensure high-capacity storage while preserving essentials like locations, affected entities, and observable actions. Only update existing entries if new data definitively supersedes previous records. Log deletions by reason (redundancy/budget) to refine future evictions.

Evaluation Log:
Same as original.
```

## Score

**Node score (mean over streams): 0.28** · correct 7/25 · evidence retained 0.4 · abstained 0.24 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.2 | 3 lines, 317 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.6 | 4 lines, 346 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.4 | 2 lines, 310 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.4 | 2 lines, 99 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.4 | 7 lines, 322 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Urban | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m7 [src E07, E08] A damaged house with a white exterior and broken windows is surrounded by debris and water. The scene of destruction after a hurricane, with numerous fallen and damaged palm trees scattered across a street. The trees are leaning and broken, with debris and fallen branches covering the ground. There are buildings in the background, including a yellow structure with a balcony, and a streetlight is visible. The sky is overcast, and the overall color palette is muted with shades of gray and brown. The scene is devoid of any readable text.
m8 [src E08] A scene of destruction after a hurricane, with numerous fallen and damaged palm trees scattered across a street. The trees are leaning and broken, with debris and fallen branches covering the ground. There are buildings in the background, including a yellow structure with a balcony, and a streetlight is visible. The sky is overcast, and the overall color palette is muted with shades of gray and brown. The scene is devoid of any readable text.
m10 [src E10] A partially collapsed building surrounded by smoke and debris. Several people gathered around, taking photos or videos with smartphones.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m3 [src E03] Flooded area with muddy water covering the ground. Partially submerged car and scattered objects, including a piece of paper. Area next to a building with balconies and a metal roof structure. Water is brown and rising.
m8 [src E08] Flooded railway yard with blue and white train carriages on elevated tracks. Water up to tracks with scattered objects floating on surface. Rural or semi-urban area with overcast sky and buildings/trees in background.
m9 [src E09] E09: People walking through floodwaters, carrying items like a baby in a basin, a suitcase, and other belongings. Urban area with buildings and trees in background. Water up to ankles, using makeshift boats to navigate. Muted colors due to wet environment. No readable text.
m10 [src E10] E10: Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water indicates possible dirt or debris. No readable text.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `invalid_citation` | no |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m1 [src E01, E08, E10] m1 [src E01 @2017-09-21 04:40 UTC, E08 @2017-09-21 08:44 UTC] Scene of a collapsed building at night with two individuals, one in a white helmet and the other in a green vest, working near debris. Significant structural damage with collapsed walls and exposed beams. Artificial lighting and power lines visible. A yellow excavator is positioned near the ruins, and there are several workers wearing hard hats and safety gear. A dog is standing on a concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. The scene appears to be in an outdoor setting, possibly a garden or a yard, with greenery visible in the background.
m10 [src E10] A dog is standing on a concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. The scene appears to be in an outdoor setting, possibly a garden or a yard, with greenery visible in the background.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `invalid_citation` | no |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m6 [src E06] Large, dark house with a vineyard in the foreground. Forested area with intense flames and smoke in the background.
m10 [src E09] Large, intense wildfire burning in the background, consuming trees and creating a dramatic, fiery display.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | C (High-rise) | `wrong_answer_evidence_in_memory` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m7 [src E04, E05] Fire emergency involving a multi-story building at night. Smoke is visible coming from one of the buildings in the cityscape photo, indicating a possible fire or other emergency.
m12 [src E09] Large fire burning at an industrial facility with flames and black smoke.
m13 [src E10] Large fire burning at an industrial facility with intense flames and black smoke.
m14 [src E10] Fire located near several buildings, including a white warehouse-like structure and smaller, rectangular buildings.
m15 [src E10] Fire scene is dark due to smoke and fire.
m16 [src E10] Sky is overcast.
m17 [src E10] Fire scene appears to be an industrial or manufacturing site.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.28 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.2 of the questions; final memory 3 lines / 317 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=3

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 5
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Urban | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* abstained_evidence_missing | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 5, deleted at step 6
  memory about E05: (none)
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* invalid_citation | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: No | evidence stored at step 6, deleted at step 9
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/125; 2:2/209; 3:2/272; 4:2/221; 5:1/40; 6:1/46; 7:2/129; 8:3/243; 9:3/232; 10:3/317
FINAL MEMORY:
  m7 [src E07, E08] A damaged house with a white exterior and broken windows is surrounded by debris and water. The scene of destruction after a hurricane, with numerous fallen and damaged palm trees scattered across a street. The trees are leaning and broken, with debris and fallen branches covering the ground. There are buildings in the background, including a yellow structure with a balcony, and a streetlight is visible. The sky is overcast, and the overall color palette is muted with shades of gray and brown. The scene is devoid of any readable text.
  m8 [src E08] A scene of destruction after a hurricane, with numerous fallen and damaged palm trees scattered across a street. The trees are leaning and broken, with debris and fallen branches covering the ground. There are buildings in the background, including a yellow structure with a balcony, and a streetlight is visible. The sky is overcast, and the overall color palette is muted with shades of gray and brown. The scene is devoid of any readable text.
  m10 [src E10] A partially collapsed building surrounded by smoke and debris. Several people gathered around, taking photos or videos with smartphones.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 4 lines / 346 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 6, deleted at step 7
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: E10: Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water indicates possible dirt or debris. No readable text.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:1/60; 3:1/72; 4:2/145; 5:2/137; 6:2/124; 7:2/125; 8:2/143; 9:3/231; 10:4/346
FINAL MEMORY:
  m3 [src E03] Flooded area with muddy water covering the ground. Partially submerged car and scattered objects, including a piece of paper. Area next to a building with balconies and a metal roof structure. Water is brown and rising.
  m8 [src E08] Flooded railway yard with blue and white train carriages on elevated tracks. Water up to tracks with scattered objects floating on surface. Rural or semi-urban area with overcast sky and buildings/trees in background.
  m9 [src E09] E09: People walking through floodwaters, carrying items like a baby in a basin, a suitcase, and other belongings. Urban area with buildings and trees in background. Water up to ankles, using makeshift boats to navigate. Muted colors due to wet environment. No readable text.
  m10 [src E10] E10: Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water indicates possible dirt or debris. No readable text.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 2 lines / 310 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* invalid_citation | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* wrong_answer_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 9, deleted at step 10
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/72; 2:2/181; 3:2/126; 4:3/239; 5:2/196; 6:2/115; 7:2/117; 8:2/165; 9:2/165; 10:2/310
FINAL MEMORY:
  m1 [src E01, E08, E10] m1 [src E01 @2017-09-21 04:40 UTC, E08 @2017-09-21 08:44 UTC] Scene of a collapsed building at night with two individuals, one in a white helmet and the other in a green vest, working near debris. Significant structural damage with collapsed walls and exposed beams. Artificial lighting and power lines visible. A yellow excavator is positioned near the ruins, and there are several workers wearing hard hats and safety gear. A dog is standing on a concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. The scene appears to be in an outdoor setting, possibly a garden or a yard, with greenery visible in the background.
  m10 [src E10] A dog is standing on a concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. The scene appears to be in an outdoor setting, possibly a garden or a yard, with greenery visible in the background.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 2 lines / 99 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 7
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees | evidence in memory (stored at step 6)
* invalid_citation | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Fire
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: Large, intense wildfire burning in the background, consuming trees and creating a dramatic, fiery display.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* abstained_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/71; 2:2/156; 3:2/130; 4:2/118; 5:2/137; 6:2/122; 7:2/100; 8:2/85; 9:2/98; 10:2/99
FINAL MEMORY:
  m6 [src E06] Large, dark house with a vineyard in the foreground. Forested area with intense flames and smoke in the background.
  m10 [src E09] Large, intense wildfire burning in the background, consuming trees and creating a dramatic, fiery display.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.4 of the questions; final memory 7 lines / 322 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=2, correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 5
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_in_memory | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence in memory (stored at step 4)
  memory about E04: Fire emergency involving a multi-story building at night. Smoke is visible coming from one of the buildings in the cityscape photo, indicating a possible fire or other emergency.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 6, deleted at step 9
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/37; 2:5/219; 3:4/164; 4:2/123; 5:2/110; 6:2/143; 7:3/264; 8:4/358; 9:2/124; 10:7/322
FINAL MEMORY:
  m7 [src E04, E05] Fire emergency involving a multi-story building at night. Smoke is visible coming from one of the buildings in the cityscape photo, indicating a possible fire or other emergency.
  m12 [src E09] Large fire burning at an industrial facility with flames and black smoke.
  m13 [src E10] Large fire burning at an industrial facility with intense flames and black smoke.
  m14 [src E10] Fire located near several buildings, including a white warehouse-like structure and smaller, rectangular buildings.
  m15 [src E10] Fire scene is dark due to smoke and fire.
  m16 [src E10] Sky is overcast.
  m17 [src E10] Fire scene appears to be an industrial or manufacturing site.
```
