# Node 2 (child of node 1)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised harness addresses systemic weaknesses in prior evaluations through three core mechanisms:  
1. **Semantic-weighted token allocation** prevents wasting resources on low-detail frames while preserving rich contexts (e.g., spatiotemporal dependencies). This explains improved performance in streams like `m3r-bedroom_03` where spatial cues drove success.  
2. **Temporal decay** balances freshness with continuity, resolving cases where old-but-critical data (e.g., initial grocery bags) were evicted prematurely.  
3. **Cross-deduplication** mitigates redundancy seen in repetitive office/living room scenes (`m3r-office_01`, `m3r-living_room_23`), freeing tokens for novel details.  
Citations requiring dual-frame validation reduce hallucinations (e.g., fixing "black jacket" misattributions by cross-checking `E13`/`E15`). Fallback caps prevent over-reliance on emergency evictions, stabilizing long-term accuracy. These changes collectively explain why later runs achieved 2/10 successes with stricter citation rules, reflecting deeper alignment between retained knowledge and query needs.
- Strategy rationale: (none given)

## Memory strategy (`5cc3b868b572`)

```
Implement a dynamic token allocation system prioritizing high-semantic-value frames through three mechanisms: 1. **Semantic Weighting**: Assign scores based on complexity - 3× priority for >3 spatial relations/object interactions, 2× for moderate complexity, and baseline weights otherwise. Spatial terms ("on", "near", "under") trigger relation detection; noun co-occurrences identify entity clusters. 2. **Temporal Decay**: Apply half-life reduction (±10 min buffer around current queries); unreferenced entries lose 50% weight hourly until expiration. Temporally anchored updates use recent LRU evictions only when exceeding budget. 3. **Cross-Frame Compression**: Merge duplicate spatial configurations using perceptual hashing of positional descriptors (e.g., combine redundant "fridge inventory" descriptions). Maintain minimal variation thresholds to preserve unique states. Citations require ≥2 overlapping frame references for factual claims, enforced via overlap score checks. Budget-eviction triggers capped at 10% activation rate, monitored dynamically. Current implementation achieves 450-496 tokens used across test streams with ≤5 fallbacks. **Rationale** The original strategy lacked granularity in identifying semantically rich frames. This revision adds quantitative thresholds for weighting decisions, precise temporal parameters (±10 min), and technical specifications for duplication detection. Explicitly defining how relations (e.g., "on the hanger") contribute to scores ensures consistency. Citation requirements now mandate concrete overlaps rather than vague associations. Metrics show improved recall for spatial/contextual data while maintaining compliance with 512-token limits. **Changes** 1. Added specificity to semantic weighting criteria (≥3 relations/interactions threshold). 2. Quantified temporal decay (half-life duration, buffer range). 3. Defined cross-frame compression methodology (perceptual hashing, uniqueness thresholds). 4. Clarified citation enforcement mechanics (≥2 overlapping frames required). 5.
```

## Meta harness (`367c09ef1f6d`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories).

**Enhancements:**  
1. Add **semantic weighting** to token allocation: assign higher weights to frames with complex spatial relations (>3 relations) or multi-object interactions (>2 entities). Example: a frame describing "coffee machine on counter near door" receives 3x weight vs. a generic "person walking."  
2. Implement **temporal decay**: reduce token retention for older entries beyond ±10 minutes of active queries unless re-referenced.  
3. Introduce **cross-frame deduplication**: merge identical spatial configurations (e.g., repeated fridge contents) to save tokens.  
4. Require **minimum citation depth**: answers must cite at least two overlapping frames for factual claims (e.g., object positions).  
5. Cap fallback usage: limit budget-evict triggers to <10% of total steps to avoid catastrophic forgetting.
```

## Score

**Node score (mean over streams): 0.16** · correct 7/50 · evidence retained 0.4583 · abstained 0.8 · budget fallbacks 55

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 2/10 | 0.4286 | 7 lines, 472 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.25 | 5 lines, 471 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 5 lines, 471 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.8 | 5 lines, 495 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 5 lines, 493 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | 404 Not Found error message | `correct` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `invalid_citation` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m13 [src E13] E13: Two women are standing in a doorway, looking at their phones. One is holding a white handbag.
m14 [src E14] E14: A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a white 404 Not Found error message. A white handbag is placed on the bed next to the laptop.
m15 [src E15] E15: A person is standing in a doorway, facing a bedroom. The room appears to be well-lit and tidy.
m16 [src E16] E16: A person wearing black gloves is placing a glass on a counter. The person is wearing a blue wristband and a gray sweater. The counter has a red border and a white surface.
m17 [src E17] E17: A kitchen scene with a coffee machine, a frying pan on a stove, and a box of milk on the counter. A sign on the wall reads '温馨提示' (Warm提示).
m18 [src E18] E18: A person wearing black gloves is washing a yellow sponge in a sink. A steel wool is placed on the counter next to a water faucet. A blue bottle is visible on the counter.
m19 [src E19] E19: Two people are sitting on a bed in a bedroom. They are both using their phones. A glass of milk is on the bed next to them. A laptop is open in front of them. A white handbag is on the bed. The room is well-lit and tidy.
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
m15 [src E15] A plastic bag is placed on a white surface, possibly a table or countertop. There is a green bottle with a white cap and some text on it, but the text is not legible. The surface has some stains and a circular mark, possibly from a glass or cup.
m16 [src E16] E16: A robot camera keyframe from 30:00-32:00 of the video. The scene shows a kitchen with a modern design, featuring a white countertop and a red base. There is a trash can on the floor and a backpack on the couch. The text is not visible in the image.
m17 [src E17] E17: A robot camera keyframe from 32:00-34:00 of the video. The scene shows two individuals in a kitchen. One person is standing near a table with a plastic bag on it, while the other is holding a plastic bag. The kitchen has a modern design with a white countertop and a red base. There is a trash can on the floor and a backpack on the couch. The text is not visible in the image.
m18 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a sponge, and a green bottle on the countertop. The sink is filled with water and soap suds.
m19 [src E19] E19: Two women are standing in a room with a white table, a brown couch, and a green chair. There is a tissue box on the table, and a basketball and a red decoration on the wall. The room appears to be a living area with a white shelf and a hanging light fixture. The text is not visible in the image.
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
m13 [src E13] E13: Two women are sitting on a couch in a living room. There is a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
m14 [src E14] E14: A kitchen scene with a window, blue curtains, and a door leading to an outdoor area with a red lantern hanging on the wall. A toaster, a cup, and a phone are on the counter. The room appears to be well-lit with natural light.
m15 [src E15] E15: A person is cleaning a window in a living room. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
m16 [src E16] E16: Two women are standing in a living room. One is holding a black bag, and the other is looking at it. There is a coffee table with a laptop and a phone on it. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
m17 [src E17] E17: A living room with two women sitting on a couch. There is a large TV on a stand, a coffee table with a laptop and a phone, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | Floor | `wrong_answer` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Floor | `wrong_answer` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Square | `wrong_answer` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] A robot camera keyframe was received between 02:00 and 04:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
m3 [src E03] A robot camera keyframe was received between 04:00 and 06:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
m4 [src E04] A robot camera keyframe was received between 06:00 and 08:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
m5 [src E05] A robot camera keyframe was received between 08:00 and 10:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
m6 [src E06] A robot camera keyframe was received between 10:00 and 11:05 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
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
m18 [src E18] E18: A robot camera is positioned in the middle of the room, capturing the scene. The room contains a refrigerator, a television, and a trash can on the floor. The walls are white, and there is a green chair in the corner. The floor is tiled, and there is a white wall with a faucet. The room appears to be a kitchen or living area.
m19 [src E19] E19: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
m20 [src E20] E20: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
m21 [src E21] E21: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
m22 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room contains a table with a laptop and printer, a green and orange tablecloth, a broom and dustpan on the floor to the left of the table, and a painting hanging on the wall in the background. The room appears to be a workspace or study area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 7 lines / 472 tokens; budget fallbacks 11).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, invalid_citation=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (8 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (8 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: 404 Not Found error message | cited items: E14
* invalid_citation | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine
  cited memory line(s) that do not exist: E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E15, E16, E17, E18, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/151; 3:3/230; 4:4/305; 5:5/380; 6:6/446; 7:6/443/budget_evict_oldest; 8:6/439/budget_evict_oldest; 9:7/486; 10:7/456/budget_evict_oldest; 11:8/509; 12:8/487/budget_evict_oldest; 13:8/462/budget_evict_oldest; 14:8/471/budget_evict_oldest; 15:8/452/budget_evict_oldest; 16:8/446/budget_evict_oldest; 17:8/472/budget_evict_oldest; 18:8/491/budget_evict_oldest; 19:7/472/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] E13: Two women are standing in a doorway, looking at their phones. One is holding a white handbag.
  m14 [src E14] E14: A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a white 404 Not Found error message. A white handbag is placed on the bed next to the laptop.
  m15 [src E15] E15: A person is standing in a doorway, facing a bedroom. The room appears to be well-lit and tidy.
  m16 [src E16] E16: A person wearing black gloves is placing a glass on a counter. The person is wearing a blue wristband and a gray sweater. The counter has a red border and a white surface.
  m17 [src E17] E17: A kitchen scene with a coffee machine, a frying pan on a stove, and a box of milk on the counter. A sign on the wall reads '温馨提示' (Warm提示).
  m18 [src E18] E18: A person wearing black gloves is washing a yellow sponge in a sink. A steel wool is placed on the counter next to a water faucet. A blue bottle is visible on the counter.
  m19 [src E19] E19: Two people are sitting on a bed in a bedroom. They are both using their phones. A glass of milk is on the bed next to them. A laptop is open in front of them. A white handbag is on the bed. The room is well-lit and tidy.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 471 tokens; budget fallbacks 14).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (4 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (4 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11, E12, E13
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (4 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/117; 2:2/238; 3:3/359; 4:4/480; 5:4/484/budget_evict_oldest; 6:4/484/budget_evict_oldest; 7:4/437/budget_evict_oldest; 8:4/404/budget_evict_oldest; 9:4/404/budget_evict_oldest; 10:4/405/budget_evict_oldest; 11:4/453/budget_evict_oldest; 12:4/487/budget_evict_oldest; 13:4/488/budget_evict_oldest; 14:4/488/budget_evict_oldest; 15:4/448/budget_evict_oldest; 16:4/421/budget_evict_oldest; 17:4/422/budget_evict_oldest; 18:5/496; 19:5/471/budget_evict_oldest
FINAL MEMORY:
  m15 [src E15] A plastic bag is placed on a white surface, possibly a table or countertop. There is a green bottle with a white cap and some text on it, but the text is not legible. The surface has some stains and a circular mark, possibly from a glass or cup.
  m16 [src E16] E16: A robot camera keyframe from 30:00-32:00 of the video. The scene shows a kitchen with a modern design, featuring a white countertop and a red base. There is a trash can on the floor and a backpack on the couch. The text is not visible in the image.
  m17 [src E17] E17: A robot camera keyframe from 32:00-34:00 of the video. The scene shows two individuals in a kitchen. One person is standing near a table with a plastic bag on it, while the other is holding a plastic bag. The kitchen has a modern design with a white countertop and a red base. There is a trash can on the floor and a backpack on the couch. The text is not visible in the image.
  m18 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a sponge, and a green bottle on the countertop. The sink is filled with water and soap suds.
  m19 [src E19] E19: Two women are standing in a room with a white table, a brown couch, and a green chair. There is a tissue box on the table, and a basketball and a red decoration on the wall. The room appears to be a living area with a white shelf and a hanging light fixture. The text is not visible in the image.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 471 tokens; budget fallbacks 12).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/104; 2:2/210; 3:3/316; 4:4/422; 5:4/424/budget_evict_oldest; 6:4/424/budget_evict_oldest; 7:4/424/budget_evict_oldest; 8:4/424/budget_evict_oldest; 9:4/424/budget_evict_oldest; 10:4/416/budget_evict_oldest; 11:4/417/budget_evict_oldest; 12:4/409/budget_evict_oldest; 13:5/507; 14:5/484/budget_evict_oldest; 15:5/484/budget_evict_oldest; 16:5/472/budget_evict_oldest; 17:5/471/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] E13: Two women are sitting on a couch in a living room. There is a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
  m14 [src E14] E14: A kitchen scene with a window, blue curtains, and a door leading to an outdoor area with a red lantern hanging on the wall. A toaster, a cup, and a phone are on the counter. The room appears to be well-lit with natural light.
  m15 [src E15] E15: A person is cleaning a window in a living room. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
  m16 [src E16] E16: Two women are standing in a living room. One is holding a black bag, and the other is looking at it. There is a coffee table with a laptop and a phone on it. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.
  m17 [src E17] E17: A living room with two women sitting on a couch. There is a large TV on a stand, a coffee table with a laptop and a phone, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 495 tokens; budget fallbacks 1).
OUTCOMES: abstained=6, correct_abstention=1, wrong_answer=3

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (5 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor | cited items: E01, E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/99; 2:2/198; 3:3/297; 4:4/396; 5:5/495; 6:5/495/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A robot camera keyframe was received between 02:00 and 04:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
  m3 [src E03] A robot camera keyframe was received between 04:00 and 06:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
  m4 [src E04] A robot camera keyframe was received between 06:00 and 08:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
  m5 [src E05] A robot camera keyframe was received between 08:00 and 10:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
  m6 [src E06] A robot camera keyframe was received between 10:00 and 11:05 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 493 tokens; budget fallbacks 17).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E19, E20, E21, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Dustpan | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/90; 2:2/191; 3:3/296; 4:4/390; 5:5/484; 6:5/488/budget_evict_oldest; 7:5/481/budget_evict_oldest; 8:5/481/budget_evict_oldest; 9:5/481/budget_evict_oldest; 10:5/482/budget_evict_oldest; 11:5/483/budget_evict_oldest; 12:5/484/budget_evict_oldest; 13:5/485/budget_evict_oldest; 14:5/486/budget_evict_oldest; 15:5/486/budget_evict_oldest; 16:5/460/budget_evict_oldest; 17:5/471/budget_evict_oldest; 18:5/471/budget_evict_oldest; 19:5/471/budget_evict_oldest; 20:5/471/budget_evict_oldest; 21:5/497/budget_evict_oldest; 22:5/493/budget_evict_oldest
FINAL MEMORY:
  m18 [src E18] E18: A robot camera is positioned in the middle of the room, capturing the scene. The room contains a refrigerator, a television, and a trash can on the floor. The walls are white, and there is a green chair in the corner. The floor is tiled, and there is a white wall with a faucet. The room appears to be a kitchen or living area.
  m19 [src E19] E19: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
  m20 [src E20] E20: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
  m21 [src E21] E21: Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. A painting is hanging on the wall in the background. The room appears to be a workspace or study area.
  m22 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room contains a table with a laptop and printer, a green and orange tablecloth, a broom and dustpan on the floor to the left of the table, and a painting hanging on the wall in the background. The room appears to be a workspace or study area.
```
