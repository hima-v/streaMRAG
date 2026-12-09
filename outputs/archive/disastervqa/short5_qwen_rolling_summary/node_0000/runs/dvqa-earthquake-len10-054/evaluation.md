# Node 0 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.0** · 0/5 questions correct with valid evidence · evidence still in memory for 0.8 of the questions · abstained on 0.4

## 1. Memory available to the answering agent (after step 10)

6 lines, 457 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m4 | E04 @ 2017-09-21 06:50 UTC | A woman is riding a yellow bicycle with a trailer attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter. |
| m5 | E05 @ 2017-09-21 07:14 UTC | A group of rescue workers are carrying a person on a stretcher from a damaged building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. The image is from a social media photo posted on Twitter. |
| m6 | E07 @ 2017-09-21 08:35 UTC | A car is parked in front of a heavily damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter. |
| m7 | E05 @ 2017-09-21 07:14 UTC | A group of rescue workers are carrying a person on a stretcher from a heavily damaged building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. |
| m8 | E09 @ 2017-09-21 10:33 UTC | A large crowd of rescue workers and soldiers are gathered around a heavily damaged building. Some are using ladders to access the building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. The image is from a social media photo posted on Twitter. |
| m9 | E10 @ 2017-09-21 10:48 UTC | A dog is searching for survivors in the rubble of a heavily damaged building. There are clothes and a red coat on the ground. The image is from a social media photo posted on Twitter. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | m4 | `unnecessary_abstention` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | B (Partially damaged) | m6 | `wrong_answer_evidence_in_memory` | 0.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | m6, m8 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m8 | `unnecessary_abstention` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | E10 | `invalid_citation` | 0.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m4
    - m4 [src E04]: A woman is riding a yellow bicycle with a trailer attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter.
- **Cited photos:** E04 (the question is about E04)
- **Memory about E04:** m4: A woman is riding a yellow bicycle with a trailer attached, passing by a damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter.
- **What the photo shows (dataset facts):** Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0

### Question 2: about E07 (posted 2017-09-21 08:35 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910784474337574912_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:35 UTC (item E07): What is the condition of the building in the image? Select all that apply.

**Options:** **A.** Intact · **B.** Partially damaged · **C.** Collapsed · **D.** Under construction

- **Gold answer:** C (Collapsed)
- **Agent's answer:** B (Partially damaged)  (raw: `B`)
- **Cited memory lines:** m6
    - m6 [src E07]: A car is parked in front of a heavily damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter.
- **Cited photos:** E07 (the question is about E07)
- **Memory about E07:** m6: A car is parked in front of a heavily damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter.
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m6, m8
    - m6 [src E07]: A car is parked in front of a heavily damaged building with debris scattered around. The building has a large crack in its wall and a door that is partially open. The image is from a social media photo posted on Twitter.
    - m8 [src E09]: A large crowd of rescue workers and soldiers are gathered around a heavily damaged building. Some are using ladders to access the building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. The image is from a social media photo posted on Twitter.
- **Cited photos:** E07, E09 (the question is about E08)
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
- **Cited memory lines:** m8
    - m8 [src E09]: A large crowd of rescue workers and soldiers are gathered around a heavily damaged building. Some are using ladders to access the building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. The image is from a social media photo posted on Twitter.
- **Cited photos:** E09 (the question is about E09)
- **Memory about E09:** m8: A large crowd of rescue workers and soldiers are gathered around a heavily damaged building. Some are using ladders to access the building. The building has a large crack in its wall and debris scattered around. The workers are wearing hard hats and vests. The image is from a social media photo posted on Twitter.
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
- **Cited memory lines:** E10
    - E10: (no such line in memory)
- **Cited photos:** none (the question is about E10)
- **Memory about E10:** m9: A dog is searching for survivors in the rubble of a heavily damaged building. There are clothes and a red coat on the ground. The image is from a social media photo posted on Twitter.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** answer correctness 1.0 (exact); citation invalid (nonexistent lines: E10)
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0
