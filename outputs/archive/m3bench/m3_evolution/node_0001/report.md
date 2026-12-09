# Node 1 (child of node 0)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: (none given)
- Strategy rationale: This addresses prior failures caused by static token quotas that disproportionately removed spatially rich/high-context data (e.g., losing "Lewis’s coat location" or "kitchen appliance positions"). Dynamic weighting ensures densely informative frames receive higher protection against eviction, while temporal prioritization maintains recency bias aligned with user questioning patterns. Explicit citations prevent knowledge leaks about non-cited details (e.g., correctly abstaining on unverified grocery costs). Compression optimizes token usage without sacrificing core contextual threads essential for grounding answers in concrete environments.
- Change: Replaced fixed-per-frame token budgets with adaptive thresholds based on lexical complexity metrics (entity counts, preposition frequency, noun diversity ratios). Integrated timestamp-weighted decay functions so older-but-semantically-rich entries survive longer if frequently accessed. Added mandatory tagging of frames containing demonstrative phrases ("this", "that", "near") to boost their priority score. Modified fallback policy: budget overflow triggers selective deletion starting with lowest-scoring non-critical frames rather than oldest entries alone.

## Memory strategy (`1eef674a2348`)

```
Implement dynamic token allocation using a weighted scoring system that combines semantic density (number of distinct entities/actions/spatial relations per frame) and temporal proximity to current queries. For example, allocate ~80% of tokens to frames containing >3 spatial relations ("on the hanger," "next to the door") or >2 interacting objects ("milk + coffee machine"), while reserving 20% for lower-density contexts. Prioritize updates to entries within ±5 minutes of query timestamps using LRU eviction only if newer additions exceed allocated capacity. Enforce explicit citations linking answers to specific frame IDs/timestamps, rejecting responses without direct references. Use compression techniques (e.g., merging identical spatial layouts across adjacent frames) to preserve critical details under 512-token constraints.
```

## Meta harness (`5e016ba8b670`)

```
**Meta Harness:**
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction *and* content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories).

**Rationale:**  
Current strategies fail due to rigid token quotas causing premature evictions of high-value context (e.g., spatiotemporal relationships). By dynamically allocating more tokens to semantically dense events (e.g., crowded scenes with multiple objects/actions) and prioritizing detail retention, the system better preserves actionable information. Hybrid eviction policies balance recency and relevance, reducing incorrect abstractions like "NOT_ENOUGH_EVIDENCE" for verifiable facts (e.g., "Lewis’s coat on the hanger"). Explicit timestamp/citation linkage improves traceability, addressing issues where valid sources existed but weren’t properly referenced. This aligns with observed failures in recalling precise locations/object states despite partial correctness scores.
```

## Score

**Node score (mean over streams): 0.19** · correct 7/50 · evidence retained 0.4583 · abstained 0.84 · budget fallbacks 15

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 2/10 | 0.2857 | 6 lines, 449 tok |
| `m3r-kitchen_03` | E01-E19 | 0.2 | 1/10 | 0.75 | 6 lines, 450 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 5 lines, 496 tok |
| `m3r-office_01` | E01-E06 | 0.2 | 1/10 | 0.6 | 4 lines, 496 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 5 lines, 400 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black jacket | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m8 [src E13] Two women are standing in a doorway, partially obscured by a curtain. The person is wearing a black jacket and has a backpack on their back. The door has a wooden frame and a metal handle.
m9 [src E15] A robot camera is positioned in the middle of the room, capturing a view of the living area. The room contains a television on a stand, a wooden dresser with various items on top, a bed with a checkered blanket, and a fan on the floor. The robot is partially visible in the doorway, wearing a black jacket and carrying a backpack.
m10 [src E16] A person wearing black gloves is placing a glass on a counter. The room has a white wall and a red counter. There is a blue sticker on the wall.
m11 [src E17] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The kitchen contains a coffee machine, a pan on a stove, and a box of milk on the counter. There is a sign on the wall with text in Chinese.
m12 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter and a blue bottle on the wall. The room has a white wall and a stainless steel sink.
m13 [src E19] E19: Two people are sitting on a bed in a bedroom. They are holding glasses of milk and using laptops. The room has a bed with a checkered blanket, a wooden dresser, and a white wall. There is a sign on the wall with text in Chinese.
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
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | A container of yogurt | `partially_correct` | yes |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m5 [src E07] A robot camera keyframe from 12:00-14:00 of the video. The scene shows a hallway with red walls and a glass door. There is a phone on the wall and a mirror on the wall.
m6 [src E08] A robot camera keyframe from 14:00-16:00 of the video. The scene shows a refrigerator with two containers of yogurt and a box of cereal inside. The refrigerator door is open, and a hand is reaching inside to grab a container of yogurt. The text is not readable.
m7 [src E10] Two people are in a kitchen. One person is wearing a white jacket with the text 'Hello There Tooba Fisoso Hero'. The kitchen has a white countertop, a red base, and a gray couch in the background. There is a trash can on the floor and a mirror on the wall.
m8 [src E15] A green bag of light soy sauce is placed on a white surface, with some stains and a circular mark.
m9 [src E18] A person wearing black gloves is washing dishes in a kitchen sink. There is a roll of paper towels, a knife, a bottle of green liquid, and a sponge on the counter. The sink is stainless steel.
m10 [src E19] Two people are standing in a room. One person is wearing a white jacket with the text 'Hello There Tooba Fisoso Hero'. There is a table with a tissue box on it, a couch, a chair, and a basketball on the wall. The room has white walls and a green chair.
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
m4 [src E10] A person is standing in front of a window in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a laptop and some papers on it. The person is wearing a white shirt and camouflage pants. There is a stuffed animal on the couch next to them.
m5 [src E14] A robot camera is positioned in a kitchen area, with a window showing a view of the outside. There is a toaster, a coffee maker, and some food items on the counter. The robot is likely recording the scene for monitoring or surveillance purposes.
m6 [src E15] Two women are standing in a living room, one holding a broom and the other cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.
m7 [src E16] Two women are standing in a living room, one holding a black bag and the other cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.
m8 [src E17] Two women are sitting on a couch in a living room, watching TV. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | On the desk | `partially_correct` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Desk | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 04:00-06:00.
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 06:00-08:00.
m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 08:00-10:00.
m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 10:00-11:05.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two men are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under the table. The room has a painting on the wall and a door in the background.
m2 [src E02] A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor to the left. The room appears to be a kitchen or living room.
m3 [src E09] Two men are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
m4 [src E10] Two men are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
m5 [src E16] A person is wearing black gloves and is handling papers on a metal shelf. There are books and a pen on the shelf. The room has a white floor and a metal shelf with papers and a pen on it.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.2, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 449 tokens; budget fallbacks 6).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E15
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17, E18, E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black jacket | cited items: E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/162; 3:3/242; 4:3/242; 5:3/242; 6:4/297; 7:5/364; 8:5/364; 9:6/428; 10:7/492; 11:7/492; 12:7/492; 13:7/475/budget_evict_oldest; 14:7/475; 15:7/490/budget_evict_oldest; 16:7/469/budget_evict_oldest; 17:7/493/budget_evict_oldest; 18:7/493/budget_evict_oldest; 19:6/449/budget_evict_oldest
FINAL MEMORY:
  m8 [src E13] Two women are standing in a doorway, partially obscured by a curtain. The person is wearing a black jacket and has a backpack on their back. The door has a wooden frame and a metal handle.
  m9 [src E15] A robot camera is positioned in the middle of the room, capturing a view of the living area. The room contains a television on a stand, a wooden dresser with various items on top, a bed with a checkered blanket, and a fan on the floor. The robot is partially visible in the doorway, wearing a black jacket and carrying a backpack.
  m10 [src E16] A person wearing black gloves is placing a glass on a counter. The room has a white wall and a red counter. There is a blue sticker on the wall.
  m11 [src E17] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The kitchen contains a coffee machine, a pan on a stove, and a box of milk on the counter. There is a sign on the wall with text in Chinese.
  m12 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter and a blue bottle on the wall. The room has a white wall and a stainless steel sink.
  m13 [src E19] E19: Two people are sitting on a bed in a bedroom. They are holding glasses of milk and using laptops. The room has a bed with a checkered blanket, a wooden dresser, and a white wall. There is a sign on the wall with text in Chinese.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 450 tokens; budget fallbacks 4).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: A container of yogurt | cited items: E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/119; 2:2/208; 3:3/298; 4:3/298; 5:3/298; 6:4/373; 7:5/446; 8:5/417/budget_evict_oldest; 9:5/417; 10:6/503; 11:6/503; 12:6/503; 13:6/503; 14:6/503; 15:6/460/budget_evict_oldest; 16:6/460; 17:6/460; 18:6/438/budget_evict_oldest; 19:6/450/budget_evict_oldest
FINAL MEMORY:
  m5 [src E07] A robot camera keyframe from 12:00-14:00 of the video. The scene shows a hallway with red walls and a glass door. There is a phone on the wall and a mirror on the wall.
  m6 [src E08] A robot camera keyframe from 14:00-16:00 of the video. The scene shows a refrigerator with two containers of yogurt and a box of cereal inside. The refrigerator door is open, and a hand is reaching inside to grab a container of yogurt. The text is not readable.
  m7 [src E10] Two people are in a kitchen. One person is wearing a white jacket with the text 'Hello There Tooba Fisoso Hero'. The kitchen has a white countertop, a red base, and a gray couch in the background. There is a trash can on the floor and a mirror on the wall.
  m8 [src E15] A green bag of light soy sauce is placed on a white surface, with some stains and a circular mark.
  m9 [src E18] A person wearing black gloves is washing dishes in a kitchen sink. There is a roll of paper towels, a knife, a bottle of green liquid, and a sponge on the counter. The sink is stainless steel.
  m10 [src E19] Two people are standing in a room. One person is wearing a white jacket with the text 'Hello There Tooba Fisoso Hero'. There is a table with a tissue box on it, a couch, a chair, and a basketball on the wall. The room has white walls and a green chair.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 496 tokens; budget fallbacks 3).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E14, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/178; 3:3/270; 4:3/270; 5:3/270; 6:3/270; 7:3/270; 8:3/270; 9:3/270; 10:4/371; 11:4/371; 12:4/371; 13:4/371; 14:5/446; 15:5/476/budget_evict_oldest; 16:5/500/budget_evict_oldest; 17:5/496/budget_evict_oldest
FINAL MEMORY:
  m4 [src E10] A person is standing in front of a window in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a laptop and some papers on it. The person is wearing a white shirt and camouflage pants. There is a stuffed animal on the couch next to them.
  m5 [src E14] A robot camera is positioned in a kitchen area, with a window showing a view of the outside. There is a toaster, a coffee maker, and some food items on the counter. The robot is likely recording the scene for monitoring or surveillance purposes.
  m6 [src E15] Two women are standing in a living room, one holding a broom and the other cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.
  m7 [src E16] Two women are standing in a living room, one holding a black bag and the other cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.
  m8 [src E17] Two women are sitting on a couch in a living room, watching TV. There is a coffee table in front of them with a coffee maker and some food items on it. The room is decorated with red lanterns and a '福' character on the door. The women are wearing white shirts and camouflage pants.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 496 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* partially_correct | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: On the desk | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Desk | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/124; 2:2/248; 3:3/372; 4:4/496; 5:4/496/budget_evict_oldest; 6:4/496/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 04:00-06:00.
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 06:00-08:00.
  m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 08:00-10:00.
  m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 10:00-11:05.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 400 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E01, E10
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/179; 3:2/179; 4:2/179; 5:2/179; 6:2/179; 7:2/179; 8:2/179; 9:3/256; 10:4/333; 11:4/333; 12:4/333; 13:4/333; 14:4/333; 15:4/333; 16:5/400; 17:5/400; 18:5/400; 19:5/400; 20:5/400; 21:5/400; 22:5/400
FINAL MEMORY:
  m1 [src E01] Two men are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under the table. The room has a painting on the wall and a door in the background.
  m2 [src E02] A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor to the left. The room appears to be a kitchen or living room.
  m3 [src E09] Two men are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
  m4 [src E10] Two men are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
  m5 [src E16] A person is wearing black gloves and is handling papers on a metal shelf. There are books and a pen on the shelf. The room has a white floor and a metal shelf with papers and a pen on it.
```
