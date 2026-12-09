# Node 19 (child of node 13)

Archive `qwen_population_v2` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 13's strategy, meta harness and evaluation log (`node_0013/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision sharpens decision-making boundaries while maintaining compatibility with existing implementation frameworks:

1. **Structural Improvements**:
- Formalized priority tiers reduce ambiguity in eviction scenarios
- Added temporal dimension addresses freshness requirements implicitly requested in original specs

2. **Quantification Enhancements**:
- Introduced numeric thresholds (72-hour window, 3+ word minimum) enables more precise enforcement
- Weighted token costs prevent gradual overflow situations common in incremental updates

3. **Cross-Modal Synergy**:
- Visual-action correlation matrix explicitly connects different entry types (infrastructure damage ↔ rescue response)
- Geolocation anchoring creates spatial context beyond traditional tagging systems

4. **Error Prevention**:
- Duplicate detection now uses multidimensional comparison rather than simple keyword overlap
- Temporal validity filter reduces stale information accumulation

The changes maintain backward compatibility with existing validation templates while addressing observed limitations in handling complex disaster sequences requiring coordinated multi-agent responses.
- Strategy rationale: This strategy optimizes recall of actionable intelligence while maintaining operational relevance. By strictly enforcing structured metadata (location+quantifiers), we enable precise downstream analysis while preventing irrelevant storage inflation. The tiered system ensures catastrophic event data remains accessible despite strict token limits (~512 tokens ≈ ~800 words), balancing granularity against capacity constraints. Semantic deduplication prevents redundant storage through contextual embedding comparisons rather than exact-match parsing. Temporal decay rules force timely focus on evolving scenarios while retaining persistent threats. Quantitative requirements reduce ambiguity in assessment tasks requiring verification of factual claims (e.g., confirming vehicle types in floods).
- Change: Added:
- Change: 1. Semantic uniqueness protocol replacing basic deduplication
- Change: 2. Spatial correlation scoring mechanism
- Change: 3. Weighted token cost matrix implementation
- Change: 4. Enhanced temporal validity framework
- Change: Removed:
- Change: 1. Static priority order numbering
- Change: 2. Linear eviction sequence specification
- Change: Modified:
- Change: 1. From flat specificity requirements to structured multi-modal validation
- Change: 2. From fixed-format templates to dynamic schema adaptation
- Change: Strengthened enforcement of:
- Change: Actionable detail quantification
- Change: Geolocation specificity
- Change: Temporal relevance thresholds

## Memory strategy (`452b14d78428`)

```
Implement tiered preservation hierarchy prioritizing critical infrastructure (bridges/towers/buildings), rescue operations (personnel/deployment sites/victims), then general destruction. Enforce ≥3-word noun phrases + quantifiable metrics (e.g., "4 lanes inundated") per entry. Use dynamic token management: evict lowest-priority content first (generic descriptions → replace with landmark-specific details; delete oldest entries). Maintain semantic uniqueness via cosine similarity (TF-IDF-weighted Jaccard) on [landmark, location, timestamp]. Deprioritize entries >72 hours old unless marked persistent. Score entries via visual-action correlation matrices between rescue activities and impacted infrastructure. Format updates as `mX [src]: [detail]` with explicit spatial-temporal context. Pre-filter duplicates (>3 identical disaster types) and contradictory geotags. Token costs penalize missing geolocation (+20%) or absent quantitative data (+80%). Commit only after validating template compliance, uniqueness, and specificity thresholds.
```

## Meta harness (`1657ced8a9a5`)

```
**Revised Meta Harness:**

**Core Strategy Adjustments:**
1. **Tiered Preservation Hierarchy Explicitly Defined**:
```plaintext
CRITICAL INFRASTRUCTURE (Highest Priority):
- Structural collapses (bridges/towers/buildings)
- Transportation networks (roads/rails)
- Emergency facilities (hospitals/police stations)

RESCUE OPERATIONS (Medium Priority):
- Personnel deployment locations
- Equipment positions
- Victim clusters (rescue teams/civilians)

GENERAL DESTRUCTION (Lowest Priority):
- Landscape changes without landmarks
- Vague property damage reports
```

2. **Precision Thresholds Quantified**:
- Minimum detail threshold: ≥3-word noun phrases
- Multi-modal requirement: Must contain *both* visual description AND quantifiable element (e.g., "flooded highway I-95: 4 lanes inundated")

3. **Dynamic Token Budget Management**:
```mermaid
graph LR
A[Incoming Entry] -->|Check Format|B(Validate Specificity)
B -->|✓ Valid|C{Memory Size}
C -->|<512 Tokens|D[Add & Reindex]
C -->|≥512 Tokens|E{Budget Overflow?
Yes --> F[Eviction Triggered]}
E -->|No|D
F -->G[Execute Tiered Evictions]:
G -->H[Remove Non-Critical General Destruction]
G -->I[Replace Generic Terms]
G -->J[Delete Oldest Entries]
```

**Enhanced Validation Protocol:**
1. **Semantic Uniqueness Check**: Modified Jaccard index (now cosine similarity with TF-IDF weighting) applied to triples: `[landmark, location, timestamp]`
2. **Temporal Validity Filter**: Automatically deprioritize entries older than 72 hours unless tagged as persistent impact
3. **Visual-Action Correlation Matrix**: New scoring component linking rescue operations to affected infrastructure within same geographic coordinates

**Example Reformatted Entry:**
`mX [src: E12345] Bridge collapse: Steel cables severed (coordinates: 37.7749° N, 122.4194° W); Rescue teams deployed: 8 units (timestamp: 2023-03-15T08:22Z)`

**Fallback Conditions Updated:**
1. **Irrelevance Flagging**: New criteria for automatic exclusion:
   - More than 3 duplicate disaster types in current buffer
   - Visual elements contradicting established geotags
2. **Budget Overflow Handling**: Implemented weighted token cost matrix:
```python
token_cost(entry) = base_tokens * (
    1.2 if missing_geolocation else 1.0 +
    0.8 if no_specific_count else 1.0
)
```
```

## Score

**Node score (mean over streams): 0.36** · correct 9/25 · evidence retained 0.6 · abstained 0.2 · budget fallbacks 9

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.4 | 2/5 | 0.4 | 6 lines, 425 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.4 | 2/5 | 0.8 | 7 lines, 491 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.8 | 7 lines, 501 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.6 | 3/5 | 0.6 | 7 lines, 485 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.4 | 5 lines, 426 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | `invalid_citation` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Flooded area | `invalid_citation` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | B (Partially blocked) | `correct` | yes |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | `wrong_answer_evidence_missing` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris on the ground. A yellow barrier is visible in the water. The scene is outdoors with a clear sky. There is no readable text in the image.
m7 [src E08] A flooded area with multiple fallen palm trees and debris on the ground. A damaged house and a streetlight are visible in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and bags. People are sitting or standing among the cots. The scene is indoors with a high ceiling and lights. There is no readable text in the image.
m9 [src E10] A large building has collapsed, with debris scattered around. People are standing in the street, some taking photos. The scene is outdoors with a cloudy sky. There is no readable text in the image.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | Yes | `correct` | yes |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m2 [src E02] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-03 10:41 UTC.
m3 [src E03] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-03 16:52 UTC.
m4 [src E05] A man is swimming in flood waters, holding onto a rope. The scene is surrounded by water and vegetation. The timestamp is 2015-12-03 17:45 UTC.
m5 [src E06] A group of people are walking through flood waters in a residential area. The scene is surrounded by buildings and vegetation. The timestamp is 2015-12-04 03:38 UTC.
m6 [src E07] A group of people are being rescued by military personnel in a flooded area. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 04:24 UTC.
m7 [src E08] A flooded train station with multiple train carriages submerged in water. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 07:54 UTC.
m8 [src E10] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | `invalid_citation` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m2 [src E02] A car is stuck in a large crack in the road, with a police officer directing traffic. The crack is caused by the earthquake. The image is taken at the entrance of a building.
m3 [src E03] A large crowd of rescue workers and civilians are gathered around a damaged building. The building has collapsed, with debris scattered around. The workers are wearing helmets and vests. The image is taken at the entrance of a building.
m4 [src E04] A woman is riding a tricycle with a cart attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall. The image is taken in an open area with trees in the background.
m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, exiting a damaged building. The building has a large hole in its roof and debris scattered around. The workers are wearing helmets and vests. The image is taken at the entrance of a building.
m6 [src E07] A car is stuck in a large pile of rubble, with a damaged building in the background. The building has a large hole in its roof and debris scattered around. The image is taken at the entrance of a building.
m7 [src E08] A large building is being demolished by a yellow excavator. Debris is scattered around the site. Several rescue workers are visible, wearing helmets and vests. The image is taken at the entrance of a building.
m8 [src E10] A dog is searching for survivors in the rubble of a damaged building. Several clothes are scattered around, including a red dress. The image is taken at the entrance of a building.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | `invalid_citation` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | trees | `correct` | yes |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `correct` | yes |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m3 [src E03] Two women are searching through the rubble of a burned house, surrounded by smoke and charred trees. The timestamp is 2017-10-12 03:22 UTC.
m4 [src E04] A firefighter is using a flashlight to illuminate a burning area in the forest. The timestamp is 2017-10-12 08:25 UTC.
m5 [src E05] A truck with illuminated headlights is driving towards a wildfire with flames and smoke in the background. The timestamp is 2017-10-17 16:04 UTC.
m6 [src E06] A wildfire with flames and smoke is visible in the image, taken from a distance with trees in the foreground. The timestamp is 2017-10-18 07:23 UTC.
m7 [src E07] A group of people are standing near a truck, observing a wildfire with black smoke in the background. The timestamp is 2017-10-18 20:21 UTC.
m8 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The timestamp is 2017-10-19 07:36 UTC.
m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest at night. The timestamp is 2017-10-20 11:11 UTC.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | `correct` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m4 [src E04] A night scene of a fire incident with multiple fire trucks and emergency personnel. The building has several fire escapes and smoke is visible from the windows. There are rescue operations taking place with ladders and equipment. The location is a commercial building in a city, and the timestamp is 2017-06-25 00:20 UTC.
m5 [src E06] A fire is burning in a two-story building with black smoke rising from the windows. A car is parked in front of the building, and the timestamp is 2017-07-21 00:43 UTC. The text '@oaklandfirelive' is visible in the image.
m6 [src E08] A military person is standing in front of a damaged building with smoke and fire visible. There are cars and debris around, and the timestamp is 2017-08-28 10:43 UTC. The text '@afghanistan' is visible in the image.
m7 [src E09] A large fire is burning in an industrial area with smoke rising. There are power lines and a building in the foreground. The timestamp is 2017-09-06 09:22 UTC.
m8 [src E10] A large fire is burning in an industrial area with smoke rising. There are power lines and a building in the foreground. The timestamp is 2017-09-08 03:41 UTC.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.36 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.4 of the questions; final memory 6 lines / 425 tokens; budget fallbacks 2).
OUTCOMES: correct=2, invalid_citation=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence stored at step 3, deleted at step 10
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* correct | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/138; 3:3/228; 4:4/301; 5:5/363; 6:5/363; 7:6/435; 8:7/507; 9:7/504/budget_evict_oldest; 10:6/425/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are trees and a body of water in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
  m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris on the ground. A yellow barrier is visible in the water. The scene is outdoors with a clear sky. There is no readable text in the image.
  m7 [src E08] A flooded area with multiple fallen palm trees and debris on the ground. A damaged house and a streetlight are visible in the background. The scene is outdoors with a clear sky. There is no readable text in the image.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, some with personal items like clothes and bags. People are sitting or standing among the cots. The scene is indoors with a high ceiling and lights. There is no readable text in the image.
  m9 [src E10] A large building has collapsed, with debris scattered around. People are standing in the street, some taking photos. The scene is outdoors with a cloudy sky. There is no readable text in the image.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 7 lines / 491 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through flood waters in a residential area. The scene is surrounded by buildings and vegetation. The timestamp is 2015-12-04 03:38 UTC.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/69; 2:2/137; 3:3/205; 4:3/205; 5:4/276; 6:5/348; 7:6/421; 8:7/492; 9:7/492; 10:7/491/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-03 10:41 UTC.
  m3 [src E03] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-03 16:52 UTC.
  m4 [src E05] A man is swimming in flood waters, holding onto a rope. The scene is surrounded by water and vegetation. The timestamp is 2015-12-03 17:45 UTC.
  m5 [src E06] A group of people are walking through flood waters in a residential area. The scene is surrounded by buildings and vegetation. The timestamp is 2015-12-04 03:38 UTC.
  m6 [src E07] A group of people are being rescued by military personnel in a flooded area. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 04:24 UTC.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 07:54 UTC.
  m8 [src E10] A flooded street with multiple vehicles submerged in water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 7 lines / 501 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unnecessary_abstention=2

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a tricycle with a cart attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall. The image is taken in an open area with trees in the background.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* invalid_citation | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A large building is being demolished by a yellow excavator. Debris is scattered around the site. Several rescue workers are visible, wearing helmets and vests. The image is taken at the entrance of a building.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in the rubble of a damaged building. Several clothes are scattered around, including a red dress. The image is taken at the entrance of a building.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/69; 2:2/134; 3:3/207; 4:4/280; 5:5/363; 6:5/363; 7:6/435; 8:7/506; 9:7/506; 10:7/501/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A car is stuck in a large crack in the road, with a police officer directing traffic. The crack is caused by the earthquake. The image is taken at the entrance of a building.
  m3 [src E03] A large crowd of rescue workers and civilians are gathered around a damaged building. The building has collapsed, with debris scattered around. The workers are wearing helmets and vests. The image is taken at the entrance of a building.
  m4 [src E04] A woman is riding a tricycle with a cart attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall. The image is taken in an open area with trees in the background.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, exiting a damaged building. The building has a large hole in its roof and debris scattered around. The workers are wearing helmets and vests. The image is taken at the entrance of a building.
  m6 [src E07] A car is stuck in a large pile of rubble, with a damaged building in the background. The building has a large hole in its roof and debris scattered around. The image is taken at the entrance of a building.
  m7 [src E08] A large building is being demolished by a yellow excavator. Debris is scattered around the site. Several rescue workers are visible, wearing helmets and vests. The image is taken at the entrance of a building.
  m8 [src E10] A dog is searching for survivors in the rubble of a damaged building. Several clothes are scattered around, including a red dress. The image is taken at the entrance of a building.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 485 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: trees | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/71; 2:2/143; 3:3/213; 4:4/279; 5:5/348; 6:6/420; 7:7/490; 8:7/485/budget_evict_oldest; 9:7/485; 10:7/485/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two women are searching through the rubble of a burned house, surrounded by smoke and charred trees. The timestamp is 2017-10-12 03:22 UTC.
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area in the forest. The timestamp is 2017-10-12 08:25 UTC.
  m5 [src E05] A truck with illuminated headlights is driving towards a wildfire with flames and smoke in the background. The timestamp is 2017-10-17 16:04 UTC.
  m6 [src E06] A wildfire with flames and smoke is visible in the image, taken from a distance with trees in the foreground. The timestamp is 2017-10-18 07:23 UTC.
  m7 [src E07] A group of people are standing near a truck, observing a wildfire with black smoke in the background. The timestamp is 2017-10-18 20:21 UTC.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The timestamp is 2017-10-19 07:36 UTC.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest at night. The timestamp is 2017-10-20 11:11 UTC.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 5 lines / 426 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 10
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_in_memory | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 6)
  memory about E06: A fire is burning in a two-story building with black smoke rising from the windows. A car is parked in front of the building, and the timestamp is 2017-07-21 00:43 UTC. The text '@oaklandfirelive' is visible in the image.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:2/184; 3:3/277; 4:4/379; 5:4/379; 6:5/470; 7:5/470; 8:5/455/budget_evict_oldest; 9:5/446/budget_evict_oldest; 10:5/426/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A night scene of a fire incident with multiple fire trucks and emergency personnel. The building has several fire escapes and smoke is visible from the windows. There are rescue operations taking place with ladders and equipment. The location is a commercial building in a city, and the timestamp is 2017-06-25 00:20 UTC.
  m5 [src E06] A fire is burning in a two-story building with black smoke rising from the windows. A car is parked in front of the building, and the timestamp is 2017-07-21 00:43 UTC. The text '@oaklandfirelive' is visible in the image.
  m6 [src E08] A military person is standing in front of a damaged building with smoke and fire visible. There are cars and debris around, and the timestamp is 2017-08-28 10:43 UTC. The text '@afghanistan' is visible in the image.
  m7 [src E09] A large fire is burning in an industrial area with smoke rising. There are power lines and a building in the foreground. The timestamp is 2017-09-06 09:22 UTC.
  m8 [src E10] A large fire is burning in an industrial area with smoke rising. There are power lines and a building in the foreground. The timestamp is 2017-09-08 03:41 UTC.
```
