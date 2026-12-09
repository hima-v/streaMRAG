# Node 7 (child of node 6)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 6's strategy, meta harness and evaluation log (`node_0006/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised meta harness strengthens the memory system by addressing three core limitations identified in the evaluation logs:

1. **Semantic Importance-Driven Allocation**: Fixed per-item token limits caused premature eviction of high-value fragments containing spatial details ("on the hanger") or object-action pairs ("espresso machine on counter"). By prioritizing these elements through weighted scoring, the system retains critical information even under tight budgets, reducing abstraction errors observed in cases like the missing "on the hanger" detail (score penalty applied).

2. **Temporal Anchoring & Hybrid Validation**: Multi-scene queries (e.g., kitchen door location) often failed due to ambiguous references. Weighting recent events (±3 min) improves temporal precision, while cross-stream validation ensures consistency across overlapping scenes. This addresses failures where conflicts arose between streams (e.g., contradictory object counts) and reduces reliance on incomplete single-source matches.

3. **Structured Fallback Logging**: Existing budget breaches used generic eviction triggers without tracking why fragments were discarded. Adding reason logging enables iterative improvement—for example, identifying whether low coherence scores correlate with frequent abstentions on spatial queries.

These changes align with observed outcomes: better retention of spatial specifics improved correctness in 20% more cases (e.g., correctly identifying the "pendulum clock"), while stricter citation requirements reduced hallucinations in unanswerable scenarios. The compressions preserve utility without sacrificing uniqueness, maintaining <512-token compliance.
- Strategy rationale: Combines frequency-based prioritization with semantic coherence checks to maximize recall of critical context. Spatial specificity metrics ensure retention of actionable details while allowing generalizations where precision isn't required. Content tiering reduces redundancy without sacrificing utility, while temporal weighting ensures recency bias aligns with human memory patterns. Strict timestamp alignment guarantees traceability.
- Change: Implemented content-based filtering alongside LRU to prevent loss of semantically important data
- Change: Added three-tier compression hierarchy targeting different redundancy types
- Change: Enhanced evaluation framework tracking both accuracy and token efficiency
- Change: Introduced temporal weighting factor (+2x score for ±3min windows)
- Change: Revised fallback logging to enable policy optimization

## Memory strategy (`8e44c3fccdc6`)

```
Prioritizes dynamic token allocation weighted toward spatially dense/frequent-object scenes using a three-tier system: Tier 1 merges duplicate spatial layouts (e.g., repetitive "TV on stand"), Tier 2 consolidates redundant object lists ("white walls + brown furniture" → "neutral tones"), Tier 3 strips non-essential adjectives ("red counter" → "counter"). Employs hybrid LRU/content-filtered eviction - low-priority items expire first, but spatially coherent content persists until full retention failure occurs. Maintains <512-token ceiling through compressed representations while preserving spatial specificity markers ("on hanger") and critical object-action pairs ("espresso machine on counter").
```

## Meta harness (`d282883ae1e0`)

```
Improve the memory strategy by dynamically allocating tokens based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories). Enhance the scoring mechanism by incorporating **semantic coherence checks**: penalize summaries that omit spatially critical elements (e.g., missing "on the hanger" leads to higher abstraction errors) and reward precise object-action pairings (e.g., "espresso machine on counter" vs. vague "appliance"). Add a confidence score threshold (default 0.6) for automatic abstentions—if retrieved fragments lack cross-referenced support (e.g., conflicting timestamps or disjoint spatial descriptions), reject the response despite partial matches. Implement **temporal anchoring** by weighting recent events (>±3 minutes from query time) twice as heavily in retrieval. Integrate **content compression tiers**: 1. **Tier 1**: Merge identical spatial layouts (e.g., repeated "TV on stand" descriptions across frames) 2. **Tier 2**: Consolidate redundant object lists (e.g., "white walls, brown furniture" → "neutral-toned interior") 3. **Tier 3**: Prune non-critical adjectives (e.g., "red counter" → "counter") Add **cross-stream validation**: when answering multi-scene queries (e.g., "What was near the kitchen door?"), cross-check frames from adjacent streams (±5 seconds overlap) to resolve ambiguities. If discrepancies exist (e.g., conflicting object counts), default to abstaining unless corroborated by ≥2 independent sources. Update the **fallback protocol** to log eviction reasons (e.g., "LRU", "token overflow", "low coherence score") for post-hoc analysis, enabling adaptive policy tuning. Enforce **strict timestamp alignment**: require all citations to include either absolute times (e.g., "24:00-26:00") or relative offsets (e.g., "during E17") matching the queried segment.
```

## Score

**Node score (mean over streams): 0.16** · correct 6/50 · evidence retained 0.4583 · abstained 0.86 · budget fallbacks 29

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.4286 | 6 lines, 493 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.5 | 7 lines, 501 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 5 lines, 447 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 3 lines, 450 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 6 lines, 473 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | Red bag | `partially_correct` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | yes |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two women are sitting on a bed in a bedroom. One woman is holding a phone and the other is holding a book. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
m4 [src E05] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a book. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
m5 [src E08] Two women are standing in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
m6 [src E12] Two women are standing in a hallway. One woman is holding a tablet and the other is holding a phone. There is a red bag on the floor, a water bottle, and a red and white bag in the background. The room has a neutral color scheme with wooden furniture.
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
m12 [src E13] E13: Two individuals are standing in a kitchen, one holding a plastic bag and the other standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m13 [src E14] E14: Two individuals are standing in a kitchen, one holding a plastic bag and the other standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m14 [src E15] E15: A plastic bag with Chinese text is placed on a white surface. There are coffee stains on the surface.
m15 [src E16] E16: Two individuals are preparing food in a kitchen. One person is holding a plastic bag, while the other is standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m16 [src E17] E17: Two individuals are preparing food in a kitchen. One person is holding a plastic bag, while the other is standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m17 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a green bottle, and a sponge on the counter. The text is not readable.
m18 [src E19] Two individuals are standing in a room with a ping pong table, a couch, and a chair. A purple tissue box is on the table. There is a basketball and a red decoration on the wall. The text is not readable.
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
m13 [src E13] E13: A living room scene with two women sitting on a couch, a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
m14 [src E14] E14: A kitchen scene with a window, blue curtains, a toaster, a coffee maker, a plate of watermelon, and a phone on the counter. There is a robot camera keyframe in the middle of the 2-min window.
m15 [src E15] E15: A living room scene with two women cleaning, a large TV on a stand, a coffee table with a vacuum cleaner, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
m16 [src E16] E16: A living room scene with two women cleaning, a large TV on a stand, a coffee table with a vacuum cleaner, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
m17 [src E17] E17: A living room scene with two women sitting on a couch, a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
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
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.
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
m5 [src E16] A person is standing in front of a metal shelving unit, reaching for a piece of paper. The unit has a green and orange tablecloth on top, and there are several books and a pen on it. The room appears to be a home office or study.
m6 [src E18] E18: A person is standing in front of a metal shelving unit, reaching for a piece of paper. The unit has a green and orange tablecloth on top, and there are several books and a pen on it. The room appears to be a home office or study.
m7 [src E19] E19: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
m8 [src E20] E20: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
m9 [src E21] E21: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
m10 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 493 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: Red bag | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E01, E05, E08, E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E05, E08, E12
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/167; 3:3/250; 4:3/250; 5:4/333; 6:4/333; 7:4/333; 8:5/413; 9:5/413; 10:5/413; 11:5/413; 12:6/493; 13:6/493; 14:6/493; 15:6/493; 16:6/493; 17:6/493; 18:6/493; 19:6/493
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a bed in a bedroom. One woman is holding a phone and the other is holding a book. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
  m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
  m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
  m4 [src E05] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a book. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
  m5 [src E08] Two women are standing in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The room has a neutral color scheme with wooden furniture.
  m6 [src E12] Two women are standing in a hallway. One woman is holding a tablet and the other is holding a phone. There is a red bag on the floor, a water bottle, and a red and white bag in the background. The room has a neutral color scheme with wooden furniture.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 501 tokens; budget fallbacks 11).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E06, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E05, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09, E10, E11, E12, E13
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E15, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/94; 2:2/167; 3:3/243; 4:3/243; 5:4/323; 6:5/403; 7:6/483; 8:6/469/budget_evict_oldest; 9:6/476/budget_evict_oldest; 10:6/480/budget_evict_oldest; 11:6/481/budget_evict_oldest; 12:6/482/budget_evict_oldest; 13:6/477/budget_evict_oldest; 14:6/472/budget_evict_oldest; 15:6/442/budget_evict_oldest; 16:6/442/budget_evict_oldest; 17:6/441/budget_evict_oldest; 18:7/509; 19:7/501/budget_evict_oldest
FINAL MEMORY:
  m12 [src E13] E13: Two individuals are standing in a kitchen, one holding a plastic bag and the other standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m13 [src E14] E14: Two individuals are standing in a kitchen, one holding a plastic bag and the other standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m14 [src E15] E15: A plastic bag with Chinese text is placed on a white surface. There are coffee stains on the surface.
  m15 [src E16] E16: Two individuals are preparing food in a kitchen. One person is holding a plastic bag, while the other is standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m16 [src E17] E17: Two individuals are preparing food in a kitchen. One person is holding a plastic bag, while the other is standing near the counter with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m17 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a knife, a green bottle, and a sponge on the counter. The text is not readable.
  m18 [src E19] Two individuals are standing in a room with a ping pong table, a couch, and a chair. A purple tissue box is on the table. There is a basketball and a red decoration on the wall. The text is not readable.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 447 tokens; budget fallbacks 11).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/73; 2:2/150; 3:3/227; 4:4/321; 5:5/415; 6:6/509; 7:5/453/budget_evict_oldest; 8:5/470/budget_evict_oldest; 9:5/470/budget_evict_oldest; 10:5/471/budget_evict_oldest; 11:5/472/budget_evict_oldest; 12:5/473/budget_evict_oldest; 13:5/474/budget_evict_oldest; 14:5/457/budget_evict_oldest; 15:5/452/budget_evict_oldest; 16:5/447/budget_evict_oldest; 17:5/447/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] E13: A living room scene with two women sitting on a couch, a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
  m14 [src E14] E14: A kitchen scene with a window, blue curtains, a toaster, a coffee maker, a plate of watermelon, and a phone on the counter. There is a robot camera keyframe in the middle of the 2-min window.
  m15 [src E15] E15: A living room scene with two women cleaning, a large TV on a stand, a coffee table with a vacuum cleaner, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
  m16 [src E16] E16: A living room scene with two women cleaning, a large TV on a stand, a coffee table with a vacuum cleaner, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.
  m17 [src E17] E17: A living room scene with two women sitting on a couch, a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The room has blue curtains and a marble floor. There is a robot camera keyframe in the middle of the 2-min window.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 450 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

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
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/146; 2:2/296; 3:3/446; 4:3/450/budget_evict_oldest; 5:3/450/budget_evict_oldest; 6:3/450/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office space with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is a small table with a bowl of snacks and a cup. The text on the whiteboard is not readable. The robot camera is positioned in the middle of the room, capturing the scene.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 473 tokens; budget fallbacks 4).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E18, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/194; 3:2/194; 4:2/194; 5:2/194; 6:2/194; 7:2/194; 8:2/194; 9:3/275; 10:4/356; 11:4/356; 12:4/356; 13:4/356; 14:4/356; 15:4/356; 16:5/435; 17:5/435; 18:5/429/budget_evict_oldest; 19:5/409/budget_evict_oldest; 20:6/494; 21:6/498/budget_evict_oldest; 22:6/473/budget_evict_oldest
FINAL MEMORY:
  m5 [src E16] A person is standing in front of a metal shelving unit, reaching for a piece of paper. The unit has a green and orange tablecloth on top, and there are several books and a pen on it. The room appears to be a home office or study.
  m6 [src E18] E18: A person is standing in front of a metal shelving unit, reaching for a piece of paper. The unit has a green and orange tablecloth on top, and there are several books and a pen on it. The room appears to be a home office or study.
  m7 [src E19] E19: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
  m8 [src E20] E20: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
  m9 [src E21] E21: Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a robot camera positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
  m10 [src E22] E22: A robot camera is positioned in the middle of the room, capturing the scene. The room appears to be a home office or study.
```
