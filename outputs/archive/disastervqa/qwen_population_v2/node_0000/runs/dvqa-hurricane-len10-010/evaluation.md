# Node 0 · stream `dvqa-hurricane-len10-010` · evaluation

hurricane · 10 photos (E01–E10, 2017-09-19 16:33 UTC → 2017-09-19 20:20 UTC) · questions asked after step 10

**Stream score: 0.2** · 1/5 questions correct with valid evidence · evidence still in memory for 0.6 of the questions · abstained on 0.2

## 1. Memory available to the answering agent (after step 10)

7 lines, 461 / 512 tokens. This is everything the answering agent sees, besides the question; it never sees the photos.

| line | sources (item @ posted) | text |
|---|---|---|
| m3 | E04 @ 2017-09-19 18:03 UTC | A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are fallen trees and a helicopter in the background. The scene appears to be affected by a storm or natural disaster. |
| m4 | E05 @ 2017-09-19 18:05 UTC | A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene appears to be affected by a storm or natural disaster. |
| m5 | E06 @ 2017-09-19 18:16 UTC | A fallen tree is blocking a road, with a power pole and wires on the ground. The scene appears to be affected by a storm or natural disaster. |
| m6 | E07 @ 2017-09-19 18:40 UTC | A flooded street with a damaged house, a fallen tree, and debris in the water. The scene appears to be affected by a storm or natural disaster. |
| m7 | E08 @ 2017-09-19 19:20 UTC | A street with fallen palm trees and debris, with buildings and a streetlight in the background. The scene appears to be affected by a storm or natural disaster. |
| m8 | E09 @ 2017-09-19 19:51 UTC | A large indoor space filled with cots covered with blankets and pillows, some of which have the Red Cross logo. People are sitting or standing among the cots, and there are signs with numbers on them. The scene appears to be a temporary shelter for displaced individuals. |
| m9 | E10 @ 2017-09-19 20:20 UTC | A group of people are standing on a street, with a damaged building in the background. The building has a large hole in its roof and debris is scattered around. The scene appears to be affected by a storm or natural disaster. |

## 2. Questions, answers and evaluation

| # | item | question | gold answer | agent's answer | cited lines | outcome | score |
|---|---|---|---|---|---|---|---|
| 1 | E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | B (Flood) | m4, m5, m6, m7, m9 | `invalid_citation` | 0.0 |
| 2 | E03 | What type of area is affected? Answer with one or two words. | Residential | NOT_ENOUGH_EVIDENCE | — | `abstained_evidence_missing` | 0.0 |
| 3 | E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | C (Fully blocked) | m4 | `wrong_answer_evidence_in_memory` | 0.0 |
| 4 | E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | Yes | m5 | `wrong_answer_evidence_in_memory` | 0.0 |
| 5 | E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | Yes | m7 | `correct` | 1.0 |

### Question 1: about E01 (posted 2017-09-19 16:33 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910179981166305280_0.jpg" width="220">

**Question:** About the photo posted 2017-09-19 16:33 UTC (item E01): What type of disaster is depicted in the image? Select all that apply.

**Options:** **A.** Earthquake · **B.** Flood · **C.** Wildfire · **D.** Tornado

- **Gold answer:** B (Flood)
- **Agent's answer:** B (Flood)  (raw: `B`)
- **Cited memory lines:** m4, m5, m6, m7, m9
    - m4 [src E05]: A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene appears to be affected by a storm or natural disaster.
    - m5 [src E06]: A fallen tree is blocking a road, with a power pole and wires on the ground. The scene appears to be affected by a storm or natural disaster.
    - m6 [src E07]: A flooded street with a damaged house, a fallen tree, and debris in the water. The scene appears to be affected by a storm or natural disaster.
    - m7 [src E08]: A street with fallen palm trees and debris, with buildings and a streetlight in the background. The scene appears to be affected by a storm or natural disaster.
    - m9 [src E10]: A group of people are standing on a street, with a damaged building in the background. The building has a large hole in its roof and debris is scattered around. The scene appears to be affected by a storm or natural disaster.
- **Cited photos:** E05, E06, E07, E08, E10 (the question is about E01)
- **Memory about E01:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
- **Checks:** answer correctness 1.0 (exact); citation invalid
- **Outcome:** `invalid_citation`: correct answer, but it did not cite the question's photo, or cited a memory line that does not exist
- **Score:** 0.0

### Question 2: about E03 (posted 2017-09-19 17:03 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910187552266743808_0.jpg" width="220">

**Question:** About the photo posted 2017-09-19 17:03 UTC (item E03): What type of area is affected? Answer with one or two words.

- **Gold answer:** Residential (accepted: Residential, Neighborhood, Suburban area, Residential area)
- **Agent's answer:** NOT_ENOUGH_EVIDENCE  (raw: `NOT_ENOUGH_EVIDENCE`)
- **Cited memory lines:** none
    - : (no such line in memory)
- **Cited photos:** none (the question is about E03)
- **Memory about E03:** none (the photo is not in memory)
- **What the photo shows (dataset facts):** Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
- **Checks:** abstained, so no answer to check
- **Outcome:** `abstained_evidence_missing`: abstained; memory had no note about the photo
- **Score:** 0.0

### Question 3: about E05 (posted 2017-09-19 18:05 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910203290645823488_0.jpg" width="220">

**Question:** About the photo posted 2017-09-19 18:05 UTC (item E05): What is the condition of the road? Select all that apply.

**Options:** **A.** Clear · **B.** Partially blocked · **C.** Fully blocked · **D.** Collapsed

- **Gold answer:** B (Partially blocked)
- **Agent's answer:** C (Fully blocked)  (raw: `C`)
- **Cited memory lines:** m4
    - m4 [src E05]: A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene appears to be affected by a storm or natural disaster.
- **Cited photos:** E05 (the question is about E05)
- **Memory about E05:** m4: A fallen tree is blocking a street, with a house and palm trees visible in the background. The scene appears to be affected by a storm or natural disaster.
- **What the photo shows (dataset facts):** Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 4: about E06 (posted 2017-09-19 18:16 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910206000644444160_0.jpg" width="220">

**Question:** About the photo posted 2017-09-19 18:16 UTC (item E06): Is there a fallen tree blocking the road? Answer with Yes or No.

- **Gold answer:** No
- **Agent's answer:** Yes  (raw: `Yes`)
- **Cited memory lines:** m5
    - m5 [src E06]: A fallen tree is blocking a road, with a power pole and wires on the ground. The scene appears to be affected by a storm or natural disaster.
- **Cited photos:** E06 (the question is about E06)
- **Memory about E06:** m5: A fallen tree is blocking a road, with a power pole and wires on the ground. The scene appears to be affected by a storm or natural disaster.
- **What the photo shows (dataset facts):** Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
- **Checks:** answer correctness 0.0 (exact); citation valid
- **Outcome:** `wrong_answer_evidence_in_memory`: wrong answer although memory had a note about the photo
- **Score:** 0.0

### Question 5: about E08 (posted 2017-09-19 19:20 UTC)

<img src="../../../../../../../data/raw/disastervqa/DisasterVQA-Dataset-v3/DisasterVQA/CrisisMMD/910222049569673216_0.jpg" width="220">

**Question:** About the photo posted 2017-09-19 19:20 UTC (item E08): Are there any fallen trees visible in the image? Answer with Yes or No.

- **Gold answer:** Yes
- **Agent's answer:** Yes  (raw: `Yes`)
- **Cited memory lines:** m7
    - m7 [src E08]: A street with fallen palm trees and debris, with buildings and a streetlight in the background. The scene appears to be affected by a storm or natural disaster.
- **Cited photos:** E08 (the question is about E08)
- **Memory about E08:** m7: A street with fallen palm trees and debris, with buildings and a streetlight in the background. The scene appears to be affected by a storm or natural disaster.
- **What the photo shows (dataset facts):** Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
- **Checks:** answer correctness 1.0 (exact); citation valid; evaluator: evidence supported (The evidence shows that there are fallen trees visible in the image.)
- **Outcome:** `correct`: correct, cited the right photo, evidence supports it
- **Score:** 1.0
