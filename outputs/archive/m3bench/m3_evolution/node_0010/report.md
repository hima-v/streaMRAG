# Node 10 (child of node 6)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 6's strategy, meta harness and evaluation log (`node_0006/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised meta harness addresses critical limitations in existing memory strategies by introducing dynamic semantic prioritization, temporal anchoring, and robust coherence checks. By emphasizing spatial relationships and object-action pairings through weighted scoring, it ensures high-value details are retained even under tight token budgets. Hybrid eviction combines LRU efficiency with content-based filtering, preventing premature loss of critical information. Semantic coherence checks penalize incomplete spatial descriptions and reward precision, reducing abstraction errors. Temporal anchoring prioritizes recent events, improving accuracy in multi-scene queries. Content compression tiers minimize redundancy without sacrificing uniqueness, while cross-stream validation enhances reliability by resolving conflicts through overlapping frames. Strict timestamp alignment ensures citations align precisely with query contexts, mitigating ambiguity. These changes collectively improve factual grounding, reduce hallucinations, and better handle complex reasoning tasks reliant on precise environmental understanding.
- Strategy rationale: This strategy enhances factual recall by emphasizing semantically rich details through explicit scoring weights (×2 for spatial specifics, ×1.5 for object-actions). Hybrid eviction balances recency and significance, while tiered compression optimizes token efficiency without losing critical context. Cross-stream validation reduces ambiguity resolution errors, and temporal anchoring prioritizes temporally relevant data. Logging enables continuous improvement through failure mode analysis. Strict timestamp enforcement ensures traceability, while confidence thresholds prevent hallucinated responses.
- Change: 1. Replaced static token limits with weighted semantic importance scoring for memory retention priorities
- Change: 2. Added three-tier content compression system targeting spatial/object redundancy reduction
- Change: 3. Implemented dual-eviction strategy (LRU + coherence-based filtering) for smarter deletions
- Change: 4. Introduced cross-stream validation requiring minimum corroboration for location-based answers
- Change: 5. Enhanced citation requirements with mandatory timestamp alignment rules
- Change: 6. Added temporal weighting favoring recent events within ±3 minute windows
- Change: 7. Created confidence score thresholding system with automated abstention triggers
- Change: 8. Developed fallback logging infrastructure tracking eviction decision rationales

## Memory strategy (`79ec761a790b`)

```
Dynamic token allocation prioritizes semantic density: spatial relationships ("on hanger"), object-action pairs ("espresso machine on counter"), and contextual anchors receive weighted retention. Hybrid LRU/content-filter eviction removes low-score fragments first, but high-coherence content persists until capacity exhaustion. Three-tier compression merges duplicate spatial layouts (Tier 1), consolidates object lists (Tier 2), and strips non-critical adjectives (Tier 3). Cross-stream validation requires ≥2 frame confirmations for shared-space queries. Citations mandate exact temporal alignment (absolute/relative timestamps). Recent events (>±3 min) double retrieval weights. Fallback logging tracks eviction causes for adaptive tuning. Confidence thresholds (≥0.6) enable abstentions for unsupported claims.
```

## Meta harness (`e2aa14a35a89`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories). Enhance the scoring mechanism by incorporating **semantic coherence checks**: penalize summaries that omit spatially critical elements (e.g., missing "on the hanger" leads to higher abstraction errors) and reward precise object-action pairings (e.g., "espresso machine on counter" vs. vague "appliance"). Add a confidence score threshold (default 0.6) for automatic abstentions—if retrieved fragments lack cross-referenced support (e.g., conflicting timestamps or disjoint spatial descriptions), reject the response despite partial matches. Integrate **temporal anchoring** by weighting recent events (>±3 minutes from query time) twice as heavily in retrieval. Implement **content compression tiers**: 1. **Tier 1**: Merge identical spatial layouts (e.g., repeated "TV on stand" descriptions across frames) 2. **Tier 2**: Consolidate redundant object lists (e.g., "white walls, brown furniture" → "neutral-toned interior") 3. **Tier 3**: Prune non-critical adjectives (e.g., "red counter" → "counter") Add **cross-stream validation**: when answering multi-scene queries (e.g., "What was near the kitchen door?"), cross-check frames from adjacent streams (±5 seconds overlap) to resolve ambiguities. If discrepancies exist (e.g., conflicting object counts), default to abstaining unless corroborated by ≥2 independent sources. Update the **fallback protocol** to log eviction reasons (e.g., "LRU", "token overflow", "low coherence score") for post-hoc analysis, enabling adaptive policy tuning. Finally, enforce **strict timestamp alignment**: require all citations to include either absolute times (e.g., "24:00-26:00") or relative offsets (e.g., "during E17") matching the queried segment.
```

## Score

**Node score (mean over streams): 0.18** · correct 8/50 · evidence retained 0.5417 · abstained 0.86 · budget fallbacks 10

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.15 | 1/10 | 0.4286 | 6 lines, 445 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.75 | 6 lines, 481 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 5 lines, 490 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.8 | 5 lines, 511 tok |
| `m3r-study_18` | E01-E22 | 0.4 | 4/10 | 0.5 | 5 lines, 504 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | yes |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
m4 [src E05] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a book. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
m5 [src E08] Two women are standing in a bedroom. One woman is holding a tablet and a phone, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
m6 [src E12] Two women are standing in a hallway. One woman is holding a tablet and a phone, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
m7 [src E18] A person is washing dishes in a kitchen sink. A sponge and a steel wool are on the counter. A water bottle is on the counter next to the sink.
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
m2 [src E02] Two individuals are in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m3 [src E03] Two individuals are preparing food on a table in a kitchen. One person is holding a plastic bag, while the other is standing near the table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m4 [src E07] A robot camera keyframe from 12:00-14:00 shows two individuals in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m5 [src E08] A robot camera keyframe from 14:00-16:00 shows two individuals in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m6 [src E12] Two individuals are standing in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
m7 [src E18] A person wearing black gloves is washing dishes in a sink. The sink is filled with water and there is a knife, a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The text is not readable.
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
m2 [src E10] A robot camera is keyframing the middle of a 2-minute window from 18:00-20:00. The camera is positioned in the living room, capturing a man standing near the window, with a large TV, chandelier, and blue curtains in the background. The room appears to be decorated with Chinese decorations and there is a coffee table with a book and a remote control. The man is wearing a white shirt and camouflage pants.
m3 [src E14] A robot camera is keyframing the middle of a 2-minute window from 26:00-28:00. The camera is positioned in the kitchen, capturing a view of the window with a curtain, a door, and a table with various items. The room appears to be decorated with Chinese decorations and there is a toaster and a cup on the table. The time is 27:00.
m4 [src E15] Two women are standing in a living room, one holding a broom and the other cleaning a coffee table. The room has a large TV, a chandelier, and blue curtains. There is a coffee table with a vacuum cleaner and a broom. The time is 28:00.
m5 [src E16] Two women are standing in a living room, one holding a black bag and the other holding a black umbrella. The room has a large TV, a chandelier, and blue curtains. There is a coffee table with a vacuum cleaner and a broom. The time is 30:00.
m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a coffee table in the center of the room with a vacuum cleaner and a broom. The time is 32:00.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | Floor | `wrong_answer` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water bottle on the floor | `wrong_answer` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m2 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m3 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m4 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
m5 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Printer | `correct` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m8 [src E18] E18: Two men are standing at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 34:00-36:00 of the video.
m9 [src E19] Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 36:00-38:00 of the video.
m10 [src E20] E20: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 38:00-40:00 of the video.
m11 [src E21] E21: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 40:00-42:00 of the video.
m12 [src E22] E22: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 42:00-43:19 of the video.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.4
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 445 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E03, E05, E08, E12, E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E05, E08, E12, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/77; 2:2/155; 3:3/232; 4:3/232; 5:4/309; 6:4/309; 7:4/309; 8:5/387; 9:5/387; 10:5/387; 11:5/387; 12:6/465; 13:6/465; 14:6/465; 15:6/465; 16:6/465; 17:6/465; 18:6/445/budget_evict_oldest; 19:6/445
FINAL MEMORY:
  m2 [src E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
  m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
  m4 [src E05] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a book. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
  m5 [src E08] Two women are standing in a bedroom. One woman is holding a tablet and a phone, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
  m6 [src E12] Two women are standing in a hallway. One woman is holding a tablet and a phone, while the other is holding a phone. There is a wooden wardrobe and a clock in the background. The room has a wooden floor and a door leading to another room.
  m7 [src E18] A person is washing dishes in a kitchen sink. A sponge and a steel wool are on the counter. A water bottle is on the counter next to the sink.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 481 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08, E12
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08, E12
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E12, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E12, E18
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E12, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/164; 3:3/242; 4:3/242; 5:3/242; 6:3/242; 7:4/333; 8:5/424; 9:5/424; 10:5/424; 11:5/424; 12:6/498; 13:6/498; 14:6/498; 15:6/498; 16:6/498; 17:6/498; 18:6/481/budget_evict_oldest; 19:6/481
FINAL MEMORY:
  m2 [src E02] Two individuals are in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m3 [src E03] Two individuals are preparing food on a table in a kitchen. One person is holding a plastic bag, while the other is standing near the table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m4 [src E07] A robot camera keyframe from 12:00-14:00 shows two individuals in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m5 [src E08] A robot camera keyframe from 14:00-16:00 shows two individuals in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m6 [src E12] Two individuals are standing in a kitchen. One person is holding a plastic bag, while the other is standing near a table with a bag on it. The room contains a couch, a trash can, and a mirror. The text is not readable.
  m7 [src E18] A person wearing black gloves is washing dishes in a sink. The sink is filled with water and there is a knife, a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The text is not readable.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 490 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (1 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E14, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:1/79; 3:1/79; 4:1/79; 5:1/79; 6:1/79; 7:1/79; 8:1/79; 9:1/79; 10:2/201; 11:2/201; 12:2/201; 13:2/201; 14:3/315; 15:4/401; 16:5/487; 17:5/490/budget_evict_oldest
FINAL MEMORY:
  m2 [src E10] A robot camera is keyframing the middle of a 2-minute window from 18:00-20:00. The camera is positioned in the living room, capturing a man standing near the window, with a large TV, chandelier, and blue curtains in the background. The room appears to be decorated with Chinese decorations and there is a coffee table with a book and a remote control. The man is wearing a white shirt and camouflage pants.
  m3 [src E14] A robot camera is keyframing the middle of a 2-minute window from 26:00-28:00. The camera is positioned in the kitchen, capturing a view of the window with a curtain, a door, and a table with various items. The room appears to be decorated with Chinese decorations and there is a toaster and a cup on the table. The time is 27:00.
  m4 [src E15] Two women are standing in a living room, one holding a broom and the other cleaning a coffee table. The room has a large TV, a chandelier, and blue curtains. There is a coffee table with a vacuum cleaner and a broom. The time is 28:00.
  m5 [src E16] Two women are standing in a living room, one holding a black bag and the other holding a black umbrella. The room has a large TV, a chandelier, and blue curtains. There is a coffee table with a vacuum cleaner and a broom. The time is 30:00.
  m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a coffee table in the center of the room with a vacuum cleaner and a broom. The time is 32:00.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 511 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water bottle on the floor | cited items: E02, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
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
MEMORY PER STEP (lines / tokens / fallback): 1:0/0; 2:1/99; 3:2/202; 4:3/305; 5:4/408; 6:5/511
FINAL MEMORY:
  m1 [src E02] A robot camera keyframe from 02:00-04:00 shows a small office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m2 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m3 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m4 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.
  m5 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with two desks, a large wooden cabinet, and a water bottle on the floor. There are two people working on laptops, and a whiteboard is visible in the background. The room appears to be well-organized with various office supplies and equipment.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.4 (4/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 504 tokens; budget fallbacks 7).
OUTCOMES: abstained=6, correct=3, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E18, E19, E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E18, E19, E20, E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:2/200; 3:2/200; 4:3/278; 5:3/278; 6:3/278; 7:3/278; 8:3/278; 9:4/375; 10:4/375; 11:4/375; 12:4/375; 13:5/453; 14:5/453; 15:5/453; 16:5/424/budget_evict_oldest; 17:5/422/budget_evict_oldest; 18:5/445/budget_evict_oldest; 19:5/445/budget_evict_oldest; 20:5/469/budget_evict_oldest; 21:5/503/budget_evict_oldest; 22:5/504/budget_evict_oldest
FINAL MEMORY:
  m8 [src E18] E18: Two men are standing at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 34:00-36:00 of the video.
  m9 [src E19] Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 36:00-38:00 of the video.
  m10 [src E20] E20: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 38:00-40:00 of the video.
  m11 [src E21] E21: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 40:00-42:00 of the video.
  m12 [src E22] E22: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The timestamp is 42:00-43:19 of the video.
```
