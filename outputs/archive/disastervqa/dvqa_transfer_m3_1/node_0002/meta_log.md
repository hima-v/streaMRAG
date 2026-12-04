NODE SCORE: 0.26 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.3, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.0
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.3 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 446 tokens; budget fallbacks 1).
OUTCOMES: correct=1, invalid_citation=1, partially_correct=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence in memory (stored at step 3)
  memory about E03: Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house partially visible in the background. The street is wet and there are no readable texts in the image.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/155; 3:3/215; 4:4/281; 5:5/339; 6:5/339; 7:6/397; 8:7/448; 9:7/446/budget_evict_oldest; 10:7/446
FINAL MEMORY:
  m2 [src E02] A police SUV with flashing lights is parked on a flooded road with power lines down and a fallen utility pole. The scene is dark and rainy, with a fence and trees in the background. There is no readable text in the image.
  m3 [src E03] Aerial view of a flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. There is no readable text in the image.
  m4 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a flooded area. There are trees and a body of water in the background. No readable text in the image.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The street is wet and there are no readable texts in the image.
  m6 [src E07] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water. No readable text in the image.
  m7 [src E08] A flooded street with a damaged house, a fallen tree, and debris. A yellow barrier is visible in the water.
  m8 [src E09] A large indoor facility with numerous cots arranged in rows, each covered with a blanket and a pillow. The cots are placed on a concrete floor, and there are a few people visible in the background. The scene suggests a temporary shelter for displaced individuals.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.2; evidence still in memory for 0.4 of the questions; final memory 7 lines / 475 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=2, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* invalid_citation | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): What is the condition of the road in the image? Flooded; What is the primary obstacle on the road? Floodwater
* invalid_citation | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 6)
  cited memory line(s) that do not exist: E06
  memory about E06: A group of people are walking through a flooded street. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/132; 3:2/132; 4:2/132; 5:3/204; 6:4/267; 7:5/334; 8:6/399; 9:7/475; 10:7/475
FINAL MEMORY:
  m1 [src E01] A flooded area with multiple campers submerged in water. The scene is surrounded by trees and vegetation. The water level is high, and the campers are partially submerged. There is no readable text in the image.
  m2 [src E02] A flooded street with multiple vehicles submerged in water. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m3 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and the man is wearing a white shirt. The scene is surrounded by trees and vegetation. There is no readable text in the image.
  m4 [src E06] A group of people are walking through a flooded street. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.
  m5 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is up to the waist of the people in the boat. There is no readable text in the image.
  m6 [src E08] A flooded train station with multiple train carriages submerged in water. The water level is high, and the station is surrounded by trees and vegetation. There is no readable text in the image.
  m7 [src E09] A group of people are walking through a flooded street. They are carrying items and rescuing a child in a bucket. The water level is high, and the street is surrounded by buildings and shops. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.8 of the questions; final memory 5 lines / 494 tokens; budget fallbacks 5).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 4, deleted at step 9
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A social media photo from Twitter on September 21, 2017, at 08:44 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* unnecessary_abstention | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 9)
  memory about E09: A social media photo from Twitter on September 21, 2017, at 10:33 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* unnecessary_abstention | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 10)
  memory about E10: A social media photo from Twitter on September 21, 2017, at 10:48 UTC, showing a scene of a building collapse with a dog searching for survivors. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:2/195; 3:3/294; 4:4/397; 5:5/496; 6:5/499/budget_evict_oldest; 7:5/499/budget_evict_oldest; 8:5/499/budget_evict_oldest; 9:5/495/budget_evict_oldest; 10:5/494/budget_evict_oldest
FINAL MEMORY:
  m6 [src E06] A social media photo from Twitter on September 21, 2017, at 07:16 UTC, showing a scene of a building collapse with a large crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m7 [src E07] A social media photo from Twitter on September 21, 2017, at 08:35 UTC, showing a scene of a building collapse with a car on a cracked road. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m8 [src E08] A social media photo from Twitter on September 21, 2017, at 08:44 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m9 [src E09] A social media photo from Twitter on September 21, 2017, at 10:33 UTC, showing a scene of a building collapse with a crowd of rescue workers and civilians. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.
  m10 [src E10] A social media photo from Twitter on September 21, 2017, at 10:48 UTC, showing a scene of a building collapse with a dog searching for survivors. The image contains debris and damaged structures, and there is a readable text that says '24:00–26:00'.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 489 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=2

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: C (Two) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/82; 2:2/152; 3:3/204; 4:4/263; 5:5/334; 6:6/411; 7:7/498; 8:7/478/budget_evict_oldest; 9:7/478; 10:7/489/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] Two people are visible in the distance, walking through the fire. The image is tagged as a social media photo from Twitter.
  m4 [src E04] A firefighter is using a flashlight to illuminate the fire, which is burning in the background. The image is tagged as a social media photo from Twitter.
  m5 [src E05] A truck with illuminated headlights is driving through a wildfire at night. The fire is burning in the background, and the truck is on a dirt road. The image is tagged as a social media photo from Twitter.
  m6 [src E06] A wildfire is burning in the background, with flames and smoke visible. A large house with a black roof is in the foreground, and a vineyard is in the foreground as well. The image is tagged as a social media photo from Twitter.
  m7 [src E07] A group of people is standing near a truck on a dirt road, observing a large plume of black smoke rising from a wildfire in the background. The fire is burning in a field, and there is a vineyard in the foreground. The image is tagged as a social media photo from Twitter.
  m8 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The fire is burning in the background, and a house with a black roof is visible.
  m9 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest. Flames and smoke are visible in the background, and a house with a black roof is in the foreground. The image is tagged as a social media photo from Twitter.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.0 (0/5 questions correct with valid evidence; abstained on 0.6; evidence still in memory for 0.6 of the questions; final memory 4 lines / 283 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, invalid_citation=1, unnecessary_abstention=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: A fire scene with firefighters and emergency personnel at night. The building is on fire, and there are multiple fire trucks and ladders. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A fire scene with multiple fire trucks and ladders. The building is on fire, and there are emergency personnel present. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* abstained_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* invalid_citation | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence never stored (no memory line ever cited this photo)
  memory about E05: (none)
  what the photo actually shows (dataset facts): What is the condition of the buildings in the image? Intact with smoke
* unnecessary_abstention | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A fire scene with a building on fire, multiple fire trucks and ladders, and emergency personnel present. The text on the sign reads '12477' and '12478'.
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/77; 2:1/77; 3:2/150; 4:2/150; 5:2/150; 6:3/220; 7:3/220; 8:4/283; 9:4/283; 10:4/283
FINAL MEMORY:
  m1 [src E01] A fire scene with firefighters and emergency personnel at night. The building is on fire, and there are multiple fire trucks and ladders. The text on the sign reads '12477' and '12478'.
  m2 [src E03] A fire scene with multiple fire trucks and ladders. The building is on fire, and there are emergency personnel present. The text on the sign reads '12477' and '12478'.
  m3 [src E06] A fire scene with a building on fire, multiple fire trucks and ladders, and emergency personnel present. The text on the sign reads '12477' and '12478'.
  m4 [src E08] A military scene with smoke and fire, multiple vehicles, and emergency personnel. The text on the sign reads '12477' and '12478'.
