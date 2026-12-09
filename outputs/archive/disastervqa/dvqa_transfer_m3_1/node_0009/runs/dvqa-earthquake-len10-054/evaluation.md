# Node 9 · stream `dvqa-earthquake-len10-054` · evaluation

earthquake · 10 photos (E01–E10, 2017-09-21 04:40 UTC → 2017-09-21 10:48 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.6

## 1. Memory available to the answering agent (after step 10)

6 lines, 512 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m5 | E05 @ 2017-09-21 07:14 UTC | A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available. |
| m6 | E06 @ 2017-09-21 07:16 UTC | A large crowd of people is gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available. |
| m7 | E07 @ 2017-09-21 08:35 UTC | A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available. |
| m8 | E05 @ 2017-09-21 07:14 UTC | A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background. |
| m9 | E09 @ 2017-09-21 10:33 UTC | A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available. |
| m10 | E10 @ 2017-09-21 10:48 UTC | A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | — | `abstained_evidence_missing` | 0.0 |
| 2 | E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | m7 | `correct` | 1.0 |
| 3 | E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | m5, m6, m7, m8, m9, m10 | `wrong_answer_evidence_missing` | 0.0 |
| 4 | E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m9 | `unnecessary_abstention` | 0.0 |
| 5 | E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | NOT_ENOUGH_EVIDENCE | E10 | `unnecessary_abstention` | 0.0 |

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
    - m7 [src E07]: A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
- **Cited photos:** E07 (the question is about E07)
- **Memory about E07:** m7: A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
- **What the photo shows (dataset facts):** Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that the building is collapsed, which matches the answer.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 3: about E08 (posted 2017-09-21 08:44 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910786811164635136_0.jpg" width="220">

**Question:** About the photo posted 2017-09-21 08:44 UTC (item E08): Is there heavy machinery present in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m5, m6, m7, m8, m9, m10
    - m5 [src E05]: A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
    - m6 [src E06]: A large crowd of people is gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
    - m7 [src E07]: A car is partially buried under debris from a building collapse. The building is heavily damaged with exposed structural elements and scattered debris. The scene is chaotic with debris scattered around and a damaged building in the background. The text is not available.
    - m8 [src E05]: A rescue operation is underway at a building collapse site. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The scene is chaotic with debris scattered around and a damaged building in the background.
    - m9 [src E09]: A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
    - m10 [src E10]: A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
- **Cited photos:** E05, E06, E07, E09, E10 (the question is about E08)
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
- **Cited memory lines:** m9
    - m9 [src E09]: A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
- **Cited photos:** E09 (the question is about E09)
- **Memory about E09:** m9: A large crowd of rescue workers and civilians are gathered at a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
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
- **Memory about E10:** m10: A dog is searching for survivors in a building collapse site. The scene is chaotic with debris scattered around and a damaged building in the background. Several rescue workers are visible, including one wearing a blue helmet. A stretcher is being used to transport a person from the debris. The text is not available.
- **What the photo shows (dataset facts):** What is the primary material visible in the debris? Concrete; How many dogs are visible? One
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0
