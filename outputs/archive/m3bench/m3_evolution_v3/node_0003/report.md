# Node 3 (child of node 1)

Archive `m3_evolution_v3` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v3` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 1's strategy, meta harness and evaluation log (`node_0001/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The original harness lacked granularity in evaluating which elements deserve preservation beyond basic salience. By adding weighted criteria (color rarity, relational novelty) and structural constraints (controlled vocabularies), the system avoids storing redundant or vague data. Time-decay ensures freshness without losing essential historical patterns, while redundancy checks optimize token usage. Schema-based triplets improve query alignment by standardizing how information is encoded, making retrieval more reliable. These changes address observed failures (e.g., missing spatial anchors) by enforcing stricter quality gates for both factual extraction and summary generation.
- Strategy rationale: Prioritizes action/event chains enabling predictive reasoning (e.g., linking ingredient preparation to later cooking steps). Weighted scoring ensures rare/impactful details persist longer. Schema standardization improves query matching precision. Time decay balances recency bias with historical fidelity through tagged metadata access.
- Change: 1. Added explicit causality weighting for action-event relationships
- Change: 2. Defined frequency-based rarity thresholds for attribute significance
- Change: 3. Specified JSON triplet schema format for consistency
- Change: 4. Clarified compression method (semantic ID substitution)
- Change: 5. Enhanced pruning logic with pre-storage deduplication checks

## Memory strategy (`4b31bee6979e`)

```
For each incoming evidence item (e.g., video keyframe), extract **structured triples** [(object, relation, context)] prioritizing:  
1. **Causal/action events** (*handing*, *pouring*) creating cross-scene dependencies.  
2. **Distinctive attributes** (e.g., "black glove," "red sweater") and **spatio-temporal anchors** (*near doorway*, *"after 15m"*).  
3. Multi-modal combinations (e.g., *[person], [holding], [remote]* near *[sofa]*).  

Apply **weighted retention rules**:  
- High weight: Rare objects (>1% frequency threshold), recurring themes (*kitchen tools*), and multi-step workflows (*preparing food → placing on counter*).  
- Low weight: Generic descriptions (*white walls*) without contextual ties.  

Use **time-decay scoring**: Recent events retain higher relevance (+20% score/hour), degrading at 1/day. Store all via timestamped tags for retrieval.  

Encode triples in **controlled vocabulary schemas**:  
```json
{
  "relation": {"type": "action/spatial/containment"},
  "attributes": {key: value} // e.g., {"color": "maroon", "material": "wood"}
}
```  

Prune redundancies via hash-check comparisons pre-storage. Compress nouns to semantic IDs (e.g., `wardrobe_1` instead of "large wooden wardrobe") to enforce <512-token limits.
```

## Meta harness (`94c3f60a42af`)

```
"Enhance the meta-harness by explicitly defining criteria for retaining/generating contextual narratives versus static facts. For example, *only* preserve action sequences involving human-object interaction ('handing tool', 'closing drawer') if they create causal links relevant to future queries. Introduce weighted scoring for attributes (e.g., 'rare color' > 'common hue'), spatio-temporal density metrics, and relationship uniqueness thresholds. Integrate time-decay logic where older memories degrade relevance scores but remain retrievable via timestamped metadata tags. Replace raw text abstraction with schema-based triplets using controlled vocabularies (e.g., predefined relation types: 'position', 'containment', 'action'). Add redundancy checks—compare new entries against existing ones to avoid duplication before pruning. Maintain strict <512-token constraint via compressed encoding (e.g., replace noun phrases with semantic IDs)."
```

## Score

**Node score (mean over streams): 0.16** · correct 7/50 · evidence retained 0.4167 · abstained 0.88 · budget fallbacks 3

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.1 | 1/10 | 0.2857 | 3 lines, 219 tok |
| `m3r-kitchen_03` | E01-E19 | 0.1 | 1/10 | 0.25 | 2 lines, 146 tok |
| `m3r-living_room_23` | E01-E17 | 0.15 | 1/10 | 0.25 | 5 lines, 480 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.8 | 3 lines, 294 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.5 | 6 lines, 483 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m43 [src E16, E17] Person wearing a black glove holding a blue wristband near a white surface with a red strip.
m44 [src E17] Person wearing black gloves holding a blue wristband near a white surface with a red strip.
m45 [src E18] Person wearing black gloves washing a yellow sponge in a stainless steel sink. The sink is located under a running water faucet. On the countertop next to the sink, there is a steel wool pad and a blue bottle. The scene appears to be taking place in a kitchen or utility area. The colors in the image include stainless steel, black gloves, yellow sponge, and blue bottle. There is no readable text in the image.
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
m25 [src E13, E16, E17] Person A is holding a tablet and using it in a kitchen setting with a modern design featuring white countertops, a red island, and stainless steel appliances.
m33 [src E19] Person B is holding a remote control and a small object in a room with a modern design featuring white walls and a white ceiling.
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
m11 [src E11, E12, E13, E14] A living room with two people sitting on a couch. The room has a large flat-screen TV on the left wall, a chandelier, and a door leading to an outdoor area. The couch is adorned with various cushions and a red bucket is on the floor. The walls are decorated with red and gold decorations, and the overall color scheme includes shades of blue, white, and gold. The room appears to be well-lit with natural light coming from the windows.
m12 [src E12] A red bucket is on the floor in the living room.
m14 [src E14] A kitchen area with a stainless steel countertop and a window with a white curtain. Outside the window, there is a patio area with a table and chairs. On the countertop, there are various items including a toaster, a coffee maker, a plate with slices of watermelon, and a few other small objects. The wall is painted in a light color, and there is a power outlet on the wall. The overall scene appears to be a domestic kitchen setting.
m16 [src E16] A person is bending over a table, possibly adjusting or setting up a black object.
m17 [src E17] A living room with three people sitting on a couch. The room has a large TV on a stand, a coffee table with various items, and a door leading to another room. The walls are decorated with blue curtains and a red decorative item. There are several plush toys on the couch. The room has a modern and cozy atmosphere with a mix of blue and white colors.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | Water cooler | `partially_correct` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | Square | `wrong_answer` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01, E03, E04] Office setting with three people: one at desk with laptop, another near shelf, third at desk with computer. Various office items like desks, chairs, shelves, and a water cooler. Personal items include a coffee cup and a bowl on desks. Neutral color scheme with wooden elements. Whiteboard and decorations on walls.
m5 [src E05] A person is sitting at a desk with a laptop, working on it. Another person is standing at a desk holding a cup.
m6 [src E06] A small office or workspace with two individuals. One person is sitting at a desk with a laptop, while the other is standing near a desk with a computer monitor. The room contains various office supplies, including a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items. The walls are adorned with notes and a pegboard, and there is a whiteboard on the right side of the room.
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
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `invalid_citation` | yes |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Printer | `correct` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m11 [src E11, E12] The table is covered with a green tablecloth on one side and an orange tablecloth on the other.
m15 [src E15, E16] A pair of hands wearing black gloves is reaching for a piece of paper on a metal shelf. The shelf is filled with various items, including a stack of books, a notebook, and a pen. The books are stacked on the left side of the shelf, and the notebook and pen are on the right side. The background includes a wall and a floor. The colors in the image are muted, with the black gloves and metal shelf being prominent.
m24 [src E15, E16] A pair of hands wearing black gloves is reaching for a piece of paper on a metal shelf.
m25 [src E15, E16] The background includes a wall and a floor.
m26 [src E15, E16] The colors in the image are muted, with the black gloves and metal shelf being prominent.
m27 [src E22] A room with a table covered by a green and orange tablecloth. On the table, there is a printer, a laptop, and a small plant. The room has a white floor, a white wall with a painting, and a door in the background. There is a small trash can on the floor near the table. The room appears to be a home office or a study area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.1, m3r-kitchen_03 0.1, m3r-living_room_23 0.15, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 3 lines / 219 tokens; budget fallbacks 2).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (11 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (3 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (3 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/115; 2:1/50; 3:1/46; 4:1/46; 5:6/268; 6:2/130; 7:9/377; 8:14/478/budget_evict_oldest; 9:12/479/budget_evict_oldest; 10:5/192; 11:11/398; 12:3/153; 13:2/74; 14:2/111; 15:9/361; 16:3/175; 17:2/106; 18:3/219; 19:3/219
FINAL MEMORY:
  m43 [src E16, E17] Person wearing a black glove holding a blue wristband near a white surface with a red strip.
  m44 [src E17] Person wearing black gloves holding a blue wristband near a white surface with a red strip.
  m45 [src E18] Person wearing black gloves washing a yellow sponge in a stainless steel sink. The sink is located under a running water faucet. On the countertop next to the sink, there is a steel wool pad and a blue bottle. The scene appears to be taking place in a kitchen or utility area. The colors in the image include stainless steel, black gloves, yellow sponge, and blue bottle. There is no readable text in the image.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 2 lines / 146 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (2 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (8 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (2 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16, E17, E19
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:1/66; 3:1/66; 4:1/37; 5:2/79; 6:2/94; 7:2/94; 8:2/116; 9:2/87; 10:6/251; 11:11/439; 12:12/489/budget_evict_oldest; 13:8/362; 14:2/99; 15:3/202; 16:2/116; 17:2/134; 18:7/340; 19:2/146
FINAL MEMORY:
  m25 [src E13, E16, E17] Person A is holding a tablet and using it in a kitchen setting with a modern design featuring white countertops, a red island, and stainless steel appliances.
  m33 [src E19] Person B is holding a remote control and a small object in a room with a modern design featuring white walls and a white ceiling.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 480 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (1 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E14, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E11, E12, E13, E14, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E14
MEMORY PER STEP (lines / tokens / fallback): 1:1/80; 2:2/194; 3:2/225; 4:2/161; 5:2/192; 6:2/237; 7:1/33; 8:1/52; 9:1/42; 10:2/107; 11:3/216; 12:2/178; 13:3/286; 14:4/406; 15:4/376; 16:4/378; 17:5/480
FINAL MEMORY:
  m11 [src E11, E12, E13, E14] A living room with two people sitting on a couch. The room has a large flat-screen TV on the left wall, a chandelier, and a door leading to an outdoor area. The couch is adorned with various cushions and a red bucket is on the floor. The walls are decorated with red and gold decorations, and the overall color scheme includes shades of blue, white, and gold. The room appears to be well-lit with natural light coming from the windows.
  m12 [src E12] A red bucket is on the floor in the living room.
  m14 [src E14] A kitchen area with a stainless steel countertop and a window with a white curtain. Outside the window, there is a patio area with a table and chairs. On the countertop, there are various items including a toaster, a coffee maker, a plate with slices of watermelon, and a few other small objects. The wall is painted in a light color, and there is a power outlet on the wall. The overall scene appears to be a domestic kitchen setting.
  m16 [src E16] A person is bending over a table, possibly adjusting or setting up a black object.
  m17 [src E17] A living room with three people sitting on a couch. The room has a large TV on a stand, a coffee table with various items, and a door leading to another room. The walls are decorated with blue curtains and a red decorative item. There are several plush toys on the couch. The room has a modern and cozy atmosphere with a mix of blue and white colors.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 294 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (2 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E01, E03, E04
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/197; 3:2/213; 4:3/335; 5:2/177; 6:3/294
FINAL MEMORY:
  m1 [src E01, E03, E04] Office setting with three people: one at desk with laptop, another near shelf, third at desk with computer. Various office items like desks, chairs, shelves, and a water cooler. Personal items include a coffee cup and a bowl on desks. Neutral color scheme with wooden elements. Whiteboard and decorations on walls.
  m5 [src E05] A person is sitting at a desk with a laptop, working on it. Another person is standing at a desk holding a cup.
  m6 [src E06] A small office or workspace with two individuals. One person is sitting at a desk with a laptop, while the other is standing near a desk with a computer monitor. The room contains various office supplies, including a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items. The walls are adorned with notes and a pegboard, and there is a whiteboard on the right side of the room.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 483 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, invalid_citation=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E15, E16, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E11, E12
* invalid_citation | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open
  cited memory line(s) that do not exist: m22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E11, E12
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E15, E16, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/101; 2:1/34; 3:2/152; 4:2/92; 5:2/113; 6:2/196; 7:3/310; 8:4/426; 9:2/200; 10:2/238; 11:2/238; 12:2/197; 13:3/320; 14:3/175; 15:2/108; 16:3/223; 17:7/385; 18:8/493; 19:5/306; 20:5/415; 21:5/379; 22:6/483
FINAL MEMORY:
  m11 [src E11, E12] The table is covered with a green tablecloth on one side and an orange tablecloth on the other.
  m15 [src E15, E16] A pair of hands wearing black gloves is reaching for a piece of paper on a metal shelf. The shelf is filled with various items, including a stack of books, a notebook, and a pen. The books are stacked on the left side of the shelf, and the notebook and pen are on the right side. The background includes a wall and a floor. The colors in the image are muted, with the black gloves and metal shelf being prominent.
  m24 [src E15, E16] A pair of hands wearing black gloves is reaching for a piece of paper on a metal shelf.
  m25 [src E15, E16] The background includes a wall and a floor.
  m26 [src E15, E16] The colors in the image are muted, with the black gloves and metal shelf being prominent.
  m27 [src E22] A room with a table covered by a green and orange tablecloth. On the table, there is a printer, a laptop, and a small plant. The room has a white floor, a white wall with a painting, and a door in the background. There is a small trash can on the floor near the table. The room appears to be a home office or a study area.
```
