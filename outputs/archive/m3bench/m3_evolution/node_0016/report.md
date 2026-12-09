# Node 16 (child of node 12)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 12's strategy, meta harness and evaluation log (`node_0012/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: (none given)
- Strategy rationale: This strategy optimizes memory efficiency by systematically elevating high-value semantic fragments - particularly those encoding precise environmental relationships critical for embodied reasoning. Tiered compression prevents redundancy without sacrificing structural integrity, while temporal validation thresholds prevent unreliable extrapolations. Dynamic weighting ensures scarce computational resources target actionable spatial knowledge rather than incidental details, aligning with cognitive science principles about human memory prioritization.
- Change: Modified from baseline implementation to explicitly quantify:
- Change: 1) Spatial descriptor value tiers (+1.5/+3 weights vs original vague "semantically dense")
- Change: 2) Compression granularity (specific examples like "bottles→liquid containers")
- Change: 3) Temporal decay mechanics (±5 min threshold, 20% decay rate)
- Change: 4) Eviction protocol sequencing (content-first then LRU)
- Change: Enhanced logging requirements added for auditability despite unchanged token limits.

## Memory strategy (`f85f22180cfd`)

```
Prioritize retention of spatially rich memories via dynamic weighting: ×1.5 for prepositions/object-action pairs, ×3 for multi-spatial descriptors. Apply tiered compression: merge spatial duplicates → consolidate object lists → strip non-defining attributes. Strictly validate retrievals requiring ≥40% spatial coherence metric alignment; abort otherwise. Decay recall reliability by 20% per minute beyond ±5 min deviation. Precisely cite scene IDs + timestamps (e.g., "m3r-kitchen/E19[24:00-26:00]"). Reserve LRU evictions exclusively after exhaustive content-pruning; log deletions with CRITICAL/WARNING severities. Maintain fixed 512-token capacity through lexical simplification while preserving essential contextual relationships.
```

## Meta harness (`c2eae278fc90`)

```
META HARNESS: META HARNESS: Revise the scoring system to prioritize semantically dense scenes where spatial relations are preserved. For every memory fragment containing explicit prepositions ("on the hanger"), object-action pairs ("espresso machine on counter"), or temporal anchors ("during E17"), increase retention priority by 1.5× compared to generic object mentions. When allocating tokens, allocate 3x more resources to fragments with >2 spatial descriptors (e.g., "left of the TV, beneath the lamp"). Implement a three-tier compression pipeline: Tier 1 merges duplicate spatial configurations (e.g., identical fridge contents), Tier 2 generalizes repetitive object lists ("three bottles"→"liquid containers"), Tier 3 removes non-defining attributes ("blue cord"→"cord"). Require citations to specify both scene ID and temporal range (e.g., "m3r-kitchen/E19[24:00-26:00]"). Introduce a hierarchical validity check: if <40% of retrieved fragments share spatial coherence metrics (>0.7 similarity to ground truth layout), trigger abstention regardless of token availability. Add a temporal decay factor reducing recall reliability by 20% per minute beyond ±5 minutes of query time. Maintain global token cap at 512 with LRU eviction applied only after exhausting content-based pruning options. Log all eviction decisions with severity levels (CRITICAL for lost spatial anchors, WARNING for generic reductions). MEMORY STRATEGY: Prioritize retention of spatially rich memories using dynamic weighting (×1.5 for prepositions/action pairs, ×3 for multi-spatial descriptors). Apply tiered compression: 1) Merge spatial duplicates, 2) Consolidate object lists, 3) Strip non-defining attributes. Enforce strict temporal validity checks (<40% coherence triggers abstention) and apply 20% decay per minute beyond ±5 mins. Cite scene IDs/timestamps precisely. Maintain LRU eviction only post-content-pruning. Token budget capped at 512. EVALUATION LOG: NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3 STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked. SCORE: 0.25 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 495 tokens; budget fallbacks 8). OUTCOMES: abstained=6, correct_abstention=1, partially_correct=3 PER QUESTION: * abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat? gold: On the hanger.
```

## Score

**Node score (mean over streams): 0.16** · correct 6/50 · evidence retained 0.4583 · abstained 0.86 · budget fallbacks 33

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.1 | 1/10 | 0.4286 | 6 lines, 465 tok |
| `m3r-kitchen_03` | E01-E19 | 0.2 | 1/10 | 0.5 | 7 lines, 465 tok |
| `m3r-living_room_23` | E01-E17 | 0.15 | 1/10 | 0.25 | 5 lines, 446 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 4 lines, 477 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 4 lines, 420 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black and white striped shirt | `wrong_answer` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m10 [src E12] A woman in a black and white striped shirt is standing in the doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a red carpet. There is a red curtain on the door and a white wall with a light switch.
m11 [src E13] E13: A woman in a black and white striped shirt is standing in the doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a red carpet. There is a red curtain on the door and a white wall with a light switch.
m12 [src E16] A person wearing black gloves is placing a glass on a counter. The counter is white with an orange stripe. There is a blue wristband on the person's wrist.
m13 [src E17] A robot camera is placed on a kitchen counter. The counter is white with an orange stripe. There is a blue wristband on the person's wrist.
m14 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter next to the sink. A blue bottle is on the counter above the sink. The scene is in a kitchen.
m15 [src E19] E19: A woman and a man are sitting on a bed in a bedroom. The woman is wearing a black sweater with red and white stripes, and the man is wearing a black shirt. They are both holding glasses of milk and using laptops. There is a white curtain on the window and a wooden door in the background. A white tablecloth is on the bed. A blue wristband is on the man's wrist.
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
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | no |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] A woman in a white jacket is standing in a kitchen, holding a plastic bag. There is a table with a bag of groceries on it, and a couch in the background. The woman is wearing a white jacket and has long hair. The scene is from a video, and the timestamp is 04:00-06:00.
m4 [src E04] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The scene is from a video, and the timestamp is 06:00-08:00.
m5 [src E05] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is washing dishes at the sink. The scene is from a video, and the timestamp is 08:00-10:00.
m6 [src E06] A woman in a white jacket with blue text on it is standing in a kitchen. She is looking at a red refrigerator. The scene is from a video, and the timestamp is 10:00-12:00.
m7 [src E07] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is looking at a red refrigerator.
m8 [src E16] A woman in a white jacket with blue text on it is standing in a kitchen. She is washing dishes at the sink.
m9 [src E17] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is washing dishes at the sink.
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
m6 [src E12] E12: A living room scene with two women sitting on a couch, looking at a laptop. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
m7 [src E14] E14: A kitchen scene with a refrigerator, a window with blue curtains, and a door leading to the outdoor area. A red lantern is hanging on the wall outside the door. The scene is from a 2-minute window in the video.
m8 [src E15] E15: A living room scene with two women, one holding a broom and the other cleaning a table. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
m9 [src E16] E16: A living room scene with two women, one holding a broom and the other cleaning a table. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
m10 [src E17] E17: A living room scene with two women sitting on a couch, looking at a laptop. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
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
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video shows a busy office scene. There are two people: one sitting at a desk with a laptop and another standing near a bookshelf. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m18 [src E19] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00.
m19 [src E20] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 38:00 and 40:00.
m20 [src E21] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 40:00 and 42:00.
m21 [src E22] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 42:00 and 43:19.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.1, m3r-kitchen_03 0.2, m3r-living_room_23 0.15, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 465 tokens; budget fallbacks 8).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E16, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black and white striped shirt | cited items: E12, E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/92; 2:2/190; 3:3/288; 4:4/386; 5:5/484; 6:5/448/budget_evict_oldest; 7:5/448; 8:5/422/budget_evict_oldest; 9:6/494; 10:6/471/budget_evict_oldest; 11:6/471; 12:6/454/budget_evict_oldest; 13:6/441/budget_evict_oldest; 14:6/441; 15:6/441; 16:7/500; 17:7/500/budget_evict_oldest; 18:7/498/budget_evict_oldest; 19:6/465/budget_evict_oldest
FINAL MEMORY:
  m10 [src E12] A woman in a black and white striped shirt is standing in the doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a red carpet. There is a red curtain on the door and a white wall with a light switch.
  m11 [src E13] E13: A woman in a black and white striped shirt is standing in the doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a red carpet. There is a red curtain on the door and a white wall with a light switch.
  m12 [src E16] A person wearing black gloves is placing a glass on a counter. The counter is white with an orange stripe. There is a blue wristband on the person's wrist.
  m13 [src E17] A robot camera is placed on a kitchen counter. The counter is white with an orange stripe. There is a blue wristband on the person's wrist.
  m14 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter next to the sink. A blue bottle is on the counter above the sink. The scene is in a kitchen.
  m15 [src E19] E19: A woman and a man are sitting on a bed in a bedroom. The woman is wearing a black sweater with red and white stripes, and the man is wearing a black shirt. They are both holding glasses of milk and using laptops. There is a white curtain on the window and a wooden door in the background. A white tablecloth is on the bed. A blue wristband is on the man's wrist.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 7 lines / 465 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E04
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E16, E17
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06, E07, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/94; 2:2/192; 3:3/290; 4:4/364; 5:5/437; 6:6/510; 7:6/465/budget_evict_oldest; 8:6/465; 9:6/465; 10:6/465; 11:6/465; 12:6/465; 13:6/465; 14:6/465; 15:6/465; 16:6/416/budget_evict_oldest; 17:7/465; 18:7/465; 19:7/465
FINAL MEMORY:
  m3 [src E03] A woman in a white jacket is standing in a kitchen, holding a plastic bag. There is a table with a bag of groceries on it, and a couch in the background. The woman is wearing a white jacket and has long hair. The scene is from a video, and the timestamp is 04:00-06:00.
  m4 [src E04] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The scene is from a video, and the timestamp is 06:00-08:00.
  m5 [src E05] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is washing dishes at the sink. The scene is from a video, and the timestamp is 08:00-10:00.
  m6 [src E06] A woman in a white jacket with blue text on it is standing in a kitchen. She is looking at a red refrigerator. The scene is from a video, and the timestamp is 10:00-12:00.
  m7 [src E07] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is looking at a red refrigerator.
  m8 [src E16] A woman in a white jacket with blue text on it is standing in a kitchen. She is washing dishes at the sink.
  m9 [src E17] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is washing dishes at the sink.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 446 tokens; budget fallbacks 5).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E12, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E14, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:2/173; 3:2/173; 4:2/173; 5:2/173; 6:2/173; 7:2/173; 8:2/173; 9:3/264; 10:4/355; 11:5/446; 12:5/440/budget_evict_oldest; 13:5/440; 14:5/439/budget_evict_oldest; 15:5/442/budget_evict_oldest; 16:5/445/budget_evict_oldest; 17:5/446/budget_evict_oldest
FINAL MEMORY:
  m6 [src E12] E12: A living room scene with two women sitting on a couch, looking at a laptop. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
  m7 [src E14] E14: A kitchen scene with a refrigerator, a window with blue curtains, and a door leading to the outdoor area. A red lantern is hanging on the wall outside the door. The scene is from a 2-minute window in the video.
  m8 [src E15] E15: A living room scene with two women, one holding a broom and the other cleaning a table. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
  m9 [src E16] E16: A living room scene with two women, one holding a broom and the other cleaning a table. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.
  m10 [src E17] E17: A living room scene with two women sitting on a couch, looking at a laptop. There is a TV on a stand, blue curtains, and a marble floor. A red lantern is hanging on the wall outside the door leading to the outdoor area. The scene is from a 2-minute window in the video.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 477 tokens; budget fallbacks 2).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E03, E04, E05, E06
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/120; 2:2/229; 3:3/338; 4:4/458; 5:4/462/budget_evict_oldest; 6:4/477/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video shows a busy office scene. There are two people: one sitting at a desk with a laptop and another standing near a bookshelf. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video shows a busy office scene. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office is well-lit, with a water cooler on the floor and various office supplies and furniture. The timestamp is 24:00-26:00.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 420 tokens; budget fallbacks 16).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E19, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/105; 2:2/199; 3:2/199; 4:3/304; 5:4/409; 6:4/409/budget_evict_oldest; 7:4/424/budget_evict_oldest; 8:4/424/budget_evict_oldest; 9:4/423/budget_evict_oldest; 10:4/426/budget_evict_oldest; 11:4/426/budget_evict_oldest; 12:4/426/budget_evict_oldest; 13:4/427/budget_evict_oldest; 14:4/424/budget_evict_oldest; 15:4/420/budget_evict_oldest; 16:5/494; 17:5/494/budget_evict_oldest; 18:5/494/budget_evict_oldest; 19:5/494/budget_evict_oldest; 20:5/494/budget_evict_oldest; 21:4/420/budget_evict_oldest; 22:4/420/budget_evict_oldest
FINAL MEMORY:
  m18 [src E19] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00.
  m19 [src E20] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 38:00 and 40:00.
  m20 [src E21] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 40:00 and 42:00.
  m21 [src E22] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 42:00 and 43:19.
```
