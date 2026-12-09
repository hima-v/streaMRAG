NODE SCORE: 0.4 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.4, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.4
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 503 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded residential area | evidence in memory (stored at step 3)
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a residential street, with a house partially visible in the background. The scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/84; 2:2/154; 3:3/237; 4:4/307; 5:5/370; 6:5/370; 7:6/443; 8:7/500; 9:7/503/budget_evict_oldest; 10:7/503
FINAL MEMORY:
  m2 [src E02] A police SUV with flashing lights is parked on a flooded road. A fallen power pole and wires are visible in the background. The scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  m3 [src E03] A flooded residential area with multiple houses and vehicles submerged in water. A police SUV with flashing lights is parked on a flooded road. Fallen power poles and wires are visible in the background. The scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  m4 [src E04] A group of military personnel are clearing debris from a road in a flooded area. There are several boats in the background, and the scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  m5 [src E05] A fallen tree is blocking a residential street, with a house partially visible in the background. The scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  m6 [src E07] A flooded residential area with a damaged house, a fallen tree, and debris on the ground. A yellow barrier is visible in the water. The scene appears to be a response to a natural disaster, possibly a hurricane or flood.
  m7 [src E08] A flooded residential area with multiple damaged buildings and fallen palm trees. Debris is scattered on the ground. A yellow barrier is visible in the water.
  m8 [src E09] A large indoor shelter with numerous cots and bedding, likely a temporary housing facility for displaced individuals. The scene is chaotic, with people and belongings scattered around. The Red Cross logo is visible on some of the bedding, indicating a relief effort. The location is not specified in the text.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 7 lines / 462 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=2, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* abstained_evidence_missing | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with several people walking through the water. The water is brown and the scene is surrounded by trees and buildings. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/62; 2:2/129; 3:2/129; 4:3/190; 5:4/252; 6:4/252; 7:5/317; 8:6/380; 9:7/463; 10:7/462/budget_evict_oldest
FINAL MEMORY:
  m2 [src E02] A flooded street with several vehicles, including a minivan, partially submerged in water. The water is brown and the scene is surrounded by buildings and shops. There is no readable text in the image.
  m3 [src E04] A flooded street with several people walking through the water. The water is brown and the scene is surrounded by buildings and shops. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the scene is surrounded by trees. There is no readable text in the image.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and the scene is surrounded by trees. There is no readable text in the image.
  m6 [src E08] A flooded train station with several train carriages submerged in water. The water is brown and the scene is surrounded by trees and buildings. There is no readable text in the image.
  m7 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The water is brown and the scene is surrounded by trees and buildings. There is no readable text in the image.
  m8 [src E10] A flooded street with several people walking through the water. The water is brown and the scene is surrounded by trees and buildings. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 5 lines / 423 tokens; budget fallbacks 3).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a yellow tricycle with a trailer attached, passing by a building that has collapsed. The building is surrounded by debris and damaged structures. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_missing | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: E08
  memory about E08: (none)
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in the rubble of a building collapse. Several pieces of clothing are scattered around, including a red dress and some jeans. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/120; 2:2/240; 3:3/355; 4:4/440; 5:4/412/budget_evict_oldest; 6:5/493; 7:5/453/budget_evict_oldest; 8:5/453; 9:5/453; 10:5/423/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A woman is riding a yellow tricycle with a trailer attached, passing by a building that has collapsed. The building is surrounded by debris and damaged structures. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  m5 [src E05] A rescue operation is underway at the scene of a building collapse. Several emergency responders are visible, wearing helmets and vests. A man is being stretchered out of the debris. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  m6 [src E06] A large crowd of people is gathered at the scene of a building collapse. Emergency responders are visible, wearing helmets and vests. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  m7 [src E07] A car is partially buried under debris from a building collapse. The building is heavily damaged, with exposed structural elements and scattered debris. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.
  m8 [src E10] A dog is searching for survivors in the rubble of a building collapse. Several pieces of clothing are scattered around, including a red dress and some jeans. The location appears to be an urban area with power lines and a ladder in the foreground. No readable text is present in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 5 lines / 415 tokens; budget fallbacks 5).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  cited memory line(s) that do not exist: NOT_ENOUGH_EVIDENCE
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/99; 2:2/198; 3:3/297; 4:4/401; 5:5/503; 6:5/509/budget_evict_oldest; 7:5/481/budget_evict_oldest; 8:5/454/budget_evict_oldest; 9:5/415/budget_evict_oldest; 10:5/415/budget_evict_oldest
FINAL MEMORY:
  m6 [src E06] A social media photo from Twitter, received on 2017-10-18 07:23 UTC. The image shows a night scene with a house and a vineyard in the foreground, and a burning area with flames and smoke in the background. The location appears to be a rural area with trees and vegetation on fire. The text is not available.
  m7 [src E07] A group of people are standing near a truck, observing a burning area with black smoke in the background. The location appears to be a rural area with a field and mountains in the distance. The text is not available.
  m8 [src E08] A person is using a hose to extinguish a fire in a forest. The fire is burning trees and vegetation, and there is a house nearby. The location appears to be a rural area with trees and vegetation on fire.
  m9 [src E07] A group of people are standing near a truck, observing a burning area with black smoke in the background. The location appears to be a rural area with a field and mountains in the distance.
  m10 [src E10] A social media photo from Twitter, received on 2017-10-20 11:11 UTC. The image shows a night scene with a fire truck with its lights on, driving through a burning area with flames and smoke. The location appears to be a rural area with trees and vegetation on fire. The text is not available.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 498 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=2, invalid_citation=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* correct | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* wrong_answer_evidence_in_memory | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning on the roof of a two-story building. The building has a red roof and white walls. There is a blue car parked in front of the building. The time is 00:43 UTC on July 21, 2017. | A large fire is burning on the roof of a building. The building has a red roof and white walls. There is a blue car parked in front of the building. The time is 00:43 UTC on July 21, 2017.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/192; 3:3/267; 4:4/351; 5:4/351; 6:5/436; 7:5/436; 8:5/436; 9:5/412/budget_evict_oldest; 10:6/498
FINAL MEMORY:
  m2 [src E02] A firefighter is standing on top of a fire truck, looking at a large fire in a building. The fire truck has the text 'E-14' on it. The time is 19:00 UTC on May 13, 2017.
  m3 [src E03] A large explosion has occurred, with a vehicle on fire and debris scattered around. There is a black smoke plume rising into the sky. The time is 13:57 UTC on June 1, 2017.
  m4 [src E04] A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'EZ Pay' and 'MetroPOS'. The time is 00:20 UTC on June 25, 2017.
  m5 [src E06] A large fire is burning on the roof of a two-story building. The building has a red roof and white walls. There is a blue car parked in front of the building. The time is 00:43 UTC on July 21, 2017.
  m6 [src E06] A large fire is burning on the roof of a building. The building has a red roof and white walls. There is a blue car parked in front of the building. The time is 00:43 UTC on July 21, 2017.
  m7 [src E10] A large fire is burning in an industrial area, with black smoke rising into the sky. The fire is near a building with a white roof and a blue car parked in front of it. The time is 03:41 UTC on September 8, 2017.
