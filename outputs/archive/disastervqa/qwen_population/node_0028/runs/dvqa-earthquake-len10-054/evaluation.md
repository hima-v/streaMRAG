# Node 28 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.0** · 0/5 questions correct with valid evidence · evidence still in memory for 0.2 of the questions · abstained on 0.8

## 1. Memory available to the answering agent (after step 10)

2 lines, 181 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m1 | E01 @ 2017-09-21 04:40 UTC | A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background. |
| m10 | E10 @ 2017-09-21 10:48 UTC | A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | m1, m10 | `abstained_evidence_missing` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | NOT_ENOUGH_EVIDENCE | m1, m10 | `abstained_evidence_missing` | 0.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | m1, m10 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m1, m10 | `abstained_evidence_missing` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | m10 | `unnecessary_abstention` | 0.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m10
    - m1 [src E01]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
    - m10 [src E10]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **Cited photos:** E01, E10 (the question is about E04)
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
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m10
    - m1 [src E01]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
    - m10 [src E10]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **Cited photos:** E01, E10 (the question is about E07)
- **Memory about E07:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m1, m10
    - m1 [src E01]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
    - m10 [src E10]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **Cited photos:** E01, E10 (the question is about E08)
- **Memory about E08:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
- **Checks:** answer correctness 0.0 (exact); citation invalid
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0

### Question 4: about E09 (posted 2017-09-21 10:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910814140192526336_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:33 UTC (item E09): Is the debris mostly concrete? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m10
    - m1 [src E01]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
    - m10 [src E10]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **Cited photos:** E01, E10 (the question is about E09)
- **Memory about E09:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-09-21 10:48 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910818046683631616_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:48 UTC (item E10): What is the primary material visible in the debris? Select all that apply.

**Options:** **A.** Wood · **B.** Metal · **C.** Concrete · **D.** Glass

- **Gold answer:** C (Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m10
    - m10 [src E10]: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **Cited photos:** E10 (the question is about E10)
- **Memory about E10:** m10: A social media photo from Twitter shows a scene with a black car parked on a cracked asphalt road with a large crack running through it. There are several people around the car, including a police officer and a man in a red shirt. The scene appears to be in a commercial area with a building in the background.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0
