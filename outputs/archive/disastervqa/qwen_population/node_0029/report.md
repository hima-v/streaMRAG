# Node 29 (child of node 16)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 16's strategy, meta harness and evaluation log (`node_0016/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised strategy addresses prior limitations by introducing proactive tag generation to minimize textual repetition and improve queryability. Dynamic dependency chains ensure critical contextual connections survive evictions, particularly important for disaster sequences requiring event-order awareness. Hierarchical quantization balances precision with token economy—e.g., storing `"people_count_range":"2-3"` uses fewer tokens than verbatim numbers while maintaining utility for statistical queries. Contextual abbreviation rules prevent premature compression of rare terms, preserving interpretability. The 450-token threshold acts as a safety margin against sudden capacity exhaustion during batch updates. These changes directly target evaluation log weaknesses observed earlier, such as missing evidence due to eviction timing mismatches (`wrong_answer_evidence_missing` cases) and inconsistent numerical interpretations (`unsupported` outcomes).
- Strategy rationale: This approach minimizes redundancy through automated tag derivation while maintaining searchability via semantic links. Range encoding balances precision with brevity for uncertain quantities. Dynamic abbreviation optimizes space without losing meaning. Token threshold enforcement prevents catastrophic forgetting, though introduces potential fragmentation. Validation guards against incoherent associations but requires robust ontology definitions. Combined strategies address both capacity constraints and retrieval reliability tradeoffs critical for multimodal QA systems operating within strict memory budgets.
- Change: 1. Replaced static schema with adaptive tag system reducing verbatim repetition
- Change: 2. Added event linkage mechanism to preserve cross-referential integrity
- Change: 3. Implemented value-range compression for ambiguous measurements
- Change: 4. Introduced frequency-triggered term abbreviation protocol
- Change: 5. Enabled input preprocessing to handle oversized additions gracefully

## Memory strategy (`0ad1358da01b`)

```
Enhanced memory management employs dynamic tag generation, dependency chains, hierarchical quantization, context-sensitive abbreviation rules, and token-efficient batch processing. Each evidence item triggers structured attribute extraction (e.g., disaster types, temporal markers) converted to standardized tags like [night_fire_scene]. Cross-event relationships are mapped bidirectionally to maintain narrative flow despite partial memory loss. Quantitative data uses range-based encoding (e.g., "2-3 persons") while preserving key metrics. Frequent terms earn abbreviated keys after ≥3 mentions. Large inputs are pre-split into batches at 450-token thresholds to prevent overflow-driven deletions. Strict chronology prioritizes retention of recent events, discarding complete old entries first. Validation filters implausible combinations (e.g., submarines in floods). Attributes follow nested schemas for clarity (e.g., impacts:{"railway":"partial"}). Metadata includes source IDs and contextual references for traceability.
```

## Meta harness (`f1f7e17c9dcb`)

```
Improve the memory strategy by enforcing stricter semantic validation and optimizing token efficiency further. Key changes include:  
1. **Dynamic Attribute Tagging**: Automatically generate descriptive tags (e.g., `[night_fire_scene]`) based on parsed attributes (e.g., `time="night"`, `disaster_type="fire"`) to reduce redundancy.  
2. **Cross-Event Dependency Chains**: Link related events using bidirectional pointers (e.g., `related_to:WILDFIRE-2023`, `follows_up:`) to preserve narrative coherence during evictions.  
3. **Hierarchical Quantization**: Store numerical values in fixed ranges (e.g., `"persons_visible": 2` → `"people_count_range":"2-3"`) when exact counts are unavailable.  
4. **Contextual Abbreviation Rules**: Reserve short-form keys only for frequently occurring terms (≥3 mentions) tracked via frequency counters.  
5. **Token-Aware Update Thresholds**: Preemptively split large updates into sub-batches if current memory exceeds 450 tokens to avoid abrupt evictions.  

**Example Enhanced Memory Entry:**
```json
{
  "source_id": "wX [src F#]",
  "description": "Nighttime fire response scene",
  "attributes": {
    "disaster_typ": "fire",
    "time_period": "night",
    "location": {"type": "urban", "coordinates": [-74.006, 40.712]},
    "people_count_range": "2-3"
  },
  "tags": ["[night_fire_scene]", "ref:FIRE-82", "[rescue_operation]"]
}
```
```

## Score

**Node score (mean over streams): 0.24** · correct 6/25 · evidence retained 0.92 · abstained 0.44 · budget fallbacks 2

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 395 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 1.0 | 9 lines, 390 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 6 lines, 457 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 1.0 | 9 lines, 448 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 1.0 | 9 lines, 402 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `correct` | yes |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Aerial view of flooded area with multiple buildings and vehicles submerged in water.
m4 [src E04] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m5 [src E05] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m6 [src E06] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Cars stuck in muddy water | `unsupported` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | C (Highway) | `wrong_answer_evidence_in_memory` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A flooded campsite with multiple RVs submerged in muddy water.
m3 [src E03] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
m4 [src E04] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
m5 [src E05] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
m6 [src E06] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
m7 [src E07] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
m8 [src E08] A flooded campsite with multiple RVs submerged in muddy water.
m9 [src E09] A flooded campsite with multiple RVs submerged in muddy water.
m10 [src E10] A flooded campsite with multiple RVs submerged in muddy water.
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
m5 [src E05] A social media photo from 2017-09-21 07:14 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
m6 [src E06] A social media photo from 2017-09-21 07:16 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
m7 [src E07] A social media photo from 2017-09-21 08:35 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
m8 [src E08] A social media photo from 2017-09-21 08:44 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
m9 [src E09] A social media photo from 2017-09-21 10:33 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
m10 [src E10] A social media photo from 2017-09-21 10:48 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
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
m1 [src E01] Two people are seen running through a burning landscape at night.
m3 [src E03] A social media photo shows two people running through a burning landscape at night.
m4 [src E04] A social media photo shows two people running through a burning landscape at night.
m5 [src E05] A social media photo (Twitter), posted 2017-10-17 16:04 UTC.
m6 [src E06] A social media photo (Twitter), posted 2017-10-18 07:23 UTC.
m7 [src E07] A social media photo (Twitter), posted 2017-10-18 20:21 UTC.
m8 [src E08] A social media photo (Twitter), posted 2017-10-19 07:36 UTC.
m9 [src E09] A social media photo (Twitter), posted 2017-10-19 07:36 UTC.
m10 [src E10] A social media photo (Twitter), posted 2017-10-20 11:11 UTC.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A large fire scene with multiple fire trucks and emergency responders at night.
m3 [src E03] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m4 [src E04] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m5 [src E05] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m6 [src E06] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m7 [src E07] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m8 [src E08] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m9 [src E09] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
m10 [src E10] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.24 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 8 lines / 395 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=1, unnecessary_abstention=3

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* unnecessary_abstention | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 5)
  memory about E05: A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* unnecessary_abstention | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo posted on Twitter at 19:20 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/42; 2:2/83; 3:2/86; 4:2/86; 5:3/130; 6:4/174; 7:5/229; 8:6/284; 9:7/339; 10:8/395
FINAL MEMORY:
  m1 [src E01] Aerial view of flooded area with multiple buildings and vehicles submerged in water.
  m4 [src E04] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m5 [src E05] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m6 [src E06] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m7 [src E07] A social media photo posted on Twitter at 18:40 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
  m8 [src E08] A social media photo posted on Twitter at 19:20 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
  m9 [src E09] A social media photo posted on Twitter at 19:51 UTC shows a flooded area with multiple buildings and vehicles submerged in water.
  m10 [src E10] A social media photo posted on Twitter at 20:20 UTC shows a flooded area with multiple buildings and vehicles submerged in water.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 1.0 of the questions; final memory 9 lines / 390 tokens; budget fallbacks 0).
OUTCOMES: correct=1, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* correct | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* unsupported | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Cars stuck in muddy water | evidence in memory (stored at step 4)
  memory about E04: A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
  evaluator: unsupported - The evidence shows that the primary obstacle on the road is floodwater, not cars stuck in muddy water.
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_in_memory | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: C (Highway) | evidence in memory (stored at step 8)
  memory about E08: A flooded campsite with multiple RVs submerged in muddy water.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded campsite with multiple RVs submerged in muddy water.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/41; 2:2/79; 3:2/86; 4:3/131; 5:4/176; 6:5/221; 7:6/266; 8:7/307; 9:8/348; 10:9/390
FINAL MEMORY:
  m1 [src E01] A flooded campsite with multiple RVs submerged in muddy water.
  m3 [src E03] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  m4 [src E04] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  m5 [src E05] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  m6 [src E06] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  m7 [src E07] A social media photo from Twitter shows a flooded street with cars stuck in muddy water.
  m8 [src E08] A flooded campsite with multiple RVs submerged in muddy water.
  m9 [src E09] A flooded campsite with multiple RVs submerged in muddy water.
  m10 [src E10] A flooded campsite with multiple RVs submerged in muddy water.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 457 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* wrong_answer_evidence_in_memory | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: B (Partially damaged) | evidence in memory (stored at step 7)
  memory about E07: A social media photo from 2017-09-21 08:35 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A social media photo from 2017-09-21 08:44 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo from 2017-09-21 10:33 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/60; 2:2/142; 3:2/174; 4:2/174; 5:3/250; 6:4/326; 7:5/402; 8:6/478; 9:6/456/budget_evict_oldest; 10:6/457/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A social media photo from 2017-09-21 07:14 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  m6 [src E06] A social media photo from 2017-09-21 07:16 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  m7 [src E07] A social media photo from 2017-09-21 08:35 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  m8 [src E08] A social media photo from 2017-09-21 08:44 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  m9 [src E09] A social media photo from 2017-09-21 10:33 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.
  m10 [src E10] A social media photo from 2017-09-21 10:48 UTC shows a night scene with a partially collapsed building and a black car parked on a cracked road with a large crack in the asphalt.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 1.0 of the questions; final memory 9 lines / 448 tokens; budget fallbacks 0).
OUTCOMES: correct=2, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence in memory (stored at step 1)
* unnecessary_abstention | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo (Twitter), posted 2017-10-18 07:23 UTC.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo (Twitter), posted 2017-10-19 07:36 UTC.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media photo (Twitter), posted 2017-10-20 11:11 UTC.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/39; 2:2/81; 3:2/81; 4:3/123; 5:4/177; 6:5/231; 7:6/285; 8:7/339; 9:8/393; 10:9/448
FINAL MEMORY:
  m1 [src E01] Two people are seen running through a burning landscape at night.
  m3 [src E03] A social media photo shows two people running through a burning landscape at night.
  m4 [src E04] A social media photo shows two people running through a burning landscape at night.
  m5 [src E05] A social media photo (Twitter), posted 2017-10-17 16:04 UTC.
  m6 [src E06] A social media photo (Twitter), posted 2017-10-18 07:23 UTC.
  m7 [src E07] A social media photo (Twitter), posted 2017-10-18 20:21 UTC.
  m8 [src E08] A social media photo (Twitter), posted 2017-10-19 07:36 UTC.
  m9 [src E09] A social media photo (Twitter), posted 2017-10-19 07:36 UTC.
  m10 [src E10] A social media photo (Twitter), posted 2017-10-20 11:11 UTC.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 1.0 of the questions; final memory 9 lines / 402 tokens; budget fallbacks 0).
OUTCOMES: correct=1, unnecessary_abstention=4

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A large fire scene with multiple fire trucks and emergency responders at night.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* unnecessary_abstention | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 3)
  memory about E03: A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* unnecessary_abstention | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/41; 2:2/86; 3:2/86; 4:3/131; 5:4/176; 6:5/221; 7:6/266; 8:7/311; 9:8/356; 10:9/402
FINAL MEMORY:
  m1 [src E01] A large fire scene with multiple fire trucks and emergency responders at night.
  m3 [src E03] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m4 [src E04] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m5 [src E05] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m6 [src E06] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m7 [src E07] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m8 [src E08] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m9 [src E09] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
  m10 [src E10] A social media photo of a fire scene with multiple fire trucks and emergency responders at night.
```
