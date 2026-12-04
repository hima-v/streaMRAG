# Node 0 (root)

Archive `m3_transfer_dvqa_1` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

Root node transferred from node `disastervqa/qwen_population_v2/2` (score there 0.4, memory agent qwen2-vl-7b): its memory strategy and meta harness, unchanged.

## Memory strategy (`aed8a9b85c25`)

```
Strictly prioritize multi-modal evidence (images/videos with identifiable landmarks/objects) and actionable summaries (numerical counts, categorical labels) using `mX [source]: [Key detail]` format. Enforce <512 tokens via:  
1) **Duplicate removal**: Semantic similarity checks (Jaccard index on keywords) to avoid redundancy.  
2) **Eviction logic**: Replace non-disaster-specific descriptors (e.g., "crowds" → "brick debris"), retain structural/critical infrastructure data, and drop older/contextually lower-priority entries.  
3) **Precision mandates**: Reject vague terms ("destroyed" → "roof caved in"); ensure citations align with stored memory.  
Pre-commit validation enforces template compliance and keyword uniqueness.
```

## Meta harness (`533cdd4a0645`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];` with strict token caps (<512 total). Update logic: 1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., ‘crowds’ → replace with ‘brick debris’), b) Text-only records when richer media exists, c) Older timestamps. Contextual priority tiers during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Prohibit vague terms (‘destroyed’ → ‘roof caved in’). Pre-commit validation ensures template compliance and keyword uniqueness."
```

## Score

**Node score (mean over streams): 0.21** · correct 9/50 · evidence retained 0.5 · abstained 0.84 · budget fallbacks 17

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.45 | 4/10 | 0.4286 | 6 lines, 500 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 5 lines, 511 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.0 | 5 lines, 452 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.8 | 4 lines, 453 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.75 | 5 lines, 507 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | 404 Not Found error message | `correct` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | Living room | `correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m10 [src E14] A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a 404 Not Found error message. There is a white handbag on the bed.
m11 [src E15] A robot camera is positioned in the middle of the room, capturing a view of the living area. The room is well-lit, with a television on the wall displaying a blue screen. There is a wooden dresser with various items on top, including a fan and a statue. A bed is visible in the foreground, and a glass door leads to another room. The robot camera is likely recording the scene for monitoring or surveillance purposes.
m12 [src E16] A person wearing black gloves is reaching for a glass on a counter. The room appears to be well-lit, with a white wall and a red shelf visible in the background. There is a blue sign on the wall.
m13 [src E17] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The kitchen is well-lit, with a coffee machine, a pan on the stove, and a sign on the wall. The robot camera is likely recording the scene for monitoring or surveillance purposes.
m14 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. A steel wool and a blue bottle are on the counter next to the sink. The room is well-lit, with a white wall and a stainless steel faucet visible.
m15 [src E19] Two individuals are sitting on a bed, using their phones. A laptop is open on the bed, and a glass of milk is on the table. The room is well-lit, with a wooden door and a light fixture visible. The robot camera is positioned in the middle of the room, capturing a view of the living area.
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
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m6 [src E09] Two women are standing in a kitchen, one wearing a white jacket and the other wearing a white hoodie. They are standing next to a table with a red base, a couch, and a trash can. The woman in the white jacket is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m7 [src E11] Two women are standing in a kitchen, one wearing a beige hoodie and the other wearing a white jacket. They are standing next to a table with a red base, a couch, and a trash can. The woman in the beige hoodie is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m8 [src E15] A green bag of light soy sauce is placed on a white surface, with a stain and a ring from a glass. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m9 [src E17] Two women are standing in a kitchen, one wearing a white jacket and the other wearing a beige hoodie. They are standing next to a table with a red base, a couch, and a trash can. The woman in the white jacket is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m10 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a green bottle, and a sponge on the counter. The sink is filled with water and soap suds.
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
m2 [src E02] Two women are sitting on a couch in a living room with a large TV, blue curtains, and a marble floor. They are looking at a laptop and a box. The room has a door leading to a courtyard with a red lantern and a statue.
m3 [src E09] A living room with two women sitting on a couch, a large TV, blue curtains, and a marble floor. The room has a door leading to a courtyard with a red lantern and a statue. There is a coffee table with a box and a red ribbon on it. The room appears to be decorated for a special occasion.
m4 [src E11] Two women are sitting on a couch in a living room with a large TV, blue curtains, and a marble floor. They are looking at a laptop and a box. The room has a door leading to a courtyard with a red lantern and a statue. There is a coffee table with a box and a red ribbon on it. The room appears to be decorated for a special occasion.
m5 [src E14] A kitchen with a stainless steel countertop, a window with blue curtains, and a door leading to a courtyard. There is a red lantern hanging on the door and a statue on the windowsill. A toaster, a coffee maker, and a plate of watermelon are on the countertop. The room appears to be decorated for a special occasion.
m6 [src E15] Two women are cleaning a living room. One is holding a broom, and the other is picking up a vacuum cleaner. The room has a large TV, blue curtains, and a marble floor. There is a door leading to a courtyard with a red lantern and a statue. The room appears to be decorated for a special occasion.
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
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
m3 [src E03] A small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
m4 [src E05] A robot camera keyframe from 08:00-10:00 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
m5 [src E06] A robot camera keyframe from 10:00-11:05 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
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
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Standing | `wrong_answer` | yes |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m5 [src E09] Two individuals are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white tile floor and a black chair. There is a robot camera positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
m6 [src E10] Two individuals are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white tile floor and a black chair. There is a robot camera positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
m7 [src E16] A person is wearing gloves and is sorting through papers on a metal shelf. The shelf has a stack of books and a pen on it. The room has a white tile floor and a metal cart with books under the table.
m8 [src E18] A person is wearing gloves and sorting through papers on a metal shelf. The shelf has a stack of books and a pen on it. The room has a white tile floor and a metal cart with books under the table.
m9 [src E22] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.21 = mean over 5 evidence stream(s): m3r-bedroom_03 0.45, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.45 (4/10 questions correct with a valid citation; abstained on 0.6; final memory 6 lines / 500 tokens; budget fallbacks 8).
OUTCOMES: abstained=5, correct=3, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: 404 Not Found error message | cited items: E14
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: Living room | cited items: E15, E17
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/76; 2:2/149; 3:3/225; 4:4/291; 5:4/291; 6:5/350; 7:6/413; 8:6/413; 9:7/491; 10:7/482/budget_evict_oldest; 11:7/482; 12:7/482; 13:7/474/budget_evict_oldest; 14:7/464/budget_evict_oldest; 15:7/511/budget_evict_oldest; 16:6/459/budget_evict_oldest; 17:6/465/budget_evict_oldest; 18:6/473/budget_evict_oldest; 19:6/500/budget_evict_oldest
FINAL MEMORY:
  m10 [src E14] A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a 404 Not Found error message. There is a white handbag on the bed.
  m11 [src E15] A robot camera is positioned in the middle of the room, capturing a view of the living area. The room is well-lit, with a television on the wall displaying a blue screen. There is a wooden dresser with various items on top, including a fan and a statue. A bed is visible in the foreground, and a glass door leads to another room. The robot camera is likely recording the scene for monitoring or surveillance purposes.
  m12 [src E16] A person wearing black gloves is reaching for a glass on a counter. The room appears to be well-lit, with a white wall and a red shelf visible in the background. There is a blue sign on the wall.
  m13 [src E17] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The kitchen is well-lit, with a coffee machine, a pan on the stove, and a sign on the wall. The robot camera is likely recording the scene for monitoring or surveillance purposes.
  m14 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. A steel wool and a blue bottle are on the counter next to the sink. The room is well-lit, with a white wall and a stainless steel faucet visible.
  m15 [src E19] Two individuals are sitting on a bed, using their phones. A laptop is open on the bed, and a glass of milk is on the table. The room is well-lit, with a wooden door and a light fixture visible. The robot camera is positioned in the middle of the room, capturing a view of the living area.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 511 tokens; budget fallbacks 4).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (4 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E11, E15, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E11, E15, E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E11, E15, E17, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/103; 2:2/210; 3:3/332; 4:3/332; 5:3/332; 6:3/332; 7:4/367; 8:5/447; 9:5/467/budget_evict_oldest; 10:5/467; 11:5/484/budget_evict_oldest; 12:5/484; 13:5/484; 14:5/484; 15:5/430/budget_evict_oldest; 16:5/430; 17:4/438/budget_evict_oldest; 18:5/511; 19:5/511
FINAL MEMORY:
  m6 [src E09] Two women are standing in a kitchen, one wearing a white jacket and the other wearing a white hoodie. They are standing next to a table with a red base, a couch, and a trash can. The woman in the white jacket is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m7 [src E11] Two women are standing in a kitchen, one wearing a beige hoodie and the other wearing a white jacket. They are standing next to a table with a red base, a couch, and a trash can. The woman in the beige hoodie is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m8 [src E15] A green bag of light soy sauce is placed on a white surface, with a stain and a ring from a glass. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m9 [src E17] Two women are standing in a kitchen, one wearing a white jacket and the other wearing a beige hoodie. They are standing next to a table with a red base, a couch, and a trash can. The woman in the white jacket is holding a plastic bag, and the other woman is holding a piece of meat. There is a mirror on the wall and a sink in the background. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m10 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a green bottle, and a sponge on the counter. The sink is filled with water and soap suds.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 452 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E09, E11, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E09, E11, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E09, E11, E14, E15
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E09, E11, E14, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/62; 2:2/137; 3:2/137; 4:2/137; 5:2/137; 6:2/137; 7:2/137; 8:2/137; 9:3/227; 10:3/227; 11:4/328; 12:4/328; 13:4/328; 14:5/423; 15:5/452/budget_evict_oldest; 16:5/452; 17:5/452
FINAL MEMORY:
  m2 [src E02] Two women are sitting on a couch in a living room with a large TV, blue curtains, and a marble floor. They are looking at a laptop and a box. The room has a door leading to a courtyard with a red lantern and a statue.
  m3 [src E09] A living room with two women sitting on a couch, a large TV, blue curtains, and a marble floor. The room has a door leading to a courtyard with a red lantern and a statue. There is a coffee table with a box and a red ribbon on it. The room appears to be decorated for a special occasion.
  m4 [src E11] Two women are sitting on a couch in a living room with a large TV, blue curtains, and a marble floor. They are looking at a laptop and a box. The room has a door leading to a courtyard with a red lantern and a statue. There is a coffee table with a box and a red ribbon on it. The room appears to be decorated for a special occasion.
  m5 [src E14] A kitchen with a stainless steel countertop, a window with blue curtains, and a door leading to a courtyard. There is a red lantern hanging on the door and a statue on the windowsill. A toaster, a coffee maker, and a plate of watermelon are on the countertop. The room appears to be decorated for a special occasion.
  m6 [src E15] Two women are cleaning a living room. One is holding a broom, and the other is picking up a vacuum cleaner. The room has a large TV, blue curtains, and a marble floor. There is a door leading to a courtyard with a red lantern and a statue. The room appears to be decorated for a special occasion.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 453 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E02, E03, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/118; 2:2/236; 3:3/335; 4:3/335; 5:4/453; 6:4/453/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
  m3 [src E03] A small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
  m4 [src E05] A robot camera keyframe from 08:00-10:00 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.
  m5 [src E06] A robot camera keyframe from 10:00-11:05 shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a cup on the floor near the sitting person's chair.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 507 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E10, E16, E18
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E10, E16, E18, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E09, E10, E16, E18, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E10, E16, E18, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E10, E16, E18, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/174; 3:3/248; 4:4/324; 5:4/324; 6:4/324; 7:4/324; 8:4/324; 9:5/465; 10:4/432/budget_evict_oldest; 11:4/432; 12:4/432; 13:4/432; 14:4/432; 15:4/432; 16:5/501; 17:5/501; 18:5/495/budget_evict_oldest; 19:5/495; 20:5/495; 21:5/495; 22:5/507/budget_evict_oldest
FINAL MEMORY:
  m5 [src E09] Two individuals are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white tile floor and a black chair. There is a robot camera positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
  m6 [src E10] Two individuals are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a metal cart with books under the table. The room has a white tile floor and a black chair. There is a robot camera positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
  m7 [src E16] A person is wearing gloves and is sorting through papers on a metal shelf. The shelf has a stack of books and a pen on it. The room has a white tile floor and a metal cart with books under the table.
  m8 [src E18] A person is wearing gloves and sorting through papers on a metal shelf. The shelf has a stack of books and a pen on it. The room has a white tile floor and a metal cart with books under the table.
  m9 [src E22] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. The room has a white tile floor, a green chair, a white refrigerator, and a black TV on a stand. There is a plastic bag on the floor near the refrigerator and a white cord running along the wall.
```
