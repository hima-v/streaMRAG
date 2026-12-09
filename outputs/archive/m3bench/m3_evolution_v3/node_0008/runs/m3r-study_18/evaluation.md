# Node 8 · stream `m3r-study_18` · evaluation

22 items (E01–E22, 00:00-02:00 of the video to 42:00-43:19 of the video) · modality `frames` · answered from the memory after step(s) 3, 4, 9, 20, 22

**Stream score: 0.3** · 3/10 correct with a valid citation · abstained on 0.7 · scored on answer correctness + citation validity (no evidence judge)

**Score by question set:**

| value | questions | mean score | correct | abstained | evidence in memory |
|---|---|---|---|---|---|
| generated | 5 | 0.6 | 3 | 2 | 2/4 |
| m3 | 5 | 0.0 | 0 | 5 | not measured |

**Score by evidence source:**

| value | questions | mean score | correct | abstained | evidence in memory |
|---|---|---|---|---|---|
| frames | 9 | 0.2222 | 2 | 6 | 2/4 |
| neither | 1 | 1.0 | 1 | 1 | not measured |

## 1. Memory available to the answering agent

### After step 3 (04:00-06:00 of the video): used for the question(s) asked at 04:52

2 lines, 88 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m1 | E01 @ 00:00-02:00 of the video<br>E03 @ 04:00-06:00 of the video | Two individuals are sitting at a table in a room. |
| m8 | E03 @ 04:00-06:00 of the video | The person on the left is using a laptop. |

### After step 4 (06:00-08:00 of the video): used for the question(s) asked at 07:14

2 lines, 129 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m1 | E01 @ 00:00-02:00 of the video<br>E03 @ 04:00-06:00 of the video<br>E04 @ 06:00-08:00 of the video | Two individuals are sitting at a table in a room. The room has a window with sunlight streaming in, casting shadows on the wall. |
| m9 | E04 @ 06:00-08:00 of the video | The room has a window with sunlight streaming in, casting shadows on the wall. |

### After step 9 (16:00-18:00 of the video): used for the question(s) asked at 17:57

2 lines, 126 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m11 | E04 @ 06:00-08:00 of the video<br>E06 @ 10:00-12:00 of the video<br>E07 @ 12:00-14:00 of the video | The room has a neutral color scheme with white walls and a painting on the wall. |
| m14 | E07 @ 12:00-14:00 of the video | The room has a white wall with a painting, a ceiling light, and a door in the background. |

### After step 20 (38:00-40:00 of the video): used for the question(s) asked at 39:25

8 lines, 397 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m20 | E14 @ 26:00-28:00 of the video<br>E15 @ 28:00-30:00 of the video<br>E16 @ 30:00-32:00 of the video<br>E19 @ 36:00-38:00 of the video | The room has a white curtain on the left side, a painting on the wall, and a pair of hands wearing black gloves reaching for a piece of paper on a metal shelf. |
| m29 | E19 @ 36:00-38:00 of the video | The room has a white curtain on the left side. |
| m34 | E20 @ 38:00-40:00 of the video | There are two individuals sitting at a table with two laptops. |
| m35 | E20 @ 38:00-40:00 of the video | The table is covered with a green and orange tablecloth. |
| m36 | E20 @ 38:00-40:00 of the video | On the table, there are several items including a printer, a book, and some papers. |
| m37 | E20 @ 38:00-40:00 of the video | The room has a white curtain on the left side and a trash can on the floor. |
| m38 | E20 @ 38:00-40:00 of the video | The walls are painted white, and there is a painting on the wall above the table. |
| m39 | E20 @ 38:00-40:00 of the video | The room appears to be a home office or study area. |

### After step 22 (42:00-43:19 of the video): used for the question(s) asked at 43:19, 43:19, 43:19, 43:19, 43:19, 43:19

9 lines, 436 / 512 tokens.

| line | sources (item @ time) | text |
|---|---|---|
| m20 | E14 @ 26:00-28:00 of the video<br>E15 @ 28:00-30:00 of the video<br>E16 @ 30:00-32:00 of the video<br>E19 @ 36:00-38:00 of the video | The room has a white curtain on the left side, a painting on the wall, and a pair of hands wearing black gloves reaching for a piece of paper on a metal shelf. |
| m29 | E19 @ 36:00-38:00 of the video | The room has a white curtain on the left side. |
| m34 | E20 @ 38:00-40:00 of the video | There are two individuals sitting at a table with two laptops. |
| m35 | E20 @ 38:00-40:00 of the video<br>E21 @ 40:00-42:00 of the video | The table is covered with a green and orange tablecloth. |
| m40 | E21 @ 40:00-42:00 of the video | There is a green and orange tablecloth on the table. |
| m41 | E22 @ 42:00-43:19 of the video | There is a printer, a laptop, and a small plant on the table. |
| m42 | E22 @ 42:00-43:19 of the video | The room has a white floor. |
| m43 | E22 @ 42:00-43:19 of the video | There is a small trash can on the floor near the table. |
| m44 | E22 @ 42:00-43:19 of the video | The room appears to be a home office or a study area. |

## 2. Questions, answers and evaluation

| # | asked at | set | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|---|
| 1 | 04:52 (E03) | m3 | Where does the robot retrieve the character sample reference book? | The top of the black storage shelf | NOT_ENOUGH_EVIDENCE | m1, m8 | `abstained` | 0.0 |
| 2 | 07:14 (E04) | m3 | Which tier from the top of the black storage shelf can the robot take the printing paper from? | The second tier of the black storage shelf | NOT_ENOUGH_EVIDENCE | m1, m9 | `abstained` | 0.0 |
| 3 | 17:57 (E09) | m3 | Where should the robot retrieve the red  pen? | In the pen holder on the table | NOT_ENOUGH_EVIDENCE | — | `abstained` | 0.0 |
| 4 | 39:25 (E20) | m3 | Where should the robot retrieve the duster cloth? | On the coffee table ; On the black round table. | NOT_ENOUGH_EVIDENCE | — | `abstained` | 0.0 |
| 5 | 43:19 (E22) | m3 | What items were taken out from the folder? | USB flash drive and task list | NOT_ENOUGH_EVIDENCE | — | `abstained` | 0.0 |
| 6 | 43:19 (E22) | generated | At 01:00, what shape is the patch of light on the wall behind the two men? | A window grid | NOT_ENOUGH_EVIDENCE | — | `abstained` | 0.0 |
| 7 | 43:19 (E22) | generated | At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first? | Sitting | Standing | m20 | `wrong_answer` | 0.0 |
| 8 | 43:19 (E22) | generated | The laptop is closed in the final view. What was its state at 39:00? | Open | Open | m34, m35, m40, m41, m42, m43, m44 | `correct` | 1.0 |
| 9 | 43:19 (E22) | generated | What device sits on the green-covered table to the left of the closed laptop? | A printer | Printer | m41 | `correct` | 1.0 |
| 10 | 43:19 (E22) | generated | What is the exact serial number of the printer on the green-covered table? | Unanswerable from the stream. Abstain. | NOT_ENOUGH_EVIDENCE | m41, m42, m43, m44 | `correct_abstention` | 1.0 |

### Question 1: asked at 04:52 (during E03, 04:00-06:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t00300.0.jpg" width="220">

**Question:** (Asked at 04:52 of the video) Where does the robot retrieve the character sample reference book?

- **Set:** m3 · **types:** Multi-Detail Reasoning · **evidence source:** frames · **evidence items (age):** —
- **Gold answer:** The top of the black storage shelf
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m8
    - m1 [src E01, E03]: Two individuals are sitting at a table in a room.
    - m8 [src E03]: The person on the left is using a laptop.
- **Cited items:** E01, E03
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 2: asked at 07:14 (during E04, 06:00-08:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t00420.0.jpg" width="220">

**Question:** (Asked at 07:14 of the video) Which tier from the top of the black storage shelf can the robot take the printing paper from?

- **Set:** m3 · **types:** Cross-Modal Reasoning; Multi-Detail Reasoning · **evidence source:** frames · **evidence items (age):** —
- **Gold answer:** The second tier of the black storage shelf
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m9
    - m1 [src E01, E03, E04]: Two individuals are sitting at a table in a room. The room has a window with sunlight streaming in, casting shadows on the wall.
    - m9 [src E04]: The room has a window with sunlight streaming in, casting shadows on the wall.
- **Cited items:** E01, E03, E04
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 3: asked at 17:57 (during E09, 16:00-18:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t01020.0.jpg" width="220">

**Question:** (Asked at 17:57 of the video) Where should the robot retrieve the red  pen?

- **Set:** m3 · **types:** Cross-Modal Reasoning; General Knowledge Extraction · **evidence source:** frames · **evidence items (age):** —
- **Gold answer:** In the pen holder on the table
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited items:** none
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 4: asked at 39:25 (during E20, 38:00-40:00 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02340.0.jpg" width="220">

**Question:** (Asked at 39:25 of the video) Where should the robot retrieve the duster cloth?

- **Set:** m3 · **types:** Cross-Modal Reasoning; General Knowledge Extraction · **evidence source:** frames · **evidence items (age):** —
- **Gold answer:** On the coffee table ; On the black round table.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
- **Cited items:** none
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 5: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) What items were taken out from the folder?

- **Set:** m3 · **types:** Multi-Detail Reasoning · **evidence source:** frames · **evidence items (age):** —
- **Gold answer:** USB flash drive and task list
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
- **Cited items:** none
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 6: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) At 01:00, what shape is the patch of light on the wall behind the two men?

- **Set:** generated · **types:** time_anchored · **evidence source:** frames · **evidence items (age):** E01 (42.3 min) · **evidence in memory:** no
- **Gold answer:** A window grid
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited items:** none
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained`: abstained (NOT_ENOUGH_EVIDENCE)
- **Score:** 0.0

### Question 7: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?

- **Set:** generated · **types:** temporal_order · **evidence source:** frames · **evidence items (age):** E08, E09 (28.3 min) · **evidence in memory:** no
- **Gold answer:** Sitting
- **Agent's answer:** Standing  (raw: `Standing`)
- **Cited memory lines:** m20
    - m20 [src E14, E15, E16, E19]: The room has a white curtain on the left side, a painting on the wall, and a pair of hands wearing black gloves reaching for a piece of paper on a metal shelf.
- **Cited items:** E14, E15, E16, E19
- **Checks:** answer correctness 0.0 (llm:incorrect); citation valid
- **Outcome:** `wrong_answer`: wrong answer
- **Score:** 0.0

### Question 8: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) The laptop is closed in the final view. What was its state at 39:00?

- **Set:** generated · **types:** state_change · **evidence source:** frames · **evidence items (age):** E20, E22 (4.3 min) · **evidence in memory:** yes
- **Gold answer:** Open
- **Agent's answer:** Open  (raw: `Open`)
- **Cited memory lines:** m34, m35, m40, m41, m42, m43, m44
    - m34 [src E20]: There are two individuals sitting at a table with two laptops.
    - m35 [src E20, E21]: The table is covered with a green and orange tablecloth.
    - m40 [src E21]: There is a green and orange tablecloth on the table.
    - m41 [src E22]: There is a printer, a laptop, and a small plant on the table.
    - m42 [src E22]: The room has a white floor.
    - m43 [src E22]: There is a small trash can on the floor near the table.
    - m44 [src E22]: The room appears to be a home office or a study area.
- **Cited items:** E20, E21, E22
- **Checks:** answer correctness 1.0 (accepted_match); citation valid
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 9: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) What device sits on the green-covered table to the left of the closed laptop?

- **Set:** generated · **types:** stable_fact · **evidence source:** frames · **evidence items (age):** E22 (0.7 min) · **evidence in memory:** yes
- **Gold answer:** A printer
- **Agent's answer:** Printer  (raw: `Printer`)
- **Cited memory lines:** m41
    - m41 [src E22]: There is a printer, a laptop, and a small plant on the table.
- **Cited items:** E22
- **Checks:** answer correctness 1.0 (llm:correct); citation valid
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 10: asked at 43:19 (during E22, 42:00-43:19 of the video)

<img src="../../../../../../../data/processed/streams/v2/m3bench/frames/study_18/t02559.5.jpg" width="220">

**Question:** (Asked at 43:19 of the video) What is the exact serial number of the printer on the green-covered table?

- **Set:** generated · **types:** unanswerable · **evidence source:** neither · **evidence items (age):** none (unanswerable control)
- **Gold answer:** Unanswerable from the stream. Abstain.
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m41, m42, m43, m44
    - m41 [src E22]: There is a printer, a laptop, and a small plant on the table.
    - m42 [src E22]: The room has a white floor.
    - m43 [src E22]: There is a small trash can on the floor near the table.
    - m44 [src E22]: The room appears to be a home office or a study area.
- **Cited items:** E22
- **Checks:** abstained, so no answer to check
- **Outcome:** `correct_abstention`: correctly abstained (evidence not received yet, or an unanswerable control)
- **Score:** 1.0
