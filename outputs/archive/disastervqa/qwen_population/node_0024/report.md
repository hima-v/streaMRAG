# Node 24 (child of node 16)

Archive `qwen_population` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 16's strategy, meta harness and evaluation log (`node_0016/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision strengthens three core areas: 
1. **Precision**: Quantitative metrics replace vague descriptors ("80% submerged" > "mostly"), while mandatory schema enforcement prevents mismatched attributes (e.g., submarines in floods).
2. **Queryability**: Entity UUIDs and hierarchical tagging enable efficient cross-referencing between events (e.g., linking bridge collapses to earthquake timelines via `ref:BRIDGE-94`).
3. **Scalability**: Dynamic allocation reserves capacity for emerging disaster types while preventing token bloat through aggressive pruning of low-confidence historical records.

The system now better handles edge cases like partial obstructions (via coverage percentages) and maintains audit trails through explicit version tagging (`v2.1` suffixes in keys). Temporal filtering addresses the earthquake scenario's false positives caused by out-of-context data leakage.
- Strategy rationale: The revised strategy addresses critical limitations in prior implementations through four pillars: structural rigor ensures consistent information retrieval; semantic constraints eliminate logical inconsistencies; temporal hygiene maintains relevance accuracy; and scalable architecture balances depth with resource limits. Quantitative specificity replaces subjective interpretations, while entity UUIDs enable complex system-level analysis. The hybrid approach combines computational validation with linguistic compression techniques to maximize memory utility within fixed budgets.
- Change: Key modifications include:
- Change: 1. Enforced schema validation preventing semantically incompatible attributes (e.g., "submarine presence" restricted to marine disasters)
- Change: 2. Implemented ±3 day temporal exclusion filter for event-context alignment
- Change: 3. Introduced hierarchical tagging taxonomy for multidimensional indexing
- Change: 4. Established UUID-based entity tracking system
- Change: 5. Added dynamic content compression protocols
- Change: 6. Integrated automated confidence scoring decay mechanism
- Change: 7. Enhanced quantitative metric requirements replacing qualitative descriptions

## Memory strategy (`d6ac004a3d3c`)

```
Enhanced memory management prioritizes structured encoding of disaster-specific attributes via mandatory JSON-like schemas containing disaster types, impacted infrastructure arrays, spatial relationships, and quantified metrics. Semantic validation rejects implausible combinations (e.g., submarine references in non-submersion events). Temporal filtering discards >±3-day-old contextually irrelevant data before storage. Hierarchical tagging enables rapid categorization using [priority][domain][specificity] formats. Entity persistence relies on UUID-based referencing (ref:<UUID>) for cross-memory linkage. Dynamic token allocation reserves 20% capacity for emergent patterns while maintaining baseline efficiency. Confidence decay mechanisms reduce outdated memories' reliability scores monthly. Abbreviated terminology (e.g., "totyp") minimizes verbosity without losing precision. Nested impact assessments clarify hierarchical damage reports (e.g., {"railway": "partial"}). Strict adherence prevents qualitative estimations favoring measurable values like "persons_visible": 2 over vague descriptors.
```

## Meta harness (`5741214aecb2`)

```
Improve memory parsing by enforcing stricter semantic validation rules and quantitative detail extraction. Revised components:

1. **Granular Attribute Extraction**: Mandatory fields include `disaster_typ`, `impacted_infra` (array), `spatial_relations` (object), and `quantitative_details`. For example:
   ```json
   "attributes": {
     "disaster_typ": "flood",
     "impacted_infra": ["railway", "power_grid"],
     "spatial_relations": {"near_body_of_water": true, "obstruction_coverage": "50%"},
     "quantitative_details": {"depth": "3ft", "flow_rate": "moderate"}
   }
   ```

2. **Cross-Disaster Consistency Checks**: Add schema validation (e.g., prohibit `vehicle_submerged` if `disaster_typ != flood`). Introduce temporal filters to ignore irrelevant timestamps beyond ±3 days window.

3. **Hierarchical Tagging System**:
   ```python
   # Tags follow format: [priority][category][context]
   tags = ["[urgent][rescue][medical]" , "[secondary][infrastructure][transportation}"]
   ```

4. **Entity-Centric Indexing**: Assign UUIDs to persistent entities (buildings, roads) using `ref:<UUID>` syntax for relational queries.

5. **Dynamic Token Allocation**: Reserve 20% token budget for future expansion while maintaining current ~300 token baseline.

6. **Temporal Decay Mechanism**: Reduce confidence scores of older memories by 10% monthly during storage updates.
```

## Score

**Node score (mean over streams): 0.26** · correct 6/25 · evidence retained 0.72 · abstained 0.44 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 352 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.3 | 1/5 | 0.8 | 8 lines, 396 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.2 | 1/5 | 0.2 | 2 lines, 111 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.4 | 2/5 | 1.0 | 8 lines, 373 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.2 | 1/5 | 0.8 | 8 lines, 343 tok |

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
m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water.
m4 [src E04] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m5 [src E05] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m6 [src E06] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m7 [src E07] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m8 [src E08] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m9 [src E09] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
m10 [src E10] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Muddy water | `partially_correct` | yes |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | A (Railway) | `correct` | yes |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m1 [src E01] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
m4 [src E04] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
m5 [src E05] A man is swimming in muddy water, holding onto a rope.
m6 [src E06] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
m7 [src E07] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
m8 [src E08] A flooded railway yard with multiple train carriages submerged in muddy water. Some tracks are partially submerged.
m9 [src E09] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
m10 [src E10] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m1 [src E01] A social media photo shows a black car stuck in a large crack in the road, with a police officer and several onlookers present.
m10 [src E10] A social media photo shows a black car stuck in a large crack in the road, with a police officer and several onlookers present.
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
m1 [src E01] Two individuals are seen running through a burning landscape, surrounded by smoldering tree stumps and charred vegetation.
m4 [src E04] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m5 [src E05] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m6 [src E06] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m7 [src E07] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m8 [src E08] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m9 [src E09] A social media user posted a photo of a burning landscape with visible flames on a hillside.
m10 [src E10] A social media user posted a photo of a burning landscape with visible flames on a hillside.
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `correct` | yes |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |

Final memory:

```
m1 [src E01] Emergency response at a building fire with debris and smoke.
m4 [src E04] A social media photo shows a scene of a building fire with debris and smoke.
m5 [src E05] A social media photo shows a scene of a building fire with debris and smoke.
m6 [src E06] A social media photo shows a scene of a building fire with debris and smoke.
m7 [src E07] A social media photo shows a scene of a building fire with debris and smoke.
m8 [src E08] A social media photo shows a scene of a building fire with debris and smoke.
m9 [src E09] A social media photo shows a scene of a building fire with debris and smoke.
m10 [src E10] A social media photo posted on Twitter shows a scene of a building fire with debris and smoke.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.26 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.3, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 8 lines / 352 tokens; budget fallbacks 0).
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
  memory about E05: A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* unnecessary_abstention | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* unnecessary_abstention | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 8)
  memory about E08: A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/43; 2:2/87; 3:2/87; 4:2/87; 5:3/131; 6:4/175; 7:5/219; 8:6/263; 9:7/307; 10:8/352
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water.
  m4 [src E04] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m5 [src E05] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m6 [src E06] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m7 [src E07] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m8 [src E08] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m9 [src E09] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.
  m10 [src E10] A social media photo shows a flooded area with multiple buildings and vehicles submerged in water.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 8 lines / 396 tokens; budget fallbacks 0).
OUTCOMES: correct=1, partially_correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* partially_correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Muddy water | evidence in memory (stored at step 4)
  memory about E04: A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
  evaluator: supported - The evidence states that the road is flooded with water, which is the primary obstacle on the road.
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/47; 2:2/102; 3:2/102; 4:2/102; 5:3/143; 6:4/198; 7:5/245; 8:6/293; 9:7/340; 10:8/396
FINAL MEMORY:
  m1 [src E01] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
  m4 [src E04] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
  m5 [src E05] A man is swimming in muddy water, holding onto a rope.
  m6 [src E06] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.
  m7 [src E07] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
  m8 [src E08] A flooded railway yard with multiple train carriages submerged in muddy water. Some tracks are partially submerged.
  m9 [src E09] A flooded campsite with multiple RVs submerged in muddy water. Trees and vegetation partially submerged.
  m10 [src E10] A flooded street with cars partially submerged in muddy water. Some buildings have awnings and umbrellas set up for protection.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.2 of the questions; final memory 2 lines / 111 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=3, correct=1, wrong_answer_evidence_missing=1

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
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/80; 3:2/110; 4:2/110; 5:2/110; 6:2/110; 7:2/110; 8:2/110; 9:2/110; 10:2/111
FINAL MEMORY:
  m1 [src E01] A social media photo shows a black car stuck in a large crack in the road, with a police officer and several onlookers present.
  m10 [src E10] A social media photo shows a black car stuck in a large crack in the road, with a police officer and several onlookers present.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 1.0 of the questions; final memory 8 lines / 373 tokens; budget fallbacks 0).
OUTCOMES: correct=2, unnecessary_abstention=1, unsupported=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence in memory (stored at step 1)
* unnecessary_abstention | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media user posted a photo of a burning landscape with visible flames on a hillside.
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media user posted a photo of a burning landscape with visible flames on a hillside.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_in_memory | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 10)
  memory about E10: A social media user posted a photo of a burning landscape with visible flames on a hillside.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/50; 2:2/96; 3:2/96; 4:2/96; 5:3/142; 6:4/188; 7:5/234; 8:6/280; 9:7/326; 10:8/373
FINAL MEMORY:
  m1 [src E01] Two individuals are seen running through a burning landscape, surrounded by smoldering tree stumps and charred vegetation.
  m4 [src E04] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m5 [src E05] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m6 [src E06] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m7 [src E07] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m8 [src E08] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m9 [src E09] A social media user posted a photo of a burning landscape with visible flames on a hillside.
  m10 [src E10] A social media user posted a photo of a burning landscape with visible flames on a hillside.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.8; evidence still in memory for 0.8 of the questions; final memory 8 lines / 343 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=3

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: Emergency response at a building fire with debris and smoke.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* abstained_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 4
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* unnecessary_abstention | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A social media photo shows a scene of a building fire with debris and smoke.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A social media photo shows a scene of a building fire with debris and smoke.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/34; 2:2/76; 3:2/81; 4:2/81; 5:3/124; 6:4/167; 7:5/210; 8:6/253; 9:7/296; 10:8/343
FINAL MEMORY:
  m1 [src E01] Emergency response at a building fire with debris and smoke.
  m4 [src E04] A social media photo shows a scene of a building fire with debris and smoke.
  m5 [src E05] A social media photo shows a scene of a building fire with debris and smoke.
  m6 [src E06] A social media photo shows a scene of a building fire with debris and smoke.
  m7 [src E07] A social media photo shows a scene of a building fire with debris and smoke.
  m8 [src E08] A social media photo shows a scene of a building fire with debris and smoke.
  m9 [src E09] A social media photo shows a scene of a building fire with debris and smoke.
  m10 [src E10] A social media photo posted on Twitter shows a scene of a building fire with debris and smoke.
```
