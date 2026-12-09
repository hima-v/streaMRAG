# Node 9 · stream `m3r-bedroom_03` · evaluation

19 items (E01–E19, 00:00-02:00 of the video to 36:00-37:14 of the video) · modality `frames` · answered from the memory after step(s) 11, 16, 19

**Stream score: 0.3** · 2/10 correct with a valid citation · abstained on 0.7 · scored on answer correctness + citation validity (no evidence judge)

**Score by question set:**

| value | questions | mean score | correct | abstained | evidence in memory |
|---|---|---|---|---|---|
| generated | 8 | 0.375 | 2 | 5 | 2/7 |
| m3 | 2 | 0.0 | 0 | 2 | not measured |

**Score by evidence source:**

| value | questions | mean score | correct | abstained | evidence in memory |
|---|---|---|---|---|---|
| both | 1 | 0.0 | 0 | 1 | not measured |
| dialogue | 1 | 0.0 | 0 | 1 | not measured |
| frames | 7 | 0.2857 | 1 | 4 | 2/7 |
| neither | 1 | 1.0 | 1 | 1 | not measured |

## 1. Memory available to the answering agent

### After step 11 (20:00-22:00 of the video): used for the question(s) asked at 21:22

9 lines, 457 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m3 | E03 @ 04:00-06:00 of the video<br>E04 @ 06:00-08:00 of the video<br>E05 @ 08:00-10:00 of the video | The room has a wooden wardrobe, a table with a tablecloth, and a door leading to another room. The room has a wooden wardrobe, a small table with a book and a cup, and a clock on the wall. The bed has a wooden headboard, and the floor is wooden. The room is well-lit, and there is a door leading to another room. The colors in the room are neutral, with shades of brown and gray. |
| m13 | E10 @ 18:00-20:00 of the video | The hallway has a wooden floor and white walls. |
| m14 | E11 @ 20:00-22:00 of the video | The hallway has a red door on the left and a white door on the right. |
| m15 | E11 @ 20:00-22:00 of the video | The hallway has wooden flooring and a light fixture hanging from the ceiling. |
| m16 | E11 @ 20:00-22:00 of the video | There is a bicycle hanging on the wall in the background. |
| m17 | E11 @ 20:00-22:00 of the video | The walls are painted in a light color. |
| m18 | E11 @ 20:00-22:00 of the video | There is a light switch on the right wall. |
| m19 | E11 @ 20:00-22:00 of the video | The hallway appears to be empty, with no visible people or objects in motion. |
| m20 | E11 @ 20:00-22:00 of the video | The image does not contain any readable text. |

### After step 16 (30:00-32:00 of the video): used for the question(s) asked at 30:37

2 lines, 111 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m13 | E10 @ 18:00-20:00 of the video<br>E15 @ 28:00-30:00 of the video | The hallway has a wooden floor and white walls. A wooden dresser with various items on top, including a statue and a box. |
| m27 | E16 @ 30:00-32:00 of the video | A person's hand wearing a black glove, holding a blue wristband. |

### After step 19 (36:00-37:14 of the video): used for the question(s) asked at 37:14, 37:14, 37:14, 37:14, 37:14, 37:14, 37:14, 37:14

2 lines, 204 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m28 | E16 @ 30:00-32:00 of the video<br>E17 @ 32:00-34:00 of the video | A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red. |
| m30 | E19 @ 36:00-37:14 of the video | A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items. |

## 2. Questions, answers and evaluation

| # | asked at | set | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|---|
| 1 | 21:22 (E11) | m3 | Where to find Lewis's coat? | On the hanger. | NOT_ENOUGH_EVIDENCE | — | `abstained` | 0.0 |
| 2 | 30:37 (E16) | m3 | What kind of drinks should Robot take for them? Coffee or milk | Milk. | NOT_ENOUGH_EVIDENCE | m13, m27 | `abstained` | 0.0 |
| 3 | 37:14 (E19) | generated | In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe? | A standing (floor) clock / pendulum clock on a stand. | NOT_ENOUGH_EVIDENCE | m30 | `abstained` | 0.0 |
| 4 | 37:14 (E19) | generated | Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door? | A pack of bottled water (with a red shopping bag nearby). | NOT_ENOUGH_EVIDENCE | m28 | `abstained` | 0.0 |
| 5 | 37:14 (E19) | generated | What decoration hangs on the wall at the end of the hallway outside the bedroom? | A (metal) bicycle ornament / bicycle-shaped wall decoration. | NOT_ENOUGH_EVIDENCE | m28, m30 | `abstained` | 0.0 |
| 6 | 37:14 (E19) | generated | Around 26-28 minutes into the video, what was displayed on the laptop screen? | A '404 Not Found' error page. | NOT_ENOUGH_EVIDENCE | m28 | `abstained` | 0.0 |
| 7 | 37:14 (E19) | generated | In the kitchen, what appliance stands on the counter to the left of the gas stove? | espresso machine | Coffee machine | m28 | `correct` | 1.0 |
| 8 | 37:14 (E19) | generated | At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video? | A cream / off-white hoodie (with black trousers). | black top | m30 | `partially_correct` | 0.5 |
| 9 | 37:14 (E19) | generated | Which room did the camera visit right before the kitchen? | The living room (with the TV). | bedroom | m30 | `partially_correct` | 0.5 |
| 10 | 37:14 (E19) | generated | What is the title of the movie the two women watched? | Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | NOT_ENOUGH_EVIDENCE | m30 | `correct_abstention` | 1.0 |

### Question 1: asked at 21:22 (during E11, 20:00-22:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01260.0.jpg" width="220">

**Question:** (Asked at 21:22 of the video) Where to find Lewis's coat?

- **Set:** m3 · **types:** Multi-Detail Reasoning · **evidence source:** both · **evidence items (age):** —
- **Gold answer:** On the hanger.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited items:** none
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 2: asked at 30:37 (during E16, 30:00-32:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t01860.0.jpg" width="220">

**Question:** (Asked at 30:37 of the video) What kind of drinks should Robot take for them? Coffee or milk

- **Set:** m3 · **types:** Person Understanding · **evidence source:** dialogue · **evidence items (age):** —
- **Gold answer:** Milk.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m13, m27
    - m13 [src E10, E15]: The hallway has a wooden floor and white walls. A wooden dresser with various items on top, including a statue and a box.
    - m27 [src E16]: A person's hand wearing a black glove, holding a blue wristband.
- **Cited items:** E10, E15, E16
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 3: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?

- **Set:** generated · **types:** stable_fact · **evidence source:** frames · **evidence items (age):** E01, E02, E03, E04, E05, E07, E08 (22.2 min) · **evidence in memory:** no
- **Gold answer:** A standing (floor) clock / pendulum clock on a stand.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m30
    - m30 [src E19]: A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.
- **Cited items:** E19
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 4: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?

- **Set:** generated · **types:** time_anchored · **evidence source:** frames · **evidence items (age):** E12 (14.2 min) · **evidence in memory:** no
- **Gold answer:** A pack of bottled water (with a red shopping bag nearby).
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m28
    - m28 [src E16, E17]: A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
- **Cited items:** E16, E17
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 5: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) What decoration hangs on the wall at the end of the hallway outside the bedroom?

- **Set:** generated · **types:** stable_fact · **evidence source:** frames · **evidence items (age):** E10, E11 (16.2 min) · **evidence in memory:** no
- **Gold answer:** A (metal) bicycle ornament / bicycle-shaped wall decoration.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m28, m30
    - m28 [src E16, E17]: A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
    - m30 [src E19]: A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.
- **Cited items:** E16, E17, E19
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 6: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) Around 26-28 minutes into the video, what was displayed on the laptop screen?

- **Set:** generated · **types:** time_anchored · **evidence source:** frames · **evidence items (age):** E14 (10.2 min) · **evidence in memory:** no
- **Gold answer:** A '404 Not Found' error page.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m28
    - m28 [src E16, E17]: A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
- **Cited items:** E16, E17
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 7: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) In the kitchen, what appliance stands on the counter to the left of the gas stove?

- **Set:** generated · **types:** stable_fact · **evidence source:** frames · **evidence items (age):** E17 (4.2 min) · **evidence in memory:** yes
- **Gold answer:** espresso machine
- **Agent's answer:** Coffee machine  (raw: `Coffee machine`)
- **Cited memory lines:** m28
    - m28 [src E16, E17]: A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
- **Cited items:** E16, E17
- **Checks:** answer correctness 1.0 (llm:correct); citation valid
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 8: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?

- **Set:** generated · **types:** state_change · **evidence source:** frames · **evidence items (age):** E01, E02, E03, E04, E05, E07 (24.2 min) · **evidence in memory:** no
- **Gold answer:** A cream / off-white hoodie (with black trousers).
- **Agent's answer:** black top  (raw: `black top`)
- **Cited memory lines:** m30
    - m30 [src E19]: A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.
- **Cited items:** E19
- **Checks:** answer correctness 0.5 (llm:partial); citation valid
- **Outcome:** `partially_correct`: partially correct, evidence supports it
- **Score:** 0.5

### Question 9: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) Which room did the camera visit right before the kitchen?

- **Set:** generated · **types:** temporal_order · **evidence source:** frames · **evidence items (age):** E15, E17 (8.2 min) · **evidence in memory:** yes
- **Gold answer:** The living room (with the TV).
- **Agent's answer:** bedroom  (raw: `bedroom`)
- **Cited memory lines:** m30
    - m30 [src E19]: A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.
- **Cited items:** E19
- **Checks:** answer correctness 0.5 (llm:partial); citation valid
- **Outcome:** `partially_correct`: partially correct, evidence supports it
- **Score:** 0.5

### Question 10: asked at 37:14 (during E19, 36:00-37:14 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/bedroom_03/t02197.0.jpg" width="220">

**Question:** (Asked at 37:14 of the video) What is the title of the movie the two women watched?

- **Set:** generated · **types:** unanswerable · **evidence source:** neither · **evidence items (age):** none (unanswerable control)
- **Gold answer:** Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m30
    - m30 [src E19]: A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.
- **Cited items:** E19
- **Checks:** abstained, so no answer to check
- **Outcome:** `correct_abstention`: correctly abstained (evidence not received yet, or an unanswerable control)
- **Score:** 1.0
