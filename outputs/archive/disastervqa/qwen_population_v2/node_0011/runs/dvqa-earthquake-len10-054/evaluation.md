# Node 11 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.0** · 0/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.6

## 1. Memory available to the answering agent (after step 10)

7 lines, 487 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m2 | E02 @ 2017-09-21 06:02 UTC | A social media photo from Twitter shows a car stuck in a large crack in the road. The car is a Toyota, and there are people standing around it. The location is not specified in the image. |
| m3 | E03 @ 2017-09-21 06:18 UTC | A large building collapse with debris scattered around. Several workers in hard hats are working on the damaged structure. The location is not specified in the image. |
| m4 | E04 @ 2017-09-21 06:50 UTC | A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image. |
| m5 | E05 @ 2017-09-21 07:14 UTC | A group of workers in hard hats are rescuing a man from the rubble of a collapsed building. The location is not specified in the image. |
| m6 | E06 @ 2017-09-21 07:16 UTC | A large crowd of people is gathered around a collapsed building. The building appears to be in a state of collapse, with a large section of the roof and walls missing. Several workers in hard hats are working on the damaged structure. The location is not specified in the image. |
| m7 | E09 @ 2017-09-21 10:33 UTC | A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image. |
| m8 | E10 @ 2017-09-21 10:48 UTC | A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | m4 | `unnecessary_abstention` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | m3, m4, m5, m6, m7, m8 | `invalid_citation` | 0.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | E08 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m7 | `unnecessary_abstention` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | E10 | `unnecessary_abstention` | 0.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m4
    - m4 [src E04]: A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
- **Cited photos:** E04 (the question is about E04)
- **Memory about E04:** m4: A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
- **What the photo shows (dataset facts):** Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0

### Question 2: about E07 (posted 2017-09-21 08:35 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910784474337574912_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:35 UTC (item E07): What is the condition of the building in the image? Select all that apply.

**Options:** **A.** Intact · **B.** Partially damaged · **C.** Collapsed · **D.** Under construction

- **Gold answer:** C (Collapsed)
- **Agent's answer:** C (Collapsed)  (raw: `C`)
- **Cited memory lines:** m3, m4, m5, m6, m7, m8
    - m3 [src E03]: A large building collapse with debris scattered around. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
    - m4 [src E04]: A woman is riding a yellow bicycle with a trailer attached, passing by a large building that has collapsed. The building is surrounded by debris, and there are no workers visible in the image. The location is not specified in the image.
    - m5 [src E05]: A group of workers in hard hats are rescuing a man from the rubble of a collapsed building. The location is not specified in the image.
    - m6 [src E06]: A large crowd of people is gathered around a collapsed building. The building appears to be in a state of collapse, with a large section of the roof and walls missing. Several workers in hard hats are working on the damaged structure. The location is not specified in the image.
    - m7 [src E09]: A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
    - m8 [src E10]: A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image.
- **Cited photos:** E03, E04, E05, E06, E09, E10 (the question is about E07)
- **Memory about E07:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 1.0 (exact); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** E08
    - E08: (no such line in memory)
- **Cited photos:** none (the question is about E08)
- **Memory about E08:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
- **Checks:** answer correctness 0.0 (exact); citation invalid (nonexistent lines: E08)
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0

### Question 4: about E09 (posted 2017-09-21 10:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910814140192526336_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:33 UTC (item E09): Is the debris mostly concrete? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m7
    - m7 [src E09]: A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
- **Cited photos:** E09 (the question is about E09)
- **Memory about E09:** m7: A large crowd of rescue workers and soldiers are working on a collapsed building. Several ladders are set up, and workers are climbing them. The building appears to be in a state of collapse, with a large section of the roof and walls missing. The location is not specified in the image.
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-09-21 10:48 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910818046683631616_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:48 UTC (item E10): What is the primary material visible in the debris? Select all that apply.

**Options:** **A.** Wood · **B.** Metal · **C.** Concrete · **D.** Glass

- **Gold answer:** C (Concrete)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** E10
    - E10: (no such line in memory)
- **Cited photos:** none (the question is about E10)
- **Memory about E10:** m8: A dog is searching for survivors in the rubble of a collapsed building. Several clothes are scattered around, including a red dress. The location is not specified in the image.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0
