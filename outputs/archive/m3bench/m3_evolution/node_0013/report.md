# Node 13 (child of node 12)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 12's strategy, meta harness and evaluation log (`node_0012/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This updated harness strengthens spatial-semantic prioritization by quadrupling token allocation for highly descriptive fragments and tightening compression criteria. By requiring spatial keywords in citations and lowering the spatial coherence threshold, it reduces false positives while enforcing precise contextual retrieval. The increased decay rate addresses rapid information drift in long sequences, and severity-tagged logging provides clearer failure diagnostics. These changes aim to balance depth-of-context preservation with practical memory constraints, improving performance on tasks requiring environmental understanding.
- Strategy rationale: This strategy enforces precision by emphasizing spatial relationships critical for grounding answers in physical environments. High-weight retention preserves contextual anchors needed to resolve queries like "What’s left of the TV?" or "Where was the milk stored?" while suppressing vague or duplicated details. Tiered compression prevents token bloat without sacrificing diagnostic specificity—merging repeated fridge shelves maintains accuracy about their location but avoids redundancy. Temporal checks ensure relevance to the queried moment, penalizing outdated information. Critical logging enables troubleshooting failure modes (e.g., why spatial coherence thresholds weren’t met). By capping capacity early, the system balances depth and efficiency, ensuring high-value memories survive even when budgets tighten.
- Change: Adjusted scoring weights to exponentially favor spatial context over generic descriptions (+2x for prepositions, +3x for ≥3 spatial descriptors). Enhanced compression tiers to merge exact spatial duplicates rather than all repetitions. Added strict temporal validity criteria (40% coherence threshold, 20% decay/minute beyond ±5 mins) with citations requiring scene IDs and timestamps. Introduced severity-tiered deletion logs. Reduced default retention buffer size from implicit "LRU" to proactive pruning based on weighted importance.

## Memory strategy (`82787bd9420a`)

```
Prioritize retaining spatially dense content through dynamic weighting: assign 1.5x weight to explicit prepositions ("on the hanger") and action-context pairs ("milk in the cooling section"), 3x weight to fragments containing ≥3 spatial descriptors (e.g., "left of the TV, beneath the lamp, adjacent to the wall"). Compress redundancies via tiered merging: Tier 1 collapses exact spatial duplicates (identical fridge shelves across frames), Tier 2 generalizes repetitive object lists (replace ≥3 similar items with "container set"), Tier 3 strips non-defining modifiers (e.g., "blue" → omitted unless critical). Enforce temporal validity checks: discard any fragment where spatial coherence drops below 40% similarity to ground-truth layouts (normalized Levenshtein distance >0.3) or exceeds ±5-minute time bounds (±20% decay rate applied incrementally). Cite retained knowledge using precise scene IDs and temporal ranges (e.g., "m3r-kitchen/E19[24:00-26:00]/fridge"). Use LRU eviction *after* pruning—low-density fragments (minimal spatial anchors/actions) lose priority. Log deletions with severity: CRITICAL (lost actions/spatial markers), WARNING (redundant compressions), INFO (time-decayed entries). Cap total tokens at 512.
```

## Meta harness (`d3a2249e1814`)

```
**Revised META HARNESS:**  
Adjust scoring weights to emphasize semantic density via spatial relations: +2× retention priority for explicit prepositions ("on the hanger"), action-context pairs ("espresso machine on counter"), and temporal anchors ("during E17") vs. 1× baseline. Allocate **4× tokens** to fragments with ≥3 spatial descriptors (e.g., "left of the TV, beneath the lamp, adjacent to the wall"). Revise compression tiers:  
Tier 1: Merge *exact* spatial duplicates (e.g., identical fridge contents across timestamps).  
Tier 2: Generalize repetitive lists (≥3 items → "container set").  
Tier 3: Remove incidental details (e.g., "red cord" → "cord", "plastic bag" → "bag").  

Enforce temporal validity checks: abstain if <40% spatial coherence (using normalized Levenshtein distance ≤0.3 against ground-truth layouts). Apply **25% decay per minute** beyond ±5 minutes of query time. Citations must include scene ID, temporal range, AND spatial keywords (e.g., "m3r-kitchen/E19[24:00-26:00]/fridge").  

Retain global token cap at 512 but prioritize eviction of low-density fragments first. Log evictions with severity tags: CRITICAL (lost spatial anchors/actions), WARNING (generic reductions), INFO (temporal decay).  

**Rationale**: This revision sharpens focus on spatially rich contexts through aggressive weighting of relational cues, stricter compression of redundant data, and enhanced temporal grounding requirements. Higher token allocation for complex descriptions ensures critical details persist while maintaining computational efficiency. Severity-based logging enables targeted debugging of retrieval failures.
```

## Score

**Node score (mean over streams): 0.17** · correct 8/50 · evidence retained 0.4167 · abstained 0.86 · budget fallbacks 42

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.15 | 1/10 | 0.4286 | 7 lines, 484 tok |
| `m3r-kitchen_03` | E01-E19 | 0.1 | 1/10 | 0.25 | 5 lines, 478 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 5 lines, 511 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.6 | 4 lines, 512 tok |
| `m3r-study_18` | E01-E22 | 0.4 | 4/10 | 0.5 | 4 lines, 452 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `invalid_citation` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m12 [src E13] E13: Two women are standing in a hallway, both holding phones. There is a wooden door in the foreground and a light fixture on the ceiling. The scene is from 24:00-26:00 of the video.
m13 [src E14] A person is sitting on a bed with a laptop and a handbag. The scene is from 26:00-28:00 of the video.
m14 [src E15] E15: A person is sitting on a bed with a laptop and a handbag. The scene is from 28:00-30:00 of the video.
m15 [src E16] E16: A person is standing in a kitchen, reaching for a glass on a countertop. The scene is from 30:00-32:00 of the video.
m16 [src E17] E17: A person is standing in a kitchen, reaching for a glass on a countertop. The scene is from 32:00-34:00 of the video.
m17 [src E18] E18: A person is washing dishes in a kitchen. A sponge is being rinsed under a running faucet, with a steel wool scrubbing pad and a blue bottle on the counter. The scene is from 34:00-36:00 of the video.
m18 [src E19] E19: Two women are sitting on a bed, using laptops and holding glasses of milk. The scene is from 36:00-37:14 of the video.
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
m7 [src E13] E13: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 24:00-26:00 of the video.
m8 [src E13] A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 24:00-26:00 of the video.
m9 [src E16] E16: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 30:00-32:00 of the video.
m10 [src E17] E17: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 32:00-34:00 of the video.
m11 [src E19] E19: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 36:00-36:53 of the video.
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
m13 [src E13] E13: Two women are sitting on a couch in the living room. They are engaged in conversation, and there is a door leading to an outdoor area. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The scene is from 24:00-26:00 of the video.
m14 [src E14] E14: A robot camera is positioned in the kitchen, capturing a view of the window and the outdoor area. The scene includes a curtain, a door with a decorative wreath, and a table with various items including a toaster, a cup, and a plate of food. The time is 26:00-28:00 of the video.
m15 [src E15] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a table with a duster. The room has a large TV on a stand, a chandelier hanging from the ceiling, and a door leading to an outdoor area. The scene is from 28:00-30:00 of the video.
m16 [src E16] Two women are standing in the living room, folding clothes on a table. There is a large TV on a stand, a chandelier hanging from the ceiling, and a door leading to an outdoor area. The scene is from 30:00-32:00 of the video.
m17 [src E17] E17: Two women are sitting on a couch in the living room. They are engaged in conversation, and there is a door leading to an outdoor area. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The scene is from 32:00-32:06 of the video.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | Floor near bottom right | `wrong_answer` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Floor near the bottom right corner | `wrong_answer` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with three people. One person is standing near a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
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
m15 [src E19] E19: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
m16 [src E20] E20: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
m17 [src E21] E21: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
m18 [src E22] E22: A person is standing near a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.4
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 7 lines / 484 tokens; budget fallbacks 10).
OUTCOMES: abstained=7, correct_abstention=1, invalid_citation=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* invalid_citation | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top
  cited memory line(s) that do not exist: m19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E14, E15
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:2/157; 3:3/237; 4:4/317; 5:5/397; 6:6/472; 7:6/459/budget_evict_oldest; 8:6/449/budget_evict_oldest; 9:7/507; 10:6/434/budget_evict_oldest; 11:6/434; 12:6/441/budget_evict_oldest; 13:6/443/budget_evict_oldest; 14:7/503; 15:7/500/budget_evict_oldest; 16:7/499/budget_evict_oldest; 17:7/507/budget_evict_oldest; 18:7/505/budget_evict_oldest; 19:7/484/budget_evict_oldest
FINAL MEMORY:
  m12 [src E13] E13: Two women are standing in a hallway, both holding phones. There is a wooden door in the foreground and a light fixture on the ceiling. The scene is from 24:00-26:00 of the video.
  m13 [src E14] A person is sitting on a bed with a laptop and a handbag. The scene is from 26:00-28:00 of the video.
  m14 [src E15] E15: A person is sitting on a bed with a laptop and a handbag. The scene is from 28:00-30:00 of the video.
  m15 [src E16] E16: A person is standing in a kitchen, reaching for a glass on a countertop. The scene is from 30:00-32:00 of the video.
  m16 [src E17] E17: A person is standing in a kitchen, reaching for a glass on a countertop. The scene is from 32:00-34:00 of the video.
  m17 [src E18] E18: A person is washing dishes in a kitchen. A sponge is being rinsed under a running faucet, with a steel wool scrubbing pad and a blue bottle on the counter. The scene is from 34:00-36:00 of the video.
  m18 [src E19] E19: Two women are sitting on a bed, using laptops and holding glasses of milk. The scene is from 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 478 tokens; budget fallbacks 5).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E19
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:1/108; 3:2/200; 4:3/270; 5:4/340; 6:5/410; 7:6/460; 8:6/460; 9:6/460; 10:6/460; 11:6/460; 12:6/460; 13:6/448/budget_evict_oldest; 14:6/448/budget_evict_oldest; 15:6/448; 16:6/474/budget_evict_oldest; 17:6/501/budget_evict_oldest; 18:6/501; 19:5/478/budget_evict_oldest
FINAL MEMORY:
  m7 [src E13] E13: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 24:00-26:00 of the video.
  m8 [src E13] A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 24:00-26:00 of the video.
  m9 [src E16] E16: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 30:00-32:00 of the video.
  m10 [src E17] E17: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 32:00-34:00 of the video.
  m11 [src E19] E19: A woman in a white coat is standing in a kitchen, holding a phone. There is a table with a book and a pen on it. The kitchen has a red and white island, a couch, and a mirror on the wall. The scene is from 36:00-36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 511 tokens; budget fallbacks 12).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/214; 3:3/321; 4:4/424; 5:4/424/budget_evict_oldest; 6:4/424/budget_evict_oldest; 7:4/424/budget_evict_oldest; 8:4/428/budget_evict_oldest; 9:4/428/budget_evict_oldest; 10:4/411/budget_evict_oldest; 11:4/412/budget_evict_oldest; 12:4/413/budget_evict_oldest; 13:4/414/budget_evict_oldest; 14:4/427/budget_evict_oldest; 15:4/424/budget_evict_oldest; 16:5/511; 17:5/511/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] E13: Two women are sitting on a couch in the living room. They are engaged in conversation, and there is a door leading to an outdoor area. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The scene is from 24:00-26:00 of the video.
  m14 [src E14] E14: A robot camera is positioned in the kitchen, capturing a view of the window and the outdoor area. The scene includes a curtain, a door with a decorative wreath, and a table with various items including a toaster, a cup, and a plate of food. The time is 26:00-28:00 of the video.
  m15 [src E15] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a table with a duster. The room has a large TV on a stand, a chandelier hanging from the ceiling, and a door leading to an outdoor area. The scene is from 28:00-30:00 of the video.
  m16 [src E16] Two women are standing in the living room, folding clothes on a table. There is a large TV on a stand, a chandelier hanging from the ceiling, and a door leading to an outdoor area. The scene is from 30:00-32:00 of the video.
  m17 [src E17] E17: Two women are sitting on a couch in the living room. They are engaged in conversation, and there is a door leading to an outdoor area. The room has a large TV on a stand, a coffee table with a book and a remote, and a chandelier hanging from the ceiling. The scene is from 32:00-32:06 of the video.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 512 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor near bottom right | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor near the bottom right corner | cited items: E03, E04, E05, E06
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
MEMORY PER STEP (lines / tokens / fallback): 1:1/124; 2:2/252; 3:3/380; 4:4/508; 5:4/512/budget_evict_oldest; 6:4/512/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 shows a busy office space with three people. One person is standing near a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 shows a busy office space with three people. One person is sitting at a desk with a laptop, another is standing near a shelf, and the third is standing near a desk with a computer. The room contains various office equipment, such as desks, chairs, and shelves. A water bottle is visible on the floor near the bottom right corner of the image. There is no readable text in the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.4 (4/10 questions correct with a valid citation; abstained on 0.7; final memory 4 lines / 452 tokens; budget fallbacks 13).
OUTCOMES: abstained=6, correct=3, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19, E20
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E19, E21
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E19, E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E19, E20, E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/132; 3:3/261; 4:4/369; 5:4/369; 6:4/369; 7:4/369; 8:4/369; 9:5/477; 10:4/457/budget_evict_oldest; 11:4/440/budget_evict_oldest; 12:4/444/budget_evict_oldest; 13:4/448/budget_evict_oldest; 14:4/449/budget_evict_oldest; 15:4/450/budget_evict_oldest; 16:4/419/budget_evict_oldest; 17:4/420/budget_evict_oldest; 18:4/420/budget_evict_oldest; 19:4/420/budget_evict_oldest; 20:4/452/budget_evict_oldest; 21:4/452/budget_evict_oldest; 22:4/452/budget_evict_oldest
FINAL MEMORY:
  m15 [src E19] E19: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
  m16 [src E20] E20: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
  m17 [src E21] E21: Two people are sitting at a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
  m18 [src E22] E22: A person is standing near a table with a laptop and papers. There is a printer on the table, a broom and dustpan on the floor, and a trash can. The room has a painting on the wall and a door in the background. The table has a green tablecloth and there is a metal cart with blue shelves under the table. The room appears to be a kitchen or a study area.
```
