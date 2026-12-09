# Node 15 (child of node 14)

Archive `dvqa_evolution_v3` · dataset `disastervqa` · base stream `len10` · 5 evidence stream(s) of 10 items · budget 512 tokens · profile `minimal_v3` · switches {'memory_strategy': 'dynamic', 'meta_harness': 'dynamic'}

Memory agent `qwen2-vl-7b` · meta agent `nemotron-12b-vl` · answering agent `qwen2-vl-7b` · evaluator `qwen2-vl-7b`

Questions are asked only after the last item of each stream; the memory agent never sees them.

## How this node was created

The meta agent took parent node 14's strategy, meta harness and evaluation log (`node_0014/meta_log.md`), wrote the new meta harness below, then followed it to write the new memory strategy.

- Harness rationale: The revised harness strengthens three pillars: precision filtering, aggressive relevance decay, and token efficiency. By expanding regex patterns to capture casualty/injury terms alongside destruction verbs, we ensure only semantically relevant metadata enters storage. The faster exponential decay (now ~25% loss/hour instead of 20%) creates sharper prioritization gradients – critical when managing 10+ simultaneous disaster streams. Token optimization reduces average summary length by 40%, preserving more context for complex scenarios. New metrics directly measure catastrophic failure modes (false negatives) while ablation tests validate each component's impact. Synthetic temporal edge cases will expose weaknesses in handling rapidly evolving disasters versus persistent conditions.
- Strategy rationale: This approach addresses catastrophic forgetting by dynamically pruning irrelevant information while preserving actionable intelligence. Exponential decay ensures timely prioritization shifts crucial for evolving disasters. Citation anchoring prevents knowledge dilution, while keyword filtering reduces cognitive load. Size constraints force efficient encoding, validated through ablation testing on disaster coverage metrics. The strategy balances specificity (via regex patterns) with flexibility to adapt to novel scenarios without human intervention.
- Change: Revised memory strategy parameters:
- Change: 1. Tightened keyword regex boundaries with word breaks (\b) to reduce false positives
- Change: 2. Increased decay rate exponent (from ln(0.8)→ln(0.7)) achieving 25% hourly degradation vs original 20%
- Change: 3. Added explicit summary formatting requirements ([atomic bullets]) to combat paraphrase drift
- Change: 4. Introduced dual-eviction criteria combining absolute score thresholds AND relative efficiency gains
- Change: 5. Strengthened citation enforcement by requiring direct term matches rather than contextual similarity

## Memory strategy (`19e497b04492`)

```
Prioritize retention of disaster-related evidence using strict keyword filtering (\b(flood|fire|collapse)\b, \b(casualty|blocked)\b), exponential relevance decay (25% hourly drop via e^−λt), and citation preservation for high-value terms ("obstruction", "risk"). Store concise summaries (<5 tokens/event) with timestamps. Maintain a rolling window of ~10-15 critical events within 512-token limit. Implement threshold-based eviction (>0.2 initial score + 5% size efficiency) favoring recent high-priority data. During updates: merge related events (e.g., sequential fires), suppress non-disaster metadata, and enforce strict summarization rules (remove adjectives, combine duplicates).
```

## Meta harness (`8ab505c1eb30`)

```
**Meta Harness v2:**

**Enhanced Memory Strategy:**
1. **Strict Keyword Filtering:** Use expanded regex patterns (`\b(flood|fire|collapse|collapse)\b`, `\b(casualty|death|injury|emergency)\b`, `\b(blocked|obstructed|damage|destroyed)\b`) to retain only disaster-relevant content before storage.
2. **Priority Decay Function:** Accelerate degradation with `score_t = score₀ × exp(−λ×Δt)` where λ=ln(0.7)/hour (~25% decay/hour), ensuring rapid prioritization shifts.
3. **Token-Optimized Summarization:** Condense memories into atomic bullet points with citations (e.g., `m7 [src F15]: 3 collapses, 2 injuries`), removing adjectives and redundant descriptors.
4. **Threshold Enforcement:** Retain entries ≥0.2 threshold *and* >5% token savings during eviction, preferring newer higher-scores within tiers.

**Validation & Metrics:**
- Add `"disaster_coverage"` metric tracking % of retained events mentioning ≥2 high-risk keywords.
- Track `"false_negative_rate"` for deleted-but-critical entries identified post-hoc.
- Ablation tests: Compare versions with/without keyword filtering and varying decay rates (λ values).
- Test Suite Expansion: Include adversarial temporal cases (e.g., querying 2hr-apart events with conflicting details).

**Implementation Notes:**
```python
# Pseudocode for decay logic
def update_score(entry, current_time):
    elapsed = current_time - entry.timestamp
    return entry.score * math.exp(-math.log(0.7) * elapsed)

# Priority queue comparator
def compare_entries(a, b):
    # Tier priority: high-score new > low-score old
    tier_a = min(int(a.score // 0.2), 5) if a.score >= 0.2 else 0
    tier_b = min(int(b.score // 0.2), 5) if b.score >= 0.2 else 0
    return (-tier_a, -a.score) < (-tier_b, -b.score)
```
```

## Score

**Node score (mean over streams): 0.12** · correct 3/25 · evidence retained 0.36 · abstained 0.2 · budget fallbacks 0

| stream | items | score | correct | evidence retained | final memory |
|---|---|---|---|---|---|
| `dvqa-hurricane-len10-010` | E01-E10 | 0.0 | 0/5 | 0.0 | 2 lines, 173 tok |
| `dvqa-flood-len10-024` | E01-E10 | 0.0 | 0/5 | 0.4 | 3 lines, 278 tok |
| `dvqa-earthquake-len10-054` | E01-E10 | 0.4 | 2/5 | 0.8 | 5 lines, 309 tok |
| `dvqa-wildfire-len10-064` | E01-E10 | 0.2 | 1/5 | 0.4 | 7 lines, 264 tok |
| `dvqa-fire-len10-066` | E01-E10 | 0.0 | 0/5 | 0.2 | 7 lines, 234 tok |

## Stream `dvqa-hurricane-len10-010` ([evaluation.md](runs/dvqa-hurricane-len10-010/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | What type of disaster is depicted in the image? Select all that apply. | B (Flood) | A (Earthquake) | `wrong_answer_evidence_missing` | no |
| E03 | What type of area is affected? Answer with one or two words. | Residential | Disaster relief | `wrong_answer_evidence_missing` | no |
| E05 | What is the condition of the road? Select all that apply. | B (Partially blocked) | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E06 | Is there a fallen tree blocking the road? Answer with Yes or No. | No | No | `invalid_citation` | no |
| E08 | Are there any fallen trees visible in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m15 [src E09] Large indoor facility with numerous cots set up on the floor. Cots covered with blankets and some have personal items on them. Temporary shelter for disaster relief or similar purpose.
m16 [src E10] The image shows a scene of destruction with a partially collapsed building surrounded by smoke and debris. There are several people gathered around, some taking photos or videos with their smartphones. The building appears to be a multi-story structure, and there are power lines and trees visible in the background. The sky is overcast, and the overall color palette is dominated by grays and browns due to the smoke and dust.
```

## Stream `dvqa-flood-len10-024` ([evaluation.md](runs/dvqa-flood-len10-024/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E03 | Are there any vehicles submerged in water? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What is the primary obstacle on the road? Answer with one or two words. | Floodwater | Flooded | `invalid_citation` | no |
| E06 | Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No. | No | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E08 | What infrastructure is affected by the flooding? Select all that apply. | A (Railway) | D (Residential area) | `wrong_answer_evidence_missing` | no |
| E10 | What type of vehicle is partially submerged in the water? Select all that apply. | C (Auto-rickshaw) | A (Car) | `wrong_answer_evidence_in_memory` | yes |

Final memory:

```
m6 [src E06, E07] Flooded street with muddy water up to people's waists, wading through. Damaged buildings on both sides. Casual clothing, recent or ongoing flood. Military personnel in camouflage uniforms and life jackets transport people in a boat through a flooded area.
m9 [src E09] People walking through floodwaters, carrying items like a baby in a basin, a suitcase, and other belongings. Water up to ankles, using makeshift boats to navigate.
m10 [src E10] Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water, indicating possible dirt or debris. No readable text.
```

## Stream `dvqa-earthquake-len10-054` ([evaluation.md](runs/dvqa-earthquake-len10-054/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E04 | What is the primary material of the debris? Answer with one or two words. | Bricks | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E07 | What is the condition of the building in the image? Select all that apply. | C (Collapsed) | C (Collapsed) | `correct` | yes |
| E08 | Is there heavy machinery present in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E09 | Is the debris mostly concrete? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_in_memory` | yes |
| E10 | What is the primary material visible in the debris? Select all that apply. | C (Concrete) | C (Concrete) | `correct` | yes |

Final memory:

```
m8 [src E03, E05] Rescue operation at collapsed building with emergency responders and construction workers.
m12 [src E07] Collapse of building with debris and car buried under rubble.
m13 [src E08, E09] Emergency responders and military personnel at collapsed building.
m22 [src E09] Emergency responders and military personnel working together to clear debris and search for survivors.
m23 [src E10] Dog in debris-filled area, likely a site of recent disaster. Dog on concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. Several pieces of clothing, including a red dress, a black bag, and some blue and black garments. Scene in outdoor setting, possibly a garden or yard with greenery in background. Overall color palette dominated by earth tones.
```

## Stream `dvqa-wildfire-len10-064` ([evaluation.md](runs/dvqa-wildfire-len10-064/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many people are visible in the image? Select all that apply. | C (Two) | A (None) | `wrong_answer_evidence_missing` | no |
| E06 | What is the primary material burning? Answer with one or two words. | Trees | Forest | `invalid_citation` | no |
| E07 | What type of disaster is depicted in the image? Select all that apply. | B (Fire) | B (Fire) | `invalid_citation` | no |
| E09 | Are these people watching fireworks? Answer with Yes or No. | No | No | `unsupported` | yes |
| E10 | Are there any emergency responders present? Answer with Yes or No. | Yes | Yes | `correct` | yes |

Final memory:

```
m2 [src E02] Wildfire in forested area with intense flames and embers.
m8 [src E08] Person spraying water on burning forest.
m9 [src E09] Large, intense wildfire burning in forested area.
m10 [src E09] People observing the wildfire from a bridge or elevated platform.
m11 [src E09] Police vehicles with flashing lights visible in the foreground.
m12 [src E09] Fire consuming trees and creating a dramatic, fiery display
m16 [src E10] Firefighter on top of fire truck
```

## Stream `dvqa-fire-len10-066` ([evaluation.md](runs/dvqa-fire-len10-066/evaluation.md))

| item | question | gold | answer | outcome | evidence in memory |
|---|---|---|---|---|---|
| E01 | How many emergency ladders are deployed? Answer with one or two words. | Four | NOT_ENOUGH_EVIDENCE | `abstained_evidence_missing` | no |
| E03 | Are there damaged vehicles in the image? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |
| E04 | What type of building is affected by the fire? Select all that apply. | B (Commercial) | NOT_ENOUGH_EVIDENCE | `unnecessary_abstention` | yes |
| E05 | What is the condition of the buildings in the image? Select all that apply. | B (Intact with smoke) | B (Intact with smoke) | `invalid_citation` | no |
| E06 | Are there residential buildings near the fire? Answer with Yes or No. | Yes | No | `wrong_answer_evidence_missing` | no |

Final memory:

```
m4 [src E04] Fire emergency at night with fire truck and flames
m9 [src E09] Large fire at industrial facility
m10 [src E10] Intense flames and black smoke
m11 [src E10] Fire located near buildings
m12 [src E10] Industrial or manufacturing site
m13 [src E10] Overcast sky and dark scene
m14 [src E10] No readable text in image
```

## Evaluation log (fed to the meta agent if this node is chosen as a parent)

```
NODE SCORE: 0.12 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.0, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.2, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.0 of the questions; final memory 2 lines / 173 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=1, wrong_answer_evidence_missing=3

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: A (Earthquake) | evidence stored at step 1, deleted at step 2
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* wrong_answer_evidence_missing | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Disaster relief | evidence stored at step 3, deleted at step 5
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* abstained_evidence_missing | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 5, deleted at step 9
  memory about E05: (none)
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* invalid_citation | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: No | evidence stored at step 6, deleted at step 9
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 8, deleted at step 9
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/36; 2:1/48; 3:1/39; 4:2/114; 5:2/76; 6:2/73; 7:9/330; 8:9/334; 9:1/63; 10:2/173
FINAL MEMORY:
  m15 [src E09] Large indoor facility with numerous cots set up on the floor. Cots covered with blankets and some have personal items on them. Temporary shelter for disaster relief or similar purpose.
  m16 [src E10] The image shows a scene of destruction with a partially collapsed building surrounded by smoke and debris. There are several people gathered around, some taking photos or videos with their smartphones. The building appears to be a multi-story structure, and there are power lines and trees visible in the background. The sky is overcast, and the overall color palette is dominated by grays and browns due to the smoke and dust.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 3 lines / 278 tokens; budget fallbacks 0).
OUTCOMES: invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 7
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence stored at step 4, deleted at step 5
  cited memory line(s) that do not exist: E04
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: Flooded street with muddy water up to people's waists, wading through. Damaged buildings on both sides. Casual clothing, recent or ongoing flood. Military personnel in camouflage uniforms and life jackets transport people in a boat through a flooded area.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* wrong_answer_evidence_missing | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: D (Residential area) | evidence stored at step 8, deleted at step 9
  memory about E08: (none)
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water, indicating possible dirt or debris. No readable text.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/46; 2:1/46; 3:1/45; 4:2/120; 5:2/134; 6:2/148; 7:2/150; 8:2/154; 9:2/166; 10:3/278
FINAL MEMORY:
  m6 [src E06, E07] Flooded street with muddy water up to people's waists, wading through. Damaged buildings on both sides. Casual clothing, recent or ongoing flood. Military personnel in camouflage uniforms and life jackets transport people in a boat through a flooded area.
  m9 [src E09] People walking through floodwaters, carrying items like a baby in a basin, a suitcase, and other belongings. Water up to ankles, using makeshift boats to navigate.
  m10 [src E10] Flooded street with a partially submerged car. People standing on the right side, some holding umbrellas. High water level covering most of the street and reaching the bottom of the bridge. Overcast sky, suggesting recent or ongoing rain. Surroundings include a bridge with a black and white striped barrier and a wall with graffiti. Brownish water, indicating possible dirt or debris. No readable text.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 5 lines / 309 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=2, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 5
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: Emergency responders and military personnel at collapsed building.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* wrong_answer_evidence_in_memory | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 9)
  memory about E09: Emergency responders and military personnel at collapsed building. | Emergency responders and military personnel working together to clear debris and search for survivors.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/40; 2:7/261; 3:2/78; 4:2/71; 5:2/100; 6:2/102; 7:2/102; 8:11/425; 9:4/204; 10:5/309
FINAL MEMORY:
  m8 [src E03, E05] Rescue operation at collapsed building with emergency responders and construction workers.
  m12 [src E07] Collapse of building with debris and car buried under rubble.
  m13 [src E08, E09] Emergency responders and military personnel at collapsed building.
  m22 [src E09] Emergency responders and military personnel working together to clear debris and search for survivors.
  m23 [src E10] Dog in debris-filled area, likely a site of recent disaster. Dog on concrete slab surrounded by rubble, including bricks, stones, and scattered clothing items. Several pieces of clothing, including a red dress, a black bag, and some blue and black garments. Scene in outdoor setting, possibly a garden or yard with greenery in background. Overall color palette dominated by earth tones.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.4 of the questions; final memory 7 lines / 264 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=2, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 2
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* invalid_citation | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence stored at step 6, deleted at step 8
  memory about E06: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Wildfire; What is the primary material burning? Trees
* invalid_citation | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence stored at step 7, deleted at step 8
  memory about E07: (none)
  what the photo actually shows (dataset facts): What type of disaster is depicted in the image? Fire
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: Large, intense wildfire burning in forested area. | People observing the wildfire from a bridge or elevated platform. | Police vehicles with flashing lights visible in the foreground. | Fire consuming trees and creating a dramatic, fiery display
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/38; 2:1/40; 3:2/76; 4:2/79; 5:2/91; 6:3/143; 7:3/133; 8:2/74; 9:9/341; 10:7/264
FINAL MEMORY:
  m2 [src E02] Wildfire in forested area with intense flames and embers.
  m8 [src E08] Person spraying water on burning forest.
  m9 [src E09] Large, intense wildfire burning in forested area.
  m10 [src E09] People observing the wildfire from a bridge or elevated platform.
  m11 [src E09] Police vehicles with flashing lights visible in the foreground.
  m12 [src E09] Fire consuming trees and creating a dramatic, fiery display
  m16 [src E10] Firefighter on top of fire truck

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.2 of the questions; final memory 7 lines / 234 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 2
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_missing | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 5
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* unnecessary_abstention | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: Fire emergency at night with fire truck and flames
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence stored at step 5, deleted at step 8
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/35; 2:1/35; 3:1/44; 4:2/81; 5:2/73; 6:2/73; 7:2/73; 8:2/70; 9:2/68; 10:7/234
FINAL MEMORY:
  m4 [src E04] Fire emergency at night with fire truck and flames
  m9 [src E09] Large fire at industrial facility
  m10 [src E10] Intense flames and black smoke
  m11 [src E10] Fire located near buildings
  m12 [src E10] Industrial or manufacturing site
  m13 [src E10] Overcast sky and dark scene
  m14 [src E10] No readable text in image
```
