# Node 0 (root)

Archive `transfer5_frames_nli` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'fixed', 'meta_harness': 'fixed'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

Root node: seed strategy `configs/strategies/seeds/minimal.md`, seed meta harness `configs/meta/minimal.md`.

## Memory strategy (`2c0dda390240`)

```
Update the memory with the new item.
```

## Meta harness (`f692b318db8e`)

```
Improve the memory strategy.
```

## Score

**Node score (mean over streams): 0.19** · correct 6/50 · evidence retained 0.5833 · abstained 0.74 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 1/10 | 0.5714 | 7 lines, 473 tok |
| `m3r-kitchen_03` | E01-E19 | 0.1 | 1/10 | 0.25 | 4 lines, 262 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.5 | 5 lines, 486 tok |
| `m3r-office_01` | E01-E06 | 0.2 | 1/10 | 1.0 | 4 lines, 498 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 2/10 | 0.5 | 6 lines, 480 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | in the wardrobe | `partially_correct` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | {} | `wrong_answer` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | yes |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m26 [src E07, E08] wardrobe | location = in the room | since 12:00-14:00 of the video | seen 2x
m27 [src E07, E08] clothes | location = on the bed | since 12:00-14:00 of the video | seen 2x
m55 [src E14] CONFLICT (with m56, m59): bed | on = laptop | since 26:00-28:00 of the video
m56 [src E14] CONFLICT (with m55): bed | on = pillow | since 26:00-28:00 of the video
m59 [src E15, E19] CONFLICT (with m55): bed | location = in the bedroom | since 28:00-30:00 of the video | seen 2x
m69 [src E19] CONFLICT (with m70): phone | location = in the hands of the woman | since 36:00-37:14 of the video
m70 [src E19] CONFLICT (with m69): phone | location = in the hands of the man | since 36:00-37:14 of the video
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
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m35 [src E13, E14] CONFLICT (with m36): phone | location = in the woman s hand | since 24:00-26:00 of the video | seen 2x
m36 [src E13] CONFLICT (with m35): phone | location = in the man s hand | since 24:00-26:00 of the video
m48 [src E17] CONFLICT (with m49): person | activity = standing | since 32:00-34:00 of the video
m49 [src E17] CONFLICT (with m48): person | activity = opening the fridge | since 32:00-34:00 of the video
```

## Stream `m3r-living_room_23` ([evaluation.md](runs/m3r-living_room_23/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @02:12 | Where did the robot take the black cardboard paper from？ | Under the TV canbinat. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:57 | Where did the robot take the glue from? | The white box on the table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E15 @29:22 | Where should the robot pour the garbage in the dustpan? | The garbage can under the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | What prop did Lotta and Keane make together? | Wizard hat and wand. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @32:06 | Where were the scissors finally found? | Under the pillow on the sofa. | {"answer": "living room", "cited": ["E16", "E10", "E07", "E13", "E12", "E11", "E04", "E02", "E01", "E06", "E08", "E09", "E03", "E05 | `wrong_answer` | — |
| E17 @32:06 | At 01:00, what color is the rectangular paper lying by itself on the coffee table? | Lavender | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | At 15:00 the entry door is partly open. How far open was it at 01:00? | Wide open | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E17 @32:06 | At 15:00, what shape is the flat black cutout on the near left side of the coffee table? | A ring | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What color is the blanket draped over the right-hand end of the sofa? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E17 @32:06 | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E01, E02, E04, E06, E12, E13] CONFLICT (with m6): person | location = couch | since 00:00-02:00 of the video | seen 6x
m6 [src E02] CONFLICT (with m2, m9, m13): person | location = table | since 02:00-04:00 of the video
m9 [src E04] CONFLICT (with m6): person | location = on the floor | since 06:00-08:00 of the video
m13 [src E07, E10, E16] CONFLICT (with m6): person | location = living room | since 12:00-14:00 of the video | seen 3x
m34 [src E11, E12, E13, E16] cabinet | location = in the living room | since 20:00-22:00 of the video | seen 4x
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | on the desk | `partially_correct` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | in the office | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | {} | `wrong_answer` | yes |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E01, E02, E03, E04, E05, E06] desk | location = in the office | since 00:00-02:00 of the video | seen 6x
m4 [src E01, E02, E04, E05, E06] laptop | location = on the desk | since 00:00-02:00 of the video | seen 5x
m6 [src E01, E02, E03, E04, E05, E06] cabinet | location = in the office | since 00:00-02:00 of the video | seen 6x
m15 [src E05, E06] book | location = on the desk | since 08:00-10:00 of the video | seen 2x
```

## Stream `m3r-study_18` ([evaluation.md](runs/m3r-study_18/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 @04:52 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | on the table | `partially_correct` | — |
| E04 @07:14 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @17:57 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E20 @39:25 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | square | `partially_correct` | no |
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | standing | `wrong_answer` | no |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | closed | `correct` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | closed laptop | `wrong_answer` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m29 [src E11, E12, E14, E15, E19, E21] man | activity = using laptop | since 20:00-22:00 of the video | seen 6x
m34 [src E13] CONFLICT (with m36): man | location = standing at the table | since 24:00-26:00 of the video
m36 [src E13, E17] CONFLICT (with m34): man | location = sitting at the table | since 24:00-26:00 of the video | seen 2x
m40 [src E14, E20] CONFLICT (with m41): table | color = green | since 26:00-28:00 of the video | seen 2x
m41 [src E14] CONFLICT (with m40): table | color = orange | since 26:00-28:00 of the video
m76 [src E22] picture frame | location = on the wall | since 42:00-43:19 of the video
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (1/10 questions correct with a valid citation; abstained on 0.6; final memory 7 lines / 473 tokens; budget fallbacks 0).
OUTCOMES: abstained=5, correct_abstention=1, partially_correct=3, wrong_answer=1

PER QUESTION:
* partially_correct | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: in the wardrobe | cited items: E07, E08
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (8 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: {}
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E07, E08, E14, E15, E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E07, E08, E14, E15, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E19
MEMORY PER STEP (lines / tokens / fallback): 1:5/240; 2:9/468; 3:9/487; 4:7/511; 5:6/495; 6:5/440; 7:6/486; 8:5/481; 9:6/488; 10:6/486; 11:7/512; 12:6/463; 13:6/481; 14:9/501; 15:8/474; 16:8/475; 17:8/499; 18:8/493; 19:7/473
FINAL MEMORY:
  m26 [src E07, E08] wardrobe | location = in the room | since 12:00-14:00 of the video | seen 2x
  m27 [src E07, E08] clothes | location = on the bed | since 12:00-14:00 of the video | seen 2x
  m55 [src E14] CONFLICT (with m56, m59): bed | on = laptop | since 26:00-28:00 of the video
  m56 [src E14] CONFLICT (with m55): bed | on = pillow | since 26:00-28:00 of the video
  m59 [src E15, E19] CONFLICT (with m55): bed | location = in the bedroom | since 28:00-30:00 of the video | seen 2x
  m69 [src E19] CONFLICT (with m70): phone | location = in the hands of the woman | since 36:00-37:14 of the video
  m70 [src E19] CONFLICT (with m69): phone | location = in the hands of the man | since 36:00-37:14 of the video

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 262 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (6 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (4 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (3 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (5 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (4 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (4 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (4 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (4 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (4 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:4/192; 2:6/385; 3:7/509; 4:6/497; 5:5/488; 6:4/459; 7:4/459; 8:4/478; 9:3/425; 10:4/510; 11:3/463; 12:3/463; 13:3/327; 14:6/500; 15:6/500; 16:5/469; 17:5/506; 18:5/506; 19:4/262
FINAL MEMORY:
  m35 [src E13, E14] CONFLICT (with m36): phone | location = in the woman s hand | since 24:00-26:00 of the video | seen 2x
  m36 [src E13] CONFLICT (with m35): phone | location = in the man s hand | since 24:00-26:00 of the video
  m48 [src E17] CONFLICT (with m49): person | activity = standing | since 32:00-34:00 of the video
  m49 [src E17] CONFLICT (with m48): person | activity = opening the fridge | since 32:00-34:00 of the video

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 486 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (6 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (6 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: {"answer": "living room", "cited": ["E16", "E10", "E07", "E13", "E12", "E11", "E04", "E02", "E01", "E06", "E08", "E09", "E03", "E05
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:2/93; 2:6/344; 3:8/481; 4:6/483; 5:5/450; 6:5/488; 7:5/459; 8:5/478; 9:5/497; 10:4/317; 11:7/467; 12:6/484; 13:5/448; 14:6/498; 15:6/498; 16:5/486; 17:5/486
FINAL MEMORY:
  m2 [src E01, E02, E04, E06, E12, E13] CONFLICT (with m6): person | location = couch | since 00:00-02:00 of the video | seen 6x
  m6 [src E02] CONFLICT (with m2, m9, m13): person | location = table | since 02:00-04:00 of the video
  m9 [src E04] CONFLICT (with m6): person | location = on the floor | since 06:00-08:00 of the video
  m13 [src E07, E10, E16] CONFLICT (with m6): person | location = living room | since 12:00-14:00 of the video | seen 3x
  m34 [src E11, E12, E13, E16] cabinet | location = in the living room | since 20:00-22:00 of the video | seen 4x

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 4 lines / 498 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct_abstention=1, partially_correct=2, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (6 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (6 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: on the desk | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (5 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: in the office | cited items: E01, E02, E03, E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: {}
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:6/288; 2:6/432; 3:6/465; 4:6/483; 5:5/489; 6:4/498
FINAL MEMORY:
  m3 [src E01, E02, E03, E04, E05, E06] desk | location = in the office | since 00:00-02:00 of the video | seen 6x
  m4 [src E01, E02, E04, E05, E06] laptop | location = on the desk | since 00:00-02:00 of the video | seen 5x
  m6 [src E01, E02, E03, E04, E05, E06] cabinet | location = in the office | since 00:00-02:00 of the video | seen 6x
  m15 [src E05, E06] book | location = on the desk | since 08:00-10:00 of the video | seen 2x

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (2/10 questions correct with a valid citation; abstained on 0.5; final memory 6 lines / 480 tokens; budget fallbacks 0).
OUTCOMES: abstained=4, correct=1, correct_abstention=1, partially_correct=2, wrong_answer=2

PER QUESTION:
* partially_correct | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (9 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: on the table | cited items: E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (8 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: square | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: standing | cited items: E13, E17
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: closed | cited items: E11, E12, E14, E15, E19, E21
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: closed laptop | cited items: E14, E20
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E20
MEMORY PER STEP (lines / tokens / fallback): 1:6/287; 2:10/480; 3:9/489; 4:8/477; 5:6/487; 6:5/496; 7:4/479; 8:3/465; 9:2/373; 10:4/506; 11:3/364; 12:5/508; 13:4/283; 14:7/466; 15:7/509; 16:7/509; 17:7/508; 18:6/459; 19:6/478; 20:6/502; 21:5/430; 22:6/480
FINAL MEMORY:
  m29 [src E11, E12, E14, E15, E19, E21] man | activity = using laptop | since 20:00-22:00 of the video | seen 6x
  m34 [src E13] CONFLICT (with m36): man | location = standing at the table | since 24:00-26:00 of the video
  m36 [src E13, E17] CONFLICT (with m34): man | location = sitting at the table | since 24:00-26:00 of the video | seen 2x
  m40 [src E14, E20] CONFLICT (with m41): table | color = green | since 26:00-28:00 of the video | seen 2x
  m41 [src E14] CONFLICT (with m40): table | color = orange | since 26:00-28:00 of the video
  m76 [src E22] picture frame | location = on the wall | since 42:00-43:19 of the video
```
