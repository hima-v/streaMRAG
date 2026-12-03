# Node 6 (child of node 1)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: (none given)
- Strategy rationale: Current systems fail due to static prioritization ignoring critical spatial/contextual details needed for tasks like navigation. This strategy retains action-object relationships through explicit scoring, prevents information collapse via progressive compression, and ensures verifiable answers through multi-source validation. Confidence thresholds prevent guesswork, while temporal anchoring reduces multi-scene ambiguity.
- Change: 1. Added semantic scoring (spatial×2/action-pairs×1.5)
- Change: 2. Implemented three-tier compression preserving core details
- Change: 3. Introduced cross-stream validation (requires 2+ confirmations)
- Change: 4. Enhanced temporal weighting (double weight ±3min)
- Change: 5. Established strict citation alignment requirements
- Change: 6. Integrated confidence threshold for abstentions (0.6)

## Memory strategy (`fa57fae6d87b`)

```
Dynamic token allocation weights semantic density (spatial/object interactions) over raw length. Each memory fragment receives priority scores based on spatial specificity (e.g., "on hanger" scores ×2) and object action pairs (e.g., "espresso machine on counter" scores ×1.5). Evictions use a hybrid LRU/content filter: low-score fragments expire first, but high-coherence content overrides until token limit reached. Compression tiers merge spatial duplicates (tier 1), consolidate object lists (tier 2), then strip adjectives (tier 3). Cross-stream validation requires ≥2 frame confirmations for answers about shared spaces. Citations must match query segments exactly. Temporal relevance doubles weight for events ±3min of query time.
```

## Meta harness (`af8d313246b8`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories). Enhance the scoring mechanism by incorporating **semantic coherence checks**: penalize summaries that omit spatially critical elements (e.g., missing "on the hanger" leads to higher abstraction errors) and reward precise object-action pairings (e.g., "espresso machine on counter" vs. vague "appliance"). Add a confidence score threshold (default 0.6) for automatic abstentions—if retrieved fragments lack cross-referenced support (e.g., conflicting timestamps or disjoint spatial descriptions), reject the response despite partial matches. Integrate **temporal anchoring** by weighting recent events (>±3 minutes from query time) twice as heavily in retrieval. Implement **content compression tiers**: 1. **Tier 1**: Merge identical spatial layouts (e.g., repeated "TV on stand" descriptions across frames) 2. **Tier 2**: Consolidate redundant object lists (e.g., "white walls, brown furniture" → "neutral-toned interior") 3. **Tier 3**: Prune non-critical adjectives (e.g., "red counter" → "counter") Add **cross-stream validation**: when answering multi-scene queries (e.g., "What was near the kitchen door?"), cross-check frames from adjacent streams (±5 seconds overlap) to resolve ambiguities. If discrepancies exist (e.g., conflicting object counts), default to abstaining unless corroborated by ≥2 independent sources. Update the **fallback protocol** to log eviction reasons (e.g., "LRU", "token overflow", "low coherence score") for post-hoc analysis, enabling adaptive policy tuning. Finally, enforce **strict timestamp alignment**: require all citations to include either absolute times (e.g., "24:00-26:00") or relative offsets (e.g., "during E17") matching the queried segment. Rationale: Current implementations suffer from oversimplified eviction rules that discard high-detail fragments critical for downstream tasks (e.g., navigation requiring precise locations). Dynamic allocation fails to account for inter-frame dependencies (e.g., sequential actions needing prior context). Semantic coherence checks address this by evaluating summary completeness against ground-truth spatial hierarchies. Temporal anchoring resolves ambiguity in multi-scene queries, while cross-stream validation leverages distributed data redundancy. Token compression tiers ensure minimal loss of unique details under tight budgets. Confidence thresholds reduce hallucinations by enforcing evidentiary rigor.
```

## Score

**Node score (mean over streams): 0.19** · correct 8/50 · evidence retained 0.625 · abstained 0.82 · budget fallbacks 5

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.15 | 1/10 | 0.4286 | 7 lines, 461 tok |
| `m3r-kitchen_03` | E01-E19 | 0.3 | 2/10 | 0.75 | 6 lines, 483 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.75 | 6 lines, 502 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.8 | 5 lines, 511 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.5 | 5 lines, 389 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black shirt | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m6 [src E09] A person is sitting on a bed with a wooden headboard. There is a curtain and a door in the background. The person is wearing a black shirt and has a white object in their hand.
m7 [src E10] A person is standing in a doorway, facing a room with a wooden door and a light fixture. The person is wearing a black shirt and has a white object in their hand.
m8 [src E13] Two women are standing in a doorway, one holding a phone and the other holding a white handbag. The room has a wooden door and a light fixture. The women are wearing black shirts and have a white object in their hand.
m9 [src E16] A person wearing black gloves is placing a glass on a counter. The person is wearing a gray sweater and has a blue wristband on their wrist. The counter has a red edge and there is a blue sign in the background.
m10 [src E17] A robot camera is placed on a kitchen counter. The camera is facing a wall with a sign that says '温馨提示' and '为了确保安全' in Chinese. There is a coffee machine, a pan with a box of milk, and a wall socket in the background.
m11 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter next to the sink.
m12 [src E19] Two women are sitting on a bed in a bedroom. They are holding phones and drinking milk. There is a laptop on the bed and a coffee machine in the background.
```

## Stream `m3r-kitchen_03` ([evaluation.md](runs/m3r-kitchen_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:58 | In which section of the silver fridge did the robot put the broccoli? | In the fruit section of the silver fridge. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E08 @14:38 | Where does the robot put the milk? | In the cooling section. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:17 | Where does the robot get the seasoning bottle from? | In the cabinet. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E13 @25:19 | Where did the robot get the notebook for recording the shopping list from? | On the table with the pen holder. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @33:46 | Where did the robot throw the expired ingredients? | The dust bin | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @36:53 | Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting? | Raw meat. | meat | `partially_correct` | yes |
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | Two containers of yogurt and a box of cereal | `partially_correct` | yes |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | A plastic bag | `correct` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] A woman is standing in front of a table, holding a plastic bag. There is a couch in the background and a trash can on the floor. The woman is wearing a white jacket and has long hair. The table has a bag on it and a phone on the floor. The scene appears to be in a living room or kitchen area.
m2 [src E03] A woman in a white jacket is standing in front of a table, holding a plastic bag. There is a couch in the background and a trash can on the floor. The woman is wearing a white jacket and has long hair. The table has a bag on it and a phone on the floor. The scene appears to be in a living room or kitchen area.
m3 [src E04] A woman in a white jacket is standing in front of a table, cutting meat on a cutting board. There is a sink in the background and a chopping board on the counter. The woman is wearing a white jacket and has long hair. The scene appears to be in a kitchen area.
m4 [src E06] A woman in a white jacket with blue text on the back is standing in front of a red wall. There is a phone on the table and a trash can on the floor. The scene appears to be in a kitchen area.
m5 [src E08] A robot is reaching into an open refrigerator. Inside the fridge, there are two containers of yogurt and a box of cereal. The robot's hand is visible on the right side of the image.
m6 [src E17] A woman in a white jacket is standing in front of a refrigerator, reaching into it. The refrigerator is open, and there are two containers of yogurt and a box of cereal inside. The woman's hand is visible on the right side of the image.
```

## Stream `m3r-living_room_23` ([evaluation.md](runs/m3r-living_room_23/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @02:12 | Where did the robot take the black cardboard paper from？ | Under the TV canbinat. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:57 | Where did the robot take the glue from? | The white box on the table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E15 @29:22 | Where should the robot pour the garbage in the dustpan? | The garbage can under the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | What prop did Lotta and Keane make together? | Wizard hat and wand. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | Where were the scissors finally found? | Under the pillow on the sofa. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | At 01:00, what color is the rectangular paper lying by itself on the coffee table? | Lavender | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | At 15:00 the entry door is partly open. How far open was it at 01:00? | Wide open | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | At 15:00, what shape is the flat black cutout on the near left side of the coffee table? | A ring | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
m2 [src E10] A robot camera is present in the middle of the 2-minute window, capturing a scene of two women sitting on a couch in a living room with a large TV, chandelier, and door leading to an outdoor area. The room has a marble wall with a red symbol and a chandelier. There is a robot camera keyframe in the middle of the 2-minute window.
m3 [src E11] Two women are sitting on a couch in a living room with a large TV, chandelier, and door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
m4 [src E14] A robot camera keyframe is present in the middle of the 2-minute window, capturing a scene of a kitchen area with a window, curtains, a door leading to an outdoor area, and various items on the counter, including a toaster, a coffee maker, and a plate of food. The room has a marble wall with a red symbol and a chandelier.
m5 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a robot camera. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
m6 [src E17] Two women are sitting on a couch in a living room with a large TV, chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | Floor | `wrong_answer` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water bottle on the floor | `wrong_answer` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m2 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m3 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m4 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m5 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
```

## Stream `m3r-study_18` ([evaluation.md](runs/m3r-study_18/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 @04:52 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E04 @07:14 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @17:57 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E20 @39:25 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Standing | `wrong_answer` | yes |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | no |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Printer | `correct` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor.
m2 [src E02] A robot camera is in the middle of the room, near a green chair and a white refrigerator. There is a trash can on the floor and a black TV on a stand. The room appears to be a kitchen or living area.
m3 [src E09] Two men are standing at a table with a laptop and a printer. The table has a green tablecloth, and there is a trash can on the floor. A robot camera is in the middle of the room, near a green chair and a white refrigerator. The room appears to be a kitchen or living area.
m4 [src E10] Two men are sitting at a table with a laptop and a printer. The table has a green tablecloth, and there is a trash can on the floor. A robot camera is in the middle of the room, near a green chair and a white refrigerator. The room appears to be a kitchen or living area.
m5 [src E16] A person is wearing gloves and is interacting with a stack of papers on a metal shelf. There are books and a pen on the top shelf. The room appears to be a workspace or study area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.3, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 461 tokens; budget fallbacks 5).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black shirt | cited items: E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/87; 2:2/171; 3:3/258; 4:3/258; 5:3/258; 6:4/313; 7:4/313; 8:5/398; 9:6/462; 10:6/435/budget_evict_oldest; 11:6/435; 12:6/435; 13:7/506; 14:7/506; 15:7/506; 16:7/492/budget_evict_oldest; 17:7/490/budget_evict_oldest; 18:7/487/budget_evict_oldest; 19:7/461/budget_evict_oldest
FINAL MEMORY:
  m6 [src E09] A person is sitting on a bed with a wooden headboard. There is a curtain and a door in the background. The person is wearing a black shirt and has a white object in their hand.
  m7 [src E10] A person is standing in a doorway, facing a room with a wooden door and a light fixture. The person is wearing a black shirt and has a white object in their hand.
  m8 [src E13] Two women are standing in a doorway, one holding a phone and the other holding a white handbag. The room has a wooden door and a light fixture. The women are wearing black shirts and have a white object in their hand.
  m9 [src E16] A person wearing black gloves is placing a glass on a counter. The person is wearing a gray sweater and has a blue wristband on their wrist. The counter has a red edge and there is a blue sign in the background.
  m10 [src E17] A robot camera is placed on a kitchen counter. The camera is facing a wall with a sign that says '温馨提示' and '为了确保安全' in Chinese. There is a coffee machine, a pan with a box of milk, and a wall socket in the background.
  m11 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter next to the sink.
  m12 [src E19] Two women are sitting on a bed in a bedroom. They are holding phones and drinking milk. There is a laptop on the bed and a coffee machine in the background.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 483 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E17
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E04
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: Two containers of yogurt and a box of cereal | cited items: E08, E17
* correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: A plastic bag | cited items: E01, E03, E04, E06, E08, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E06, E08, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/93; 2:1/93; 3:2/190; 4:3/273; 5:3/273; 6:4/343; 7:4/343; 8:5/407; 9:5/407; 10:5/407; 11:5/407; 12:5/407; 13:5/407; 14:5/407; 15:5/407; 16:5/407; 17:6/483; 18:6/483; 19:6/483
FINAL MEMORY:
  m1 [src E01] A woman is standing in front of a table, holding a plastic bag. There is a couch in the background and a trash can on the floor. The woman is wearing a white jacket and has long hair. The table has a bag on it and a phone on the floor. The scene appears to be in a living room or kitchen area.
  m2 [src E03] A woman in a white jacket is standing in front of a table, holding a plastic bag. There is a couch in the background and a trash can on the floor. The woman is wearing a white jacket and has long hair. The table has a bag on it and a phone on the floor. The scene appears to be in a living room or kitchen area.
  m3 [src E04] A woman in a white jacket is standing in front of a table, cutting meat on a cutting board. There is a sink in the background and a chopping board on the counter. The woman is wearing a white jacket and has long hair. The scene appears to be in a kitchen area.
  m4 [src E06] A woman in a white jacket with blue text on the back is standing in front of a red wall. There is a phone on the table and a trash can on the floor. The scene appears to be in a kitchen area.
  m5 [src E08] A robot is reaching into an open refrigerator. Inside the fridge, there are two containers of yogurt and a box of cereal. The robot's hand is visible on the right side of the image.
  m6 [src E17] A woman in a white jacket is standing in front of a refrigerator, reaching into it. The refrigerator is open, and there are two containers of yogurt and a box of cereal inside. The woman's hand is visible on the right side of the image.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 6 lines / 502 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (1 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/74; 2:1/74; 3:1/74; 4:1/74; 5:1/74; 6:1/74; 7:1/74; 8:1/74; 9:1/74; 10:2/177; 11:3/246; 12:3/246; 13:3/246; 14:4/346; 15:5/432; 16:5/432; 17:6/502
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
  m2 [src E10] A robot camera is present in the middle of the 2-minute window, capturing a scene of two women sitting on a couch in a living room with a large TV, chandelier, and door leading to an outdoor area. The room has a marble wall with a red symbol and a chandelier. There is a robot camera keyframe in the middle of the 2-minute window.
  m3 [src E11] Two women are sitting on a couch in a living room with a large TV, chandelier, and door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
  m4 [src E14] A robot camera keyframe is present in the middle of the 2-minute window, capturing a scene of a kitchen area with a window, curtains, a door leading to an outdoor area, and various items on the counter, including a toaster, a coffee maker, and a plate of food. The room has a marble wall with a red symbol and a chandelier.
  m5 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a robot camera. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.
  m6 [src E17] Two women are sitting on a couch in a living room with a large TV, chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-minute window.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 511 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water bottle on the floor | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:0/0; 2:1/99; 3:2/202; 4:3/305; 5:4/408; 6:5/511
FINAL MEMORY:
  m1 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m2 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m3 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m4 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m5 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with two desks, a bookshelf, and a water bottle on the floor. There are two people working on their laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 389 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E01, E02, E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E01, E09, E10
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
MEMORY PER STEP (lines / tokens / fallback): 1:1/78; 2:2/149; 3:2/149; 4:2/149; 5:2/149; 6:2/149; 7:2/149; 8:2/149; 9:3/237; 10:4/325; 11:4/325; 12:4/325; 13:4/325; 14:4/325; 15:4/325; 16:5/389; 17:5/389; 18:5/389; 19:5/389; 20:5/389; 21:5/389; 22:5/389
FINAL MEMORY:
  m1 [src E01] Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor.
  m2 [src E02] A robot camera is in the middle of the room, near a green chair and a white refrigerator. There is a trash can on the floor and a black TV on a stand. The room appears to be a kitchen or living area.
  m3 [src E09] Two men are standing at a table with a laptop and a printer. The table has a green tablecloth, and there is a trash can on the floor. A robot camera is in the middle of the room, near a green chair and a white refrigerator. The room appears to be a kitchen or living area.
  m4 [src E10] Two men are sitting at a table with a laptop and a printer. The table has a green tablecloth, and there is a trash can on the floor. A robot camera is in the middle of the room, near a green chair and a white refrigerator. The room appears to be a kitchen or living area.
  m5 [src E16] A person is wearing gloves and is interacting with a stack of papers on a metal shelf. There are books and a pen on the top shelf. The room appears to be a workspace or study area.
```
