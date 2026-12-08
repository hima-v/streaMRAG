# Node 0 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.0

## 1. Memory available to the answering agent (after step 10)

6 lines, 413 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m18 | E04 @ 2017-09-21 06:50 UTC<br>E10 @ 2017-09-21 10:48 UTC | CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x |
| m20 | E04 @ 2017-09-21 06:50 UTC | CONFLICT (with m30): people / activity = riding / since 2017-09-21 06:50 UTC |
| m22 | E04 @ 2017-09-21 06:50 UTC | CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC |
| m30 | E06 @ 2017-09-21 07:16 UTC | CONFLICT (with m20): people / activity = searching / since 2017-09-21 07:16 UTC |
| m50 | E09 @ 2017-09-21 10:33 UTC | CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC |
| m54 | E10 @ 2017-09-21 10:48 UTC | CONFLICT (with m18): debris / type = clothing / since 2017-09-21 10:48 UTC |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | brick | m18, m22, m50, m54 | `correct` | 1.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | B (Partially damaged) | m22, m50 | `wrong_answer_evidence_missing` | 0.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | m18, m22, m50, m54 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | m50 | `wrong_answer_evidence_in_memory` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | A (Wood) | m18, m22, m54 | `wrong_answer_evidence_in_memory` | 0.0 |

### Question 1: about E04 (posted 2017-09-21 06:50 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910758076579491840_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 06:50 UTC (item E04): What is the primary material of the debris? Answer with one or two words.

- **Gold answer:** Bricks (accepted: Bricks, Wood, Brick, Concrete)
- **Agent's answer:** brick  (raw: `brick`)
- **Cited memory lines:** m18, m22, m50, m54
    - m18 [src E04, E10]: CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x
    - m22 [src E04]: CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC
    - m50 [src E09]: CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC
    - m54 [src E10]: CONFLICT (with m18): debris / type = clothing / since 2017-09-21 10:48 UTC
- **Cited photos:** E04, E09, E10 (the question is about E04)
- **Memory about E04:** m18: CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x | m20: CONFLICT (with m30): people / activity = riding / since 2017-09-21 06:50 UTC | m22: CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC
- **What the photo shows (dataset facts):** Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
- **Checks:** answer correctness 1.0 (accepted_match); citation valid; evaluator: evidence supported (The evidence states that the primary material of the debris is bricks.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 2: about E07 (posted 2017-09-21 08:35 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910784474337574912_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:35 UTC (item E07): What is the condition of the building in the image? Select all that apply.

**Options:** **A.** Intact · **B.** Partially damaged · **C.** Collapsed · **D.** Under construction

- **Gold answer:** C (Collapsed)
- **Agent's answer:** B (Partially damaged)  (raw: `B`)
- **Cited memory lines:** m22, m50
    - m22 [src E04]: CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC
    - m50 [src E09]: CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC
- **Cited photos:** E04, E09 (the question is about E07)
- **Memory about E07:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 0.0 (exact); citation invalid
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m18, m22, m50, m54
    - m18 [src E04, E10]: CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x
    - m22 [src E04]: CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC
    - m50 [src E09]: CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC
    - m54 [src E10]: CONFLICT (with m18): debris / type = clothing / since 2017-09-21 10:48 UTC
- **Cited photos:** E04, E09, E10 (the question is about E08)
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
- **Cited memory lines:** m50
    - m50 [src E09]: CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC
- **Cited photos:** E09 (the question is about E09)
- **Memory about E09:** m50: CONFLICT (with m22): debris / type = building / since 2017-09-21 10:33 UTC
- **What the photo shows (dataset facts):** Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-09-21 10:48 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910818046683631616_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 10:48 UTC (item E10): What is the primary material visible in the debris? Select all that apply.

**Options:** **A.** Wood · **B.** Metal · **C.** Concrete · **D.** Glass

- **Gold answer:** C (Concrete)
- **Agent's answer:** A (Wood)  (raw: `A`)
- **Cited memory lines:** m18, m22, m54
    - m18 [src E04, E10]: CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x
    - m22 [src E04]: CONFLICT (with m18, m50): debris / type = wood / since 2017-09-21 06:50 UTC
    - m54 [src E10]: CONFLICT (with m18): debris / type = clothing / since 2017-09-21 10:48 UTC
- **Cited photos:** E04, E10 (the question is about E10)
- **Memory about E10:** m18: CONFLICT (with m22, m54): debris / type = brick / since 2017-09-21 06:50 UTC / seen 2x | m54: CONFLICT (with m18): debris / type = clothing / since 2017-09-21 10:48 UTC
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0
