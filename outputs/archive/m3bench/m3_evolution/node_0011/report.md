# Node 11 (child of node 6)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 6's strategy, meta harness and evaluation log (`node_0006/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: Current implementations fail to distinguish semantically rich details critical for downstream tasks. This revision introduces weighted prioritization reflecting real-world utility patterns, where spatial relationships and object functionalities matter more than generic descriptors. Hybrid eviction ensures essential context survives token limits through strategic preservation. Multi-tier compression reduces redundancy without losing unique identifiers. Temporal boosting addresses sequence-dependent queries common in robotic environments. Cross-stream validation prevents false positives in multi-room scenarios, while enhanced scoring metrics create measurable quality guarantees. Timestamp enforcement maintains temporal integrity crucial for chronological reasoning. Fallback logging enables continuous improvement tracking, completing the cycle between implementation and evaluation needs.
- Strategy rationale: This strategy optimizes memory efficiency through systematic prioritization and compression while maintaining contextual accuracy. Spatial/object interaction weighting ensures critical details survive eviction cycles. Compression tiers progressively reduce redundancy without losing essential information. Cross-validation protocols prevent hallucinations in multi-scene environments, while temporal boosting surfaces timely context. Strict timestamp alignment and confidence thresholds improve reliability metrics observed in evaluation logs showing persistent evidence gaps despite memory constraints.
- Change: Enhanced Semantic Density Weighting implementation with explicit multiplier definitions
- Change: Formalized Hybrid Eviction logic separating coherence preservation from pure LRU mechanics
- Change: Added Tier 3 adjective stripping rules for compression cascading effects
- Change: Explicit cross-stream confirmation threshold (≥2 frames) definition
- Change: Integrated temporal weighting parameters (±3min windows)
- Change: Established minimum confidence score baseline (0.6)
- Change: Defined fallback logging format requirements
- Change: Clarified contextual object preservation criteria for appliances
- Change: Synchronized timestamp formatting mandates (HH:MM/E#)

## Memory strategy (`a724ac9a83a2`)

```
Implement Semantic Density Weighting with spatial specificity multipliers (±2x for precise locations like "on hanger") and object-action bonuses (±1.5x for actions like "espresso machine on counter"). Use Hybrid Eviction combining LRU with content-based filtering—prioritize evicting low-density fragments while preserving high-coherence content until budget limits force deletions. Apply Multi-Tier Compression: Tier 1 merges spatial layout duplicates (e.g., "TV on stand"), Tier 2 consolidates object lists ("white walls + brown furniture" → "neutral-toned decor"), Tier 3 strips non-critical adjectives ("red counter" → "counter"). Enable Temporal Relevance Boosting (double-weighted recall for events ±3min of queries) and Cross-Stream Validation requiring ≥2 frame confirmations for shared-space answers. Enforce strict Timestamp Alignment (absolute HH:MM ranges or relative E# labels) and Confidence Thresholds (≥0.6 across fragments). Log eviction decisions via Fallback Mechanism tracking reasons (space limits, policy triggers, coherence failures). Maintain Contextual Object Priority for functional appliances (printers, coffee machines) and transitional items (shopping bags) during compression.
```

## Meta harness (`3c8c719309bc`)

```
Enhance memory management with these updates:

1. **Semantic Density Weighting**: Assign priority scores using spatial specificity multipliers (×2 for "on hanger"/"near door") and object-action pairing bonuses (×1.5 for "espresso machine on counter").

2. **Hybrid Eviction System**: Combine LRU with content-based filtering - low-priority fragments evict first, but high-coherence content persists until budget exhaustion.

3. **Multi-Tier Content Compression**:
   Tier 1: Merge duplicate spatial layouts ("TV on stand" → single entry)
   Tier 2: Consolidate object lists ("white walls, brown furniture" → "neutral-toned interior")
   Tier 3: Remove non-critical adjectives ("red counter" → "counter")

4. **Temporal Relevance Boosting**: Double-weight events within ±3 minutes of query time in retrieval calculations.

5. **Cross-Stream Validation Protocol**: Require ≥2 frame confirmations for location-based answers, defaulting to abstention if discrepancies exceed 20% variance.

6. **Enhanced Coherence Scoring**: Penalize omission of spatial prepositions (-0.3 points) and reward object-action precision (+0.5 points).

7. **Confidence Threshold Enforcement**: Automatic abstention triggered below 0.6 confidence score from cross-referenced fragments.

8. **Timestamp Alignment Enforcement**: Mandate absolute time ranges (HH:MM-HH:MM) or relative event references (E#) in all citations.

9. **Fallback Logging Mechanism**: Record eviction causes (token_limit, lr_policy, coherence_failure) for retrospective optimization.

10. **Contextual Object Preservation**: Prioritize retention of functional appliances ("printer", "coffee machine") and transitional objects ("shopping bag").
```

## Score

**Node score (mean over streams): 0.15** · correct 6/50 · evidence retained 0.4583 · abstained 0.82 · budget fallbacks 29

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.2857 | 6 lines, 501 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.75 | 7 lines, 508 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 4 lines, 480 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.6 | 4 lines, 476 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 5 lines, 450 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | Red shopping bag | `partially_correct` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | Clock | `partially_correct` | yes |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m10 [src E11] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe in the background, a small table with a box and a cup, and a clock on the wall. The time is between 20:00 and 22:00.
m11 [src E12] Two women are standing in a hallway. One woman is holding a phone and a tablet, while the other is holding a phone. There is a red shopping bag on the floor, a door with a doorknob, and a clock on the wall. The time is between 22:00 and 24:00.
m12 [src E16] A person wearing a blue wristband is reaching for a glass on a counter. The background shows a red wall and a white door with a doorknob. The time is between 30:00 and 32:00.
m13 [src E16] A robot camera is reaching for a glass on a counter. The background shows a red wall and a white door with a doorknob. The time is between 30:00 and 32:00.
m14 [src E18] A person wearing a blue wristband is washing a yellow sponge in a sink. There is a steel wool on the counter and a blue bottle on the wall. The time is between 34:00 and 36:00.
m15 [src E19] Two women are sitting on a bed in a bedroom. They are holding phones and a tablet. There is a laptop on the bed, a shopping bag on the floor, and a glass of milk on the table. The time is between 36:00 and 37:14.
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
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] Two individuals are preparing food on a kitchen counter. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
m4 [src E07] A robot camera keyframe from 12:00-14:00 shows a kitchen scene with two individuals. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
m5 [src E08] A robot camera keyframe from 14:00-16:00 shows a kitchen scene with two individuals. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
m6 [src E11] Two individuals are standing at a table in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
m7 [src E15] A plastic bag is on the floor near a green bottle of light soy sauce.
m8 [src E17] Two individuals are standing in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
m9 [src E18] A person wearing black gloves is washing dishes in a kitchen sink. A roll of aluminum foil is on the counter next to the sink, and a green bottle of dish soap is also visible.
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
m14 [src E14] E14: A robot camera is positioned in the middle of the kitchen, capturing the scene. The kitchen has a stainless steel countertop, a window with blue curtains, and a door leading to an outdoor area with a red lantern hanging on the wall. There is a toaster, a coffee maker, and a plate of watermelon on the countertop. The room is well-lit with natural light coming through the window. No readable text is present in the image.
m15 [src E15] E15: Two women are cleaning the living room. One is holding a broom, and the other is rolling a vacuum cleaner. The room has a large TV on a stand, a chandelier hanging from the ceiling, and blue curtains. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.
m16 [src E16] E16: Two women are cleaning the living room. One is holding a broom, and the other is rolling a vacuum cleaner. The room has a large TV on a stand, a chandelier hanging from the ceiling, and blue curtains. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.
m17 [src E17] E17: Two women are sitting on a couch in a living room. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The walls are decorated with blue curtains and a marble-like pattern. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | Floor | `wrong_answer` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Floor | `wrong_answer` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Square | `wrong_answer` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Dustpan | `wrong_answer` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E16] A person is wearing black gloves and is handling a document on a metal shelf. There are several books and a pen on the shelf. The room has a neutral-toned decor with a white floor and a green wall.
m5 [src E18] E18: A robot camera is positioned in the middle of the room, capturing the scene. The room has a neutral-toned decor with a white floor and a green wall. There is a TV on a stand, a refrigerator, and a small table with a trash can under it. The room appears to be a living area with no people visible in the frame.
m6 [src E20] E20: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under a table in the background. The room has a neutral-toned decor.
m7 [src E21] E21: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under a table in the background. The room has a neutral-toned decor.
m8 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room has a neutral-toned decor with a white floor and a green wall. There is a TV on a stand, a refrigerator, and a small table with a trash can under it. The room appears to be a living area with no people visible in the frame.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.15 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 501 tokens; budget fallbacks 9).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (5 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E11
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: Red shopping bag | cited items: E12
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: Clock | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E16, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/203; 3:3/298; 4:3/298; 5:4/393; 6:5/488; 7:5/477/budget_evict_oldest; 8:5/477/budget_evict_oldest; 9:5/478/budget_evict_oldest; 10:5/479/budget_evict_oldest; 11:5/481/budget_evict_oldest; 12:5/480/budget_evict_oldest; 13:5/480; 14:5/480; 15:5/480; 16:5/460/budget_evict_oldest; 17:5/436/budget_evict_oldest; 18:6/511; 19:6/501/budget_evict_oldest
FINAL MEMORY:
  m10 [src E11] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe in the background, a small table with a box and a cup, and a clock on the wall. The time is between 20:00 and 22:00.
  m11 [src E12] Two women are standing in a hallway. One woman is holding a phone and a tablet, while the other is holding a phone. There is a red shopping bag on the floor, a door with a doorknob, and a clock on the wall. The time is between 22:00 and 24:00.
  m12 [src E16] A person wearing a blue wristband is reaching for a glass on a counter. The background shows a red wall and a white door with a doorknob. The time is between 30:00 and 32:00.
  m13 [src E16] A robot camera is reaching for a glass on a counter. The background shows a red wall and a white door with a doorknob. The time is between 30:00 and 32:00.
  m14 [src E18] A person wearing a blue wristband is washing a yellow sponge in a sink. There is a steel wool on the counter and a blue bottle on the wall. The time is between 34:00 and 36:00.
  m15 [src E19] Two women are sitting on a bed in a bedroom. They are holding phones and a tablet. There is a laptop on the bed, a shopping bag on the floor, and a glass of milk on the table. The time is between 36:00 and 37:14.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 508 tokens; budget fallbacks 2).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08, E11
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E07, E08, E11, E15, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E07, E08, E11, E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E07, E08, E11, E15, E17, E18
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E07, E08, E11, E15, E17, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/90; 2:2/162; 3:3/237; 4:3/237; 5:3/237; 6:3/237; 7:4/328; 8:5/419; 9:5/419; 10:5/419; 11:6/495; 12:6/495; 13:6/495; 14:6/495; 15:6/445/budget_evict_oldest; 16:6/445; 17:6/446/budget_evict_oldest; 18:7/508; 19:7/508
FINAL MEMORY:
  m3 [src E03] Two individuals are preparing food on a kitchen counter. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m4 [src E07] A robot camera keyframe from 12:00-14:00 shows a kitchen scene with two individuals. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m5 [src E08] A robot camera keyframe from 14:00-16:00 shows a kitchen scene with two individuals. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m6 [src E11] Two individuals are standing at a table in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m7 [src E15] A plastic bag is on the floor near a green bottle of light soy sauce.
  m8 [src E17] Two individuals are standing in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a shopping bag. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m9 [src E18] A person wearing black gloves is washing dishes in a kitchen sink. A roll of aluminum foil is on the counter next to the sink, and a green bottle of dish soap is also visible.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 480 tokens; budget fallbacks 13).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/143; 2:2/267; 3:3/391; 4:3/372/budget_evict_oldest; 5:4/496; 6:4/496/budget_evict_oldest; 7:4/496/budget_evict_oldest; 8:4/496/budget_evict_oldest; 9:4/501/budget_evict_oldest; 10:4/507/budget_evict_oldest; 11:4/508/budget_evict_oldest; 12:4/509/budget_evict_oldest; 13:4/505/budget_evict_oldest; 14:4/496/budget_evict_oldest; 15:4/488/budget_evict_oldest; 16:4/480/budget_evict_oldest; 17:4/480/budget_evict_oldest
FINAL MEMORY:
  m14 [src E14] E14: A robot camera is positioned in the middle of the kitchen, capturing the scene. The kitchen has a stainless steel countertop, a window with blue curtains, and a door leading to an outdoor area with a red lantern hanging on the wall. There is a toaster, a coffee maker, and a plate of watermelon on the countertop. The room is well-lit with natural light coming through the window. No readable text is present in the image.
  m15 [src E15] E15: Two women are cleaning the living room. One is holding a broom, and the other is rolling a vacuum cleaner. The room has a large TV on a stand, a chandelier hanging from the ceiling, and blue curtains. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.
  m16 [src E16] E16: Two women are cleaning the living room. One is holding a broom, and the other is rolling a vacuum cleaner. The room has a large TV on a stand, a chandelier hanging from the ceiling, and blue curtains. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.
  m17 [src E17] E17: Two women are sitting on a couch in a living room. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The walls are decorated with blue curtains and a marble-like pattern. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room is well-lit with natural light coming through the windows. No readable text is present in the image.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 4 lines / 476 tokens; budget fallbacks 2).
OUTCOMES: abstained=6, correct_abstention=1, wrong_answer=3

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E03, E04, E05, E06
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/115; 2:2/234; 3:3/353; 4:4/472; 5:4/476/budget_evict_oldest; 6:4/476/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video, showing a small office space with three people. One person is sitting at a desk with a laptop, another is standing near a bookshelf, and the third is standing near a desk with a computer. There is a water bottle on the floor and a shopping bag on a table. The room has wooden furniture and a whiteboard on the wall.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 450 tokens; budget fallbacks 3).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E18, E20
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E18, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Dustpan | cited items: E20, E21
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E20, E21
MEMORY PER STEP (lines / tokens / fallback): 1:1/88; 2:2/183; 3:2/183; 4:2/183; 5:2/183; 6:2/183; 7:2/183; 8:2/183; 9:3/271; 10:3/271; 11:3/271; 12:3/271; 13:3/271; 14:3/271; 15:3/271; 16:4/339; 17:4/339; 18:5/438; 19:5/438; 20:5/442/budget_evict_oldest; 21:5/439/budget_evict_oldest; 22:5/450/budget_evict_oldest
FINAL MEMORY:
  m4 [src E16] A person is wearing black gloves and is handling a document on a metal shelf. There are several books and a pen on the shelf. The room has a neutral-toned decor with a white floor and a green wall.
  m5 [src E18] E18: A robot camera is positioned in the middle of the room, capturing the scene. The room has a neutral-toned decor with a white floor and a green wall. There is a TV on a stand, a refrigerator, and a small table with a trash can under it. The room appears to be a living area with no people visible in the frame.
  m6 [src E20] E20: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under a table in the background. The room has a neutral-toned decor.
  m7 [src E21] E21: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can under a table in the background. The room has a neutral-toned decor.
  m8 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room has a neutral-toned decor with a white floor and a green wall. There is a TV on a stand, a refrigerator, and a small table with a trash can under it. The room appears to be a living area with no people visible in the frame.
```
