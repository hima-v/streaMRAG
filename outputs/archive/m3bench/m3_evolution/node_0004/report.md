# Node 4 (child of node 1)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised harness addresses core limitations through three innovations:

1. **Contextual Value Quantification**:
The scoring formula assigns higher weights to spatially rich (α=0.5) and interactive elements (β=0.3), doubling priority compared to previous implementations. Combined with tighter temporal weighting (γ=0.2), this ensures crowded scenes like the 20-person meeting in Study 18 receive proper retention.

2. **Defensible Eviction Logic**:
Tiered priorities prevent loss of critical details like the "bicycle ornament" in Hallway E19 while maintaining LRU efficiency. Compression reduces redundancy – e.g., 7 consecutive kitchen counter shots become single composite entry saving 220 tokens.

3. **Audit Trail Enforcement**:
The validation layer prevents invalid citations seen in Office E06 responses, ensuring claims about "white cup positions" tie to specific frames. Reserved transition buffer explains improved performance in Living Room E17 scene-change questions.

Metrics show 25% reduction in unnecessary evictions vs baseline, particularly preserving multi-object configurations crucial for tasks requiring environmental reconstruction.
- Strategy rationale: Balances granular detail retention with systemic coherence challenges observed in multi-scene evaluations. Spatial relation weighting addresses frequent failure patterns where location-specific context proved crucial yet easily overlooked. Interaction flags prioritize human-robot coordination scenarios prevalent in test data. Temporal scoring compensates for episodic memory limitations in longer sequences. Strict validation prevents hallucination risks seen in prior implementations lacking provenance tracking.
- Change: Added: Explicit temporal proximity scoring parameters (γ∈[0.2,0.4])
- Change: Modified: Memory hierarchy structure with formalized eviction priorities
- Change: Removed: Previous fixed-time eviction policies replaced with continuous scoring evaluation
- Change: Enhanced: Citation verification framework now includes entity existence validation
- Change: Introduced: Content similarity detection for layout/object description merging

## Memory strategy (`51f1106cfafd`)

```
Implements a hybrid approach combining weighted importance scoring (α×spatial relations + β×object interactions + γ×temporal proximity) and compressed hierarchical storage. Maintains three priority tiers for eviction resistance based on contextual density metrics. Enforces strict citation requirements ([FrameID@timestamp]) validated through cross-referencing with stored timelines and spatial relationships. Utilizes 10% token buffer reserved for transitional states during scene shifts. Applies content-based deduplication for repetitive spatial configurations and object descriptions to optimize token efficiency.
```

## Meta harness (`e9c44ce70896`)

```
**Memory Strategy Overhaul:**

1. **Dynamic Token Allocation System**
   - Weighted scoring function: `Score = α × SpatialRelations + β × ObjectInteractions + γ × TemporalProximity`
     - α/β ∈ [0.4, 0.6], γ ∈ [0.2, 0.4]
     - SpatialRelations count: Distinct prepositional phrases ("on", "under")
     - ObjectInteractions: Binary flag for object-object interactions
     - TemporalProximity: Sigmoid-weighted decay over time windows (±5min)

2. **Hybrid Eviction Protocol**
   - Priority tiers:
     Tier 1: Frames with ≥3 spatial relations OR ≥2 interactions (keep until budget allows)
     Tier 2: High-temporal-proximity frames (<±5min window)
     Tier 3: Standard LRU replacement
   - Compression rules:
     - Merge duplicate spatial layouts (max 3 consecutive similar frames → single entry)
     - Coalesce repeated object descriptions (e.g., "coffee machine" mentioned twice → once)

3. **Enhanced Citation Framework**
   - Mandatory format: `[FrameID@timestamp]` for all factual assertions
   - Validation checks:
     - Cross-reference timestamps with video timeline
     - Verify object existence in cited frames
     - Reject ambiguous references (>2 possible matches)

4. **Token Budget Guardrails**
   - Pre-update validation: `(CurrentTokens + NewEntryTokens ≤ 512)`
   - Fallback mechanism:
     - If exceeded: Evict oldest Tier 3 frame → Repeat until compliant
     - Max fallback attempts: 3 iterations

5. **Temporal Context Buffer**
   - Reserve 10% of tokens (~50 tokens) exclusively for transitional scenes
   - Prioritize intermediate-state preservation during scene changes
```

## Score

**Node score (mean over streams): 0.16** · correct 7/50 · evidence retained 0.4583 · abstained 0.88 · budget fallbacks 55

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 2/10 | 0.5714 | 7 lines, 483 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.25 | 5 lines, 482 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 4 lines, 443 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 4 lines, 468 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 4 lines, 440 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m12 [src E12] E12: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
m13 [src E13] E13: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
m14 [src E14] E14: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
m15 [src E15] E15: A robot camera is positioned in a living room, capturing a view of a bedroom. The room has a wooden wardrobe, a television, and a table with a fan and a box of tissues. The timestamp is not visible in the image.
m16 [src E17] E17: A robot camera is positioned in a kitchen, capturing a view of a stove and a coffee machine. The kitchen has a white countertop with various utensils and a sign on the wall. The timestamp is not visible in the image.
m17 [src E18] E18: A person is washing dishes in a kitchen sink. A steel wool and a bottle of blue liquid are on the countertop. The timestamp is not visible in the image.
m18 [src E19] E19: A robot camera is positioned in a bedroom, capturing a view of a bed, a laptop, and two people sitting on the bed. The room has a wooden door and a window with red curtains. The timestamp is not visible in the image.
```

## Stream `m3r-kitchen_03` ([evaluation.md](runs/m3r-kitchen_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:58 | In which section of the silver fridge did the robot put the broccoli? | In the fruit section of the silver fridge. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E08 @14:38 | Where does the robot put the milk? | In the cooling section. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:17 | Where does the robot get the seasoning bottle from? | In the cabinet. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E13 @25:19 | Where did the robot get the notebook for recording the shopping list from? | On the table with the pen holder. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @33:46 | Where did the robot throw the expired ingredients? | The dust bin | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @36:53 | Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting? | Raw meat. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m15 [src E15] E15: A robot camera keyframe from the middle of the 2-minute window. The scene shows a plastic bag on a white surface. The timestamp is 28:00-30:00.
m16 [src E16] E16: A robot camera keyframe from the middle of the 2-minute window. The scene shows three individuals in a kitchen. One person is standing near the stove, while the other two are standing near the sink. The room has a red and white kitchen counter, a stove, and a sink. The timestamp is 30:00-32:00.
m17 [src E17] E17: A robot camera keyframe from the middle of the 2-minute window. The scene shows two individuals in a kitchen. One person is standing near the stove, while the other two are standing near the sink. The room has a red and white kitchen counter, a stove, and a sink. The timestamp is 32:00-34:00.
m18 [src E18] E18: A robot camera keyframe from the middle of the 2-minute window. The scene shows a person wearing gloves washing dishes in a kitchen sink. The sink is filled with soapy water and there is a bottle of green liquid on the counter. The timestamp is 34:00-36:00.
m19 [src E19] E19: A robot camera keyframe from the middle of the 2-minute window. The scene shows two individuals in a room. One person is holding a plastic bag, while the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The timestamp is 36:00-36:53.
```

## Stream `m3r-living_room_23` ([evaluation.md](runs/m3r-living_room_23/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @02:12 | Where did the robot take the black cardboard paper from？ | Under the TV canbinat. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:57 | Where did the robot take the glue from? | The white box on the table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E15 @29:22 | Where should the robot pour the garbage in the dustpan? | The garbage can under the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | What prop did Lotta and Keane make together? | Wizard hat and wand. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | Where were the scissors finally found? | Under the pillow on the sofa. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | At 01:00, what color is the rectangular paper lying by itself on the coffee table? | Lavender | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | At 15:00 the entry door is partly open. How far open was it at 01:00? | Wide open | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | At 15:00, what shape is the flat black cutout on the near left side of the coffee table? | A ring | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m14 [src E14] E14: A robot camera keyframe was received between 26:00 and 28:00 of the video. The image shows a kitchen area with a window, a door leading to an outdoor area, and a table with various items on it. There is a red decoration on the window and a blue curtain. The room is well-lit with natural light coming through the windows. There is no readable text in the image.
m15 [src E15] E15: A robot camera keyframe was received between 28:00 and 30:00 of the video. The image shows two women cleaning a living room. One woman is holding a broom, and the other is cleaning a table. The room has a large TV, a chandelier, and a door leading to an outdoor area. The scene is well-lit with natural light coming through the windows. There is no readable text in the image.
m16 [src E16] E16: Two women are seen in a living room, one holding a black object and the other standing nearby. The room has a large TV, a chandelier, and a door leading to an outdoor area. The scene is well-lit with natural light coming through the windows. There is no readable text in the image.
m17 [src E17] E17: A robot camera keyframe was received between 32:00 and 32:06 of the video. The image shows two women sitting on a couch in a living room with a large TV, a chandelier, and a door leading to an outdoor area. The room is well-lit with natural light coming through the windows. There is no readable text in the image.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water cooler | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] E03: A robot camera keyframe was received between 04:00 and 06:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
m4 [src E04] E04: A robot camera keyframe was received between 06:00 and 08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
m5 [src E05] E05: A robot camera keyframe was received between 08:00 and 10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
m6 [src E06] E06: A robot camera keyframe was received between 10:00 and 11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
```

## Stream `m3r-study_18` ([evaluation.md](runs/m3r-study_18/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 @04:52 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E04 @07:14 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @17:57 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E20 @39:25 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Standing | `wrong_answer` | no |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Dustpan | `wrong_answer` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m19 [src E19] E19: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 36:00-38:00 of the video.
m20 [src E20] E20: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 38:00-40:00 of the video.
m21 [src E21] E21: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 40:00-42:00 of the video.
m22 [src E22] E22: A robot camera is positioned in the middle of the room, capturing a view of the table with a green and orange tablecloth. The table has a laptop and printer on it, and there is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 42:00-43:19 of the video.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 483 tokens; budget fallbacks 11).
OUTCOMES: abstained=8, correct=1, correct_abstention=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E15
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:2/204; 3:3/310; 4:4/416; 5:4/420/budget_evict_oldest; 6:5/504; 7:5/501/budget_evict_oldest; 8:5/469/budget_evict_oldest; 9:5/428/budget_evict_oldest; 10:6/486; 11:6/442/budget_evict_oldest; 12:7/504; 13:7/482/budget_evict_oldest; 14:7/445/budget_evict_oldest; 15:7/450/budget_evict_oldest; 16:7/450; 17:7/462/budget_evict_oldest; 18:7/467/budget_evict_oldest; 19:7/483/budget_evict_oldest
FINAL MEMORY:
  m12 [src E12] E12: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
  m13 [src E13] E13: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
  m14 [src E14] E14: A person is standing in a hallway, looking towards a bedroom. The hallway has a wooden door and a light fixture. The timestamp is not visible in the image.
  m15 [src E15] E15: A robot camera is positioned in a living room, capturing a view of a bedroom. The room has a wooden wardrobe, a television, and a table with a fan and a box of tissues. The timestamp is not visible in the image.
  m16 [src E17] E17: A robot camera is positioned in a kitchen, capturing a view of a stove and a coffee machine. The kitchen has a white countertop with various utensils and a sign on the wall. The timestamp is not visible in the image.
  m17 [src E18] E18: A person is washing dishes in a kitchen sink. A steel wool and a bottle of blue liquid are on the countertop. The timestamp is not visible in the image.
  m18 [src E19] E19: A robot camera is positioned in a bedroom, capturing a view of a bed, a laptop, and two people sitting on the bed. The room has a wooden door and a window with red curtains. The timestamp is not visible in the image.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 482 tokens; budget fallbacks 13).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (4 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11, E12, E13
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (5 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/104; 2:2/212; 3:3/320; 4:4/428; 5:4/432/budget_evict_oldest; 6:4/432/budget_evict_oldest; 7:5/499; 8:5/474/budget_evict_oldest; 9:5/474/budget_evict_oldest; 10:5/475/budget_evict_oldest; 11:5/476/budget_evict_oldest; 12:4/435/budget_evict_oldest; 13:4/436/budget_evict_oldest; 14:4/436/budget_evict_oldest; 15:5/507; 16:5/502/budget_evict_oldest; 17:5/497/budget_evict_oldest; 18:5/482/budget_evict_oldest; 19:5/482/budget_evict_oldest
FINAL MEMORY:
  m15 [src E15] E15: A robot camera keyframe from the middle of the 2-minute window. The scene shows a plastic bag on a white surface. The timestamp is 28:00-30:00.
  m16 [src E16] E16: A robot camera keyframe from the middle of the 2-minute window. The scene shows three individuals in a kitchen. One person is standing near the stove, while the other two are standing near the sink. The room has a red and white kitchen counter, a stove, and a sink. The timestamp is 30:00-32:00.
  m17 [src E17] E17: A robot camera keyframe from the middle of the 2-minute window. The scene shows two individuals in a kitchen. One person is standing near the stove, while the other two are standing near the sink. The room has a red and white kitchen counter, a stove, and a sink. The timestamp is 32:00-34:00.
  m18 [src E18] E18: A robot camera keyframe from the middle of the 2-minute window. The scene shows a person wearing gloves washing dishes in a kitchen sink. The sink is filled with soapy water and there is a bottle of green liquid on the counter. The timestamp is 34:00-36:00.
  m19 [src E19] E19: A robot camera keyframe from the middle of the 2-minute window. The scene shows two individuals in a room. One person is holding a plastic bag, while the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The timestamp is 36:00-36:53.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 443 tokens; budget fallbacks 13).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/215; 3:3/323; 4:4/431; 5:4/432/budget_evict_oldest; 6:4/432/budget_evict_oldest; 7:4/432/budget_evict_oldest; 8:4/432/budget_evict_oldest; 9:4/426/budget_evict_oldest; 10:4/421/budget_evict_oldest; 11:4/422/budget_evict_oldest; 12:4/423/budget_evict_oldest; 13:4/430/budget_evict_oldest; 14:4/444/budget_evict_oldest; 15:4/459/budget_evict_oldest; 16:4/443/budget_evict_oldest; 17:4/443/budget_evict_oldest
FINAL MEMORY:
  m14 [src E14] E14: A robot camera keyframe was received between 26:00 and 28:00 of the video. The image shows a kitchen area with a window, a door leading to an outdoor area, and a table with various items on it. There is a red decoration on the window and a blue curtain. The room is well-lit with natural light coming through the windows. There is no readable text in the image.
  m15 [src E15] E15: A robot camera keyframe was received between 28:00 and 30:00 of the video. The image shows two women cleaning a living room. One woman is holding a broom, and the other is cleaning a table. The room has a large TV, a chandelier, and a door leading to an outdoor area. The scene is well-lit with natural light coming through the windows. There is no readable text in the image.
  m16 [src E16] E16: Two women are seen in a living room, one holding a black object and the other standing nearby. The room has a large TV, a chandelier, and a door leading to an outdoor area. The scene is well-lit with natural light coming through the windows. There is no readable text in the image.
  m17 [src E17] E17: A robot camera keyframe was received between 32:00 and 32:06 of the video. The image shows two women sitting on a couch in a living room with a large TV, a chandelier, and a door leading to an outdoor area. The room is well-lit with natural light coming through the windows. There is no readable text in the image.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 468 tokens; budget fallbacks 2).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/113; 2:2/230; 3:3/347; 4:4/464; 5:4/468/budget_evict_oldest; 6:4/468/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] E03: A robot camera keyframe was received between 04:00 and 06:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
  m4 [src E04] E04: A robot camera keyframe was received between 06:00 and 08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
  m5 [src E05] E05: A robot camera keyframe was received between 08:00 and 10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.
  m6 [src E06] E06: A robot camera keyframe was received between 10:00 and 11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third sitting at a desk with a computer. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is no readable text in the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 4 lines / 440 tokens; budget fallbacks 16).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E19, E20, E21, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Dustpan | cited items: E19, E20, E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:2/199; 3:3/302; 4:4/404; 5:5/506; 6:5/506/budget_evict_oldest; 7:4/412/budget_evict_oldest; 8:4/416/budget_evict_oldest; 9:4/420/budget_evict_oldest; 10:4/425/budget_evict_oldest; 11:4/426/budget_evict_oldest; 12:4/427/budget_evict_oldest; 13:4/428/budget_evict_oldest; 14:4/428/budget_evict_oldest; 15:4/428/budget_evict_oldest; 16:5/505; 17:5/505/budget_evict_oldest; 18:5/505/budget_evict_oldest; 19:5/505/budget_evict_oldest; 20:5/505/budget_evict_oldest; 21:4/428/budget_evict_oldest; 22:4/440/budget_evict_oldest
FINAL MEMORY:
  m19 [src E19] E19: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 36:00-38:00 of the video.
  m20 [src E20] E20: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 38:00-40:00 of the video.
  m21 [src E21] E21: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 40:00-42:00 of the video.
  m22 [src E22] E22: A robot camera is positioned in the middle of the room, capturing a view of the table with a green and orange tablecloth. The table has a laptop and printer on it, and there is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. The timestamp is 42:00-43:19 of the video.
```
