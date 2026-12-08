# Node 0 (root)

Archive `transfer5_frames_nli_prompt` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'fixed', 'meta_harness': 'fixed'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

Root node: seed strategy `configs/strategies/seeds/nli_prompt_m3bench.md`, seed meta harness `configs/meta/minimal.md`.

## Memory strategy (`cc041e16e368`)

```
Keep one line per fact: a thing (person, room, piece of furniture, object or device), one attribute of it, and its value, written as "thing | attribute = value | since <received time>". Describe what the photo shows concretely (room, people and what they do or hold, objects and where they are, doors, lights and appliances, readable text).
For each new item, split what it shows into such facts and compare each one with the existing lines about the same thing and attribute:
- Same value (reinforce): update that line, adding the new item id to its sources. Do not add a duplicate line.
- Nothing about it yet (new): add a new line citing the new item.
- Different value and clearly later in time (state change): update the old line to end with "until <received time>", then add a new line with the new value and "since <received time>". Keep both, so the history is preserved.
- Different value at about the same time, or one report is uncertain (conflict): keep the old line and add the new one, both starting with "CONFLICT:".
When the memory would exceed the budget, in this order: merge lines that state the same fact into one line keeping all their sources; shorten wording; then delete facts seen in only one item that are not the current value of anything. Never delete the latest value of a thing, a line that ends a state ("until ..."), or a CONFLICT line.
```

## Meta harness (`f692b318db8e`)

```
Improve the memory strategy.
```

## Score

**Node score (mean over streams): 0.21** · correct 7/50 · evidence retained 0.5 · abstained 0.78 · budget fallbacks 10

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.4286 | 6 lines, 457 tok |
| `m3r-kitchen_03` | E01-E19 | 0.25 | 1/10 | 1.0 | 7 lines, 506 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.0 | 4 lines, 482 tok |
| `m3r-office_01` | E01-E06 | 0.2 | 1/10 | 0.4 | 3 lines, 325 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.75 | 5 lines, 494 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | Chinese error message | `partially_correct` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m7 [src E13] Two women are standing in a bedroom. One woman is holding a phone and a white handbag, while the other is holding a phone. There is a wooden door with a doorknob, a wooden wardrobe, and a bed with a wooden headboard in the background. There is no readable text in the image.
m8 [src E14] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed with a checkered blanket. The laptop screen shows a Chinese error message.
m9 [src E16] Two hands wearing black gloves are holding a glass in a kitchen. There is a red countertop and a white wall in the background. There is no readable text in the image.
m10 [src E17] A robot camera is positioned in a kitchen, capturing a scene. The camera is mounted on a wall, and a curtain is partially covering it. The room has a wooden door with a doorknob. There is a red countertop and a white wall in the background. There is no readable text in the image.
m11 [src E18] A person wearing black gloves is washing a yellow sponge in a stainless steel sink. A steel wool is placed on the countertop next to the sink. A blue bottle is placed on the countertop above the sink. There is no readable text in the image.
m12 [src E19] Two women are sitting on a bed in a bedroom. They are holding glasses and using a laptop. There is a wooden door with a doorknob, a wooden wardrobe, and a bed with a wooden headboard in the background. There is no readable text in the image.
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
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | Cereal and two containers of yogurt | `partially_correct` | yes |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E04] Two people are in a kitchen. One is cutting meat on a cutting board, the other is standing next to them. There is a sink, a refrigerator, and a microwave in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
m4 [src E07] The image is a plain white wall with no visible objects or people. There is no readable text in the image.
m5 [src E08] A person is holding a white object in a kitchen. There is a refrigerator with a box of cereal and two containers of yogurt on the shelf. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
m6 [src E11] Two women are in a kitchen. One is holding a red pen, the other is holding a white object. There is a table with a phone and a bottle on it, a couch, and a mirror. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
m7 [src E15] A green plastic bag with Chinese text is on a white surface. There are two dark circular stains on the surface.
m8 [src E16] Two women are in a kitchen. One is holding a white object, the other is washing dishes in the sink. There is a refrigerator, a microwave, and a sink in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
m9 [src E18] Two women are in a kitchen. One is washing dishes in the sink, the other is holding a white object. There is a refrigerator, a microwave, and a sink in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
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
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] Two women are sitting on a couch in a living room, looking at a laptop. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
m3 [src E03] Two women are sitting on a couch in a living room, working on a laptop. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
m4 [src E09] Two women are sitting on a couch in a living room, with a robot vacuum cleaner on the floor near the coffee table. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
m5 [src E15] Two women are standing in a living room, one holding a broom and the other holding a robot vacuum cleaner. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water cooler | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | {} | `wrong_answer` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | Fan | `partially_correct` | no |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] A man in a black jacket with white stripes is sitting at a desk with a laptop, typing on a keyboard. Another man in a green jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.
m2 [src E03] A man in a black jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.
m3 [src E04] A man in a black jacket is sitting at a desk with a laptop, typing on a keyboard. Another man in a yellow jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.
```

## Stream `m3r-study_18` ([evaluation.md](runs/m3r-study_18/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 @04:52 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | under the table | `wrong_answer` | — |
| E04 @07:14 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @17:57 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E20 @39:25 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Sitting | `correct` | yes |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E04] Two men are sitting at a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
m5 [src E09] Two men are standing at a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
m6 [src E16] A person is wearing black gloves and is handling a piece of paper on a metal shelf. There are books and a pen on the shelf. The room has a white floor and a wall socket visible. The scene is well-lit.
m7 [src E18] A person is standing near a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
m8 [src E22] A room with a white floor, a green and orange tablecloth on a table, a metal cart with books under the table, a trash can on the floor, and a wall socket visible. There is a painting on the wall and a door with a doorknob. The room appears to be well-lit.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.21 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.25, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 457 tokens; budget fallbacks 5).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E13, E14, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: Chinese error message | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E18, E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/101; 2:2/199; 3:3/300; 4:3/300; 5:3/300; 6:4/364; 7:4/364; 8:4/364; 9:5/439; 10:5/439; 11:6/505; 12:6/505; 13:6/495/budget_evict_oldest; 14:6/452/budget_evict_oldest; 15:6/452; 16:7/512; 17:7/501/budget_evict_oldest; 18:6/439/budget_evict_oldest; 19:6/457/budget_evict_oldest
FINAL MEMORY:
  m7 [src E13] Two women are standing in a bedroom. One woman is holding a phone and a white handbag, while the other is holding a phone. There is a wooden door with a doorknob, a wooden wardrobe, and a bed with a wooden headboard in the background. There is no readable text in the image.
  m8 [src E14] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed with a checkered blanket. The laptop screen shows a Chinese error message.
  m9 [src E16] Two hands wearing black gloves are holding a glass in a kitchen. There is a red countertop and a white wall in the background. There is no readable text in the image.
  m10 [src E17] A robot camera is positioned in a kitchen, capturing a scene. The camera is mounted on a wall, and a curtain is partially covering it. The room has a wooden door with a doorknob. There is a red countertop and a white wall in the background. There is no readable text in the image.
  m11 [src E18] A person wearing black gloves is washing a yellow sponge in a stainless steel sink. A steel wool is placed on the countertop next to the sink. A blue bottle is placed on the countertop above the sink. There is no readable text in the image.
  m12 [src E19] Two women are sitting on a bed in a bedroom. They are holding glasses and using a laptop. There is a wooden door with a doorknob, a wooden wardrobe, and a bed with a wooden headboard in the background. There is no readable text in the image.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 7 lines / 506 tokens; budget fallbacks 2).
OUTCOMES: abstained=6, correct_abstention=1, partially_correct=3

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E04
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: Cereal and two containers of yogurt | cited items: E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:2/196; 3:2/196; 4:3/280; 5:3/280; 6:3/280; 7:4/327; 8:5/402; 9:5/402; 10:5/402; 11:6/489; 12:6/489; 13:6/489; 14:6/489; 15:6/428/budget_evict_oldest; 16:7/511; 17:7/511; 18:7/506/budget_evict_oldest; 19:7/506
FINAL MEMORY:
  m3 [src E04] Two people are in a kitchen. One is cutting meat on a cutting board, the other is standing next to them. There is a sink, a refrigerator, and a microwave in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
  m4 [src E07] The image is a plain white wall with no visible objects or people. There is no readable text in the image.
  m5 [src E08] A person is holding a white object in a kitchen. There is a refrigerator with a box of cereal and two containers of yogurt on the shelf. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
  m6 [src E11] Two women are in a kitchen. One is holding a red pen, the other is holding a white object. There is a table with a phone and a bottle on it, a couch, and a mirror. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
  m7 [src E15] A green plastic bag with Chinese text is on a white surface. There are two dark circular stains on the surface.
  m8 [src E16] Two women are in a kitchen. One is holding a white object, the other is washing dishes in the sink. There is a refrigerator, a microwave, and a sink in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.
  m9 [src E18] Two women are in a kitchen. One is washing dishes in the sink, the other is holding a white object. There is a refrigerator, a microwave, and a sink in the kitchen. The room is well-lit with a light on the ceiling. There is a backpack on the couch.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 482 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E09, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E09, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E09, E15
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E09, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/115; 2:2/232; 3:3/349; 4:3/349; 5:3/349; 6:3/349; 7:3/349; 8:3/349; 9:4/474; 10:4/474; 11:4/474; 12:4/474; 13:4/474; 14:4/474; 15:4/482/budget_evict_oldest; 16:4/482; 17:4/482
FINAL MEMORY:
  m2 [src E02] Two women are sitting on a couch in a living room, looking at a laptop. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
  m3 [src E03] Two women are sitting on a couch in a living room, working on a laptop. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
  m4 [src E09] Two women are sitting on a couch in a living room, with a robot vacuum cleaner on the floor near the coffee table. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.
  m5 [src E15] Two women are standing in a living room, one holding a broom and the other holding a robot vacuum cleaner. The room has a large TV on a stand, a coffee table with a laptop, and a chandelier hanging from the ceiling. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. The women are engaged in a conversation, with one of them holding a remote control.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 3 lines / 325 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct_abstention=1, partially_correct=2, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E01, E03, E04
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: {}
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: Fan | cited items: E01, E03, E04
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
MEMORY PER STEP (lines / tokens / fallback): 1:1/117; 2:1/117; 3:2/211; 4:3/325; 5:3/325; 6:3/325
FINAL MEMORY:
  m1 [src E01] A man in a black jacket with white stripes is sitting at a desk with a laptop, typing on a keyboard. Another man in a green jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.
  m2 [src E03] A man in a black jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.
  m3 [src E04] A man in a black jacket is sitting at a desk with a laptop, typing on a keyboard. Another man in a yellow jacket is standing near a bookshelf, holding a book. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a whiteboard on the wall. The room has wooden furniture and a fan on the wall. The text on the whiteboard is not readable.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 494 tokens; budget fallbacks 2).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* wrong_answer | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: under the table | cited items: E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16, E18, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E04, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E04, E09, E18, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E18, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/100; 2:2/173; 3:3/282; 4:4/393; 5:4/393; 6:4/393; 7:4/393; 8:4/393; 9:5/504; 10:5/504; 11:5/504; 12:5/504; 13:5/504; 14:5/504; 15:5/504; 16:5/475/budget_evict_oldest; 17:5/475; 18:4/404/budget_evict_oldest; 19:4/404; 20:4/404; 21:4/404; 22:5/494
FINAL MEMORY:
  m4 [src E04] Two men are sitting at a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
  m5 [src E09] Two men are standing at a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
  m6 [src E16] A person is wearing black gloves and is handling a piece of paper on a metal shelf. There are books and a pen on the shelf. The room has a white floor and a wall socket visible. The scene is well-lit.
  m7 [src E18] A person is standing near a table with a laptop, papers, and a printer. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The room appears to be well-lit.
  m8 [src E22] A room with a white floor, a green and orange tablecloth on a table, a metal cart with books under the table, a trash can on the floor, and a wall socket visible. There is a painting on the wall and a door with a doorknob. The room appears to be well-lit.
```
