NODE SCORE: 0.2 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 471 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 7
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* abstained_evidence_missing | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 3, deleted at step 9
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house and trees visible in the background. The scene is from Twitter, received on 2017-09-19 18:05 UTC.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_in_memory | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence in memory (stored at step 6)
  memory about E06: A fallen tree is blocking a street, with a house and trees visible in the background. The scene is from Twitter, received on 2017-09-19 18:16 UTC.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/99; 2:2/190; 3:3/268; 4:4/355; 5:5/427; 6:6/499; 7:6/473/budget_evict_oldest; 8:6/460/budget_evict_oldest; 9:6/471/budget_evict_oldest; 10:6/471/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A fallen tree is blocking a street, with a house and trees visible in the background. The scene is from Twitter, received on 2017-09-19 18:05 UTC.
  m6 [src E06] A fallen tree is blocking a street, with a house and trees visible in the background. The scene is from Twitter, received on 2017-09-19 18:16 UTC.
  m7 [src E07] A flooded area with multiple damaged buildings and debris. A yellow barrier is visible in the water. The scene is from Twitter, received on 2017-09-19 18:40 UTC.
  m8 [src E08] A street scene with fallen palm trees, debris, and damaged buildings. A streetlight and a blue object are visible. The scene is from Twitter, received on 2017-09-19 19:20 UTC.
  m9 [src E09] A large indoor space filled with numerous cots covered with blankets and pillows. The cots are arranged in rows, and there are people sitting or standing in the background. The scene is from Twitter, received on 2017-09-19 19:51 UTC.
  m10 [src E10] A group of people are standing on a street, surrounded by debris and damaged buildings. The scene appears to be chaotic, with smoke and dust in the air. The image is from Twitter, received on 2017-09-19 20:20 UTC.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 455 tokens; budget fallbacks 3).
OUTCOMES: invalid_citation=2, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence stored at step 3, deleted at step 9
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 03:38 UTC.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with several train carriages submerged in water. The scene is surrounded by vegetation and a cloudy sky. The timestamp is 2015-12-04 07:54 UTC.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/72; 2:2/147; 3:3/222; 4:4/291; 5:5/363; 6:6/432; 7:7/511; 8:6/438/budget_evict_oldest; 9:6/454/budget_evict_oldest; 10:6/455/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A man is swimming in a flooded area, holding onto a rope. The scene is surrounded by water and vegetation. The timestamp is 2015-12-03 17:45 UTC.
  m6 [src E06] A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 03:38 UTC.
  m7 [src E07] A group of people, including soldiers and civilians, are being transported in a boat through a flooded area. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 04:24 UTC.
  m8 [src E08] A flooded train station with several train carriages submerged in water. The scene is surrounded by vegetation and a cloudy sky. The timestamp is 2015-12-04 07:54 UTC.
  m9 [src E09] A group of people, including adults and children, are walking through a flooded area. They are carrying items such as a baby in a basin and a suitcase. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 08:05 UTC.
  m10 [src E10] A flooded street with several people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 3 lines / 394 tokens; budget fallbacks 6).
OUTCOMES: correct=2, invalid_citation=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* invalid_citation | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: Concrete and brick | evidence stored at step 4, deleted at step 8
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* invalid_citation | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence stored at step 7, deleted at step 10
  memory about E07: (none)
  what the photo actually shows (dataset facts): Are there any vehicles trapped under debris? Yes; How many vehicles are visible in the image? One; What is the condition of the building in the image? Collapsed
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: E08: A social media photo from Twitter, received on 2017-09-21 08:44 UTC. The image shows a scene of a building collapse with a crowd of rescue workers and civilians. The building appears to be in a state of collapse, with concrete and brick debris scattered around. The workers are wearing hard hats and safety gear. The image is taken during the day, as indicated by the daylight and shadows. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* correct | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 9)
* correct | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/131; 2:2/269; 3:3/400; 4:4/472; 5:4/429/budget_evict_oldest; 6:4/422/budget_evict_oldest; 7:4/422/budget_evict_oldest; 8:4/481/budget_evict_oldest; 9:3/393/budget_evict_oldest; 10:3/394/budget_evict_oldest
FINAL MEMORY:
  m8 [src E08] E08: A social media photo from Twitter, received on 2017-09-21 08:44 UTC. The image shows a scene of a building collapse with a crowd of rescue workers and civilians. The building appears to be in a state of collapse, with concrete and brick debris scattered around. The workers are wearing hard hats and safety gear. The image is taken during the day, as indicated by the daylight and shadows. There is no readable text in the image.
  m9 [src E09] E09: A social media photo from Twitter, received on 2017-09-21 10:33 UTC. The image shows a scene of a building collapse with a crowd of rescue workers and civilians. The building appears to be in a state of collapse, with concrete and brick debris scattered around. The workers are wearing hard hats and safety gear. The image is taken during the day, as indicated by the daylight and shadows. There is no readable text in the image.
  m10 [src E10] E10: A social media photo from Twitter, received on 2017-09-21 10:48 UTC. The image shows a scene of a building collapse with a crowd of rescue workers and civilians. The building appears to be in a state of collapse, with concrete and brick debris scattered around. The workers are wearing hard hats and safety gear. The image is taken during the day, as indicated by the daylight and shadows. There is no readable text in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.8 of the questions; final memory 6 lines / 464 tokens; budget fallbacks 4).
OUTCOMES: correct=2, invalid_citation=1, unsupported=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest or rural area with trees and vegetation | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in the forest at night, with flames and smoke visible. People are standing near a truck, observing the fire. The location appears to be a rural area with trees and vegetation.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* invalid_citation | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A firefighter is on top of a fire engine, extinguishing a large fire in a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. People are standing near the fire engine, observing the fire.
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/110; 2:2/221; 3:3/293; 4:4/381; 5:5/453; 6:5/427/budget_evict_oldest; 7:6/512; 8:6/477/budget_evict_oldest; 9:6/473/budget_evict_oldest; 10:6/464/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A truck with illuminated headlights is driving through a burnt area with a mountain in the background. The fire is intense, with flames and smoke visible. The location appears to be a forest or rural area with trees and vegetation.
  m6 [src E06] A large fire is burning in the distance, with flames visible against a dark sky. The location appears to be a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. The image captures the intensity of the fire and the danger it poses.
  m7 [src E07] A group of people are standing near a truck, observing a large fire burning in the distance. The fire is producing thick black smoke, and there are mountains in the background. The location appears to be a rural area with fields and vegetation. The image captures the scene of a fire emergency.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. The location appears to be a forest or rural area with trees and vegetation.
  m9 [src E09] A large fire is burning in the forest at night, with flames and smoke visible. People are standing near a truck, observing the fire. The location appears to be a rural area with trees and vegetation.
  m10 [src E10] A firefighter is on top of a fire engine, extinguishing a large fire in a forest or rural area with trees and vegetation. The fire is intense, with flames and smoke visible. People are standing near the fire engine, observing the fire.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.8 of the questions; final memory 5 lines / 485 tokens; budget fallbacks 0).
OUTCOMES: invalid_citation=3, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_in_memory | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: 2 | evidence in memory (stored at step 1)
  memory about E01: A group of firefighters and emergency medical technicians are responding to a building fire. The fire trucks are parked on the street, and there are ladders extended to the windows of the building. The scene is illuminated by the lights of the emergency vehicles and the night sky. There is an American flag visible in the background. The time is 03:14 UTC on February 25, 2017.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* invalid_citation | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 3)
  cited memory line(s) that do not exist: E03
  memory about E03: A large explosion has occurred, with a vehicle on fire and debris scattered around. Smoke is rising into the sky, and there are cars and trucks in the background. The time is 13:57 UTC on June 1, 2017.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* invalid_citation | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
  cited memory line(s) that do not exist: E04
  memory about E04: A large fire is burning on the roof of a building, with smoke and flames visible. Firefighters are standing in front of a fire truck, and there is a sign for a Bitcoin ATM on the truck. The time is 00:20 UTC on June 25, 2017.
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A large fire is burning on the roof of a building, with smoke and flames visible. There is a blue car parked in front of the building, and a sign for a Bitcoin ATM on the fire truck. The time is 00:43 UTC on July 21, 2017.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/114; 2:2/221; 3:3/302; 4:4/394; 5:4/394; 6:5/485; 7:5/485; 8:5/485; 9:5/485; 10:5/485
FINAL MEMORY:
  m1 [src E01] A group of firefighters and emergency medical technicians are responding to a building fire. The fire trucks are parked on the street, and there are ladders extended to the windows of the building. The scene is illuminated by the lights of the emergency vehicles and the night sky. There is an American flag visible in the background. The time is 03:14 UTC on February 25, 2017.
  m2 [src E02] A firefighter is standing on top of a fire truck, observing the fire. The fire is large and intense, with smoke and flames visible. The scene is illuminated by the fire and the night sky. There are cars parked in the foreground, and a tree is visible in the background. The time is 19:00 UTC on May 13, 2017.
  m3 [src E03] A large explosion has occurred, with a vehicle on fire and debris scattered around. Smoke is rising into the sky, and there are cars and trucks in the background. The time is 13:57 UTC on June 1, 2017.
  m4 [src E04] A large fire is burning on the roof of a building, with smoke and flames visible. Firefighters are standing in front of a fire truck, and there is a sign for a Bitcoin ATM on the truck. The time is 00:20 UTC on June 25, 2017.
  m5 [src E06] A large fire is burning on the roof of a building, with smoke and flames visible. There is a blue car parked in front of the building, and a sign for a Bitcoin ATM on the fire truck. The time is 00:43 UTC on July 21, 2017.
