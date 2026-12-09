# Node 14 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.4** · 2/5 questions correct with valid evidence · evidence still in memory for 0.8 of the questions · abstained on 0.2

## 1. Memory available to the answering agent (after step 10)

6 lines, 443 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m5 | E05 @ 2017-09-21 07:14 UTC | A group of rescue workers are carrying a stretcher with a person on it, walking through a damaged building. The workers are wearing hard hats and high-visibility vests. The building appears to be in a state of collapse, with debris scattered around. The location is not specified in the image. |
| m6 | E06 @ 2017-09-21 07:16 UTC | A large crowd of people is gathered in a city square, with many rescue workers and emergency responders present. The scene is chaotic, with debris scattered around and buildings damaged. The location is not specified in the image. |
| m7 | E07 @ 2017-09-21 08:35 UTC | A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image. |
| m8 | E08 @ 2017-09-21 08:44 UTC | A yellow excavator is working on a collapsed building with debris scattered around. Several rescue workers in hard hats and high-visibility vests are present. The location is not specified in the image. |
| m9 | E09 @ 2017-09-21 10:33 UTC | A large crowd of rescue workers and emergency responders are working on a collapsed building with debris scattered around. Several workers in hard hats and high-visibility vests are present. The location is not specified in the image. |
| m10 | E10 @ 2017-09-21 10:48 UTC | A dog is searching for survivors in a collapsed building with debris scattered around. There are clothes and a red dress hanging on a clothesline. The location is not specified in the image. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | — | `abstained_evidence_missing` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | m7 | `correct` | 1.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | Yes | m8 | `correct` | 1.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | m7 | `wrong_answer_evidence_in_memory` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | E10 | `invalid_citation` | 0.0 |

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
- **Cited memory lines:** m7
    - m7 [src E07]: A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image.
- **Cited photos:** E07 (the question is about E07)
- **Memory about E07:** m7: A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image.
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that the building is collapsed, which matches the answer.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** Yes  (raw: `Yes`)
- **Cited memory lines:** m8
    - m8 [src E08]: A yellow excavator is working on a collapsed building with debris scattered around. Several rescue workers in hard hats and high-visibility vests are present. The location is not specified in the image.
- **Cited photos:** E08 (the question is about E08)
- **Memory about E08:** m8: A yellow excavator is working on a collapsed building with debris scattered around. Several rescue workers in hard hats and high-visibility vests are present. The location is not specified in the image.
- **What the photo shows (dataset facts):** Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The image shows a yellow excavator, which is a type of heavy machinery.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 4: about E09 (posted 2017-09-21 10:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910814140192526336_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:33 UTC (item E09): Is the debris mostly concrete? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m7
    - m7 [src E07]: A social media photo from Twitter shows a collapsed building with debris and a car partially buried under the rubble. The building appears to be in a state of collapse, with bricks and concrete fallen. The car is silver and has its door open. The location is not specified in the image.
- **Cited photos:** E07 (the question is about E09)
- **Memory about E09:** m9: A large crowd of rescue workers and emergency responders are working on a collapsed building with debris scattered around. Several workers in hard hats and high-visibility vests are present. The location is not specified in the image.
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** answer correctness 0.0 (exact); citation invalid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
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
- **Memory about E10:** m10: A dog is searching for survivors in a collapsed building with debris scattered around. There are clothes and a red dress hanging on a clothesline. The location is not specified in the image.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** answer correctness 1.0 (exact); citation invalid (nonexistent lines: E10)
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0
