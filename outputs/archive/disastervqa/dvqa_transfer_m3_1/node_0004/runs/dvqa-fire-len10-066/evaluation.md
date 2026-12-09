# Node 4 · stream `dvqa-fire-len10-066` · evaluation

fire · 10 photos (E01–E10, 2017-02-25 03:14 UTC → 2017-09-08 03:41 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.2

## 1. Memory available to the answering agent (after step 10)

6 lines, 480 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m3 | E03 @ 2017-06-01 13:57 UTC | A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image. |
| m4 | E04 @ 2017-06-25 00:20 UTC | A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground. |
| m5 | E06 @ 2017-07-21 00:43 UTC | A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night. |
| m6 | E08 @ 2017-08-28 10:43 UTC | A large explosion has occurred, with smoke and debris visible. There are soldiers and civilians present, with cars and a damaged building in the background. The scene is at a location with a fence and trees in the background. There is no readable text in the image. |
| m7 | E06 @ 2017-07-21 00:43 UTC | A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night. |
| m8 | E10 @ 2017-09-08 03:41 UTC | A large fire is burning in an industrial area, with black smoke and flames visible. There are buildings and a damaged structure in the foreground. The scene is at night. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | — | `abstained_evidence_missing` | 0.0 |
| 2 | E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | m3 | `wrong_answer_evidence_in_memory` | 0.0 |
| 3 | E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | B (Commercial) | m4 | `correct` | 1.0 |
| 4 | E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | m4, m7 | `invalid_citation` | 0.0 |
| 5 | E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | m5, m7 | `wrong_answer_evidence_in_memory` | 0.0 |

### Question 1: about E01 (posted 2017-02-25 03:14 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/MEDIC/buildingfire_2017-02-25_03-14-47.jpg" width="220">

**Question:** About the photo posted 2017-02-25 03:14 UTC (item E01): How many emergency ladders are deployed? Answer with one or two words.

- **Gold answer:** Four (accepted: Four, 4, Four ladders, Four deployed)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited photos:** none (the question is about E01)
- **Memory about E01:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 2: about E03 (posted 2017-06-01 13:57 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/MEDIC/suicidebombing_2017-06-01_13-57-59.jpg" width="220">

**Question:** About the photo posted 2017-06-01 13:57 UTC (item E03): Are there damaged vehicles in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m3
    - m3 [src E03]: A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
- **Cited photos:** E03 (the question is about E03)
- **Memory about E03:** m3: A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
- **What the photo shows (dataset facts):** Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 3: about E04 (posted 2017-06-25 00:20 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/MEDIC/buildingfire_2017-06-25_00-20-19.jpg" width="220">

**Question:** About the photo posted 2017-06-25 00:20 UTC (item E04): What type of building is affected by the fire? Select all that apply.

**Options:** **A.** Residential · **B.** Commercial · **C.** High-rise · **D.** Town house

- **Gold answer:** B (Commercial)
- **Agent's answer:** B (Commercial)  (raw: `B`)
- **Cited memory lines:** m4
    - m4 [src E04]: A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
- **Cited photos:** E04 (the question is about E04)
- **Memory about E04:** m4: A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
- **What the photo shows (dataset facts):** Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The image shows a commercial building on fire, which matches the answer given.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0

### Question 4: about E05 (posted 2017-06-25 21:15 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/MEDIC/buildingfire_2017-06-25_21-15-49.jpg" width="220">

**Question:** About the photo posted 2017-06-25 21:15 UTC (item E05): What is the condition of the buildings in the image? Select all that apply.

**Options:** **A.** Collapsed · **B.** Intact with smoke · **C.** Flooded · **D.** Damaged by wind

- **Gold answer:** B (Intact with smoke)
- **Agent's answer:** B (Intact with smoke)  (raw: `B`)
- **Cited memory lines:** m4, m7
    - m4 [src E04]: A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
    - m7 [src E06]: A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
- **Cited photos:** E04, E06 (the question is about E05)
- **Memory about E05:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** What is the condition of the buildings in the image? Intact with smoke
- **Checks:** answer correctness 1.0 (exact); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 5: about E06 (posted 2017-07-21 00:43 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/MEDIC/buildingfire_2017-07-21_00-43-25.jpg" width="220">

**Question:** About the photo posted 2017-07-21 00:43 UTC (item E06): Are there residential buildings near the fire? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** No  (raw: `No`)
- **Cited memory lines:** m5, m7
    - m5 [src E06]: A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
    - m7 [src E06]: A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
- **Cited photos:** E06 (the question is about E06)
- **Memory about E06:** m5: A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night. | m7: A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
- **What the photo shows (dataset facts):** Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0
