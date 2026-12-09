# Node 0 · stream `dvqa-wildfire-len10-064` · evaluation

wildfire · 10 photos (E01–E10, 2017-10-12 03:11 UTC → 2017-10-20 11:11 UTC) · questions asked after step 10

**Stream score: 0.0** · 0/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.8

## 1. Memory available to the answering agent (after step 10)

4 lines, 222 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m1 | E01 @ 2017-10-12 03:11 UTC | A social media photo from Twitter was posted on October 12, 2017, at 3:22 UTC. |
| m4 | E07 @ 2017-10-18 20:21 UTC | A social media photo from Twitter was posted on October 18, 2017, at 20:21 UTC. |
| m5 | E08 @ 2017-10-19 07:36 UTC | A social media photo from Twitter was posted on October 19, 2017, at 7:36 UTC. |
| m6 | E10 @ 2017-10-20 11:11 UTC | A social media photo from Twitter was posted on October 20, 2017, at 11:11 UTC. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | m1 | `wrong_answer_evidence_in_memory` | 0.0 |
| 2 | E06 | What is the primary material burning? Answer with one or two words. | Trees | NOT_ENOUGH_EVIDENCE | m4, m5, m6 | `abstained_evidence_missing` | 0.0 |
| 3 | E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | NOT_ENOUGH_EVIDENCE | m4 | `unnecessary_abstention` | 0.0 |
| 4 | E09 | Are these people watching fireworks? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | m5 | `abstained_evidence_missing` | 0.0 |
| 5 | E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | NOT_ENOUGH_EVIDENCE | m1, m4, m5, m6 | `unnecessary_abstention` | 0.0 |

### Question 1: about E01 (posted 2017-10-12 03:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/918313136654049281_0.jpg" width="220">

**Question:** About the photo posted 2017-10-12 03:11 UTC (item E01): How many people are visible in the image? Select all that apply.

**Options:** **A.** None · **B.** One · **C.** Two · **D.** Three

- **Gold answer:** C (Two)
- **Agent's answer:** A (None)  (raw: `A`)
- **Cited memory lines:** m1
    - m1 [src E01]: A social media photo from Twitter was posted on October 12, 2017, at 3:22 UTC.
- **Cited photos:** E01 (the question is about E01)
- **Memory about E01:** m1: A social media photo from Twitter was posted on October 12, 2017, at 3:22 UTC.
- **What the photo shows (dataset facts):** Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 2: about E06 (posted 2017-10-18 07:23 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920550861343948800_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 07:23 UTC (item E06): What is the primary material burning? Answer with one or two words.

- **Gold answer:** Trees (accepted: Trees, Vegetation)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m4, m5, m6
    - m4 [src E07]: A social media photo from Twitter was posted on October 18, 2017, at 20:21 UTC.
    - m5 [src E08]: A social media photo from Twitter was posted on October 19, 2017, at 7:36 UTC.
    - m6 [src E10]: A social media photo from Twitter was posted on October 20, 2017, at 11:11 UTC.
- **Cited photos:** E07, E08, E10 (the question is about E06)
- **Memory about E06:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 3: about E07 (posted 2017-10-18 20:21 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920746714637721600_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 20:21 UTC (item E07): What type of disaster is depicted in the image? Select all that apply.

**Options:** **A.** Flood · **B.** Fire · **C.** Earthquake · **D.** Tornado

- **Gold answer:** B (Fire)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m4
    - m4 [src E07]: A social media photo from Twitter was posted on October 18, 2017, at 20:21 UTC.
- **Cited photos:** E07 (the question is about E07)
- **Memory about E07:** m4: A social media photo from Twitter was posted on October 18, 2017, at 20:21 UTC.
- **What the photo shows (dataset facts):** What type of disaster is depicted in the image? Fire
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0

### Question 4: about E09 (posted 2017-10-19 07:36 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920916661519007745_3.jpg" width="220">

**Question:** About the photo posted 2017-10-19 07:36 UTC (item E09): Are these people watching fireworks? Answer with Yes or No.

- **Gold answer:** No
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m5
    - m5 [src E08]: A social media photo from Twitter was posted on October 19, 2017, at 7:36 UTC.
- **Cited photos:** E08 (the question is about E09)
- **Memory about E09:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 5: about E10 (posted 2017-10-20 11:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/921332920840843265_0.jpg" width="220">

**Question:** About the photo posted 2017-10-20 11:11 UTC (item E10): Are there any emergency responders present? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** m1, m4, m5, m6
    - m1 [src E01]: A social media photo from Twitter was posted on October 12, 2017, at 3:22 UTC.
    - m4 [src E07]: A social media photo from Twitter was posted on October 18, 2017, at 20:21 UTC.
    - m5 [src E08]: A social media photo from Twitter was posted on October 19, 2017, at 7:36 UTC.
    - m6 [src E10]: A social media photo from Twitter was posted on October 20, 2017, at 11:11 UTC.
- **Cited photos:** E01, E07, E08, E10 (the question is about E10)
- **Memory about E10:** m6: A social media photo from Twitter was posted on October 20, 2017, at 11:11 UTC.
- **What the photo shows (dataset facts):** Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
- **Checks:** abstained, so no answer to check
- **Outcome:** `unnecessary_abstention`: abstained although memory had a note about the photo
- **Score:** 0.0
