# Node 14 (child of node 12)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 12's strategy, meta harness and evaluation log (`node_0012/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The modifications address three core limitations observed in the evaluation log:

1. **Spatial Precision Enhancement**: By doubling weights for explicit spatial triads (vs. single descriptors), we better preserve crucial relational information demonstrated vital in failed cases like "left of the TV" queries. This aligns with the study stream's higher success rate despite lower token utilization efficiency.

2. **Contextual Robustness**: Adding synonym compression prevents loss of meaning when specific nouns disappear (e.g., maintaining "printer" visibility even if described as "black device"), explaining why the study stream achieved perfect accuracy on equipment identification while others struggled with vague descriptions.

3. **Temporal Reasoning Balance**: Softening validation criteria through cross-scene corroboration allows reconstruction of events when direct recordings fail (as seen in partial successes with indirect spatial inferences), while stricter decay combats the office stream's high false positive rates due to frequent location transitions.

These changes maintain the 512-token constraint while enabling richer reconstructions - particularly important for complex environments requiring simultaneous action-object-spatial reasoning. The implementation preserves backward compatibility with existing compression pipelines but adds explicit bias toward preserving unique spatial signatures proven valuable in real-world interactions.
- Strategy rationale: This strategy optimizes memory reliability by emphasizing spatial precision (via weighting) while balancing detail retention through structured compression. Temporal flexibility accommodates distributed evidence but penalizes outdated data aggressively. Scene-grouped token tracking prevents resource exhaustion, ensuring high-value memories persist despite capacity constraints.
- Change: 1. Clarified spatial weighting tiers (+2x triads, +1x simple mentions)
- Change: 2. Expanded compression to synonym normalization
- Change: 3. Revised temporal validity to permit cross-scene corroboration
- Change: 4. Reduced decay rate (15%/minute) for faster forgetting
- Change: 5. Enhanced citations with metadata (scene ID/time/confidence)
- Change: 6. Introduced granular logging distinctions

## Memory strategy (`3e66ab91ab59`)

```
Prioritize retention of spatially detailed memories via weighted scoring (+2x for explicit spatial triads, +1x for standalone elements). Implement tiered compression: merge spatial duplicates, consolidate object lists, strip non-defining attributes. Use dynamic weighting (×1.5 for action-preposition pairs, ×3 for multi-spatial descriptions). Enforce temporal validity requiring ≥40% coherence or ≥3 corroborating fragments across scenes; apply 15% decay per minute beyond ±3-minute windows. Manage citations with scene IDs, timestamps, and confidence scores ([E19:0.8]). Track token usage per scene group separately. Log critical failures (unique object loss) versus generic term warnings.
```

## Meta harness (`7d5bb16f0daf`)

```
**Revised META HARNESS:**

Enhance semantic density prioritization through weighted scoring: +2x points for explicit spatial triads ("between chair and bookshelf") vs. base weight (default), +1x for singular actions/objects without spatial context. Tiered compression now includes synonym normalization ("bottle → drinking vessel") alongside original rules. Temporal validity requires ≥40% overlap *or* ≥3 corroborating fragments across streams (reducing false abstentions). Decay adjusted to 15% penalty/minute beyond ±3 minutes (±5 originally allowed wider windows but caused over-retention). Citations must include scene ID, temporal bounds, and confidence score ([E19:0.8]). Token management adds parallel eviction tracking - monitor usage per scene group (e.g., all bedroom memories) separately from global pool. Logging upgraded to differentiate critical failures (lost unique objects) from warnings (generic terms like "furniture").

**Key Changes Summary:**
1. Spatial weighting tiers clarified (+2x triads, +1x simple mentions)
2. Compression expanded to synonym grouping
3. Temporal validity softened to allow cross-stream corroboration
4. Decay rate reduced to accelerate forgetting
5. Citation format enriched with metadata
6. Added granular logging categories
```

## Score

**Node score (mean over streams): 0.16** · correct 6/50 · evidence retained 0.5 · abstained 0.84 · budget fallbacks 23

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.2857 | 5 lines, 425 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 6 lines, 466 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.75 | 6 lines, 500 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 4 lines, 512 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 5 lines, 383 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m12 [src E12] Two women are standing in a hallway. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 22:00-24:00 of the video.
m13 [src E13] Two women are standing in a hallway. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 24:00-26:00 of the video.
m14 [src E14] Two women are standing in a bedroom. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 26:00-28:00 of the video.
m15 [src E18] A person is washing dishes in a kitchen. There is a sponge, a steel wool, and a bottle of soap on the counter. The scene is from 34:00-36:00 of the video.
m16 [src E19] Two women are sitting on a bed in a bedroom. They are looking at their phones. There is a laptop on the bed, a glass of milk, and a bag on the bed. The scene is from 36:00-37:14 of the video.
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
m13 [src E14] E14: A woman is standing at a table, holding a phone. Another woman is sitting at the table, writing on a piece of paper. There is a backpack on the couch in the background. No readable text is present in the image.
m14 [src E15] A plastic bag with Chinese text is placed on a white surface. There are coffee stains on the surface.
m15 [src E16] E16: A woman is standing at a table, holding a phone. Another woman is sitting at the table, writing on a piece of paper. There is a backpack on the couch in the background. No readable text is present in the image.
m16 [src E17] E17: Two individuals are in a kitchen. One person is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
m17 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. A roll of paper towels, a knife, a green bottle, and a sponge are visible on the counter. The scene is well-lit with a light fixture in the background. No readable text is present in the image.
m18 [src E19] E19: Two women are standing in a room. One is holding a remote control, and the other is holding a phone. There is a couch with a jacket on it, a chair with a red cushion, a table with a tissue box, and a basketball on the wall. The room is well-lit with a light fixture in the background. No readable text is present in the image.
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
m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
m2 [src E09] A robot camera is positioned in the middle of the living room, capturing the scene. The room has a large TV, blue curtains, and a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
m3 [src E11] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
m4 [src E15] Two women are standing in a living room. One woman is holding a broom, and the other is cleaning a robot camera. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.
m5 [src E16] Two women are standing in a living room. One woman is holding a robot camera, and the other is cleaning it. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.
m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.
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
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Square | `wrong_answer` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Trash can | `wrong_answer` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under the table. The room has a painting on the wall and a door in the background.
m2 [src E02] A robot camera is positioned in the middle of the room, capturing the scene. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The robot camera is likely recording the activities in this room.
m3 [src E09] Two individuals are standing at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
m4 [src E10] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
m5 [src E16] A person is wearing black gloves and is interacting with a metal shelf. There are papers and a pen on the shelf. The background shows a wall with a light switch.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 425 tokens; budget fallbacks 10).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (5 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11, E12, E13, E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E14, E18, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:2/181; 3:3/273; 4:4/365; 5:5/457; 6:6/507; 7:6/504/budget_evict_oldest; 8:6/504/budget_evict_oldest; 9:6/501/budget_evict_oldest; 10:6/499/budget_evict_oldest; 11:6/497/budget_evict_oldest; 12:5/448/budget_evict_oldest; 13:5/449/budget_evict_oldest; 14:5/450/budget_evict_oldest; 15:5/450; 16:5/450; 17:5/450; 18:5/432/budget_evict_oldest; 19:5/425/budget_evict_oldest
FINAL MEMORY:
  m12 [src E12] Two women are standing in a hallway. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 22:00-24:00 of the video.
  m13 [src E13] Two women are standing in a hallway. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 24:00-26:00 of the video.
  m14 [src E14] Two women are standing in a bedroom. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The scene is from 26:00-28:00 of the video.
  m15 [src E18] A person is washing dishes in a kitchen. There is a sponge, a steel wool, and a bottle of soap on the counter. The scene is from 34:00-36:00 of the video.
  m16 [src E19] Two women are sitting on a bed in a bedroom. They are looking at their phones. There is a laptop on the bed, a glass of milk, and a bag on the bed. The scene is from 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 466 tokens; budget fallbacks 11).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E15, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/99; 2:2/180; 3:2/180; 4:3/281; 5:4/368; 6:5/455; 7:5/443/budget_evict_oldest; 8:6/512; 9:5/415/budget_evict_oldest; 10:6/500; 11:6/499/budget_evict_oldest; 12:6/498/budget_evict_oldest; 13:6/497/budget_evict_oldest; 14:6/504/budget_evict_oldest; 15:6/465/budget_evict_oldest; 16:6/456/budget_evict_oldest; 17:6/447/budget_evict_oldest; 18:6/446/budget_evict_oldest; 19:6/466/budget_evict_oldest
FINAL MEMORY:
  m13 [src E14] E14: A woman is standing at a table, holding a phone. Another woman is sitting at the table, writing on a piece of paper. There is a backpack on the couch in the background. No readable text is present in the image.
  m14 [src E15] A plastic bag with Chinese text is placed on a white surface. There are coffee stains on the surface.
  m15 [src E16] E16: A woman is standing at a table, holding a phone. Another woman is sitting at the table, writing on a piece of paper. There is a backpack on the couch in the background. No readable text is present in the image.
  m16 [src E17] E17: Two individuals are in a kitchen. One person is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
  m17 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. A roll of paper towels, a knife, a green bottle, and a sponge are visible on the counter. The scene is well-lit with a light fixture in the background. No readable text is present in the image.
  m18 [src E19] E19: Two women are standing in a room. One is holding a remote control, and the other is holding a phone. There is a couch with a jacket on it, a chair with a red cushion, a table with a tissue box, and a basketball on the wall. The room is well-lit with a light fixture in the background. No readable text is present in the image.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 6 lines / 500 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E11, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (6 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:1/81; 3:1/81; 4:1/81; 5:1/81; 6:1/81; 7:1/81; 8:1/81; 9:2/160; 10:2/160; 11:3/234; 12:3/234; 13:3/234; 14:3/234; 15:4/328; 16:5/420; 17:6/500
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
  m2 [src E09] A robot camera is positioned in the middle of the living room, capturing the scene. The room has a large TV, blue curtains, and a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
  m3 [src E11] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a small table with a book and a remote control. The room is well-lit and appears to be a comfortable space for relaxation.
  m4 [src E15] Two women are standing in a living room. One woman is holding a broom, and the other is cleaning a robot camera. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.
  m5 [src E16] Two women are standing in a living room. One woman is holding a robot camera, and the other is cleaning it. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.
  m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a small table with a book and a remote control. There is a chandelier hanging from the ceiling. The room appears to be well-lit and comfortable.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 512 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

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
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/124; 2:2/252; 3:3/380; 4:4/508; 5:4/512/budget_evict_oldest; 6:4/512/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is a whiteboard on the wall and a bookshelf in the background. The scene is well-lit with natural light.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 383 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, wrong_answer=2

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
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E01, E10, E16
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Trash can | cited items: E01, E09, E10
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
MEMORY PER STEP (lines / tokens / fallback): 1:1/88; 2:2/177; 3:2/177; 4:2/177; 5:2/177; 6:2/177; 7:2/177; 8:2/177; 9:3/251; 10:4/325; 11:4/325; 12:4/325; 13:4/325; 14:4/325; 15:4/325; 16:5/383; 17:5/383; 18:5/383; 19:5/383; 20:5/383; 21:5/383; 22:5/383
FINAL MEMORY:
  m1 [src E01] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under the table. The room has a painting on the wall and a door in the background.
  m2 [src E02] A robot camera is positioned in the middle of the room, capturing the scene. The room has a white floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor and a wall socket visible. The robot camera is likely recording the activities in this room.
  m3 [src E09] Two individuals are standing at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
  m4 [src E10] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can under the table. The room has a painting on the wall and a door in the background.
  m5 [src E16] A person is wearing black gloves and is interacting with a metal shelf. There are papers and a pen on the shelf. The background shows a wall with a light switch.
```
