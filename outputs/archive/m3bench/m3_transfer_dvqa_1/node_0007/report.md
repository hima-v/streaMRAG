# Node 7 (child of node 3)

Archive `m3_transfer_dvqa_1` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 3's strategy, meta harness and evaluation log (`node_0003/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: **Additions:**
1. Spatial/Temporal Clarity: Enforces explicit spatial terms ("left of", "above") and actions ("holding") per original constraints while adding *temporal tracking* to resolve contradictions (e.g., conflicting object states across frames).
2. Eviction Logic Enhancement: Maintains existing rules but adds redundancy removal for inconsistent data (e.g., evict older entries if newer ones confirm prior details).

**Rationale:**  
Existing issues included ambiguity around contradictory descriptions (e.g., "partially open vs. wide open doors"). Temporal tracking prevents logical inconsistencies, ensuring memories align chronologically. For example, resolving whether a door was fully open based on later confirmation would improve QA accuracy. This update addresses gaps highlighted in partial scores (e.g., misinterpreted motion states) without exceeding the 400-word limit or compromising core priorities.
- Strategy rationale: Balances multimodal precision with compact storage through forced specificity. Spatial/temporal constraints enable relational reasoning while token limits demand ruthless curation. Duplicate removal via semantic checks prevents redundancy, while value-tiered eviction retains crisis-critical information despite capacity pressures.
- Change: Added explicit mandate for spatial relationships and interaction verbs; refined duplication criteria to target generic terms; reinforced chronological contradiction resolution rules per observational conflicts observed across streams.

## Memory strategy (`1d8327529ed0`)

```
Strictly prioritize multi-modal evidence (images/video frames with identifiable landmarks/objects) using `mX[source]: [key detail]` format for structured, searchable summaries (<512 tokens). Enforce spatial relationships ("left of", "above") and object interactions ("holding", "on top of"). Apply Jaccard index to detect/replace duplicates (e.g., "crowd"→"debris"). Tiered eviction: preserve disaster-specific structural data > infrastructure > rescue ops; purge text-only/missing-media records first. Track temporal consistency—retain contradictory object locations/actions only if later confirmation overrides prior claims.
```

## Meta harness (`9c0dc1aa3fa0`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX[source]: [Key detail];`. Strict token cap: <512 total. Update logic: 1) Remove duplicates via semantic similarity checks (Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., ‘crowds’ → replace with ‘brick debris’), b) Text-only records when richer media exists, c) Older timestamps. Contextual priority tiers during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Pre-commit validation ensures template compliance and keyword uniqueness. **New constraint: Explicitly include spatial relationships (e.g., 'left of', 'above') and object interactions (e.g., 'holding', 'on top of**). Add temporal consistency tracking: retain events where an object’s location/action contradicts earlier observations unless confirmed."
```

## Score

**Node score (mean over streams): 0.17** · correct 7/50 · evidence retained 0.4583 · abstained 0.88 · budget fallbacks 10

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.15 | 1/10 | 0.2857 | 6 lines, 451 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 6 lines, 480 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.75 | 5 lines, 432 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 5 lines, 409 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.25 | 5 lines, 458 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | Chinese error message | `partially_correct` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is sitting on the bed and using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
m4 [src E06] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed. The laptop screen shows a Chinese error message.
m5 [src E07] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is standing in front of a wooden wardrobe and using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
m6 [src E09] A robot camera is positioned in a doorway, capturing a view of a wooden door and a curtain. The robot is likely observing the room or preparing to enter.
m7 [src E13] Two women are standing in a doorway, one holding a phone and the other holding a white handbag. The room behind them has a wooden door and a curtain. A robot camera is positioned in the doorway, capturing the scene.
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
m10 [src E14] E14: Two individuals are in a kitchen. One person is standing at a table with a phone and a bottle, while the other is standing next to a couch. The image contains identifiable landmarks such as the table, couch, and phone.
m11 [src E15] A green bag of light soy sauce is placed on a white surface, with a circular stain and a plastic bag nearby. The image is from a robot camera keyframe received at 28:00-30:00 of the video.
m12 [src E16] E16: A person is standing in a kitchen, reaching for a container of yogurt in the refrigerator. The refrigerator door is open, revealing the yogurt and a carton of milk. The person is wearing a glove on their hand.
m13 [src E17] E17: A person is standing in a kitchen, reaching for a container of yogurt in the refrigerator. The refrigerator door is open, revealing the yogurt and a carton of milk. The person is wearing a glove on their hand.
m14 [src E18] A person wearing gloves is washing dishes in a kitchen sink. A roll of paper towels, a knife, a bottle of green liquid, and a sponge are visible on the counter. The image is from a robot camera keyframe received at 34:00-36:00 of the video.
m15 [src E19] E19: Two individuals are standing in a kitchen. One person is holding a remote control, while the other is holding a phone. A table with a tissue box is visible in the foreground. The image is from a robot camera keyframe received at 36:00-36:53 of the video.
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
m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control on it. The women are engaged in conversation.
m2 [src E02] Two women are sitting on a couch in a living room. They are engaged in conversation. There is a coffee table in the center of the room with a book and a remote control on it. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-min window.
m3 [src E09] A robot camera keyframe is present in the middle of the 2-min window. The room has a door leading to an outdoor area, a couch, and a coffee table with a book and a remote control on it. The room is decorated with red decorations and curtains.
m4 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There are red decorations and curtains on the walls.
m5 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control on it. The room is decorated with red decorations and curtains.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water cooler | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | green | `wrong_answer` | yes |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] A robot camera keyframe from 00:00-02:00 shows a middle-aged man in a green jacket and jeans standing in an office. He is holding a white object in his right hand. There are two desks with computers, a water cooler, and various office supplies. The room has bookshelves, a whiteboard, and a fan on the wall.
m2 [src E02] A middle-aged man in a black jacket and jeans is sitting at a desk with a laptop and a cup of coffee. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
m3 [src E03] A middle-aged man in a black jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
m4 [src E04] A middle-aged man in a yellow jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
m5 [src E05] A middle-aged man in a green jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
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
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Sitting | `correct` | yes |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | no |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
m3 [src E08] Two men are sitting at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
m4 [src E09] Two men are standing at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
m5 [src E14] Two men are sitting at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. A trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
m6 [src E16] A person is wearing gloves and is sorting through papers on a metal shelf. There are books and a pen on the shelf. The room appears to be cluttered with papers and other items.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 451 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: Chinese error message | cited items: E06
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E06, E07, E09, E13
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/178; 3:3/264; 4:3/264; 5:3/264; 6:4/314; 7:5/411; 8:5/411; 9:6/467; 10:6/467; 11:6/467; 12:6/467; 13:6/451/budget_evict_oldest; 14:6/451; 15:6/451; 16:6/451; 17:6/451; 18:6/451; 19:6/451
FINAL MEMORY:
  m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is sitting on the bed and using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
  m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
  m4 [src E06] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed. The laptop screen shows a Chinese error message.
  m5 [src E07] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is standing in front of a wooden wardrobe and using a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a wooden floor and a door with a light switch.
  m6 [src E09] A robot camera is positioned in a doorway, capturing a view of a wooden door and a curtain. The robot is likely observing the room or preparing to enter.
  m7 [src E13] Two women are standing in a doorway, one holding a phone and the other holding a white handbag. The room behind them has a wooden door and a curtain. A robot camera is positioned in the doorway, capturing the scene.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 480 tokens; budget fallbacks 8).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E15
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/164; 3:2/164; 4:3/257; 5:4/332; 6:4/332; 7:5/397; 8:6/466; 9:6/466; 10:6/466; 11:6/449/budget_evict_oldest; 12:6/450/budget_evict_oldest; 13:6/431/budget_evict_oldest; 14:7/506; 15:7/507/budget_evict_oldest; 16:6/447/budget_evict_oldest; 17:6/447/budget_evict_oldest; 18:6/462/budget_evict_oldest; 19:6/480/budget_evict_oldest
FINAL MEMORY:
  m10 [src E14] E14: Two individuals are in a kitchen. One person is standing at a table with a phone and a bottle, while the other is standing next to a couch. The image contains identifiable landmarks such as the table, couch, and phone.
  m11 [src E15] A green bag of light soy sauce is placed on a white surface, with a circular stain and a plastic bag nearby. The image is from a robot camera keyframe received at 28:00-30:00 of the video.
  m12 [src E16] E16: A person is standing in a kitchen, reaching for a container of yogurt in the refrigerator. The refrigerator door is open, revealing the yogurt and a carton of milk. The person is wearing a glove on their hand.
  m13 [src E17] E17: A person is standing in a kitchen, reaching for a container of yogurt in the refrigerator. The refrigerator door is open, revealing the yogurt and a carton of milk. The person is wearing a glove on their hand.
  m14 [src E18] A person wearing gloves is washing dishes in a kitchen sink. A roll of paper towels, a knife, a bottle of green liquid, and a sponge are visible on the counter. The image is from a robot camera keyframe received at 34:00-36:00 of the video.
  m15 [src E19] E19: Two individuals are standing in a kitchen. One person is holding a remote control, while the other is holding a phone. A table with a tissue box is visible in the foreground. The image is from a robot camera keyframe received at 36:00-36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 432 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E15, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/85; 2:2/186; 3:2/186; 4:2/186; 5:2/186; 6:2/186; 7:2/186; 8:2/186; 9:3/265; 10:3/265; 11:3/265; 12:3/265; 13:3/265; 14:3/265; 15:4/344; 16:4/344; 17:5/432
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control on it. The women are engaged in conversation.
  m2 [src E02] Two women are sitting on a couch in a living room. They are engaged in conversation. There is a coffee table in the center of the room with a book and a remote control on it. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a robot camera keyframe in the middle of the 2-min window.
  m3 [src E09] A robot camera keyframe is present in the middle of the 2-min window. The room has a door leading to an outdoor area, a couch, and a coffee table with a book and a remote control on it. The room is decorated with red decorations and curtains.
  m4 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There are red decorations and curtains on the walls.
  m5 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control on it. The room is decorated with red decorations and curtains.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 409 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (5 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E01, E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: green | cited items: E01, E05
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E05
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E05
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E05
MEMORY PER STEP (lines / tokens / fallback): 1:1/104; 2:2/178; 3:3/255; 4:4/332; 5:5/409; 6:5/409
FINAL MEMORY:
  m1 [src E01] A robot camera keyframe from 00:00-02:00 shows a middle-aged man in a green jacket and jeans standing in an office. He is holding a white object in his right hand. There are two desks with computers, a water cooler, and various office supplies. The room has bookshelves, a whiteboard, and a fan on the wall.
  m2 [src E02] A middle-aged man in a black jacket and jeans is sitting at a desk with a laptop and a cup of coffee. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
  m3 [src E03] A middle-aged man in a black jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
  m4 [src E04] A middle-aged man in a yellow jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.
  m5 [src E05] A middle-aged man in a green jacket and jeans is standing in an office. He is holding a white object in his right hand. There is a water cooler on the floor and a fan on the wall. The room has bookshelves and a whiteboard.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 458 tokens; budget fallbacks 1).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E08, E09, E14, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E08, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E08, E09, E14, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09, E14, E16
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09, E14, E16
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/157; 3:2/157; 4:2/157; 5:2/157; 6:2/157; 7:2/157; 8:3/263; 9:4/369; 10:4/369; 11:4/369; 12:4/369; 13:4/369; 14:5/487; 15:5/487; 16:5/458/budget_evict_oldest; 17:5/458; 18:5/458; 19:5/458; 20:5/458; 21:5/458; 22:5/458
FINAL MEMORY:
  m2 [src E02] A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
  m3 [src E08] Two men are sitting at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
  m4 [src E09] Two men are standing at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
  m5 [src E14] Two men are sitting at a table with a laptop, papers, and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. A trash can is on the floor near the table. A robot camera is positioned in the middle of the room, capturing a view of the floor, a refrigerator, a green chair, and a television. There is a trash can on the floor near the refrigerator.
  m6 [src E16] A person is wearing gloves and is sorting through papers on a metal shelf. There are books and a pen on the shelf. The room appears to be cluttered with papers and other items.
```
