# Node 1 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.6** · 3/5 questions correct with valid evidence · evidence still in memory for 0.8 of the questions · abstained on 0.4

## 1. Memory available to the answering agent (after step 10)

7 lines, 268 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m1 | E01 @ 2017-09-21 04:40 UTC | Building collapse |
| m3 | E05 @ 2017-09-21 07:14 UTC | Rescue workers are seen carrying a person on a stretcher from the rubble of a collapsed building. |
| m4 | E06 @ 2017-09-21 07:16 UTC | Aerial view of a collapsed building with rescue workers and onlookers |
| m5 | E07 @ 2017-09-21 08:35 UTC | A car is partially buried under rubble. |
| m6 | E08 @ 2017-09-21 08:44 UTC | A yellow excavator is present at the scene. |
| m7 | E09 @ 2017-09-21 10:33 UTC | Rescue workers are using ladders to access the rubble. |
| m8 | E10 @ 2017-09-21 10:48 UTC | A dog is searching for survivors in the rubble. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | — | `abstained_evidence_missing` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | m1, m3, m4, m5, m6, m7, m8 | `correct` | 1.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | m6 | `correct` | 1.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m9 | `unnecessary_abstention` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | m1, m3, m4, m5, m6, m7, m8 | `correct` | 1.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited photos:** none (the question is about E04)
- **Memory about E04:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 2: about E07 (posted 2017-09-21 08:35 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910784474337574912_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:35 UTC (item E07): What is the condition of the building in the image? Select all that apply.

**Options:** **A.** Intact · **B.** Partially damaged · **C.** Collapsed · **D.** Under construction

- **Gold answer:** C (Collapsed)
- **Agent's answer:** C (Collapsed)  (raw: `C`)
- **Cited memory lines:** m1, m3, m4, m5, m6, m7, m8
    - m1 [src E01]: Building collapse
    - m3 [src E05]: Rescue workers are seen carrying a person on a stretcher from the rubble of a collapsed building.
    - m4 [src E06]: Aerial view of a collapsed building with rescue workers and onlookers
    - m5 [src E07]: A car is partially buried under rubble.
    - m6 [src E08]: A yellow excavator is present at the scene.
    - m7 [src E09]: Rescue workers are using ladders to access the rubble.
    - m8 [src E10]: A dog is searching for survivors in the rubble.
- **Cited photos:** E01, E05, E06, E07, E08, E09, E10 (the question is about E07)
- **Memory about E07:** m5: A car is partially buried under rubble.
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that the building is collapsed, which matches the answer.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** Yes  (raw: `Yes`)
- **Cited memory lines:** m6
    - m6 [src E08]: A yellow excavator is present at the scene.
- **Cited photos:** E08 (the question is about E08)
- **Memory about E08:** m6: A yellow excavator is present at the scene.
- **What the photo shows (dataset facts):** Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The image shows a yellow excavator, which is a type of heavy machinery.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 4: about E09 (posted 2017-09-21 10:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910814140192526336_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:33 UTC (item E09): Is the debris mostly concrete? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m9
    - m9: (no such line in memory)
- **Cited photos:** none (the question is about E09)
- **Memory about E09:** m7: Rescue workers are using ladders to access the rubble.
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-09-21 10:48 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910818046683631616_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:48 UTC (item E10): What is the primary material visible in the debris? Select all that apply.

**Options:** **A.** Wood · **B.** Metal · **C.** Concrete · **D.** Glass

- **Gold answer:** C (Concrete)
- **Agent's answer:** C (Concrete)  (raw: `C`)
- **Cited memory lines:** m1, m3, m4, m5, m6, m7, m8
    - m1 [src E01]: Building collapse
    - m3 [src E05]: Rescue workers are seen carrying a person on a stretcher from the rubble of a collapsed building.
    - m4 [src E06]: Aerial view of a collapsed building with rescue workers and onlookers
    - m5 [src E07]: A car is partially buried under rubble.
    - m6 [src E08]: A yellow excavator is present at the scene.
    - m7 [src E09]: Rescue workers are using ladders to access the rubble.
    - m8 [src E10]: A dog is searching for survivors in the rubble.
- **Cited photos:** E01, E05, E06, E07, E08, E09, E10 (the question is about E10)
- **Memory about E10:** m8: A dog is searching for survivors in the rubble.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The debris is primarily made of concrete, as indicated by the annotations.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0
