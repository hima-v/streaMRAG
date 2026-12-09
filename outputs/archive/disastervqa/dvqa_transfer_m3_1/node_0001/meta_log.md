NODE SCORE: 0.22 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.1, dvqa-flood-len10-024 0.0, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.1 (0/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 440 tokens; budget fallbacks 2).
OUTCOMES: invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded area with buildings and cars submerged in water. The scene includes a flooded road with power lines fallen over, causing a traffic jam. The timestamp is 2017-09-19 17:03 UTC.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:05 UTC.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_in_memory | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence in memory (stored at step 6)
  memory about E06: A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:16 UTC.
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/78; 2:2/151; 3:3/232; 4:4/311; 5:5/379; 6:6/447; 7:6/447; 8:6/447; 9:6/452/budget_evict_oldest; 10:6/440/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Aerial view of a flooded area with buildings and cars submerged in water. The scene includes a flooded road with power lines fallen over, causing a traffic jam. The timestamp is 2017-09-19 17:03 UTC.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. The scene includes a body of water and a hillside with houses. The timestamp is 2017-09-19 18:03 UTC.
  m5 [src E05] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:05 UTC.
  m6 [src E06] A fallen tree is blocking a street, with a house and palm trees visible in the background. The timestamp is 2017-09-19 18:16 UTC.
  m7 [src E09] A large indoor space filled with cots covered in blankets and pillows. People are sitting on the cots, and there are signs with the American Red Cross logo. The timestamp is 2017-09-19 19:51 UTC.
  m8 [src E10] A large indoor space filled with cots covered in blankets and pillows. People are sitting on the cots, and there are signs with the American Red Cross logo.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.6 of the questions; final memory 6 lines / 452 tokens; budget fallbacks 3).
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
  memory about E06: A flooded street with multiple people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 03:38 UTC.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The scene is surrounded by vegetation and a cloudy sky. The timestamp is 2015-12-04 07:54 UTC.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* wrong_answer_evidence_in_memory | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: A (Car) | evidence in memory (stored at step 10)
  memory about E10: A flooded street with multiple people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/69; 2:2/137; 3:3/205; 4:4/274; 5:5/345; 6:6/414; 7:7/493; 8:7/498/budget_evict_oldest; 9:6/451/budget_evict_oldest; 10:6/452/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A man is swimming in a flooded area, holding a rope. The scene is surrounded by water and vegetation. The timestamp is 2015-12-03 17:45 UTC.
  m6 [src E06] A flooded street with multiple people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 03:38 UTC.
  m7 [src E07] A group of people, including soldiers and civilians, are being transported in a boat through a flooded area. The scene is surrounded by water and vegetation. The timestamp is 2015-12-04 04:24 UTC.
  m8 [src E08] A flooded train station with multiple train carriages submerged in water. The scene is surrounded by vegetation and a cloudy sky. The timestamp is 2015-12-04 07:54 UTC.
  m9 [src E09] A group of people, including adults and children, are carrying items through a flooded area. They are using buckets and basins to transport belongings. The scene is surrounded by vegetation and a cloudy sky. The timestamp is 2015-12-04 08:05 UTC.
  m10 [src E10] A flooded street with multiple people walking through the water. The scene is surrounded by buildings and shops. The timestamp is 2015-12-04 17:45 UTC.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 6 lines / 503 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 10
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* correct | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A large crowd of rescue workers and civilians are gathered around a damaged building. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. There are rescue workers and civilians present, including one wearing a yellow helmet. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for something in the debris of a damaged building. There are clothes on the ground, including a red dress hanging on a hanger. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/187; 3:3/294; 4:4/384; 5:5/473; 6:5/477/budget_evict_oldest; 7:5/441/budget_evict_oldest; 8:5/414/budget_evict_oldest; 9:6/512; 10:6/503/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, through a damaged building. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  m6 [src E06] A large crowd of people is gathered around a damaged building, with rescue workers and civilians visible. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  m7 [src E07] A silver car is partially buried under debris from a collapsed building. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. There is no readable text in the image.
  m8 [src E08] A yellow excavator is working on a damaged building, with debris scattered around. There are rescue workers and civilians present, including one wearing a yellow helmet. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  m9 [src E09] A large crowd of rescue workers and civilians are gathered around a damaged building. The building appears to have suffered significant structural damage, with parts of the roof and walls collapsed. There are rescue workers and civilians present, including one wearing a yellow helmet. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.
  m10 [src E10] A dog is searching for something in the debris of a damaged building. There are clothes on the ground, including a red dress hanging on a hanger. The scene is illuminated by natural light, suggesting it is daytime. There is no readable text in the image.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 489 tokens; budget fallbacks 3).
OUTCOMES: correct=2, unsupported=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 7
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A large fire is burning in a forested area at night, with flames visible on the hillside. A group of people is standing near a truck, observing the fire. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-19 07:36 UTC.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: NOT_ENOUGH_EVIDENCE
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/160; 3:3/240; 4:4/320; 5:5/402; 6:6/463; 7:6/459/budget_evict_oldest; 8:6/471/budget_evict_oldest; 9:6/489/budget_evict_oldest; 10:6/489
FINAL MEMORY:
  m4 [src E04] A firefighter is using a flashlight to illuminate a burning area in a forest. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-12 08:25 UTC.
  m5 [src E05] A truck with illuminated headlights is driving through a burnt area with a mountain in the background. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-17 16:04 UTC.
  m6 [src E06] A fire is burning in a forested area, with flames visible on the hillside. A large house is visible in the foreground, and the sky is hazy.
  m7 [src E07] A group of people is standing near a truck, observing a large plume of black smoke rising from a forested area. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-18 20:21 UTC.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a forested area. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-19 07:36 UTC.
  m9 [src E09] A large fire is burning in a forested area at night, with flames visible on the hillside. A group of people is standing near a truck, observing the fire. The sky is hazy, and the ground is covered in ash. The timestamp is 2017-10-19 07:36 UTC.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 6 lines / 475 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=1, correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A fire truck is on fire, surrounded by debris and smoke. There are several cars and a fence in the background. The sky is clear and the scene is chaotic. | A fire is burning in a high-rise building, with smoke rising from the windows. The sky is clear and the scene is chaotic. The fire truck is parked on a street with several cars around it. The sky is dark, indicating it is either early morning or late evening. There is a visible moon in the sky. The fire is intense, with flames and smoke billowing. The scene is chaotic and dangerous, with emergency services present.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:0/0; 2:1/109; 3:2/170; 4:2/170; 5:3/225; 6:4/386; 7:5/462; 8:5/420/budget_evict_oldest; 9:6/475; 10:6/475
FINAL MEMORY:
  m2 [src E03] A fire truck is on fire, surrounded by debris and smoke. There are several cars and a fence in the background. The sky is clear and the scene is chaotic.
  m3 [src E05] A fire is burning in a high-rise building, with smoke rising from the windows. The sky is clear and the scene is chaotic.
  m4 [src E02, E03, E05] A fire is burning in a high-rise building, with smoke rising from the windows. The sky is clear and the scene is chaotic. The fire truck is parked on a street with several cars around it. The sky is dark, indicating it is either early morning or late evening. There is a visible moon in the sky. The fire is intense, with flames and smoke billowing. The scene is chaotic and dangerous, with emergency services present.
  m5 [src E07] A fire is burning in a house, with black smoke and flames visible. The house is surrounded by a fence and there is a ladder in front of it. The sky is cloudy and the scene is chaotic. Firefighters are present.
  m6 [src E08] A military person is standing in the middle of a street, surrounded by smoke and debris. There are several cars and a damaged building in the background. The sky is dark and the scene is chaotic.
  m7 [src E09] A fire is burning in an industrial area, with black smoke and flames visible. The scene is chaotic and dangerous, with emergency services present.
