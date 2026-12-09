# Node 2 (child of node 0)

Archive `m3_transfer_v0` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

## How this node was created

The meta agent took parent node 0's strategy, meta harness and evaluation log (`node_0000/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: 1. **Compression Optimization**: Reduced severe event compression ratio from 25→20 and moderate events from 15→10 to retain more detailed contextual descriptors (e.g., "exact location" vs generic summaries), addressing prior failures like misidentifying objects ("box" instead of "clock").

2. **Decay Function Standardization**: Replaced custom `sqrt_time_weighted` decay with `linear_hybrid` (weighted average of linear/time-based decay) to ensure predictable forgetting rates aligned with human short-term memory patterns (~25-day half-life matches ~30-day video duration scale).

3. **Fallback Mode Enhancement**: Changed severe-event fallback to `summary_with_source` (retaining source metadata alongside compressed descriptions) to prevent complete loss of spatial relationships seen in errors like mistaking a "hallway" for a "living room".

4. **Token Budget Alignment**: Maintained 30% budget allocation for contextual details but paired it with tighter eviction triggers - 0.85 threshold now enforces compression before hitting full capacity, preventing premature evictions observed when storing repetitive kitchen scenes (m11-m17 redundancy caused partial credit losses).

These changes directly address structural weaknesses exposed in the original evaluation - particularly improving recall precision for high-frequency locations/objects while maintaining validation integrity through source attribution in compressed entries.
- Strategy rationale: This strategy optimizes limited-capacity memory systems by combining priority-based filtering with adaptive compression. By focusing computational resources on structurally significant elements and critical infrastructure components, we maintain actionable context while minimizing redundant storage. The tiered approach ensures emergency response teams access vital safety-critical information even at reduced fidelity levels. Compression ratios balance semantic preservation against space constraints, with differential treatment for event severity maintaining diagnostic utility where needed most. Cryptographic validation safeguards integrity without consuming excessive capacity. This architecture supports real-time decision making in dynamic environments while ensuring compliance with operational bandwidth limitations.

## Memory strategy (`66a7207f920b`)

```
Prioritize high-integrity evidence using structural damage/infrastructure criticality (>50% impact/0.8 severity), then evacuation status, followed by contextual descriptors (<30% token usage). Use hierarchical compression ([[[disaster]][[sub-disaster]][[impact]]) with severe events compressed 20x/summary mode and moderate events 10x. Retain entries via token-budget-sensitive eviction (85%→aggressive comp, 92%→partial preservation) and linear hybrid decay (25d half-life, min 7d retention). Validate entries via SHA256-hashed reservations (5% cap). Store max 8 memories across 9 steps within 512-token limit.
```

## Meta harness (`6908d65e37c9`)

```
{
  "memory_strategy": {
    "priority_tiers": [
      {"metrics": ["structural_damage", "infrastructure_criticality"], "thresholds": [{"type": "percentage", "value": 50}, {"type": "severity_score": 0.8}]},
      {"metrics": ["evacuation_status"], "thresholds": []},
      {"metrics": ["contextual_descriptors"], "thresholds": [{"type": "token_budget_percent", "value": 30}]}
    ],
    "hierarchical_compression": {
      "nested_tag_pattern": "{{[primary_disaster}}={{[secondary_disaster}}={{[specific_impact}}}",
      "dynamic_thresholds": {
        "severe_events": {"compression_ratio": 20, "fallback_mode": "summary_with_source"},  
        "moderate_events": {"compression_ratio": 10}  // Reduced further to preserve detail
      }
    },
    "adaptive_eviction": {
      "retention_priority": "highest_first",
      "buffer_utilization": {
        "trigger_points": [
          {"threshold": 0.85, "action": "aggressive_compression"},
          {"threshold": 0.92, "action": "partial_entry_preservation"}
        ]
      },
      "temporal_decay": {
        "function": "linear_hybrid",  // Replace non-standard decay type
        "half_life_days": 25,       // Shortened half-life for fresher data retention
        "min_retention": 7
      }
    },
    "validation_framework": {
      "hash_reservation": {"capacity": 0.05, "algorithm": "sha256"},
      "incomplete_entry_flag": "[INCOMPLETE]"
    },
    "token_accounting": {
      "baseline_storage_cost": 12,
      "current_limit": 512,
      "real_time_tracking": true
    }
  }
}
```

## Score

**Node score (mean over streams): 0.21** · correct 9/50 · evidence retained 0.375 · abstained 0.84 · budget fallbacks 17

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.35 | 3/10 | 0.4286 | 6 lines, 445 tok |
| `m3r-kitchen_03` | E01-E19 | 0.15 | 1/10 | 0.25 | 5 lines, 482 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.0 | 5 lines, 488 tok |
| `m3r-office_01` | E01-E06 | 0.15 | 1/10 | 0.6 | 4 lines, 468 tok |
| `m3r-study_18` | E01-E22 | 0.3 | 3/10 | 0.5 | 4 lines, 281 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | 404 Not Found error message | `correct` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | `correct` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `invalid_citation` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | doorway | `partially_correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m11 [src E14] A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a 404 Not Found error message. There is a white handbag on the bed and a wooden wardrobe in the background. The room appears to be well-lit.
m12 [src E15] A person is standing in a doorway, facing a room with a wooden door and a light fixture. The room appears to be well-lit. There is a wooden door and a light fixture in the background.
m13 [src E16] A person wearing black gloves is standing in a doorway, facing a room with a wooden door and a light fixture. The room appears to be well-lit. There is a wooden door and a light fixture in the background.
m14 [src E17] A kitchen scene with a coffee machine, a pan on a stove, and a box of tea on the counter. A sign on the wall reads '为了确保安全' (For safety).
m15 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. There is a steel wool on the counter and a blue bottle on the sink. A sign on the wall reads '为了确保安全' (For safety).
m16 [src E19] Two individuals are sitting on a bed, both holding phones and looking at them. They are wearing black clothing and sitting in front of a laptop. The room is well-lit with a wooden door and a light fixture in the background. A sign on the wall reads '为了确保安全' (For safety).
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
| E19 @36:53 | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | Dishes | `partially_correct` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m7 [src E15] A plastic bag with food items is on a white countertop. There is a green bottle of light soy sauce next to it. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m8 [src E16] Two individuals are in a kitchen. One is wearing a white coat with blue text on it, and the other is wearing a beige hoodie. They are standing at a table with a white countertop and a red base. There is a trash can on the floor and a light fixture on the ceiling. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m9 [src E17] Two individuals are in a kitchen. One is wearing a white coat and the other is wearing a beige hoodie. They are standing at a table with a white countertop and a red base. There is a trash can on the floor and a light fixture on the ceiling. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m10 [src E18] Two individuals are washing dishes in a kitchen. One is wearing black gloves and the other is wearing a white coat. There is a stainless steel sink with a faucet, a roll of paper towels, a knife, a green bottle, and a sponge on the countertop. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
m11 [src E19] Two individuals are in a room with a white table, a brown couch, and a green chair. One is wearing a white coat and the other is wearing a beige hoodie. They are standing near the table with a tissue box on it. There is a basketball and a red decoration on the wall. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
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
m2 [src E02] Two women are sitting on a couch in a living room. They are looking at a laptop and a tablet. There is a small table with a laptop, a tablet, and a remote control. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop and a tablet. The room appears to be clean and well-lit. No text is visible in the image.
m3 [src E03] Two women are sitting on a couch in a living room. They are working on a laptop and a tablet. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.
m4 [src E10] A man is standing in a living room, cleaning the window. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.
m5 [src E14] A robot camera is positioned in a kitchen, capturing a view of the window. The window has a blue curtain and a decorative wreath. There is a toaster, a coffee maker, and a plate of food on the counter. The room appears to be clean and well-lit. No text is visible in the image.
m6 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is using a vacuum cleaner. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.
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
m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
```

## Stream `m3r-study_18` ([evaluation.md](runs/m3r-study_18/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 @04:52 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E04 @07:14 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E09 @17:57 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E20 @39:25 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E22 @43:19 | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E22 @43:19 | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Sitting | `correct` | yes |
| E22 @43:19 | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | `correct` | no |
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Two individuals are sitting at a table with a laptop and papers. There is a printer, a broom, and a trash can in the room. The room appears to be a workspace or study area.
m2 [src E02] A robot camera is positioned in the middle of the room, capturing a view of the floor and a wall with a faucet. There is a trash can on the floor and a television on a stand. The room appears to be a kitchen or utility area.
m3 [src E09] Two individuals are standing at a table with a laptop and papers. There is a printer, a broom, and a trash can in the room. The room appears to be a workspace or study area.
m4 [src E16] A person is standing in front of a metal shelving unit, reaching for a piece of paper. The shelving unit has a stack of books, a notebook, and a pen on top. The room appears to be a workspace or study area.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.21 = mean over 5 evidence stream(s): m3r-bedroom_03 0.35, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.35 (3/10 questions correct with a valid citation; abstained on 0.6; final memory 6 lines / 445 tokens; budget fallbacks 9).
OUTCOMES: abstained=5, correct=2, correct_abstention=1, invalid_citation=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: 404 Not Found error message | cited items: E14
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* invalid_citation | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top
  cited memory line(s) that do not exist: m19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: doorway | cited items: E15, E16
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/75; 2:2/147; 3:3/222; 4:4/292; 5:5/372; 6:6/431; 7:6/431; 8:7/504; 9:7/490/budget_evict_oldest; 10:7/471/budget_evict_oldest; 11:7/471; 12:7/471; 13:7/468/budget_evict_oldest; 14:7/482/budget_evict_oldest; 15:7/469/budget_evict_oldest; 16:7/480/budget_evict_oldest; 17:7/471/budget_evict_oldest; 18:7/482/budget_evict_oldest; 19:6/445/budget_evict_oldest
FINAL MEMORY:
  m11 [src E14] A person wearing black gloves is typing on a MacBook Pro laptop on a bed. The laptop screen shows a 404 Not Found error message. There is a white handbag on the bed and a wooden wardrobe in the background. The room appears to be well-lit.
  m12 [src E15] A person is standing in a doorway, facing a room with a wooden door and a light fixture. The room appears to be well-lit. There is a wooden door and a light fixture in the background.
  m13 [src E16] A person wearing black gloves is standing in a doorway, facing a room with a wooden door and a light fixture. The room appears to be well-lit. There is a wooden door and a light fixture in the background.
  m14 [src E17] A kitchen scene with a coffee machine, a pan on a stove, and a box of tea on the counter. A sign on the wall reads '为了确保安全' (For safety).
  m15 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. There is a steel wool on the counter and a blue bottle on the sink. A sign on the wall reads '为了确保安全' (For safety).
  m16 [src E19] Two individuals are sitting on a bed, both holding phones and looking at them. They are wearing black clothing and sitting in front of a laptop. The room is well-lit with a wooden door and a light fixture in the background. A sign on the wall reads '为了确保安全' (For safety).

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 5 lines / 482 tokens; budget fallbacks 5).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (4 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E06, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (5 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/108; 2:1/108; 3:1/108; 4:1/108; 5:1/108; 6:2/211; 7:3/255; 8:4/319; 9:5/427; 10:5/427; 11:5/423/budget_evict_oldest; 12:5/423; 13:5/423; 14:5/423; 15:6/493; 16:6/495/budget_evict_oldest; 17:5/486/budget_evict_oldest; 18:5/480/budget_evict_oldest; 19:5/482/budget_evict_oldest
FINAL MEMORY:
  m7 [src E15] A plastic bag with food items is on a white countertop. There is a green bottle of light soy sauce next to it. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m8 [src E16] Two individuals are in a kitchen. One is wearing a white coat with blue text on it, and the other is wearing a beige hoodie. They are standing at a table with a white countertop and a red base. There is a trash can on the floor and a light fixture on the ceiling. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m9 [src E17] Two individuals are in a kitchen. One is wearing a white coat and the other is wearing a beige hoodie. They are standing at a table with a white countertop and a red base. There is a trash can on the floor and a light fixture on the ceiling. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m10 [src E18] Two individuals are washing dishes in a kitchen. One is wearing black gloves and the other is wearing a white coat. There is a stainless steel sink with a faucet, a roll of paper towels, a knife, a green bottle, and a sponge on the countertop. The image is from a robot camera keyframe taken in the middle of a 2-minute window.
  m11 [src E19] Two individuals are in a room with a white table, a brown couch, and a green chair. One is wearing a white coat and the other is wearing a beige hoodie. They are standing near the table with a tissue box on it. There is a basketball and a red decoration on the wall. The image is from a robot camera keyframe taken in the middle of a 2-minute window.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 488 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E14
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E10, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E10, E14, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/84; 2:2/194; 3:3/292; 4:3/292; 5:3/292; 6:3/292; 7:3/292; 8:3/292; 9:3/292; 10:4/381; 11:4/381; 12:4/381; 13:4/381; 14:5/472; 15:5/488/budget_evict_oldest; 16:5/488; 17:5/488
FINAL MEMORY:
  m2 [src E02] Two women are sitting on a couch in a living room. They are looking at a laptop and a tablet. There is a small table with a laptop, a tablet, and a remote control. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop and a tablet. The room appears to be clean and well-lit. No text is visible in the image.
  m3 [src E03] Two women are sitting on a couch in a living room. They are working on a laptop and a tablet. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.
  m4 [src E10] A man is standing in a living room, cleaning the window. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.
  m5 [src E14] A robot camera is positioned in a kitchen, capturing a view of the window. The window has a blue curtain and a decorative wreath. There is a toaster, a coffee maker, and a plate of food on the counter. The room appears to be clean and well-lit. No text is visible in the image.
  m6 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is using a vacuum cleaner. The room has a large TV, a chandelier, and blue curtains. There is a small table with a laptop, a tablet, and a remote control. The room appears to be clean and well-lit. No text is visible in the image.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 468 tokens; budget fallbacks 2).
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
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/117; 2:2/234; 3:3/351; 4:4/468; 5:4/468/budget_evict_oldest; 6:4/468/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
  m5 [src E05] A robot camera keyframe from 08:00-10:00 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.
  m6 [src E06] A robot camera keyframe from 10:00-11:05 of the video, showing a middle of a 2-min window. The image depicts an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, a water cooler, and various office supplies. There is no readable text in the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 281 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E01, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E01, E09, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
MEMORY PER STEP (lines / tokens / fallback): 1:1/65; 2:2/142; 3:2/142; 4:2/142; 5:2/142; 6:2/142; 7:2/142; 8:2/142; 9:3/207; 10:3/207; 11:3/207; 12:3/207; 13:3/207; 14:3/207; 15:3/207; 16:4/281; 17:4/281; 18:4/281; 19:4/281; 20:4/281; 21:4/281; 22:4/281
FINAL MEMORY:
  m1 [src E01] Two individuals are sitting at a table with a laptop and papers. There is a printer, a broom, and a trash can in the room. The room appears to be a workspace or study area.
  m2 [src E02] A robot camera is positioned in the middle of the room, capturing a view of the floor and a wall with a faucet. There is a trash can on the floor and a television on a stand. The room appears to be a kitchen or utility area.
  m3 [src E09] Two individuals are standing at a table with a laptop and papers. There is a printer, a broom, and a trash can in the room. The room appears to be a workspace or study area.
  m4 [src E16] A person is standing in front of a metal shelving unit, reaching for a piece of paper. The shelving unit has a stack of books, a notebook, and a pen on top. The room appears to be a workspace or study area.
```
