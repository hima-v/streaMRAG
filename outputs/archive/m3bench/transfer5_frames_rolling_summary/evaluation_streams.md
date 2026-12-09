# Evaluation streams: archive `transfer5_frames_rolling_summary`

Experiment `transfer5_frames_rolling_summary` · dataset `m3bench` · 5 streams · 50 questions · memory budget 512 tokens · modality `frames` · questions answered at `ask_time`.

Each stream is one robot video cut at the latest ask time of its questions. Each item is one window: the keyframe at its midpoint (dialogue dropped: frames-only run).

| stream | items | video time | questions (ask times) |
|---|---|---|---|
| [`m3r-bedroom_03`](#m3r-bedroom_03) | 19 | 00:00 to 36:00-37:14 of the video | 10 (21:22, 30:37, 37:14, 37:14, 37:14, 37:14, 37:14, 37:14, 37:14, 37:14) |
| [`m3r-kitchen_03`](#m3r-kitchen_03) | 19 | 00:00 to 36:00-36:53 of the video | 10 (03:58, 14:38, 16:17, 25:19, 33:46, 36:53, 36:53, 36:53, 36:53, 36:53) |
| [`m3r-living_room_23`](#m3r-living_room_23) | 17 | 00:00 to 32:00-32:06 of the video | 10 (02:12, 16:57, 29:22, 32:06, 32:06, 32:06, 32:06, 32:06, 32:06, 32:06) |
| [`m3r-office_01`](#m3r-office_01) | 6 | 00:00 to 10:00-11:05 of the video | 10 (03:25, 05:38, 09:53, 11:05, 11:05, 11:05, 11:05, 11:05, 11:05, 11:05) |
| [`m3r-study_18`](#m3r-study_18) | 22 | 00:00 to 42:00-43:19 of the video | 10 (04:52, 07:14, 17:57, 39:25, 43:19, 43:19, 43:19, 43:19, 43:19, 43:19) |

## m3r-bedroom_03

| step | item | window | keyframe | dialogue lines |
|---|---|---|---|---|
| 1 | E01 | 00:00-02:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00060.0.jpg" width="160"> | 0 |
| 2 | E02 | 02:00-04:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00180.0.jpg" width="160"> | 0 |
| 3 | E03 | 04:00-06:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00300.0.jpg" width="160"> | 0 |
| 4 | E04 | 06:00-08:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00420.0.jpg" width="160"> | 0 |
| 5 | E05 | 08:00-10:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00540.0.jpg" width="160"> | 0 |
| 6 | E06 | 10:00-12:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00660.0.jpg" width="160"> | 0 |
| 7 | E07 | 12:00-14:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00780.0.jpg" width="160"> | 0 |
| 8 | E08 | 14:00-16:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t00900.0.jpg" width="160"> | 0 |
| 9 | E09 | 16:00-18:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01020.0.jpg" width="160"> | 0 |
| 10 | E10 | 18:00-20:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01140.0.jpg" width="160"> | 0 |
| 11 | E11 **(asked)** | 20:00-22:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01260.0.jpg" width="160"> | 0 |
| 12 | E12 | 22:00-24:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01380.0.jpg" width="160"> | 0 |
| 13 | E13 | 24:00-26:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01500.0.jpg" width="160"> | 0 |
| 14 | E14 | 26:00-28:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01620.0.jpg" width="160"> | 0 |
| 15 | E15 | 28:00-30:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01740.0.jpg" width="160"> | 0 |
| 16 | E16 **(asked)** | 30:00-32:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01860.0.jpg" width="160"> | 0 |
| 17 | E17 | 32:00-34:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01980.0.jpg" width="160"> | 0 |
| 18 | E18 | 34:00-36:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02100.0.jpg" width="160"> | 0 |
| 19 | E19 **(asked)** | 36:00-37:14 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="160"> | 0 |

**Questions:**

| asked at | item | set | types | question | gold answer | evidence source | evidence items (age) |
|---|---|---|---|---|---|---|---|
| 21:22 | E11 | m3 | Multi-Detail Reasoning | Where to find Lewis's coat? | On the hanger. | both | — |
| 30:37 | E16 | m3 | Person Understanding | What kind of drinks should Robot take for them? Coffee or milk | Milk. | dialogue | — |
| 37:14 | E19 | generated | stable_fact | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | frames | E01, E02, E03, E04, E05, E07, E08 (22.2 min) |
| 37:14 | E19 | generated | time_anchored | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | frames | E12 (14.2 min) |
| 37:14 | E19 | generated | stable_fact | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | frames | E10, E11 (16.2 min) |
| 37:14 | E19 | generated | time_anchored | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | frames | E14 (10.2 min) |
| 37:14 | E19 | generated | stable_fact | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | frames | E17 (4.2 min) |
| 37:14 | E19 | generated | state_change | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | frames | E01, E02, E03, E04, E05, E07 (24.2 min) |
| 37:14 | E19 | generated | temporal_order | Which room did the camera visit right before the kitchen? | The living room (with the TV). | frames | E15, E17 (8.2 min) |
| 37:14 | E19 | generated | unanswerable | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | neither | none (unanswerable control) |

## m3r-kitchen_03

| step | item | window | keyframe | dialogue lines |
|---|---|---|---|---|
| 1 | E01 | 00:00-02:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00060.0.jpg" width="160"> | 0 |
| 2 | E02 **(asked)** | 02:00-04:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00180.0.jpg" width="160"> | 0 |
| 3 | E03 | 04:00-06:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00300.0.jpg" width="160"> | 0 |
| 4 | E04 | 06:00-08:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00420.0.jpg" width="160"> | 0 |
| 5 | E05 | 08:00-10:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00540.0.jpg" width="160"> | 0 |
| 6 | E06 | 10:00-12:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00660.0.jpg" width="160"> | 0 |
| 7 | E07 | 12:00-14:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00780.0.jpg" width="160"> | 0 |
| 8 | E08 **(asked)** | 14:00-16:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t00900.0.jpg" width="160"> | 0 |
| 9 | E09 **(asked)** | 16:00-18:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01020.0.jpg" width="160"> | 0 |
| 10 | E10 | 18:00-20:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01140.0.jpg" width="160"> | 0 |
| 11 | E11 | 20:00-22:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01260.0.jpg" width="160"> | 0 |
| 12 | E12 | 22:00-24:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01380.0.jpg" width="160"> | 0 |
| 13 | E13 **(asked)** | 24:00-26:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01500.0.jpg" width="160"> | 0 |
| 14 | E14 | 26:00-28:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01620.0.jpg" width="160"> | 0 |
| 15 | E15 | 28:00-30:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01740.0.jpg" width="160"> | 0 |
| 16 | E16 | 30:00-32:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01860.0.jpg" width="160"> | 0 |
| 17 | E17 **(asked)** | 32:00-34:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t01980.0.jpg" width="160"> | 0 |
| 18 | E18 | 34:00-36:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t02100.0.jpg" width="160"> | 0 |
| 19 | E19 **(asked)** | 36:00-36:53 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/kitchen_03/t02186.5.jpg" width="160"> | 0 |

**Questions:**

| asked at | item | set | types | question | gold answer | evidence source | evidence items (age) |
|---|---|---|---|---|---|---|---|
| 03:58 | E02 | m3 | Cross-Modal Reasoning; General Knowledge Extraction; Multi-Detail Reasoning | In which section of the silver fridge did the robot put the broccoli? | In the fruit section of the silver fridge. | frames | — |
| 14:38 | E08 | m3 | Multi-Detail Reasoning | Where does the robot put the milk? | In the cooling section. | both | — |
| 16:17 | E09 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Where does the robot get the seasoning bottle from? | In the cabinet. | frames | — |
| 25:19 | E13 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Where did the robot get the notebook for recording the shopping list from? | On the table with the pen holder. | frames | — |
| 33:46 | E17 | m3 | Cross-Modal Reasoning | Where did the robot throw the expired ingredients? | The dust bin | frames | — |
| 36:53 | E19 | generated | time_anchored | Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting? | Raw meat. | frames | E04 (29.9 min) |
| 36:53 | E19 | generated | time_anchored | Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front? | A multipack of yogurt cups (with a carton behind it). | frames | E08 (21.9 min) |
| 36:53 | E19 | generated | state_change | At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end? | A white plastic shopping bag (of groceries). | frames | E01, E02, E03, E09, E10, E11, E12, E13, E14 (9.9 min) |
| 36:53 | E19 | generated | time_anchored | Around 34-36 minutes into the video, what was being washed in the sink? | A knife (and a wooden cutting board). | frames | E18 (1.9 min) |
| 36:53 | E19 | generated | unanswerable | How much did the groceries cost in total? | Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | neither | none (unanswerable control) |

## m3r-living_room_23

| step | item | window | keyframe | dialogue lines |
|---|---|---|---|---|
| 1 | E01 | 00:00-02:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00060.0.jpg" width="160"> | 0 |
| 2 | E02 **(asked)** | 02:00-04:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00180.0.jpg" width="160"> | 0 |
| 3 | E03 | 04:00-06:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00300.0.jpg" width="160"> | 0 |
| 4 | E04 | 06:00-08:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00420.0.jpg" width="160"> | 0 |
| 5 | E05 | 08:00-10:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00540.0.jpg" width="160"> | 0 |
| 6 | E06 | 10:00-12:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00660.0.jpg" width="160"> | 0 |
| 7 | E07 | 12:00-14:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00780.0.jpg" width="160"> | 0 |
| 8 | E08 | 14:00-16:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t00900.0.jpg" width="160"> | 0 |
| 9 | E09 **(asked)** | 16:00-18:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01020.0.jpg" width="160"> | 0 |
| 10 | E10 | 18:00-20:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01140.0.jpg" width="160"> | 0 |
| 11 | E11 | 20:00-22:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01260.0.jpg" width="160"> | 0 |
| 12 | E12 | 22:00-24:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01380.0.jpg" width="160"> | 0 |
| 13 | E13 | 24:00-26:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01500.0.jpg" width="160"> | 0 |
| 14 | E14 | 26:00-28:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01620.0.jpg" width="160"> | 0 |
| 15 | E15 **(asked)** | 28:00-30:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01740.0.jpg" width="160"> | 0 |
| 16 | E16 | 30:00-32:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01860.0.jpg" width="160"> | 0 |
| 17 | E17 **(asked)** | 32:00-32:06 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/living_room_23/t01923.0.jpg" width="160"> | 0 |

**Questions:**

| asked at | item | set | types | question | gold answer | evidence source | evidence items (age) |
|---|---|---|---|---|---|---|---|
| 02:12 | E02 | m3 | General Knowledge Extraction | Where did the robot take the black cardboard paper from？ | Under the TV canbinat. | frames | — |
| 16:57 | E09 | m3 | General Knowledge Extraction | Where did the robot take the glue from? | The white box on the table. | frames | — |
| 29:22 | E15 | m3 | Cross-Modal Reasoning; General Knowledge Extraction | Where should the robot pour the garbage in the dustpan? | The garbage can under the round table. | frames | — |
| 32:06 | E17 | m3 | Person Understanding; Cross-Modal Reasoning; Multi-Detail Reasoning | What prop did Lotta and Keane make together? | Wizard hat and wand. | frames | — |
| 32:06 | E17 | m3 | Cross-Modal Reasoning | Where were the scissors finally found? | Under the pillow on the sofa. | both | — |
| 32:06 | E17 | generated | time_anchored | At 01:00, what color is the rectangular paper lying by itself on the coffee table? | Lavender | frames | E01 (31.1 min) |
| 32:06 | E17 | generated | state_change | At 15:00 the entry door is partly open. How far open was it at 01:00? | Wide open | frames | E01, E08 (31.1 min) |
| 32:06 | E17 | generated | time_anchored | At 15:00, what shape is the flat black cutout on the near left side of the coffee table? | A ring | frames | E08 (17.1 min) |
| 32:06 | E17 | generated | stable_fact | What color is the blanket draped over the right-hand end of the sofa? | Yellow | frames | E17 (0.1 min) |
| 32:06 | E17 | generated | unanswerable | What is the exact serial number of the living-room television? | Unanswerable from the stream. Abstain. | neither | none (unanswerable control) |

## m3r-office_01

| step | item | window | keyframe | dialogue lines |
|---|---|---|---|---|
| 1 | E01 | 00:00-02:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00060.0.jpg" width="160"> | 0 |
| 2 | E02 **(asked)** | 02:00-04:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00180.0.jpg" width="160"> | 0 |
| 3 | E03 **(asked)** | 04:00-06:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00300.0.jpg" width="160"> | 0 |
| 4 | E04 | 06:00-08:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00420.0.jpg" width="160"> | 0 |
| 5 | E05 **(asked)** | 08:00-10:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00540.0.jpg" width="160"> | 0 |
| 6 | E06 **(asked)** | 10:00-11:05 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/office_01/t00632.5.jpg" width="160"> | 0 |

**Questions:**

| asked at | item | set | types | question | gold answer | evidence source | evidence items (age) |
|---|---|---|---|---|---|---|---|
| 03:25 | E02 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Where can the robot get Asher's red pen? | In the pen holder on Daniel's desk | both | — |
| 05:38 | E03 | m3 | Cross-Modal Reasoning | Where are the documents that were just dealt with? | in the filing cabinet | both | — |
| 09:53 | E05 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Where can the robot get Felix's bottle? | On the desk behind the water container ; Beside the bookshelf on the table | frames | — |
| 11:05 | E06 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Where can the robot get water for Daniel? | From the water container in front of the desk | frames | — |
| 11:05 | E06 | generated | time_anchored | At 01:00, what color is the standing person's jacket? | Yellow | frames | E01 (10.1 min) |
| 11:05 | E06 | generated | temporal_order | Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it? | It was on the round table. | frames | E03, E05 (6.1 min) |
| 11:05 | E06 | generated | time_anchored | At 03:00, what color is the small cup at the aisle-side edge of the round table? | White | frames | E02 (8.1 min) |
| 11:05 | E06 | generated | stable_fact | What appliance is mounted on the wall directly above the wooden cabinets? | An air conditioner | frames | E06 (0.6 min) |
| 11:05 | E06 | generated | stable_fact | What shape is the tabletop on the small table between the two desks? | Round | frames | E06 (0.6 min) |
| 11:05 | E06 | generated | unanswerable | What is the exact serial number of the wall-mounted air conditioner? | Unanswerable from the stream. Abstain. | neither | none (unanswerable control) |

## m3r-study_18

| step | item | window | keyframe | dialogue lines |
|---|---|---|---|---|
| 1 | E01 | 00:00-02:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00060.0.jpg" width="160"> | 0 |
| 2 | E02 | 02:00-04:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00180.0.jpg" width="160"> | 0 |
| 3 | E03 **(asked)** | 04:00-06:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00300.0.jpg" width="160"> | 0 |
| 4 | E04 **(asked)** | 06:00-08:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00420.0.jpg" width="160"> | 0 |
| 5 | E05 | 08:00-10:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00540.0.jpg" width="160"> | 0 |
| 6 | E06 | 10:00-12:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00660.0.jpg" width="160"> | 0 |
| 7 | E07 | 12:00-14:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00780.0.jpg" width="160"> | 0 |
| 8 | E08 | 14:00-16:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t00900.0.jpg" width="160"> | 0 |
| 9 | E09 **(asked)** | 16:00-18:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01020.0.jpg" width="160"> | 0 |
| 10 | E10 | 18:00-20:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01140.0.jpg" width="160"> | 0 |
| 11 | E11 | 20:00-22:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01260.0.jpg" width="160"> | 0 |
| 12 | E12 | 22:00-24:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01380.0.jpg" width="160"> | 0 |
| 13 | E13 | 24:00-26:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01500.0.jpg" width="160"> | 0 |
| 14 | E14 | 26:00-28:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01620.0.jpg" width="160"> | 0 |
| 15 | E15 | 28:00-30:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01740.0.jpg" width="160"> | 0 |
| 16 | E16 | 30:00-32:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01860.0.jpg" width="160"> | 0 |
| 17 | E17 | 32:00-34:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t01980.0.jpg" width="160"> | 0 |
| 18 | E18 | 34:00-36:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t02100.0.jpg" width="160"> | 0 |
| 19 | E19 | 36:00-38:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t02220.0.jpg" width="160"> | 0 |
| 20 | E20 **(asked)** | 38:00-40:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t02340.0.jpg" width="160"> | 0 |
| 21 | E21 | 40:00-42:00 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t02460.0.jpg" width="160"> | 0 |
| 22 | E22 **(asked)** | 42:00-43:19 of the video | <img src="../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="160"> | 0 |

**Questions:**

| asked at | item | set | types | question | gold answer | evidence source | evidence items (age) |
|---|---|---|---|---|---|---|---|
| 04:52 | E03 | m3 | Multi-Detail Reasoning | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | frames | — |
| 07:14 | E04 | m3 | Cross-Modal Reasoning; Multi-Detail Reasoning | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | frames | — |
| 17:57 | E09 | m3 | Cross-Modal Reasoning; General Knowledge Extraction | Where should the robot retrieve the red  pen? | In the pen holder on the table | frames | — |
| 39:25 | E20 | m3 | Cross-Modal Reasoning; General Knowledge Extraction | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | frames | — |
| 43:19 | E22 | m3 | Multi-Detail Reasoning | What items were taken out from the folder? | USB flash drive and task list | frames | — |
| 43:19 | E22 | generated | time_anchored | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | frames | E01 (42.3 min) |
| 43:19 | E22 | generated | temporal_order | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | frames | E08, E09 (28.3 min) |
| 43:19 | E22 | generated | state_change | The laptop is closed in the final view. What was its state at 39:00? | Open | frames | E20, E22 (4.3 min) |
| 43:19 | E22 | generated | stable_fact | What device sits on the green-covered table to the left of the closed laptop? | A printer | frames | E22 (0.7 min) |
| 43:19 | E22 | generated | unanswerable | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | neither | none (unanswerable control) |
