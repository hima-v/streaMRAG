# Node 2 (child of node 1)

Archive `dvqa_transfer_m3_1` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: **Key Improvements:**
1. Added contextual decay to prevent stale priorities skewing relevance.
2. Tiered eviction clarifies LRU's role while reserving capacity for critical data.
3. Explicit causal dependencies strengthen answer reliability beyond basic coherence.
4. Rolling segmentation balances freshness and continuity better than fixed timelines.
5. Adaptive compression handles diverse redundancies more granularly.
6. Relaxed cross-source rules enable practical use cases where strict consensus fails.
7. Dual abstention criteria catch previously missed failure modes (variance conflicts).
8. Strict citation formatting prevents misuse of incomplete references.

These changes directly address observed issues like misplaced abstractions (via slot tracking), inconsistent abstentions (through variance checking), and citation ambiguities while maintaining efficiency.**
- Strategy rationale: The strategy optimizes recall of actionable, granular details critical for accurate situational analysis. By weighting spatial and causal relationships highly, it surfaces dependencies essential for understanding scenes (e.g., “falling tree” implies “blocked road”). Hybrid eviction prevents catastrophic forgetting by preserving recent/high-value data while trimming noise. Temporal merging captures evolving scenarios (e.g., spreading floods), while multi-source validation mitigates hallucination risks. Confidence-based abstention avoids unreliable outputs, and strict citation formatting ensures traceability. These choices align with observed failures (e.g., losing flood-related evidence due to LRU) and successes (retaining earthquake debris details), addressing gaps like unsubstantiated abstentions and misattributed citations.
- Change: Added temporal segmentation and adaptive compression tiers to address redundancy. Strengthened causal link penalties to enforce logical consistency. Adjusted confidence thresholds post-evidence loss incidents. Clarified citation requirements to resolve partial overlap issues. Integrated tiered eviction’s 20% high-coherence reserve to prevent premature removal of critical data.

## Memory strategy (`43892ffe6188`)

```
This system dynamically prioritizes memory retention based on semantic density and utility, assigning weights: spatial relations (“on hanger”) receive +2×, object-action pairs (“espresso machine running”) +1.5×, while vague terms (“area”) incur -0.5×. It employs hybrid eviction—removing low-priority fragments first, then applying LRU—to retain critical context. High-coherence snippets (C≥0.7) reserve 20% capacity, avoiding LRU displacement. Semantic coherence rules penalize omissions of spatial anchors or causal links (e.g., “fire” requires “detector”), enforcing validity thresholds. Time-sensitive segmentation stores memories in hourly blocks, merging adjacent timestamps and boosting recency (±5-minute window, ×1.5 relevance). Adaptive compression clusters spatial redundancies, abstracts recurring actions, and strips repetitive modifiers. Multi-source verification cross-checks geospatial claims across overlapping streams (≥2 sources, ±10m radius), flagging discrepancies without aborting responses. Confidence-driven responses abstain if certainty falls below C=0.6 or conflicts exceed 20%, surfacing uncertainty explicitly. Citations require precise timestamp ranges (e.g., `24:00–26:00`), rejecting partial overlaps. This balances precision, efficiency, and contextual integrity while adhering to strict token budgets.
```

## Meta harness (`6b0dabb053da`)

```
**Revised Meta Harness:**

1. **Dynamic Token Prioritization**  
   - Adjust semantic density weights: +2× for spatial relations ("on hanger"), +1.5× for object-action pairs ("espresso machine running"), -0.5× for vague terms ("area").  
   - Maintain a *contextual decay factor*: lower-weight fragments lose 0.1× priority per hour since storage unless accessed.  

2. **Hybrid Eviction System**  
   - Tiered eviction: First remove low-priority fragments (<0.5), then use LRU for remaining entries.  
   - Reserve 20% capacity for high-coherence snippets (C≥0.7); bypass LRU if room exists.  

3. **Enhanced Coherence Mechanism**  
   - Define *critical slots*: Spatial anchors (e.g., "near kitchen table") require co-occurrence with supporting elements (e.g., "table location"). Omitting them incurs a 30% validity penalty.  
   - Add causal logic: Action outcomes (e.g., "smoke detector activated") demand preceding causes (e.g., "fire detected").  

4. **Time-Aware Memory Segmentation**  
   - Store fragmented memories in rolling hourly blocks; merge related segments across adjacent hours automatically.  
   - Boost recency: Events within ±5 minutes get ×1.5 relevance boost.  

5. **Adaptive Compression Framework**  
   - Tier 1: Cluster identical spatial patterns (e.g., "window sill" vs. "shelf edge").  
   - Tier 2: Abstract repeating sequences (e.g., "person walks into frame 3x" → "recurring movement").  
   - Tier 3: Remove redundant modifiers (e.g., "blue blue chair" → "chair").  

6. **Multi-Source Verification Protocol**  
   - For geospatial queries, validate against ≥2 streams within ±10m radius. Failures trigger warnings but don’t block responses.  
   - Introduce *cross-reality checks*: Contrast visual data with metadata (e.g., weather reports conflicting with scene content).  

7. **Confidence-Driven Response Logic**  
   - Abstain if confidence drops below C=0.6 OR if conflicting evidence exceeds 20% variance (e.g., spatial mismatch between streams).  
   - Surface confidence metrics explicitly when answering uncertainly.  

8. **Precision Citation Engine**  
   - Format citations as `{timestamp}: {segment}` (e.g., `24:00–26:00: Man enters frame`). Disallow partial overlaps.  
   - Flag citations lacking both start AND end markers (e.g., `[3:00]` instead of `24:00–26:00`).  

---
```

## Score

**Node score (mean over streams): 0.26** · correct 6/25 · evidence retained 0.6 · abstained 0.28 · budget fallbacks 8

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.3 | 1/5 | 0.6 | 7 lines, 446 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.2 | 1/5 | 0.4 | 7 lines, 475 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 5 lines, 494 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.6 | 7 lines, 489 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.6 | 4 lines, 283 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `partially_correct` | yes |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | `wrong_answer_evidence_in_memory` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m2 [src E02] A police SUV with flashing lights is parked on a flooded road with power lines down and a fallen utility pole. The scene is dark and rainy, with a fence and trees in the background. There is no readable text in the image.
m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
m4 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a flooded area. There are trees and a body of water in the background. No readable text in the image.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The street is wet and there are no readable texts in the image.
m6 [src E07] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water. No readable text in the image.
m7 [src E08] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water.
m8 [src E09] A large indoor facility with numerous cots arranged in rows, each covered with a blanket and a pillow. The cots are placed on a concrete floor, and there are a few people visible in the background. The scene suggests a temporary shelter for displaced individuals.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | No | `invalid_citation` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |

Final memory:

```
m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
m2 [src E02] A flooded street with multiple vehicles submerged in water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is surrounded by trees and vegetation. There is no readable text in the image.
m4 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the people in the boat. There is no readable text in the image.
m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
m7 [src E09] A group of people are walking through a flooded street. They are carrying items and rescuing a child in a bucket. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m6 [src E06] A social media photo from Twitter on September 21, 2017, at 07:16 UTC, showing a scene of a building collapse with a large crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
m7 [src E07] A social media photo from Twitter on September 21, 2017, at 08:35 UTC, showing a scene of a building collapse with a car on a cracked road. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
m8 [src E08] A social media photo from Twitter on September 21, 2017, at 08:44 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
m9 [src E09] A social media photo from Twitter on September 21, 2017, at 10:33 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
m10 [src E10] A social media photo from Twitter on September 21, 2017, at 10:48 UTC, showing a scene of a building collapse with a dog searching for survivors. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Two people are visible in the distance, walking through the fire. The image is tagged as a social media photo from Twitter.
m4 [src E04] A firefighter is using a flashlight to illuminate the fire, which is burning in the background. The image is tagged as a social media photo from Twitter.
m5 [src E05] A truck with illuminated headlights is driving through a wildfire at night. The fire is burning in the background, and the truck is on a dirt road. The image is tagged as a social media photo from Twitter.
m6 [src E06] A wildfire is burning in the background, with flames and smoke visible. A large house with a black roof is in the foreground, and a vineyard is in the foreground as well. The image is tagged as a social media photo from Twitter.
m7 [src E07] A group of people is standing near a truck on a dirt road, observing a large plume of black smoke rising from a wildfire in the background. The fire is burning in a field, and there is a vineyard in the foreground. The image is tagged as a social media photo from Twitter.
m8 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The fire is burning in the background, and a house with a black roof is visible.
m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest. Flames and smoke are visible in the background, and a house with a black roof is in the foreground. The image is tagged as a social media photo from Twitter.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] A fire scene with firefighters and emergency personnel at night. The building is on fire, and there are multiple fire trucks and ladders. The text on the sign reads '12477' and '12478'.
m2 [src E03] A fire scene with multiple fire trucks and ladders. The building is on fire, and there are emergency personnel present. The text on the sign reads '12477' and '12478'.
m3 [src E06] A fire scene with a building on fire, multiple fire trucks and ladders, and emergency personnel present. The text on the sign reads '12477' and '12478'.
m4 [src E08] A military scene with smoke and fire, multiple vehicles, and emergency personnel. The text on the sign reads '12477' and '12478'.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.26 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 446 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The street is wet and there are no readable texts in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/155; 3:3/215; 4:4/281; 5:5/339; 6:5/339; 7:6/397; 8:7/448; 9:7/446/budget_evict_oldest; 10:7/446
FINAL MEMORY:
  m2 [src E02] A police SUV with flashing lights is parked on a flooded road with power lines down and a fallen utility pole. The scene is dark and rainy, with a fence and trees in the background. There is no readable text in the image.
  m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  m4 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a flooded area. There are trees and a body of water in the background. No readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The street is wet and there are no readable texts in the image.
  m6 [src E07] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water. No readable text in the image.
  m7 [src E08] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water.
  m8 [src E09] A large indoor facility with numerous cots arranged in rows, each covered with a blanket and a pillow. The cots are placed on a concrete floor, and there are a few people visible in the background. The scene suggests a temporary shelter for displaced individuals.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 7 lines / 475 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* invalid_citation | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 6)
  cited memory line(s) that do not exist: E06
  memory about E06: A group of people are walking through a flooded street. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/132; 3:2/132; 4:2/132; 5:3/204; 6:4/267; 7:5/334; 8:6/399; 9:7/475; 10:7/475
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is surrounded by trees and vegetation. There is no readable text in the image.
  m4 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the people in the boat. There is no readable text in the image.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  m7 [src E09] A group of people are walking through a flooded street. They are carrying items and rescuing a child in a bucket. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 5 lines / 494 tokens; budget fallbacks 5).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 9
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A social media photo from Twitter on September 21, 2017, at 08:44 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo from Twitter on September 21, 2017, at 10:33 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo from Twitter on September 21, 2017, at 10:48 UTC, showing a scene of a building collapse with a dog searching for survivors. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:2/195; 3:3/294; 4:4/397; 5:5/496; 6:5/499/budget_evict_oldest; 7:5/499/budget_evict_oldest; 8:5/499/budget_evict_oldest; 9:5/495/budget_evict_oldest; 10:5/494/budget_evict_oldest
FINAL MEMORY:
  m6 [src E06] A social media photo from Twitter on September 21, 2017, at 07:16 UTC, showing a scene of a building collapse with a large crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m7 [src E07] A social media photo from Twitter on September 21, 2017, at 08:35 UTC, showing a scene of a building collapse with a car on a cracked road. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m8 [src E08] A social media photo from Twitter on September 21, 2017, at 08:44 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m9 [src E09] A social media photo from Twitter on September 21, 2017, at 10:33 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m10 [src E10] A social media photo from Twitter on September 21, 2017, at 10:48 UTC, showing a scene of a building collapse with a dog searching for survivors. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 489 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/82; 2:2/152; 3:3/204; 4:4/263; 5:5/334; 6:6/411; 7:7/498; 8:7/478/budget_evict_oldest; 9:7/478; 10:7/489/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two people are visible in the distance, walking through the fire. The image is tagged as a social media photo from Twitter.
  m4 [src E04] A firefighter is using a flashlight to illuminate the fire, which is burning in the background. The image is tagged as a social media photo from Twitter.
  m5 [src E05] A truck with illuminated headlights is driving through a wildfire at night. The fire is burning in the background, and the truck is on a dirt road. The image is tagged as a social media photo from Twitter.
  m6 [src E06] A wildfire is burning in the background, with flames and smoke visible. A large house with a black roof is in the foreground, and a vineyard is in the foreground as well. The image is tagged as a social media photo from Twitter.
  m7 [src E07] A group of people is standing near a truck on a dirt road, observing a large plume of black smoke rising from a wildfire in the background. The fire is burning in a field, and there is a vineyard in the foreground. The image is tagged as a social media photo from Twitter.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The fire is burning in the background, and a house with a black roof is visible.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest. Flames and smoke are visible in the background, and a house with a black roof is in the foreground. The image is tagged as a social media photo from Twitter.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 4 lines / 283 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A fire scene with firefighters and emergency personnel at night. The building is on fire, and there are multiple fire trucks and ladders. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A fire scene with multiple fire trucks and ladders. The building is on fire, and there are emergency personnel present. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* abstained_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A fire scene with a building on fire, multiple fire trucks and ladders, and emergency personnel present. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/77; 2:1/77; 3:2/150; 4:2/150; 5:2/150; 6:3/220; 7:3/220; 8:4/283; 9:4/283; 10:4/283
FINAL MEMORY:
  m1 [src E01] A fire scene with firefighters and emergency personnel at night. The building is on fire, and there are multiple fire trucks and ladders. The text on the sign reads '12477' and '12478'.
  m2 [src E03] A fire scene with multiple fire trucks and ladders. The building is on fire, and there are emergency personnel present. The text on the sign reads '12477' and '12478'.
  m3 [src E06] A fire scene with a building on fire, multiple fire trucks and ladders, and emergency personnel present. The text on the sign reads '12477' and '12478'.
  m4 [src E08] A military scene with smoke and fire, multiple vehicles, and emergency personnel. The text on the sign reads '12477' and '12478'.
```
