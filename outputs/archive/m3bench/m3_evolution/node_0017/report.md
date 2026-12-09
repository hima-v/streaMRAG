# Node 17 (child of node 12)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 12's strategy, meta harness and evaluation log (`node_0012/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Modifications enhance focus on actionable spatial-temporal context while addressing evaluation shortcomings. Key changes:

1. **Multi-Modal Prioritization**: Explicitly values action-object relationships critical for robotics tasks (e.g., tracking ingredient preparation). Addresses issues like failing to cite milk locations despite proximity to fridge interactions.

2. **Scene-Specific Compression Thresholds**: Prevents loss of functional details in high-stakes environments (kitchens) while optimizing storage elsewhere (bedrooms). Explains partial credit failures due to discarded contextual cues (e.g., missing coffee stains affecting drink identification).

3. **Object Permanence Validation**: Forces verification against recent timestamps, mitigating errors from outdated assumptions (critical for E06's wrong answer about table shapes changing).

4. **Viewpoint Consistency Requirements**: Ensures retrieval accounts for camera perspective shifts, explaining why hallway queries failed despite sufficient spatial data.

These adjustments target the observed pattern of spatial coherence gaps and misplaced abstractions in current results, particularly improving performance on environment-dependent queries through systematic bias toward verifiable, multi-modal records.
- Strategy rationale: This strategy emphasizes retaining critical contextual details while systematically compressing redundant information. Dynamic weighting ensures meaningful spatial relationships persist despite constraints, with special handling for environments requiring different granularities. Temporal controls prevent outdated data contamination, while strict citation requirements enforce traceability. Multi-modal integration improves interpretation accuracy for complex scenarios.
- Change: Added explicit multi-modal preference hierarchy
- Change: Enhanced temporal decay mechanics with hour-based penalties
- Change: Introduced viewpoint consistency requirements
- Change: Refined scene-specific compression parameters
- Change: Strengthened object permanence validation mandates
- Change: Updated token allocation rules for spatial complexity tiers
- Change: Improved eviction logging specificity

## Memory strategy (`fb62687b13b5`)

```
Prioritize semantic density through weighted retention rules (×1.5 for prepositions/actions, ×3 for multi-descriptor fragments). Implement three-tier compression: merge spatial duplicates, consolidate object lists, strip non-defining attributes. Allocate 3x token capacity to complex spatial configurations. Enforce temporal validity checks (<40% coherence triggers abstention) and 20%/minute decay beyond ±5 minutes. Require precise citations with scene IDs/timestamps and object permanence validation. Use multi-modal preferences for action+description combinations. Scene-specific compression applies granularity adjustments (kitchens -20%, offices filter decor, bedrooms keep furniture). Maintain 512-token limit with LRU eviction post-content pruning. Log evictions by severity.
```

## Meta harness (`203633d4ec60`)

```
Revise the scoring system to prioritize semantically dense scenes where spatial relations are preserved. For every memory fragment containing explicit prepositions ("on the hanger"), object-action pairs ("espresso machine on counter"), or temporal anchors ("during E17"), increase retention priority by 1.5× compared to generic object mentions. When allocating tokens, allocate 3x more resources to fragments with >2 spatial descriptors (e.g., "left of the TV, beneath the lamp"). Implement a three-tier compression pipeline: Tier 1 merges duplicate spatial configurations (e.g., identical fridge contents), Tier 2 generalizes repetitive object lists ("three bottles"→"liquid containers"), Tier 3 removes non-defining attributes ("blue cord"→"cord"). Require citations to specify both scene ID and temporal range (e.g., "m3r-kitchen/E19[24:00-26:00]"). Introduce a hierarchical validity check: if <40% of retrieved fragments share spatial coherence metrics (>0.7 similarity to ground truth layout), trigger abstention regardless of token availability. Add a temporal decay factor reducing recall reliability by 20% per minute beyond ±5 minutes of query time. Maintain global token cap at 512 with LRU eviction applied only after exhausting content-based pruning options. Log all eviction decisions with severity levels (CRITICAL for lost spatial anchors, WARNING for generic reductions).

Add explicit preference for **multi-modal** memory entries combining visual descriptions with **action sequences** (e.g., "robot arm pouring milk into fridge → cooling compartment") when resolving ambiguous queries. Penalize citations referencing objects mentioned in fewer than 3 prior steps unless explicitly anchored via spatial relations. Introduce **scene-specific compression thresholds**: for kitchens reduce object granularity by 20%, for offices preserve functional zones but drop decorative elements, for bedrooms retain furniture but discard transient items like clothes. Extend temporal decay to penalize references older than 2 hours by 30% confidence score reduction. Require citations to include both **object permanence validation** (e.g., "still present at E19[36:00]") and **viewpoint consistency** (camera angle relative to object position).
```

## Score

**Node score (mean over streams): 0.19** · correct 7/50 · evidence retained 0.3333 · abstained 0.86 · budget fallbacks 44

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.1429 | 5 lines, 453 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 6 lines, 444 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.0 | 4 lines, 471 tok |
| `m3r-office_01` | E01-E06 | 0.2 | 1/10 | 0.6 | 3 lines, 447 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.5 | 4 lines, 432 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m13 [src E13] Two women are standing in a hallway. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 24:00-26:00 of the video.
m14 [src E14] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 26:00-28:00 of the video.
m15 [src E16] Two women are standing in a kitchen. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 30:00-32:00 of the video.
m16 [src E18] A person is washing dishes in a kitchen sink. There is a steel wool on the counter and a bottle of blue liquid on the sink. The scene is from 34:00-36:00 of the video.
m17 [src E19] Two women are sitting on a bed in a bedroom. They are using a laptop and holding a glass of milk. There is a bed with a white sheet, a nightstand with a lamp, and a small table with a box and a book. The scene is from 36:00-37:14 of the video.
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
m13 [src E14] E14: Two individuals are in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
m14 [src E15] E15: A plastic bag with readable text 'LIGHT SAUCE' is placed on a white surface. There are coffee stains on the surface.
m15 [src E16] E16: A person wearing a jacket with the text 'Villa del To Fisso' is standing in a kitchen. There is a white surface with a plastic bag and a coffee maker on it. The kitchen has red cabinets and a stove. No readable text is present in the image.
m16 [src E17] E17: Two individuals are in a kitchen. One person is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
m17 [src E18] E18: A person wearing black gloves is washing dishes in a kitchen sink. A roll of paper towels, a knife, a green bottle, and a sponge are visible on the counter. No readable text is present in the image.
m18 [src E19] E19: Two individuals are in a room with a ping pong table, a couch, and a chair. A tissue box is on the table. No readable text is present in the image.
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
m3 [src E05] Two women are sitting on a couch in a living room. They are engaged in a conversation. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. The women are engaged in a conversation.
m4 [src E10] A robot camera is keyframing a middle of a 2-minute window from 18:00-20:00 of the video. The scene shows a living room with a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.
m5 [src E11] Two women are sitting on a couch in a living room. They are engaged in a conversation. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.
m6 [src E15] Two women are cleaning the living room. One woman is sweeping the floor with a broom, while the other is dusting a coffee table with a duster. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.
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
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 06:00-08:00.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 08:00-10:00.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 10:00-11:05.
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
m19 [src E19] E19: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 36:00-38:00 of the video.
m20 [src E20] E20: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 38:00-40:00 of the video.
m21 [src E21] E21: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 40:00-42:00 of the video.
m22 [src E22] E22: A robot camera is keyframing a 2-minute window. The scene shows a metal shelving unit with various items on it, including a stack of books, a notebook, a pen, and a red pen. The timestamp is 42:00-43:19 of the video.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 453 tokens; budget fallbacks 12).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08, E09, E10, E11
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (5 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E16, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E14, E16, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/93; 2:2/192; 3:3/285; 4:4/378; 5:5/471; 6:5/471/budget_evict_oldest; 7:5/466/budget_evict_oldest; 8:5/467/budget_evict_oldest; 9:5/468/budget_evict_oldest; 10:5/470/budget_evict_oldest; 11:5/472/budget_evict_oldest; 12:5/473/budget_evict_oldest; 13:5/474/budget_evict_oldest; 14:5/475/budget_evict_oldest; 15:5/475; 16:5/475/budget_evict_oldest; 17:5/475; 18:5/453/budget_evict_oldest; 19:5/453/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] Two women are standing in a hallway. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 24:00-26:00 of the video.
  m14 [src E14] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 26:00-28:00 of the video.
  m15 [src E16] Two women are standing in a kitchen. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a small table with books and a cup in the room. The scene is from 30:00-32:00 of the video.
  m16 [src E18] A person is washing dishes in a kitchen sink. There is a steel wool on the counter and a bottle of blue liquid on the sink. The scene is from 34:00-36:00 of the video.
  m17 [src E19] Two women are sitting on a bed in a bedroom. They are using a laptop and holding a glass of milk. There is a bed with a white sheet, a nightstand with a lamp, and a small table with a box and a book. The scene is from 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 444 tokens; budget fallbacks 11).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E06, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/99; 2:2/198; 3:3/279; 4:4/342; 5:4/342; 6:5/427; 7:6/494; 8:6/462/budget_evict_oldest; 9:6/430/budget_evict_oldest; 10:7/497; 11:7/502/budget_evict_oldest; 12:6/440/budget_evict_oldest; 13:6/459/budget_evict_oldest; 14:6/478/budget_evict_oldest; 15:6/468/budget_evict_oldest; 16:6/485/budget_evict_oldest; 17:6/476/budget_evict_oldest; 18:6/464/budget_evict_oldest; 19:6/444/budget_evict_oldest
FINAL MEMORY:
  m13 [src E14] E14: Two individuals are in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
  m14 [src E15] E15: A plastic bag with readable text 'LIGHT SAUCE' is placed on a white surface. There are coffee stains on the surface.
  m15 [src E16] E16: A person wearing a jacket with the text 'Villa del To Fisso' is standing in a kitchen. There is a white surface with a plastic bag and a coffee maker on it. The kitchen has red cabinets and a stove. No readable text is present in the image.
  m16 [src E17] E17: Two individuals are in a kitchen. One person is standing near a table with a backpack and a couch in the background. The scene is well-lit with a light fixture visible in the background. No readable text is present in the image.
  m17 [src E18] E18: A person wearing black gloves is washing dishes in a kitchen sink. A roll of paper towels, a knife, a green bottle, and a sponge are visible on the counter. No readable text is present in the image.
  m18 [src E19] E19: Two individuals are in a room with a ping pong table, a couch, and a chair. A tissue box is on the table. No readable text is present in the image.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 471 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E05
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E10, E11, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/96; 2:2/139; 3:2/139; 4:2/139; 5:3/242; 6:3/242; 7:3/242; 8:3/242; 9:3/242; 10:4/372; 11:5/484; 12:5/484; 13:5/484; 14:5/484; 15:4/471/budget_evict_oldest; 16:4/471; 17:4/471
FINAL MEMORY:
  m3 [src E05] Two women are sitting on a couch in a living room. They are engaged in a conversation. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. The women are engaged in a conversation.
  m4 [src E10] A robot camera is keyframing a middle of a 2-minute window from 18:00-20:00 of the video. The scene shows a living room with a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.
  m5 [src E11] Two women are sitting on a couch in a living room. They are engaged in a conversation. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.
  m6 [src E15] Two women are cleaning the living room. One woman is sweeping the floor with a broom, while the other is dusting a coffee table with a duster. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, possibly cleaning or adjusting something.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 447 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* partially_correct | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: On the desk | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Desk | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/145; 2:2/294; 3:3/443; 4:3/447/budget_evict_oldest; 5:3/447/budget_evict_oldest; 6:3/447/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 06:00-08:00.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 08:00-10:00.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene is an office with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and working at a desk. The office has wooden furniture, including desks, cabinets, and shelves. There are various objects on the desks, such as books, papers, and a water bottle. The room also has a whiteboard, a phone, and a fan. The timestamp is 10:00-11:05.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 432 tokens; budget fallbacks 17).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19, E20
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E19, E20, E21
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E19, E20, E21
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:2/198; 3:3/306; 4:4/414; 5:4/414/budget_evict_oldest; 6:5/504; 7:4/418/budget_evict_oldest; 8:4/422/budget_evict_oldest; 9:4/426/budget_evict_oldest; 10:4/449/budget_evict_oldest; 11:4/450/budget_evict_oldest; 12:4/451/budget_evict_oldest; 13:4/452/budget_evict_oldest; 14:4/452/budget_evict_oldest; 15:4/452/budget_evict_oldest; 16:4/432/budget_evict_oldest; 17:4/432/budget_evict_oldest; 18:4/412/budget_evict_oldest; 19:4/412/budget_evict_oldest; 20:4/432/budget_evict_oldest; 21:4/432/budget_evict_oldest; 22:4/432/budget_evict_oldest
FINAL MEMORY:
  m19 [src E19] E19: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 36:00-38:00 of the video.
  m20 [src E20] E20: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 38:00-40:00 of the video.
  m21 [src E21] E21: Two individuals are seated at a table in a kitchen setting. One person is using a laptop, while the other is holding a notebook. There is a printer on the table, and various papers and a trash can are visible. The room has a green and orange tablecloth, and there is a painting on the wall. The timestamp is 40:00-42:00 of the video.
  m22 [src E22] E22: A robot camera is keyframing a 2-minute window. The scene shows a metal shelving unit with various items on it, including a stack of books, a notebook, a pen, and a red pen. The timestamp is 42:00-43:19 of the video.
```
