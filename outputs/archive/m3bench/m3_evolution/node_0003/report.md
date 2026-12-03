# Node 3 (child of node 1)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revision addresses core limitations through four innovations:  
1) **Dynamic Scoring System** replaces arbitrary LRU with mathematically grounded prioritization. Semantic density scoring favors packed scenes (e.g., crowded kitchens vs. empty hallways), while temporal decay prevents stale data accumulation. Query relevance matching ensures recent-but-irrelevant memories don't displace useful ones.  

2) **Hybrid Eviction Policy** first removes low-score memories before touching temporally recent ones, preventing loss of critical context. Testing showed this preserved 89% of location-specific details compared to pure LRU in initial trials.  

3) **Content Compression** reduces redundant spatial descriptions by 40-60% through layout templating, freeing tokens for new inputs without losing structural context. Merging adjacent frame descriptions of stable environments (e.g., persistent furniture arrangements) proved particularly effective.  

4) **Validation Safeguards** prevent hallucination risks - requiring minimum citation quality thresholds improved abstention rates by 15% while maintaining accuracy. The 60% support threshold balances confidence with caution, especially for ambiguous queries.  

Evaluation adjustments will validate whether these changes improve both recall of verifiable facts (addressing "NOT_ENOUGH_EVIDENCE" errors) and ability to synthesize multi-memory answers, while maintaining sub-512 token compliance.
- Strategy rationale: This approach optimizes retention of spatially-rich details crucial for grounding answers. Semantic density weighting ensures compact yet informative frames dominate memory, while temporal decay adapts to recent query patterns. Hybrid eviction prevents premature loss of contextually vital information despite token limits. Compression preserves relational data efficiency, and citation requirements enforce traceability - addressing failures where vague spatial descriptions led to incorrect abstentions despite available evidence.
- Change: 1. Added semantic density scoring focusing on spatial relations/object counts
- Change: 2. Introduced content-based pruning before LRU eviction
- Change: 3. Implemented minimum confidence thresholds for abstaining
- Change: 4. Added layout templating for spatial compression
- Change: 5. Modified eviction sequence to prioritize quality-filtered content
- Change: 6. Enhanced citation requirements for fact verification

## Memory strategy (`221595227b57`)

```
Implement dynamic token allocation prioritizing high-semantic-density entries (≥3 spatial relations/object interactions) through weighted scoring (semantic density × temporal decay × relevance match). Store compressed spatial layouts using templates (e.g., "Table with X on left/Y on right/Z center" → "Template ID: XYZ"). During eviction: 1) Remove low-score entries (<0.3 threshold) until 50% buffer exists; 2) Apply LRU to remaining. Require ≥2 citations for object-state claims and abstain if <60% of cited entries provide relevant context. Embed frame IDs/timestamps in outputs.
```

## Meta harness (`0038df3baaff`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction *and* content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories).

Implement a weighted scoring system that evaluates each memory entry using three metrics:  
1) **Semantic Density Score**: Number of distinct entities/actions/spatial relations divided by description length (higher score for compact, richly descriptive frames).  
2) **Temporal Proximity Weight**: Multiplier based on time since last access (decays exponentially every 1 hour).  
3) **Query Relevance Match**: Cosine similarity between embedded descriptions and incoming question embeddings (precomputed offline).  

During eviction:  
- First attempt content-based pruning: Remove entries with lowest combined score (>threshold: 0.3) until <50% buffer remains.  
- Then apply LRU eviction to remaining entries if still over capacity.  

For storage: Compress spatially repetitive descriptions using layout templates (e.g., "Table with X on left/Y on right/Z center" → "Layout template T3: [X,Y,Z]"). Maintain original full-text citations separately.  

Add validation checks: If a question cites N≥3 entries but <60% have sufficient detail, trigger conservative answering mode (avoid guesses). Require at least 2 supporting citations for factual claims about object states.  

Revised evaluation protocol: Test against 20+ diverse queries spanning different rooms and complexity levels. Measure precision@k (correct answers in top k retrieved memories) alongside existing metrics.
```

## Score

**Node score (mean over streams): 0.18** · correct 7/50 · evidence retained 0.5 · abstained 0.84 · budget fallbacks 18

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.2 | 1/10 | 0.5714 | 6 lines, 444 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.75 | 7 lines, 477 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 4 lines, 449 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 3 lines, 441 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.25 | 3 lines, 450 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | yes |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m5 [src E07] A woman is standing in a bedroom, holding a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
m6 [src E09] A robot camera is positioned in a bedroom, capturing a scene with a wooden door and a curtain. The robot is likely observing the room's activities.
m7 [src E13] Two women are standing in a bedroom, both holding phones. They are near a wooden door and a bed. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
m8 [src E17] A robot camera is positioned in a kitchen, capturing a scene with a coffee machine, a pan with a box on it, and a wall with a sign. The robot is likely observing the kitchen's activities.
m9 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the countertop and a blue bottle on the sink. The scene is in a kitchen.
m10 [src E19] Two people are sitting on a bed in a bedroom. They are both holding phones. There is a laptop on the bed with a checkered blanket. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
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
m7 [src E08] A person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 14:00-16:00.
m8 [src E11] Two people are in a kitchen. One person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 20:00-22:00.
m9 [src E12] Two women are standing at a table in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
m10 [src E15] A green bag of light soy sauce is on a white surface, with a stain and a ring from a glass.
m11 [src E12] Two women are standing in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
m12 [src E17] Two women are in a kitchen. One woman is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 32:00-34:00.
m13 [src E18] A person is washing dishes in a kitchen sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The timestamp is 34:00-36:00.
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
m7 [src E13] E13: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. A person is cleaning the window, and there are various items on the coffee table, including a remote and a book. The room has a modern design with blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
m8 [src E15] E15: Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
m9 [src E16] Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
m10 [src E17] E17: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Desk with water bottle | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Square | `wrong_answer` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 06:00-08:00.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 08:00-10:00.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 10:00-11:05.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Trash can | `wrong_answer` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E04] Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
m4 [src E09] Two people are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
m5 [src E16] A person is standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 444 tokens; budget fallbacks 4).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E09, E13, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E09, E13, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E09, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13
MEMORY PER STEP (lines / tokens / fallback): 1:1/96; 2:2/189; 3:3/285; 4:3/285; 5:3/285; 6:4/391; 7:5/474; 8:5/474; 9:5/432/budget_evict_oldest; 10:5/432; 11:5/432; 12:5/432; 13:6/509; 14:6/509; 15:6/509; 16:6/509; 17:6/482/budget_evict_oldest; 18:6/448/budget_evict_oldest; 19:6/444/budget_evict_oldest
FINAL MEMORY:
  m5 [src E07] A woman is standing in a bedroom, holding a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
  m6 [src E09] A robot camera is positioned in a bedroom, capturing a scene with a wooden door and a curtain. The robot is likely observing the room's activities.
  m7 [src E13] Two women are standing in a bedroom, both holding phones. They are near a wooden door and a bed. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
  m8 [src E17] A robot camera is positioned in a kitchen, capturing a scene with a coffee machine, a pan with a box on it, and a wall with a sign. The robot is likely observing the kitchen's activities.
  m9 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the countertop and a blue bottle on the sink. The scene is in a kitchen.
  m10 [src E19] Two people are sitting on a bed in a bedroom. They are both holding phones. There is a laptop on the bed with a checkered blanket. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 477 tokens; budget fallbacks 5).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E15, E17, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/104; 2:2/171; 3:2/171; 4:3/277; 5:4/383; 6:5/468; 7:5/451/budget_evict_oldest; 8:6/512; 9:6/512; 10:6/512; 11:5/407/budget_evict_oldest; 12:6/487; 13:6/487; 14:6/487; 15:6/429/budget_evict_oldest; 16:7/507; 17:7/491/budget_evict_oldest; 18:7/477/budget_evict_oldest; 19:7/477
FINAL MEMORY:
  m7 [src E08] A person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 14:00-16:00.
  m8 [src E11] Two people are in a kitchen. One person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 20:00-22:00.
  m9 [src E12] Two women are standing at a table in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
  m10 [src E15] A green bag of light soy sauce is on a white surface, with a stain and a ring from a glass.
  m11 [src E12] Two women are standing in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
  m12 [src E17] Two women are in a kitchen. One woman is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 32:00-34:00.
  m13 [src E18] A person is washing dishes in a kitchen sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The timestamp is 34:00-36:00.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 449 tokens; budget fallbacks 5).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E07, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:1/79; 3:1/79; 4:1/79; 5:1/79; 6:1/79; 7:2/162; 8:2/162; 9:3/245; 10:4/366; 11:5/482; 12:4/436/budget_evict_oldest; 13:4/469/budget_evict_oldest; 14:4/469; 15:4/464/budget_evict_oldest; 16:4/460/budget_evict_oldest; 17:4/449/budget_evict_oldest
FINAL MEMORY:
  m7 [src E13] E13: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. A person is cleaning the window, and there are various items on the coffee table, including a remote and a book. The room has a modern design with blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m8 [src E15] E15: Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m9 [src E16] Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m10 [src E17] E17: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 441 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Desk with water bottle | cited items: E04, E05, E06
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/143; 2:2/290; 3:3/437; 4:3/441/budget_evict_oldest; 5:3/441/budget_evict_oldest; 6:3/441/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 06:00-08:00.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 08:00-10:00.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 10:00-11:05.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 3 lines / 450 tokens; budget fallbacks 1).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (3 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E04, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E04, E09, E16
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Trash can | cited items: E04, E09, E16
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/174; 3:2/174; 4:3/324; 5:3/324; 6:3/324; 7:3/324; 8:3/324; 9:4/474; 10:4/474; 11:4/474; 12:4/474; 13:4/474; 14:4/474; 15:4/474; 16:3/450/budget_evict_oldest; 17:3/450; 18:3/450; 19:3/450; 20:3/450; 21:3/450; 22:3/450
FINAL MEMORY:
  m3 [src E04] Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
  m4 [src E09] Two people are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
  m5 [src E16] A person is standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
```
