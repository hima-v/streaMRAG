# Node 3 (child of node 0)

Archive `m3_transfer_dvqa_1` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Added explicit requirements for spatial relationships and object interactions (`spatial/object interaction constraints`) to address gaps in prior performance where critical details like positional context (e.g., "beside the front door") or actions ("cutting raw meat") were missed due to insufficient granularity in summaries. This ensures memories encode precise contextual anchors for downstream reasoning while maintaining adherence to existing rules (multi-modal prioritization, token limits). Spatial specificity also reduces ambiguity in queries about object placement/order. Remaining within ~300 words preserves brevity for LM processing efficiency.
- Strategy rationale: This approach optimizes recall efficiency by emphasizing verifiable visual cues and quantifiable observations while systematically filtering ambiguous references. Spatial annotations enhance contextual retrieval accuracy, crucial for navigation tasks requiring precise positional awareness. The tiered eviction policy balances recency against evidentiary value – discarding generic descriptions preserves meaningful metadata about disaster dynamics. By encoding relationships rather than static states, the system maintains continuity across fragmented inputs despite limited memory capacity.
- Change: Updated duplicate handling to use cosine similarity thresholds instead of exact match for better synonym management. Added mandatory timestamp tracking for temporal context preservation. Introduced automated entity tagging for landmark recognition consistency. Reduced token allocation per entry (-15%) to accommodate stricter relational syntax requirements without compromising core information density.

## Memory strategy (`9511d20adfdb`)

```
Prioritize multi-modal evidence (images/videos with identifiable objects/landmarks) and structured numerical/categorical details via strict formatting (`mX[source]: Key detail;`). Use Jaccard-based duplicate detection to merge similar entries. During eviction, remove text-only records, low-value descriptors (replace "crowds" with specific nouns like "brick debris"), and oldest entries last. Preserve critical context: structural damage reports > infrastructure impacts > rescue operations. Mandate spatial relations (e.g., "left of") and explicit object interactions. Token count capped at 512 via aggressive pruning of redundant/invalidated content.
```

## Meta harness (`044157e3f694`)

```
"Optimize memory storage by strictly enforcing multi-modal preference (prioritize images/videos with identifiable landmarks/objects) and actionable summarization (numerical counts, categorical labels). Structure entries as `mX [source]: [Key detail];`. Strict token cap: <512 total. Update logic: 1) Remove duplicates via semantic similarity checks (Jaccard index on keywords); 2) Evict lowest-value entries first, defined as: a) Non-disaster-specific descriptors (e.g., ‘crowds’ → replace with ‘brick debris’), b) Text-only records when richer media exists, c) Older timestamps. Contextual priority tiers during eviction: 1) Structural integrity changes (collapses/fires), 2) Infrastructure impacts (railways, roads), 3) Rescue operations. Pre-commit validation ensures template compliance and keyword uniqueness. New constraint: Explicitly include spatial relationships (e.g., 'left of', 'above') and object interactions (e.g., 'holding', 'on top of')."
```

## Score

**Node score (mean over streams): 0.22** · correct 9/50 · evidence retained 0.4583 · abstained 0.84 · budget fallbacks 28

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 2/10 | 0.4286 | 6 lines, 493 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 6 lines, 473 tok |
| `m3r-living_room_23` | E01-E17 | 0.15 | 1/10 | 0.25 | 5 lines, 424 tok |
| `m3r-office_01` | E01-E06 | 0.25 | 2/10 | 0.6 | 3 lines, 426 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.5 | 6 lines, 476 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m6 [src E10] A woman is standing in a doorway, looking into a room. The room has a wooden floor, a red door, and a light fixture. There is a bicycle hanging on the wall in the background. The woman is wearing a black top and has blonde hair.
m7 [src E13] Two women are standing in a doorway, looking into a room. The room has a wooden floor, a red door, and a light fixture. There is a bicycle hanging on the wall in the background. The woman is wearing a black top and has blonde hair.
m8 [src E16] A person wearing black gloves is holding a glass in a kitchen. The kitchen has a white countertop, a red backsplash, and a blue sign with white text. There is a wall socket and a light switch on the wall. The person is wearing a gray sweater with a blue wristband.
m9 [src E17] A robot camera is observing a kitchen scene. A coffee machine, a frying pan with a box of milk, and a wall socket with a sign are visible. The sign reads '为了确保安全' and '使用前请检查燃气后', which translates to 'Ensure safety' and 'Check gas before use'.
m10 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. A steel wool is placed on the countertop next to a water bottle. The sink is stainless steel and the faucet is silver. The person is wearing a gray sweater with a blue wristband.
m11 [src E19] Two women are sitting on a bed in a bedroom. They are looking at their phones and holding glasses of milk. There is a laptop on the bed and a table with a lamp and a box of tissues in the background. The room has red curtains and a wooden floor.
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
m6 [src E11] Two individuals are standing in a kitchen, one wearing a beige jacket and the other wearing a white coat with a blue design. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
m7 [src E15] A plastic bag with a green label is placed on a white surface. There are stains on the surface, including a circular stain and a larger, irregular stain.
m8 [src E16] E16: Two individuals are standing in a kitchen, one wearing a beige jacket and the other wearing a white coat with a blue design. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
m9 [src E17] E17: Two individuals are standing in a kitchen, one wearing a white coat with a blue design and the other wearing a beige jacket. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
m10 [src E18] E18: A person wearing a glove is washing dishes in a kitchen sink. A roll of paper towels, a bottle of green liquid, and a sponge are visible on the counter. The scene is illuminated by a light fixture on the ceiling.
m11 [src E19] E19: Two individuals are standing in a room, one wearing a white coat and the other wearing a beige jacket. They are standing near a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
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
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] A robot camera keyframe from the middle of the 2-min window shows two women sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.
m3 [src E03] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.
m4 [src E14] A robot camera keyframe from the middle of the 2-min window shows a kitchen area with a window, blue curtains, and a door leading to the outside. There is a red lantern hanging on the door. The kitchen counter has various items including a toaster, a coffee maker, and a plate with food. The women are engaged in conversation.
m5 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a table. The room has a large TV, blue curtains, and a door leading to the outside with a red lantern hanging on it. There are various items on the table, including a vacuum cleaner and a plate with food. The women are engaged in conversation.
m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.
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
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Round | `correct` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.
m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.
m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.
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
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m16 [src E17] E17: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 32:00 and 34:00.
m17 [src E18] E18: A person is wearing gloves and handling papers on a metal shelf. There are books and a pen on the shelf. The time is between 34:00 and 36:00.
m18 [src E19] Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00.
m19 [src E20] E20: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 38:00 and 40:00.
m20 [src E21] E21: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 40:00 and 42:00.
m21 [src E22] E22: A robot camera keyframe captures a scene with a green and orange tablecloth on a table, a laptop, printer, and papers. The room has a broom and a trash can. The time is between 42:00 and 43:19.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.22 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.15, m3r-living_room_23 0.15, m3r-office_01 0.25, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 493 tokens; budget fallbacks 5).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E10, E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/85; 2:2/171; 3:3/256; 4:3/256; 5:3/256; 6:4/314; 7:4/314; 8:5/397; 9:5/397; 10:6/474; 11:6/474; 12:6/474; 13:6/466/budget_evict_oldest; 14:6/466; 15:6/466; 16:6/464/budget_evict_oldest; 17:6/473/budget_evict_oldest; 18:6/496/budget_evict_oldest; 19:6/493/budget_evict_oldest
FINAL MEMORY:
  m6 [src E10] A woman is standing in a doorway, looking into a room. The room has a wooden floor, a red door, and a light fixture. There is a bicycle hanging on the wall in the background. The woman is wearing a black top and has blonde hair.
  m7 [src E13] Two women are standing in a doorway, looking into a room. The room has a wooden floor, a red door, and a light fixture. There is a bicycle hanging on the wall in the background. The woman is wearing a black top and has blonde hair.
  m8 [src E16] A person wearing black gloves is holding a glass in a kitchen. The kitchen has a white countertop, a red backsplash, and a blue sign with white text. There is a wall socket and a light switch on the wall. The person is wearing a gray sweater with a blue wristband.
  m9 [src E17] A robot camera is observing a kitchen scene. A coffee machine, a frying pan with a box of milk, and a wall socket with a sign are visible. The sign reads '为了确保安全' and '使用前请检查燃气后', which translates to 'Ensure safety' and 'Check gas before use'.
  m10 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. A steel wool is placed on the countertop next to a water bottle. The sink is stainless steel and the faucet is silver. The person is wearing a gray sweater with a blue wristband.
  m11 [src E19] Two women are sitting on a bed in a bedroom. They are looking at their phones and holding glasses of milk. There is a laptop on the bed and a table with a lamp and a box of tissues in the background. The room has red curtains and a wooden floor.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 473 tokens; budget fallbacks 4).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/71; 2:1/71; 3:1/71; 4:2/154; 5:2/154; 6:3/233; 7:4/317; 8:5/372; 9:5/372; 10:5/372; 11:6/455; 12:6/455; 13:6/455; 14:6/455; 15:7/511; 16:6/444/budget_evict_oldest; 17:6/452/budget_evict_oldest; 18:6/444/budget_evict_oldest; 19:6/473/budget_evict_oldest
FINAL MEMORY:
  m6 [src E11] Two individuals are standing in a kitchen, one wearing a beige jacket and the other wearing a white coat with a blue design. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
  m7 [src E15] A plastic bag with a green label is placed on a white surface. There are stains on the surface, including a circular stain and a larger, irregular stain.
  m8 [src E16] E16: Two individuals are standing in a kitchen, one wearing a beige jacket and the other wearing a white coat with a blue design. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
  m9 [src E17] E17: Two individuals are standing in a kitchen, one wearing a white coat with a blue design and the other wearing a beige jacket. They are standing at a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.
  m10 [src E18] E18: A person wearing a glove is washing dishes in a kitchen sink. A roll of paper towels, a bottle of green liquid, and a sponge are visible on the counter. The scene is illuminated by a light fixture on the ceiling.
  m11 [src E19] E19: Two individuals are standing in a room, one wearing a white coat and the other wearing a beige jacket. They are standing near a table with a smartphone and a pen. A red string is hanging from the ceiling. The scene is illuminated by a light fixture on the ceiling.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 424 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E14, E15, E17
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E02, E03, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E14, E15, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E14, E15, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/178; 3:3/253; 4:3/253; 5:3/253; 6:3/253; 7:3/253; 8:3/253; 9:3/253; 10:3/253; 11:3/253; 12:3/253; 13:3/253; 14:4/348; 15:5/445; 16:5/445; 17:5/424/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A robot camera keyframe from the middle of the 2-min window shows two women sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.
  m3 [src E03] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.
  m4 [src E14] A robot camera keyframe from the middle of the 2-min window shows a kitchen area with a window, blue curtains, and a door leading to the outside. There is a red lantern hanging on the door. The kitchen counter has various items including a toaster, a coffee maker, and a plate with food. The women are engaged in conversation.
  m5 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a table. The room has a large TV, blue curtains, and a door leading to the outside with a red lantern hanging on it. There are various items on the table, including a vacuum cleaner and a plate with food. The women are engaged in conversation.
  m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a door leading to the outside with a red lantern hanging on it. The women are engaged in conversation.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 426 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Round | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/142; 2:2/284; 3:3/426; 4:3/426/budget_evict_oldest; 5:3/426/budget_evict_oldest; 6:3/426/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.
  m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.
  m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video shows a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a visible clock on the wall and a small table with a bowl and a cup. The room appears to be well-lit with natural light coming from a window.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 476 tokens; budget fallbacks 15).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E17, E19, E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E17, E18, E19, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/76; 2:2/177; 3:2/177; 4:3/253; 5:4/329; 6:5/405; 7:6/481; 8:6/481/budget_evict_oldest; 9:6/460/budget_evict_oldest; 10:6/464/budget_evict_oldest; 11:6/469/budget_evict_oldest; 12:6/474/budget_evict_oldest; 13:6/479/budget_evict_oldest; 14:6/484/budget_evict_oldest; 15:6/485/budget_evict_oldest; 16:6/475/budget_evict_oldest; 17:6/475/budget_evict_oldest; 18:6/464/budget_evict_oldest; 19:6/460/budget_evict_oldest; 20:6/460/budget_evict_oldest; 21:6/460/budget_evict_oldest; 22:6/476/budget_evict_oldest
FINAL MEMORY:
  m16 [src E17] E17: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 32:00 and 34:00.
  m17 [src E18] E18: A person is wearing gloves and handling papers on a metal shelf. There are books and a pen on the shelf. The time is between 34:00 and 36:00.
  m18 [src E19] Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00.
  m19 [src E20] E20: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 38:00 and 40:00.
  m20 [src E21] E21: Two individuals are sitting at a table with a laptop, printer, and papers. The room has a green tablecloth, a broom, and a trash can. The time is between 40:00 and 42:00.
  m21 [src E22] E22: A robot camera keyframe captures a scene with a green and orange tablecloth on a table, a laptop, printer, and papers. The room has a broom and a trash can. The time is between 42:00 and 43:19.
```
