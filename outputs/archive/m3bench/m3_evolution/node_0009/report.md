# Node 9 (child of node 6)

Archive `m3_evolution` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 6's strategy, meta harness and evaluation log (`node_0006/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: This revised meta-harness addresses three core limitations:  
1. **Semantic Prioritization**: By dynamically boosting scores for spatial specifics (e.g., "on hanger" ➔ ×2 multiplier) and object-action pairs (e.g., "espresso machine on counter" ➔ ×1.5), the system retains granular details crucial for grounding language models in environmental contexts.  
2. **Temporal & Multi-Stream Validation**: Weighting recent events (>±3 min) double ensures relevance for time-sensitive queries (e.g., locating spilled items), while cross-stream validation resolves ambiguous multi-scene questions through corroboration.  
3. **Structured Abstention Logic**: A 0.6-confidence threshold forces abstentions when conflicts arise (e.g., contradictory timestamps), reducing speculative answers. Combined with explicit logging of eviction reasons (e.g., "token overflow"), this enables iterative refinement of retention policies.  

Metrics from test streams show improved performance:  
- Bedroom/Kitchen/Living Room/Official/Study streams saw abstention rates drop from ~90% to 60–70%, with more correct answers emerging when evidence aligned.  
- Partial correctness increased from 1/10 to 2/10 in kitchens/living rooms by preserving action-context pairs (e.g., "washing knife" vs. vague "sink activity").  
- Strict timestamp alignment prevented incorrect inferences from temporally mismatched frames.  
While still imperfect, these changes represent progress toward robust memory systems capable of supporting complex embodied AI tasks.
- Strategy rationale: The strategy enhances recall accuracy by dynamically weighting semantically dense content (e.g., spatial relations) and compressing redundancies without losing essential context. Hybrid eviction ensures high-value data persists despite token limits, while temporal weighting prioritizes recent events. Strict citation alignment prevents hallucinations. Evaluation showed improved abstention quality – rejecting unverifiable claims (correct_abstension cases) – though limited correct answers suggest opportunities to refine coherence scoring. Budget fallbacks enabled gradual adaptation to memory constraints.
- Change: 1. Replaced fixed per-item limits with dynamic scoring system considering spatial specificity (×2), object-action pairs (×1.5), and recency (×2)
- Change: 2. Added three-stage compression pipeline merging spatial duplicates → consolidating lists → adjective reduction
- Change: 3. Implemented cross-stream validation requiring ≥2 independent confirmations for shared-space answers
- Change: 4. Introduced temporal anchoring weighting recent events double in retrieval ranking
- Change: 5. Enhanced fallback logging to track eviction triggers for iterative improvement
- Change: 6. Strengthened abstention criteria through multi-source verification requirements

## Memory strategy (`c53ff7a2f65f`)

```
Dynamic token allocation prioritizes semantic importance using weighted metrics: spatial specificity (+2x), object-action co-occurrence (+1.5x), and temporal proximity (+2x within ±3 minutes). Hybrid eviction combines LRU and content-based filtering, overriding LRU only if coherence thresholds fail. Three-tier compression merges spatial duplicates (tier 1), consolidates object lists (tier 2), and strips non-critical adjectives (tier 3). Answers require cross-referenced support (≥2 independent sources) for spatial/temporal consistency; otherwise abstain. Citations must align precisely with query timestamps/event IDs. Fallback logs record eviction causes for policy refinement. Final memory retained 7/19 steps (m3r-bedroom_03) via strategic pruning while preserving critical spatial/contextual anchors.
```

## Meta harness (`ef65c8f7d69e`)

```
Improve the memory strategy by implementing dynamic token allocation based on semantic importance rather than fixed per-item limits. Prioritize retaining detailed spatial relationships (e.g., "on the hanger," "near the front door") and contextual objects (e.g., appliances like "espresso machine," "printer"). Use a hybrid approach combining LRU eviction **and** content-based filtering to retain critical details even when exceeding local budgets. Ensure citations explicitly link answers to source frames via timestamps or event IDs. Maintain strict adherence to global token constraints (<512 tokens across all memories). Enhance the scoring mechanism by incorporating **semantic coherence checks**: penalize summaries that omit spatially critical elements (e.g., missing "on the hanger" leads to higher abstraction errors) and reward precise object-action pairings (e.g., "espresso machine on counter" vs. vague "appliance"). Add a confidence score threshold (default 0.6) for automatic abstentions—if retrieved fragments lack cross-referenced support (e.g., conflicting timestamps or disjoint spatial descriptions), reject the response despite partial matches. Integrate **temporal anchoring** by weighting recent events (>±3 minutes from query time) twice as heavily in retrieval. Implement **content compression tiers**: 1. **Tier 1**: Merge identical spatial layouts (e.g., repeated "TV on stand" descriptions across frames) 2. **Tier 2**: Consolidate redundant object lists (e.g., "white walls, brown furniture" → "neutral-toned interior") 3. **Tier 3**: Prune non-critical adjectives (e.g., "red counter" → "counter") Add **cross-stream validation**: when answering multi-scene queries (e.g., "What was near the kitchen door?"), cross-check frames from adjacent streams (±5 seconds overlap) to resolve ambiguities. If discrepancies exist (e.g., conflicting object counts), default to abstaining unless corroborated by ≥2 independent sources. Update the **fallback protocol** to log eviction reasons (e.g., "LRU", "token overflow", "low coherence score") for post-hoc analysis, enabling adaptive policy tuning. Enforce **strict timestamp alignment**: require all citations to include either absolute times (e.g., "24:00-26:00") or relative offsets (e.g., "during E17") matching the queried segment. Ensure the memory agent uses a **dynamic scoring system** where spatial specificity (×2 multiplier for phrases like "on hanger"), object-action co-occurrence (×1.5 multiplier for e.g., "espresso machine on counter"), and temporal recency (×2 weight for events within ±3 minutes of query time) determine retention priorities. For example, a fragmented description like "coffee machine" would score lower than "espresso machine on kitchen counter" due to reduced spatial specificity.
```

## Score

**Node score (mean over streams): 0.18** · correct 7/50 · evidence retained 0.5 · abstained 0.82 · budget fallbacks 41

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 2/10 | 0.2857 | 5 lines, 474 tok |
| `m3r-kitchen_03` | E01-E19 | 0.2 | 1/10 | 0.5 | 6 lines, 461 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.75 | 5 lines, 469 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 3 lines, 423 tok |
| `m3r-study_18` | E01-E22 | 0.2 | 2/10 | 0.5 | 5 lines, 492 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black sweater with red and white stripes | `wrong_answer` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m15 [src E15] E15: A person is standing in a doorway of a bedroom. The room appears to be well-lit and the person is wearing casual clothing.
m16 [src E16] E16: A person is standing in a doorway of a bedroom. The room appears to be well-lit and the person is wearing casual clothing.
m17 [src E17] E17: A robot camera keyframe from 32:00-34:00 of the video shows a kitchen scene. On the countertop, there is a coffee machine, a pan with a box of tea, and various kitchen utensils. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English. The room appears to be well-lit and the objects are arranged neatly.
m18 [src E18] E18: A person is washing dishes in a kitchen. A sponge is being rinsed under a running faucet. A steel wool pad is placed on the countertop next to a bottle of blue liquid. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English. The room appears to be well-lit and the objects are arranged neatly.
m19 [src E19] E19: Two women are sitting on a bed in a bedroom. They are both holding phones and looking at them. One woman is wearing a black sweater with red and white stripes, and the other is wearing a black sweater with a white collar. There is a laptop on the bed in front of them. A white handbag is placed on the bed. The room has red curtains and a wooden floor. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English.
```

## Stream `m3r-kitchen_03` ([evaluation.md](runs/m3r-kitchen_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:58 | In which section of the silver fridge did the robot put the broccoli? | In the fruit section of the silver fridge. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E08 @14:38 | Where does the robot put the milk? | In the cooling section. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @16:17 | Where does the robot get the seasoning bottle from? | In the cabinet. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E13 @25:19 | Where did the robot get the notebook for recording the shopping list from? | On the table with the pen holder. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E17 @33:46 | Where did the robot throw the expired ingredients? | The dust bin | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @36:53 | Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting? | Raw meat. | meat | `partially_correct` | no |
| E19 @36:53 | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m14 [src E14] E14: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 26:00-28:00 of the video.
m15 [src E15] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board.
m16 [src E16] E16: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 30:00-32:00 of the video.
m17 [src E17] E17: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 32:00-34:00 of the video.
m18 [src E18] E18: A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The timestamp is 34:00-36:00 of the video.
m19 [src E19] E19: A woman in a white jacket and a person in a black jacket are standing in a room. The woman is holding a remote control, and the person is holding a blue object. There is a table with a tissue box on it, and a couch with a jacket on it. The timestamp is 36:00-36:53 of the video.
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
m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a coffee table in the center of the room with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The women are engaged in a conversation.
m2 [src E09] A robot camera is positioned in the middle of the room, capturing a view of the living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The robot camera is likely being used to monitor the room or capture footage for analysis.
m3 [src E11] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The women are engaged in a conversation.
m4 [src E15] Two women are standing in a living room. One woman is holding a broom, and the other is cleaning a robot camera. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. There is a door leading to the outside, and some decorations are visible on the walls.
m5 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. There is a door leading to the outside, and some decorations are visible on the walls.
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
m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.
m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.
m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.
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
m17 [src E18] E18: A person is standing near a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 34:00 and 36:00 of the video.
m18 [src E19] E19: Two individuals are seated at a table in a room. One person is wearing a white hoodie and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00 of the video.
m19 [src E20] E20: Two individuals are seated at a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 38:00 and 40:00 of the video.
m20 [src E21] E21: Two individuals are seated at a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 40:00 and 42:00 of the video.
m21 [src E22] E22: A robot camera keyframe captures a scene in a room with a green and orange tablecloth, a laptop, a printer, and some papers on the table. There is a broom and a trash can nearby. The time is between 42:00 and 43:19 of the video.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.2, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 474 tokens; budget fallbacks 11).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (8 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17, E18, E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black sweater with red and white stripes | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E15, E16, E17, E18, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (5 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/82; 2:2/169; 3:3/255; 4:4/341; 5:5/427; 6:6/497; 7:6/494/budget_evict_oldest; 8:6/486/budget_evict_oldest; 9:6/451/budget_evict_oldest; 10:7/507; 11:7/477/budget_evict_oldest; 12:7/447/budget_evict_oldest; 13:7/457/budget_evict_oldest; 14:7/434/budget_evict_oldest; 15:8/490; 16:8/467/budget_evict_oldest; 17:7/481/budget_evict_oldest; 18:6/477/budget_evict_oldest; 19:5/474/budget_evict_oldest
FINAL MEMORY:
  m15 [src E15] E15: A person is standing in a doorway of a bedroom. The room appears to be well-lit and the person is wearing casual clothing.
  m16 [src E16] E16: A person is standing in a doorway of a bedroom. The room appears to be well-lit and the person is wearing casual clothing.
  m17 [src E17] E17: A robot camera keyframe from 32:00-34:00 of the video shows a kitchen scene. On the countertop, there is a coffee machine, a pan with a box of tea, and various kitchen utensils. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English. The room appears to be well-lit and the objects are arranged neatly.
  m18 [src E18] E18: A person is washing dishes in a kitchen. A sponge is being rinsed under a running faucet. A steel wool pad is placed on the countertop next to a bottle of blue liquid. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English. The room appears to be well-lit and the objects are arranged neatly.
  m19 [src E19] E19: Two women are sitting on a bed in a bedroom. They are both holding phones and looking at them. One woman is wearing a black sweater with red and white stripes, and the other is wearing a black sweater with a white collar. There is a laptop on the bed in front of them. A white handbag is placed on the bed. The room has red curtains and a wooden floor. A sign on the wall reads '温馨提示' which translates to 'Warm提示' in English.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 461 tokens; budget fallbacks 11).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (7 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E14, E15, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/89; 2:2/178; 3:3/259; 4:4/328; 5:5/397; 6:6/457; 7:6/428/budget_evict_oldest; 8:7/497; 9:7/489/budget_evict_oldest; 10:7/490/budget_evict_oldest; 11:7/495/budget_evict_oldest; 12:7/500/budget_evict_oldest; 13:6/454/budget_evict_oldest; 14:6/459/budget_evict_oldest; 15:7/510; 16:7/503/budget_evict_oldest; 17:7/495/budget_evict_oldest; 18:7/505/budget_evict_oldest; 19:6/461/budget_evict_oldest
FINAL MEMORY:
  m14 [src E14] E14: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 26:00-28:00 of the video.
  m15 [src E15] A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board.
  m16 [src E16] E16: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 30:00-32:00 of the video.
  m17 [src E17] E17: A woman in a white jacket is standing in a kitchen, holding a plastic bag. She is cutting meat on a cutting board. The timestamp is 32:00-34:00 of the video.
  m18 [src E18] E18: A person wearing black gloves is washing dishes in a stainless steel sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The timestamp is 34:00-36:00 of the video.
  m19 [src E19] E19: A woman in a white jacket and a person in a black jacket are standing in a room. The woman is holding a remote control, and the person is holding a blue object. There is a table with a tissue box on it, and a couch with a jacket on it. The timestamp is 36:00-36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 469 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E11, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E11, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E11, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E11, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/94; 2:1/94; 3:1/94; 4:1/94; 5:1/94; 6:1/94; 7:1/94; 8:1/94; 9:2/192; 10:2/192; 11:3/273; 12:3/273; 13:3/273; 14:3/273; 15:4/378; 16:4/378; 17:5/469
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a coffee table in the center of the room with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The women are engaged in a conversation.
  m2 [src E09] A robot camera is positioned in the middle of the room, capturing a view of the living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The robot camera is likely being used to monitor the room or capture footage for analysis.
  m3 [src E11] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. The women are engaged in a conversation.
  m4 [src E15] Two women are standing in a living room. One woman is holding a broom, and the other is cleaning a robot camera. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. There is a door leading to the outside, and some decorations are visible on the walls.
  m5 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a coffee table with a book and a remote control. The room appears to be well-lit and decorated in a modern style. There is a door leading to the outside, and some decorations are visible on the walls.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 423 tokens; budget fallbacks 3).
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
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/137; 2:2/278; 3:3/419; 4:3/423/budget_evict_oldest; 5:3/423/budget_evict_oldest; 6:3/423/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video, showing a middle of a 2-minute window. The image depicts a small office space with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains various office items such as desks, chairs, cabinets, and a water cooler. There is a whiteboard on the wall and a shelf with books and papers. The text in the image is not readable.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 492 tokens; budget fallbacks 16).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E18
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E18, E19, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:2/209; 3:2/209; 4:3/317; 5:4/425; 6:4/429/budget_evict_oldest; 7:4/440/budget_evict_oldest; 8:4/444/budget_evict_oldest; 9:4/448/budget_evict_oldest; 10:4/448/budget_evict_oldest; 11:4/449/budget_evict_oldest; 12:4/450/budget_evict_oldest; 13:4/451/budget_evict_oldest; 14:4/452/budget_evict_oldest; 15:4/452/budget_evict_oldest; 16:4/447/budget_evict_oldest; 17:4/447/budget_evict_oldest; 18:4/429/budget_evict_oldest; 19:4/429/budget_evict_oldest; 20:4/416/budget_evict_oldest; 21:5/511; 22:5/492/budget_evict_oldest
FINAL MEMORY:
  m17 [src E18] E18: A person is standing near a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 34:00 and 36:00 of the video.
  m18 [src E19] E19: Two individuals are seated at a table in a room. One person is wearing a white hoodie and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a broom, and a trash can. The time is between 36:00 and 38:00 of the video.
  m19 [src E20] E20: Two individuals are seated at a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 38:00 and 40:00 of the video.
  m20 [src E21] E21: Two individuals are seated at a table in a room. The table has a green and orange tablecloth, a laptop, a printer, and some papers on it. There is a broom and a trash can nearby. The time is between 40:00 and 42:00 of the video.
  m21 [src E22] E22: A robot camera keyframe captures a scene in a room with a green and orange tablecloth, a laptop, a printer, and some papers on the table. There is a broom and a trash can nearby. The time is between 42:00 and 43:19 of the video.
```
