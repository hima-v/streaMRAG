# Node 2 (child of node 0)

Archive `m3_transfer_dvqa_1` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised meta-harness tightens critical constraints while preserving core principles. Key modifications include:
1) Added explicit token limit enforcement (<512) to prevent resource exhaustion during pre-validation.
2) Formalized contextual priority tiers into a rigid hierarchy (structural > infrastructure > rescue) to guide deterministic evictions.
3) Strengthened duplicate detection by specifying semantic similarity methods (e.g., Jaccard index thresholds) rather than leaving implementation ambiguous.
4) Introduced mandatory keyword uniqueness validation to eliminate lexical redundancies that could bypass semantic checks.
These refinements address observed failures where token overflow occurred despite nominal budget adherence and vague descriptors persisted due to loose eviction criteria. For example, in the study room scenario (m3r-study_18), stricter keyword filtering might have prevented the retention of redundant descriptions like "robot camera in middle of room" across multiple steps. Additionally, explicitly ranking contextual priorities would have elevated evacuation-related entries over generic spatial details in disaster scenarios, improving recall accuracy.
- Strategy rationale: This approach optimizes recall accuracy while managing cognitive load. Multi-modal prioritization ensures critical visual context persists (e.g., identifying objects enables spatial reasoning). Actionable details reduce ambiguity during QA. Token efficiency prevents overload - 512-token cap requires aggressive pruning. Contextual eviction preserves mission-critical disaster info (structural collapses matter more than generic crowds). Precision rules minimize hallucination risks.
- Change: Updated to stricter token enforcement per system constraints. Added explicit examples for clarity (e.g., "brick debris" vs "crowds"). Emphasized citation alignment for evaluation transparency. Streamlined formatting guidelines for LM readability while maintaining core principles.

## Memory strategy (`35cc8119c561`)

```
Prioritize multi-modal evidence (images/videos with identifiable landmarks/objects) and actionable summaries (numerical counts, categorical labels) using the `mX [source]: [Key detail]` format. Strictly enforce <512 tokens via duplicate removal (semantic similarity checks on keywords), contextual priority-based eviction (structural > infrastructure > rescue), and precision mandates (reject vague terms like "destroyed"). Validate pre-commit for template compliance, keyword uniqueness, and token limits.
```

## Meta harness (`cacd75cc604c`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];`. Update logic: 1) Remove duplicates via semantic similarity checks (e.g., Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., “crowds” → “brick debris”), b) Text-only records when richer media exists, c) Older timestamps. Contextual priority tiers during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Pre-commit validation ensures template compliance, keyword uniqueness, and token limits (<512 total)."
```

## Score

**Node score (mean over streams): 0.17** · correct 6/50 · evidence retained 0.4583 · abstained 0.86 · budget fallbacks 26

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.15 | 1/10 | 0.4286 | 7 lines, 505 tok |
| `m3r-kitchen_03` | E01-E19 | 0.2 | 1/10 | 0.5 | 6 lines, 490 tok |
| `m3r-living_room_23` | E01-E17 | 0.15 | 1/10 | 0.0 | 4 lines, 478 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.8 | 5 lines, 490 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 6 lines, 474 tok |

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
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E06] Two people are sitting on a bed in a bedroom. One person is wearing black gloves and typing on a laptop. The laptop is on a bed with a checkered blanket. There is a wooden wardrobe, a clock, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.
m5 [src E09] A person is sitting on a bed in a bedroom. The room has a wooden door and a curtain. The person is wearing black pants and a black shirt. There is a wooden wardrobe, a clock, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.
m6 [src E10] A person is standing in a doorway, facing a bedroom. The room has a wooden door, a light fixture, and a wall socket. The person is wearing a black shirt and black pants.
m7 [src E13] Two women are standing in a doorway, looking at their phones. One woman is holding a white handbag. The room has a wooden door and a light fixture. The women are wearing black clothing.
m8 [src E16] A person wearing black gloves is standing in a doorway, facing a room with a wooden door and a light fixture. The person is wearing a black shirt and black pants.
m9 [src E17] A robot camera is standing in a doorway, facing a room with a wooden door and a light fixture. The robot is wearing a black shirt and black pants.
m10 [src E19] Two people are sitting on a bed in a bedroom. One person is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a curtain, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.
```

## Stream `m3r-kitchen_03` ([evaluation.md](runs/m3r-kitchen_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:58 | In which section of the silver fridge did the robot put the broccoli? | In the fruit section of the silver fridge. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E08 @14:38 | Where does the robot put the milk? | In the cooling section. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:17 | Where does the robot get the seasoning bottle from? | In the cabinet. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E13 @25:19 | Where did the robot get the notebook for recording the shopping list from? | On the table with the pen holder. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @33:46 | Where did the robot throw the expired ingredients? | The dust bin | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @36:53 | Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting? | Raw meat. | meat | `partially_correct` | no |
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E05] Two individuals are in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
m5 [src E07] A robot camera keyframe from 12:00-14:00 shows two individuals in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
m6 [src E08] A robot camera keyframe from 14:00-16:00 shows two individuals in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
m7 [src E15] A plastic bag is on the floor, with some stains. The image is from the middle of a 2-minute window.
m8 [src E18] A person wearing gloves is washing dishes in a kitchen sink. A roll of paper towels and a bottle of green liquid are on the counter. The image is from the middle of a 2-minute window.
m9 [src E19] Two individuals are standing in a kitchen. One person is holding a remote control, while the other is holding a phone. The room has a couch, a table with a tissue box, and a chair. There is a basketball on the wall and a red decoration on the wall. The image is from the middle of a 2-minute window.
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
| E17 @32:06 | At 15:00 the entry door is partly open. How far open was it at 01:00? | Wide open | PARTIALLY_OPEN | `partially_correct` | no |
| E17 @32:06 | At 15:00, what shape is the flat black cutout on the near left side of the coffee table? | A ring | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows two women sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows two women sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
m6 [src E06] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
m7 [src E15] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a table with a duster. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The room is decorated with a red and gold decoration on the wall.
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
m2 [src E02] A robot camera keyframe from 02:00-04:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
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
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Sitting | `correct` | no |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Closed | `wrong_answer` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m17 [src E17] At 32:00-34:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 32:00 and 34:00.
m18 [src E18] At 34:00-36:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 34:00 and 36:00.
m19 [src E19] At 36:00-38:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 36:00 and 38:00.
m20 [src E20] At 38:00-40:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 38:00 and 40:00.
m21 [src E21] At 40:00-42:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 40:00 and 42:00.
m22 [src E22] At 42:00-43:19, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 42:00 and 43:19.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.2, m3r-living_room_23 0.15, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 505 tokens; budget fallbacks 3).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E09, E10, E13, E16, E17, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/82; 2:2/165; 3:3/247; 4:3/247; 5:3/247; 6:4/339; 7:4/339; 8:4/339; 9:5/428; 10:6/491; 11:6/491; 12:6/491; 13:6/473/budget_evict_oldest; 14:6/473; 15:6/473; 16:6/448/budget_evict_oldest; 17:7/504; 18:7/504; 19:7/505/budget_evict_oldest
FINAL MEMORY:
  m4 [src E06] Two people are sitting on a bed in a bedroom. One person is wearing black gloves and typing on a laptop. The laptop is on a bed with a checkered blanket. There is a wooden wardrobe, a clock, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.
  m5 [src E09] A person is sitting on a bed in a bedroom. The room has a wooden door and a curtain. The person is wearing black pants and a black shirt. There is a wooden wardrobe, a clock, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.
  m6 [src E10] A person is standing in a doorway, facing a bedroom. The room has a wooden door, a light fixture, and a wall socket. The person is wearing a black shirt and black pants.
  m7 [src E13] Two women are standing in a doorway, looking at their phones. One woman is holding a white handbag. The room has a wooden door and a light fixture. The women are wearing black clothing.
  m8 [src E16] A person wearing black gloves is standing in a doorway, facing a room with a wooden door and a light fixture. The person is wearing a black shirt and black pants.
  m9 [src E17] A robot camera is standing in a doorway, facing a room with a wooden door and a light fixture. The robot is wearing a black shirt and black pants.
  m10 [src E19] Two people are sitting on a bed in a bedroom. One person is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a curtain, and a door in the background. The room has a wooden floor and a bed with a wooden headboard.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 490 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E05, E07, E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E07, E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E07, E08, E15, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/98; 2:2/178; 3:2/178; 4:3/278; 5:4/360; 6:4/360; 7:5/460; 8:5/462/budget_evict_oldest; 9:5/462; 10:5/462; 11:5/462; 12:5/462; 13:5/462; 14:5/462; 15:6/511; 16:6/511; 17:6/511; 18:6/497/budget_evict_oldest; 19:6/490/budget_evict_oldest
FINAL MEMORY:
  m4 [src E05] Two individuals are in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
  m5 [src E07] A robot camera keyframe from 12:00-14:00 shows two individuals in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
  m6 [src E08] A robot camera keyframe from 14:00-16:00 shows two individuals in a kitchen. One person is cutting meat on a cutting board, while the other is standing near a table with a backpack on it. The room has a couch, a mirror, and a trash can. The image is from the middle of a 2-minute window.
  m7 [src E15] A plastic bag is on the floor, with some stains. The image is from the middle of a 2-minute window.
  m8 [src E18] A person wearing gloves is washing dishes in a kitchen sink. A roll of paper towels and a bottle of green liquid are on the counter. The image is from the middle of a 2-minute window.
  m9 [src E19] Two individuals are standing in a kitchen. One person is holding a remote control, while the other is holding a phone. The room has a couch, a table with a tissue box, and a chair. There is a basketball on the wall and a red decoration on the wall. The image is from the middle of a 2-minute window.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 478 tokens; budget fallbacks 3).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E04, E05, E06, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E15
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/124; 2:2/229; 3:3/334; 4:4/466; 5:4/474/budget_evict_oldest; 6:4/480/budget_evict_oldest; 7:4/480; 8:4/480; 9:4/480; 10:4/480; 11:4/480; 12:4/480; 13:4/480; 14:4/480; 15:4/478/budget_evict_oldest; 16:4/478; 17:4/478
FINAL MEMORY:
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows two women sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
  m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows two women sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
  m6 [src E06] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The women are wearing casual clothing and appear to be engaged in a conversation. There is a large stuffed animal on the couch next to them. The room is decorated with a red and gold decoration on the wall.
  m7 [src E15] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a table with a duster. The room has a large TV, blue curtains, and a marble floor. The door is open, leading to a courtyard with a red lantern and a stone pillar. The room is decorated with a red and gold decoration on the wall.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 490 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (5 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05, E06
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/119; 2:2/217; 3:3/315; 4:4/413; 5:5/511; 6:5/490/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A robot camera keyframe from 02:00-04:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
  m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
  m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.
  m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video shows two people working on laptops in an office. The office has wooden furniture, including desks, cabinets, and a bookshelf. There is a water cooler on the floor. The room appears to be a typical office setting with various office supplies and equipment.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 474 tokens; budget fallbacks 16).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Closed | cited items: E20
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/77; 2:2/141; 3:3/205; 4:4/282; 5:5/359; 6:6/436; 7:6/436/budget_evict_oldest; 8:6/449/budget_evict_oldest; 9:6/463/budget_evict_oldest; 10:6/465/budget_evict_oldest; 11:6/467/budget_evict_oldest; 12:6/469/budget_evict_oldest; 13:6/471/budget_evict_oldest; 14:6/473/budget_evict_oldest; 15:6/474/budget_evict_oldest; 16:6/474/budget_evict_oldest; 17:6/474/budget_evict_oldest; 18:6/474/budget_evict_oldest; 19:6/474/budget_evict_oldest; 20:6/474/budget_evict_oldest; 21:6/474/budget_evict_oldest; 22:6/474/budget_evict_oldest
FINAL MEMORY:
  m17 [src E17] At 32:00-34:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 32:00 and 34:00.
  m18 [src E18] At 34:00-36:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 34:00 and 36:00.
  m19 [src E19] At 36:00-38:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 36:00 and 38:00.
  m20 [src E20] At 38:00-40:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 38:00 and 40:00.
  m21 [src E21] At 40:00-42:00, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 40:00 and 42:00.
  m22 [src E22] At 42:00-43:19, a robot camera is positioned in the middle of the room, capturing a view of the floor and a television. The time is between 42:00 and 43:19.
```
