# Node 0 · stream `dvqa-wildfire-len10-064` · evaluation

wildfire · 10 photos (E01–E10, 2017-10-12 03:11 UTC → 2017-10-20 11:11 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.0

## 1. Memory available to the answering agent (after step 10)

7 lines, 478 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m1 | E01 @ 2017-10-12 03:11 UTC | A social media photo from Twitter shows a fire burning in a forested area. Two people are visible in the background, walking away from the fire. The fire is consuming trees and other vegetation, and there is a lot of smoke and flames. The image is tagged as E01. |
| m2 | E02 @ 2017-10-12 03:14 UTC | A social media photo from Twitter shows a fire burning in a forested area. The fire is consuming trees and other vegetation, and there is a lot of smoke and flames. |
| m3 | E03 @ 2017-10-12 03:22 UTC | Two people are visible in the image, walking through a burnt area with charred trees and debris. The sky is hazy with smoke. |
| m4 | E04 @ 2017-10-12 08:25 UTC | A firefighter is using a hose to extinguish a fire in a forested area. The fire is consuming trees and other vegetation, and there is a lot of smoke and flames. The sky is hazy with smoke. |
| m5 | E05 @ 2017-10-17 16:04 UTC | A large truck with bright lights is driving through a forested area with a fire burning in the background. The sky is hazy with smoke. |
| m6 | E06 @ 2017-10-18 07:23 UTC | A large fire is burning in a forested area, with flames visible in the distance. A house with a dark roof is visible in the foreground, surrounded by trees. The sky is hazy with smoke. |
| m7 | E09 @ 2017-10-19 07:36 UTC | A large fire is burning in a forested area at night, with flames visible in the distance. A group of people is standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The sky is hazy with smoke. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E01 | How many people are visible in the image? Select all that apply. | C (Two) | C (Two) | m1 | `correct` | 1.0 |
| 2 | E06 | What is the primary material burning? Answer with one or two words. | Trees | Trees | E06 | `invalid_citation` | 0.0 |
| 3 | E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | m6 | `invalid_citation` | 0.0 |
| 4 | E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | E09 | `invalid_citation` | 0.0 |
| 5 | E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | NOT_ENOUGH_EVIDENCE | `wrong_answer_evidence_missing` | 0.0 |

### Question 1: about E01 (posted 2017-10-12 03:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/918313136654049281_0.jpg" width="220">

**Question:** About the photo posted 2017-10-12 03:11 UTC (item E01): How many people are visible in the image? Select all that apply.

**Options:** **A.** None · **B.** One · **C.** Two · **D.** Three

- **Gold answer:** C (Two)
- **Agent's answer:** C (Two)  (raw: `C`)
- **Cited memory lines:** m1
    - m1 [src E01]: A social media photo from Twitter shows a fire burning in a forested area. Two people are visible in the background, walking away from the fire. The fire is consuming trees and other vegetation, and there is a lot of smoke and flames. The image is tagged as E01.
- **Cited photos:** E01 (the question is about E01)
- **Memory about E01:** m1: A social media photo from Twitter shows a fire burning in a forested area. Two people are visible in the background, walking away from the fire. The fire is consuming trees and other vegetation, and there is a lot of smoke and flames. The image is tagged as E01.
- **What the photo shows (dataset facts):** Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that there are two people visible in the image.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 2: about E06 (posted 2017-10-18 07:23 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920550861343948800_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 07:23 UTC (item E06): What is the primary material burning? Answer with one or two words.

- **Gold answer:** Trees (accepted: Trees, Vegetation)
- **Agent's answer:** Trees  (raw: `Trees`)
- **Cited memory lines:** E06
    - E06: (no such line in memory)
- **Cited photos:** none (the question is about E06)
- **Memory about E06:** m6: A large fire is burning in a forested area, with flames visible in the distance. A house with a dark roof is visible in the foreground, surrounded by trees. The sky is hazy with smoke.
- **What the photo shows (dataset facts):** What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
- **Checks:** answer correctness 1.0 (accepted_match); citation invalid (nonexistent lines: E06)
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 3: about E07 (posted 2017-10-18 20:21 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920746714637721600_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 20:21 UTC (item E07): What type of disaster is depicted in the image? Select all that apply.

**Options:** **A.** Flood · **B.** Fire · **C.** Earthquake · **D.** Tornado

- **Gold answer:** B (Fire)
- **Agent's answer:** B (Fire)  (raw: `B`)
- **Cited memory lines:** m6
    - m6 [src E06]: A large fire is burning in a forested area, with flames visible in the distance. A house with a dark roof is visible in the foreground, surrounded by trees. The sky is hazy with smoke.
- **Cited photos:** E06 (the question is about E07)
- **Memory about E07:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** What type of disaster is depicted in the image? Fire
- **Checks:** answer correctness 1.0 (exact); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 4: about E09 (posted 2017-10-19 07:36 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920916661519007745_3.jpg" width="220">

**Question:** About the photo posted 2017-10-19 07:36 UTC (item E09): Are these people watching fireworks? Answer with Yes or No.

- **Gold answer:** No
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** E09
    - E09: (no such line in memory)
- **Cited photos:** none (the question is about E09)
- **Memory about E09:** m7: A large fire is burning in a forested area at night, with flames visible in the distance. A group of people is standing on a bridge, watching the fire. A police car with flashing lights is parked nearby. The sky is hazy with smoke.
- **What the photo shows (dataset facts):** Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
- **Checks:** answer correctness 1.0 (exact); citation invalid (nonexistent lines: E09)
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 5: about E10 (posted 2017-10-20 11:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/921332920840843265_0.jpg" width="220">

**Question:** About the photo posted 2017-10-20 11:11 UTC (item E10): Are there any emergency responders present? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** NOT_ENOUGH_EVIDENCE
    - NOT_ENOUGH_EVIDENCE: (no such line in memory)
- **Cited photos:** none (the question is about E10)
- **Memory about E10:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
- **Checks:** answer correctness 0.0 (exact); citation invalid (nonexistent lines: NOT_ENOUGH_EVIDENCE)
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0
