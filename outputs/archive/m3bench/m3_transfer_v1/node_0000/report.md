# Node 0 (root)

Archive `m3_transfer_v1` · dataset `m3bench` · base stream `w120` · 5 evidence stream(s) of 19 items · budget 512 tokens · profile `minimal_v2` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Each question is answered from the memory at its ask time; the memory agent never sees them.

Root node transferred from node `disastervqa/qwen_population/19` (score there 0.28, memory agent qwen2-vl-7b): its memory strategy and meta harness, unchanged.

## Memory strategy (`01585e666e43`)

```
Implements a prioritized hierarchical memory system with structured tagging and dynamic resource management. Stores evidence using nested tags [[[primary_disaster]][[secondary_disaster]][[specific_impact]]], retaining only highest-priority information based on predefined thresholds. Utilizes 15% compression ratio during moderate events and preserves critical metrics exactly despite storage costs. Maintains temporal decay function sqrt_time_weighted(h=30d) while reserving 5% capacity for cryptographic validation. Memory updates follow strict sequence: assess token limits > compress low-value content > archive expired records. Currently stores 8 active memories across 9 steps within 512-token cap, demonstrating effective utilization of buffer zones between threshold actions.
```

## Meta harness (`1fed9eee889b`)

```
{
  "memory_strategy": {
    "priority_tiers": [
      {"metrics": ["structural_damage", "infrastructure_criticality"], "thresholds": [{"type": "percentage", "value": 50}, {"type": "severity_score": 0.8}]},
      {"metrics": ["evacuation_status"], "thresholds": []},
      {"metrics": ["contextual_descriptors"], "thresholds": [{"type": "token_budget_percent", "value": 30}]}
    ],
    "hierarchical_compression": {
      "nested_tag_pattern": "{{[primary_disaster}}}={{[secondary_disaster}}}={{[specific_impact}}}",
      "dynamic_thresholds": {
        "severe_events": {"compression_ratio": 25, "fallback_mode": "exact_values"},
        "moderate_events": {"compression_ratio": 15}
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
        "function": "sqrt_time_weighted",
        "half_life_days": 30,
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

**Node score (mean over streams): 0.18** · correct 8/50 · evidence retained 0.5833 · abstained 0.88 · budget fallbacks 37

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `m3r-bedroom_03` | E01-E19 | 0.25 | 2/10 | 0.7143 | 9 lines, 495 tok |
| `m3r-kitchen_03` | E01-E19 | 0.1 | 1/10 | 0.5 | 9 lines, 495 tok |
| `m3r-living_room_23` | E01-E17 | 0.1 | 1/10 | 0.25 | 9 lines, 494 tok |
| `m3r-office_01` | E01-E06 | 0.1 | 1/10 | 0.8 | 5 lines, 270 tok |
| `m3r-study_18` | E01-E22 | 0.35 | 3/10 | 0.5 | 9 lines, 495 tok |

## Stream `m3r-bedroom_03` ([evaluation.md](runs/m3r-bedroom_03/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E11 @21:22 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E16 @30:37 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E19 @37:14 | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E19 @37:14 | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | Robot camera keyframe | `wrong_answer` | yes |
| E19 @37:14 | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @37:14 | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | `partially_correct` | no |
| E19 @37:14 | Which room did the camera visit right before the kitchen? | The living room (with the TV). | Living room | `correct` | yes |
| E19 @37:14 | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-37:14 of the video.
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
| E19 @36:53 | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E19 @36:53 | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-36:53 of the video.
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
m9 [src E09] Robot camera keyframe (middle of the 2-min window), posted 16:00-18:00 of the video.
m10 [src E10] Robot camera keyframe (middle of the 2-min window), posted 18:00-20:00 of the video.
m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-32:06 of the video.
```

## Stream `m3r-office_01` ([evaluation.md](runs/m3r-office_01/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E02 @03:25 | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E03 @05:38 | Where are the documents that were just dealt with? | in the filing cabinet | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E05 @09:53 | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | Where can the robot get water for Daniel? | From the water container in front of the desk | NOT_ENOUGH_EVIDENCE | `abstained` | — |
| E06 @11:05 | At 01:00, what color is the standing person's jacket? | Yellow | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | NOT_ENOUGH_EVIDENCE | `abstained` | no |
| E06 @11:05 | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What shape is the tabletop on the small table between the two desks? | Round | NOT_ENOUGH_EVIDENCE | `abstained` | yes |
| E06 @11:05 | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m1 [src E01] Robot camera keyframe (middle of the 2-min window), posted 00:00-02:00 of the video.
m3 [src E03] Robot camera keyframe (middle of the 2-min window), posted 04:00-06:00 of the video.
m4 [src E04] Robot camera keyframe (middle of the 2-min window), posted 06:00-08:00 of the video.
m5 [src E05] Robot camera keyframe (middle of the 2-min window), posted 08:00-10:00 of the video.
m6 [src E06] Robot camera keyframe (middle of the 2-min window), posted 10:00-11:05 of the video.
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
| E22 @43:19 | What device sits on the green-covered table to the left of the closed laptop? | A printer | Robot camera | `partially_correct` | yes |
| E22 @43:19 | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | `correct_abstention` | — |

Final memory:

```
m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-38:00 of the video.
m20 [src E20] Robot camera keyframe (middle of the 2-min window), posted 38:00-40:00 of the video.
m21 [src E21] Robot camera keyframe (middle of the 2-min window), posted 40:00-42:00 of the video.
m22 [src E22] Robot camera keyframe (middle of the 2-min window), posted 42:00-43:19 of the video.
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.35
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 9 lines / 495 tokens; budget fallbacks 9).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (9 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (9 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: Robot camera keyframe | cited items: E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: Living room | cited items: E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (9 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:3/162; 5:4/216; 6:5/270; 7:6/324; 8:7/378; 9:8/432; 10:9/487; 11:9/488/budget_evict_oldest; 12:9/489/budget_evict_oldest; 13:9/490/budget_evict_oldest; 14:9/491/budget_evict_oldest; 15:9/492/budget_evict_oldest; 16:9/493/budget_evict_oldest; 17:9/494/budget_evict_oldest; 18:9/495/budget_evict_oldest; 19:9/495/budget_evict_oldest
FINAL MEMORY:
  m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
  m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
  m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
  m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
  m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
  m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
  m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
  m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
  m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 9 lines / 495 tokens; budget fallbacks 9).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (7 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (8 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06, E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (9 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (9 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (9 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (9 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (9 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (9 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (9 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:3/162; 5:4/216; 6:5/270; 7:6/324; 8:7/378; 9:8/432; 10:9/487; 11:9/488/budget_evict_oldest; 12:9/489/budget_evict_oldest; 13:9/490/budget_evict_oldest; 14:9/491/budget_evict_oldest; 15:9/492/budget_evict_oldest; 16:9/493/budget_evict_oldest; 17:9/494/budget_evict_oldest; 18:9/495/budget_evict_oldest; 19:9/495/budget_evict_oldest
FINAL MEMORY:
  m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
  m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
  m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
  m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
  m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
  m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
  m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
  m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
  m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 9 lines / 494 tokens; budget fallbacks 7).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (8 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (9 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (9 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:3/162; 5:4/216; 6:5/270; 7:6/324; 8:7/378; 9:8/432; 10:9/487; 11:9/488/budget_evict_oldest; 12:9/489/budget_evict_oldest; 13:9/490/budget_evict_oldest; 14:9/491/budget_evict_oldest; 15:9/492/budget_evict_oldest; 16:9/493/budget_evict_oldest; 17:9/494/budget_evict_oldest
FINAL MEMORY:
  m9 [src E09] Robot camera keyframe (middle of the 2-min window), posted 16:00-18:00 of the video.
  m10 [src E10] Robot camera keyframe (middle of the 2-min window), posted 18:00-20:00 of the video.
  m11 [src E11] Robot camera keyframe (middle of the 2-min window), posted 20:00-22:00 of the video.
  m12 [src E12] Robot camera keyframe (middle of the 2-min window), posted 22:00-24:00 of the video.
  m13 [src E13] Robot camera keyframe (middle of the 2-min window), posted 24:00-26:00 of the video.
  m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
  m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
  m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
  m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-32:06 of the video.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 270 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (5 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:3/162; 5:4/216; 6:5/270
FINAL MEMORY:
  m1 [src E01] Robot camera keyframe (middle of the 2-min window), posted 00:00-02:00 of the video.
  m3 [src E03] Robot camera keyframe (middle of the 2-min window), posted 04:00-06:00 of the video.
  m4 [src E04] Robot camera keyframe (middle of the 2-min window), posted 06:00-08:00 of the video.
  m5 [src E05] Robot camera keyframe (middle of the 2-min window), posted 08:00-10:00 of the video.
  m6 [src E06] Robot camera keyframe (middle of the 2-min window), posted 10:00-11:05 of the video.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.35 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 9 lines / 495 tokens; budget fallbacks 12).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (8 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (9 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E22
* partially_correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Robot camera | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/54; 2:2/108; 3:2/108; 4:3/162; 5:4/216; 6:5/270; 7:6/324; 8:7/378; 9:8/432; 10:9/487; 11:9/488/budget_evict_oldest; 12:9/489/budget_evict_oldest; 13:9/490/budget_evict_oldest; 14:9/491/budget_evict_oldest; 15:9/492/budget_evict_oldest; 16:9/493/budget_evict_oldest; 17:9/494/budget_evict_oldest; 18:9/495/budget_evict_oldest; 19:9/495/budget_evict_oldest; 20:9/495/budget_evict_oldest; 21:9/495/budget_evict_oldest; 22:9/495/budget_evict_oldest
FINAL MEMORY:
  m14 [src E14] Robot camera keyframe (middle of the 2-min window), posted 26:00-28:00 of the video.
  m15 [src E15] Robot camera keyframe (middle of the 2-min window), posted 28:00-30:00 of the video.
  m16 [src E16] Robot camera keyframe (middle of the 2-min window), posted 30:00-32:00 of the video.
  m17 [src E17] Robot camera keyframe (middle of the 2-min window), posted 32:00-34:00 of the video.
  m18 [src E18] Robot camera keyframe (middle of the 2-min window), posted 34:00-36:00 of the video.
  m19 [src E19] Robot camera keyframe (middle of the 2-min window), posted 36:00-38:00 of the video.
  m20 [src E20] Robot camera keyframe (middle of the 2-min window), posted 38:00-40:00 of the video.
  m21 [src E21] Robot camera keyframe (middle of the 2-min window), posted 40:00-42:00 of the video.
  m22 [src E22] Robot camera keyframe (middle of the 2-min window), posted 42:00-43:19 of the video.
```
