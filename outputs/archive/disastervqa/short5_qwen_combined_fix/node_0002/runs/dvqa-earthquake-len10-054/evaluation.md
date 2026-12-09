# Node 2 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.4 of the questions · abstained on 0.0

## 1. Memory available to the answering agent (after step 10)

4 lines, 153 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m1 | E01 @ 2017-09-21 04:40 UTC | Woman on bicycle - Fallen car - Partially blocked |
| m4 | E06 @ 2017-09-21 07:16 UTC | Earthquake - Collapsed commercial warehouse with bricks - Partially blocked |
| m5 | E07 @ 2017-09-21 08:35 UTC | Car - Fallen car - Partially blocked |
| m6 | E09 @ 2017-09-21 10:33 UTC | Earthquake - Fallen car - Partially blocked |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | Bricks | m4 | `invalid_citation` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | m5, m6 | `correct` | 1.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | m1, m4, m5, m6 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | m4, m5, m6 | `wrong_answer_evidence_in_memory` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | m4, m5, m6 | `invalid_citation` | 0.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** Bricks  (raw: `Bricks`)
- **Cited memory lines:** m4
    - m4 [src E06]: Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
- **Cited photos:** E06 (the question is about E04)
- **Memory about E04:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
- **Checks:** answer correctness 1.0 (accepted_match); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 2: about E07 (posted 2017-09-21 08:35 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910784474337574912_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:35 UTC (item E07): What is the condition of the building in the image? Select all that apply.

**Options:** **A.** Intact · **B.** Partially damaged · **C.** Collapsed · **D.** Under construction

- **Gold answer:** C (Collapsed)
- **Agent's answer:** C (Collapsed)  (raw: `C`)
- **Cited memory lines:** m5, m6
    - m5 [src E07]: Car - Fallen car - Partially blocked
    - m6 [src E09]: Earthquake - Fallen car - Partially blocked
- **Cited photos:** E07, E09 (the question is about E07)
- **Memory about E07:** m5: Car - Fallen car - Partially blocked
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that the building is collapsed, which matches the answer.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m1, m4, m5, m6
    - m1 [src E01]: Woman on bicycle - Fallen car - Partially blocked
    - m4 [src E06]: Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
    - m5 [src E07]: Car - Fallen car - Partially blocked
    - m6 [src E09]: Earthquake - Fallen car - Partially blocked
- **Cited photos:** E01, E06, E07, E09 (the question is about E08)
- **Memory about E08:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
- **Checks:** answer correctness 0.0 (exact); citation invalid
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0

### Question 4: about E09 (posted 2017-09-21 10:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910814140192526336_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:33 UTC (item E09): Is the debris mostly concrete? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m4, m5, m6
    - m4 [src E06]: Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
    - m5 [src E07]: Car - Fallen car - Partially blocked
    - m6 [src E09]: Earthquake - Fallen car - Partially blocked
- **Cited photos:** E06, E07, E09 (the question is about E09)
- **Memory about E09:** m6: Earthquake - Fallen car - Partially blocked
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-09-21 10:48 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910818046683631616_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:48 UTC (item E10): What is the primary material visible in the debris? Select all that apply.

**Options:** **A.** Wood · **B.** Metal · **C.** Concrete · **D.** Glass

- **Gold answer:** C (Concrete)
- **Agent's answer:** C (Concrete)  (raw: `C`)
- **Cited memory lines:** m4, m5, m6
    - m4 [src E06]: Earthquake - Collapsed commercial warehouse with bricks - Partially blocked
    - m5 [src E07]: Car - Fallen car - Partially blocked
    - m6 [src E09]: Earthquake - Fallen car - Partially blocked
- **Cited photos:** E06, E07, E09 (the question is about E10)
- **Memory about E10:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** answer correctness 1.0 (exact); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0
