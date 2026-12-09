# Node 0 · stream `dvqa-wildfire-len10-064` · evaluation

wildfire · 10 photos (E01–E10, 2017-10-12 03:11 UTC → 2017-10-20 11:11 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.0

## 1. Memory available to the answering agent (after step 10)

7 lines, 488 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m13 | E05 @ 2017-10-17 16:04 UTC | CONFLICT (with m14): light / type = headlights / since 2017-10-17 16:04 UTC |
| m14 | E05 @ 2017-10-17 16:04 UTC | CONFLICT (with m13): light / type = emergency lights / since 2017-10-17 16:04 UTC |
| m15 | E05 @ 2017-10-17 16:04 UTC<br>E06 @ 2017-10-18 07:23 UTC | fire / location = mountain / since 2017-10-17 16:04 UTC / seen 2x |
| m16 | E06 @ 2017-10-18 07:23 UTC | CONFLICT (with m19): smoke / location = mountain / since 2017-10-18 07:23 UTC |
| m19 | E06 @ 2017-10-18 07:23 UTC | CONFLICT (with m16): smoke / location = trees / since 2017-10-18 07:23 UTC |
| m30 | E08 @ 2017-10-19 07:36 UTC<br>E10 @ 2017-10-20 11:11 UTC | CONFLICT (with m35): people / activity = fighting fire / since 2017-10-19 07:36 UTC / seen 2x |
| m35 | E09 @ 2017-10-19 07:36 UTC | CONFLICT (with m30): people / activity = watching / since 2017-10-19 07:36 UTC |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | NOT_ENOUGH_EVIDENCE | `wrong_answer_evidence_missing` | 0.0 |
| 2 | E06 | What is the primary material burning? Answer with one or two words. | Trees | trees | m15, m16, m19 | `correct` | 1.0 |
| 3 | E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | m15, m16, m19 | `invalid_citation` | 0.0 |
| 4 | E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | m30, m35 | `unsupported` | 0.0 |
| 5 | E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | No | m30, m35 | `wrong_answer_evidence_in_memory` | 0.0 |

### Question 1: about E01 (posted 2017-10-12 03:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/918313136654049281_0.jpg" width="220">

**Question:** About the photo posted 2017-10-12 03:11 UTC (item E01): How many people are visible in the image? Select all that apply.

**Options:** **A.** None · **B.** One · **C.** Two · **D.** Three

- **Gold answer:** C (Two)
- **Agent's answer:** A (None)  (raw: `A`)
- **Cited memory lines:** NOT_ENOUGH_EVIDENCE
    - NOT_ENOUGH_EVIDENCE: (no such line in memory)
- **Cited photos:** none (the question is about E01)
- **Memory about E01:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
- **Checks:** answer correctness 0.0 (exact); citation invalid (nonexistent lines: NOT_ENOUGH_EVIDENCE)
- **Outcome:** `wrong_answer_evidence_missing`: wrong answer; memory had no note about the photo
- **Score:** 0.0

### Question 2: about E06 (posted 2017-10-18 07:23 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920550861343948800_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 07:23 UTC (item E06): What is the primary material burning? Answer with one or two words.

- **Gold answer:** Trees (accepted: Trees, Vegetation)
- **Agent's answer:** trees  (raw: `trees`)
- **Cited memory lines:** m15, m16, m19
    - m15 [src E05, E06]: fire / location = mountain / since 2017-10-17 16:04 UTC / seen 2x
    - m16 [src E06]: CONFLICT (with m19): smoke / location = mountain / since 2017-10-18 07:23 UTC
    - m19 [src E06]: CONFLICT (with m16): smoke / location = trees / since 2017-10-18 07:23 UTC
- **Cited photos:** E05, E06 (the question is about E06)
- **Memory about E06:** m15: fire / location = mountain / since 2017-10-17 16:04 UTC / seen 2x | m16: CONFLICT (with m19): smoke / location = mountain / since 2017-10-18 07:23 UTC | m19: CONFLICT (with m16): smoke / location = trees / since 2017-10-18 07:23 UTC
- **What the photo shows (dataset facts):** What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
- **Checks:** answer correctness 1.0 (accepted_match); citation valid; evaluator: evidence supported (The evidence states that the primary material burning is trees.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 3: about E07 (posted 2017-10-18 20:21 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/920746714637721600_0.jpg" width="220">

**Question:** About the photo posted 2017-10-18 20:21 UTC (item E07): What type of disaster is depicted in the image? Select all that apply.

**Options:** **A.** Flood · **B.** Fire · **C.** Earthquake · **D.** Tornado

- **Gold answer:** B (Fire)
- **Agent's answer:** B (Fire)  (raw: `B`)
- **Cited memory lines:** m15, m16, m19
    - m15 [src E05, E06]: fire / location = mountain / since 2017-10-17 16:04 UTC / seen 2x
    - m16 [src E06]: CONFLICT (with m19): smoke / location = mountain / since 2017-10-18 07:23 UTC
    - m19 [src E06]: CONFLICT (with m16): smoke / location = trees / since 2017-10-18 07:23 UTC
- **Cited photos:** E05, E06 (the question is about E07)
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
- **Cited memory lines:** m30, m35
    - m30 [src E08, E10]: CONFLICT (with m35): people / activity = fighting fire / since 2017-10-19 07:36 UTC / seen 2x
    - m35 [src E09]: CONFLICT (with m30): people / activity = watching / since 2017-10-19 07:36 UTC
- **Cited photos:** E08, E09, E10 (the question is about E09)
- **Memory about E09:** m35: CONFLICT (with m30): people / activity = watching / since 2017-10-19 07:36 UTC
- **What the photo shows (dataset facts):** Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence unsupported (The image shows a wildfire, not fireworks.)
- **Outcome:** `unsupported`: correct answer text, but the cited photo does not support it
- **Score:** 0.0

### Question 5: about E10 (posted 2017-10-20 11:11 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/921332920840843265_0.jpg" width="220">

**Question:** About the photo posted 2017-10-20 11:11 UTC (item E10): Are there any emergency responders present? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m30, m35
    - m30 [src E08, E10]: CONFLICT (with m35): people / activity = fighting fire / since 2017-10-19 07:36 UTC / seen 2x
    - m35 [src E09]: CONFLICT (with m30): people / activity = watching / since 2017-10-19 07:36 UTC
- **Cited photos:** E08, E09, E10 (the question is about E10)
- **Memory about E10:** m30: CONFLICT (with m35): people / activity = fighting fire / since 2017-10-19 07:36 UTC / seen 2x
- **What the photo shows (dataset facts):** Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0
