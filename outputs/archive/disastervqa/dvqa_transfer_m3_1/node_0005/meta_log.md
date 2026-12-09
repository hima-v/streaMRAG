NODE SCORE: 0.42 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.5, dvqa-flood-len10-024 0.4, dvqa-earthquake-len10-054 0.2, dvqa-wildfire-len10-064 0.6, dvqa-fire-len10-066 0.4
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.5 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 7 lines / 472 tokens; budget fallbacks 1).
OUTCOMES: correct=2, invalid_citation=1, partially_correct=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* invalid_citation | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What type of disaster is depicted in the image? Flood; What is the condition of the roads in the image? Completely flooded
* partially_correct | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: flooded area | evidence in memory (stored at step 3)
  memory about E03: A flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. A fallen power pole and wires are visible in the background. The scene is dark and rainy.
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
  evaluator: supported - The image shows a flooded residential area with vehicles on the road, indicating that the area is affected by flooding.
* correct | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: B (Partially blocked) | evidence in memory (stored at step 5)
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* correct | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 8)
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/140; 3:3/206; 4:4/277; 5:5/334; 6:5/334; 7:6/402; 8:7/479; 9:7/472/budget_evict_oldest; 10:7/472
FINAL MEMORY:
  m2 [src E02] A police SUV with flashing lights is parked on a flooded road. A fallen power pole and wires are visible in the background. The scene is dark and rainy.
  m3 [src E03] A flooded street with multiple vehicles driving through the water. The street is lined with houses and trees. A fallen power pole and wires are visible in the background. The scene is dark and rainy.
  m4 [src E04] A group of military personnel are clearing debris from a road near a flooded area. There are boats in the water and houses on a hill in the background. The scene is outdoors with trees and a body of water visible.
  m5 [src E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene is outdoors with trees and a body of water visible.
  m6 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes a body of water and palm trees in the background. There is no readable text in the image.
  m7 [src E08] A flooded area with multiple fallen palm trees and debris on the ground. A damaged house and a fallen tree are visible in the background. The scene includes a body of water and palm trees in the background. There is no readable text in the image.
  m8 [src E09] A large indoor shelter with numerous cots arranged in rows. The cots are covered with blankets and some have personal items on them. There are people sitting and standing in the background. The scene is well-lit with overhead lights.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 439 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through a flooded street. The water is brown and murky, and there are buildings and shops on both sides of the street. The street is surrounded by trees and vegetation. There is no readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* correct | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/73; 2:2/161; 3:2/161; 4:3/242; 5:4/309; 6:5/386; 7:6/471; 8:6/456/budget_evict_oldest; 9:6/439/budget_evict_oldest; 10:6/439
FINAL MEMORY:
  m3 [src E04] A flooded street with people walking through the water. The street is lined with buildings and shops, and there are trees and vegetation on both sides. The water level is high, and the street is surrounded by trees and vegetation. There is no readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and murky, and there is a boat in the background. There is no readable text in the image.
  m5 [src E06] A group of people are walking through a flooded street. The water is brown and murky, and there are buildings and shops on both sides of the street. The street is surrounded by trees and vegetation. There is no readable text in the image.
  m6 [src E07] A group of people, including soldiers, are being transported in a boat through a flooded area. The water is brown and murky, and there are buildings and shops on both sides of the street. The street is surrounded by trees and vegetation. There is no readable text in the image.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The station is surrounded by trees and vegetation. There is no readable text in the image.
  m8 [src E09] A group of people are walking through a flooded street, carrying items in buckets. There are buildings and shops on both sides of the street, and trees and vegetation surrounding it. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 7 lines / 457 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E04 (posted 2017-09-21 06:50 UTC): What is the primary material of the debris? Answer with one or two words.
  gold: Bricks | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 4)
  memory about E04: A woman is riding a tricycle with a trailer, passing by a partially destroyed building with debris scattered around. The sky is cloudy, suggesting it is daytime.
  what the photo actually shows (dataset facts): Is the debris blocking the road? No; What is the condition of the building in the image? Completely Collapsed; What is the primary material of the debris? Bricks
* correct | E07 (posted 2017-09-21 08:35 UTC): What is the condition of the building in the image? Select all that apply.
  gold: C (Collapsed) | given: C (Collapsed) | evidence in memory (stored at step 7)
* wrong_answer_evidence_in_memory | E08 (posted 2017-09-21 08:44 UTC): Is there heavy machinery present in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 8)
  memory about E08: A large crowd of people, including rescue workers and civilians, are gathered around a partially destroyed building. The scene is chaotic with debris scattered around. The sky is clear, suggesting it is daytime.
  what the photo actually shows (dataset facts): Is there heavy machinery present in the image? Yes; Are there any people visible in the image? Yes; What is the primary material of the damaged building? Concrete
* abstained_evidence_missing | E09 (posted 2017-09-21 10:33 UTC): Is the debris mostly concrete? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* invalid_citation | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: C (Concrete) | evidence in memory (stored at step 10)
  memory about E10: A dog is searching for survivors in a collapsed building. There are clothes and debris scattered around, including a red dress hanging on a hanger.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/83; 2:2/147; 3:3/229; 4:4/289; 5:5/359; 6:6/424; 7:7/482; 8:7/465/budget_evict_oldest; 9:7/465; 10:7/457/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A large crowd of people, including rescue workers and civilians, are gathered around a collapsed building. The scene is chaotic, with debris scattered everywhere. Some individuals are wearing helmets and vests, indicating they are rescue workers. The sky is clear, suggesting it is daytime.
  m4 [src E04] A woman is riding a tricycle with a trailer, passing by a partially destroyed building with debris scattered around. The sky is cloudy, suggesting it is daytime.
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a victim of the building collapse. The scene is chaotic with debris scattered around. The sky is clear, suggesting it is daytime.
  m6 [src E06] A large crowd of people, including rescue workers and civilians, are gathered around a collapsed building. The scene is chaotic with debris scattered around. The sky is clear, suggesting it is daytime.
  m7 [src E07] A car is partially buried under debris from a collapsed building. The sky is clear, suggesting it is daytime. The scene is chaotic with debris scattered around.
  m8 [src E08] A large crowd of people, including rescue workers and civilians, are gathered around a partially destroyed building. The scene is chaotic with debris scattered around. The sky is clear, suggesting it is daytime.
  m9 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and debris scattered around, including a red dress hanging on a hanger.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.6 (3/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 6 lines / 473 tokens; budget fallbacks 2).
OUTCOMES: correct=3, invalid_citation=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 8
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Trees | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* invalid_citation | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E09: (none)
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
* correct | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: Yes | evidence in memory (stored at step 10)
MEMORY PER STEP (lines / tokens / fallback): 1:1/84; 2:1/84; 3:2/159; 4:3/233; 5:4/307; 6:5/374; 7:6/473; 8:6/467/budget_evict_oldest; 9:6/467; 10:6/473/budget_evict_oldest
FINAL MEMORY:
  m3 [src E04] A firefighter is using a flashlight to illuminate a burning tree during a wildfire. The scene is filled with flames and smoke, and the ground is covered in ash and debris. The image captures the destruction caused by the fire.
  m4 [src E05] A truck with illuminated headlights is driving through a wildfire-affected area at night. The scene shows a mountain in the background with flames and smoke. The truck is likely a fire truck or a rescue vehicle responding to the emergency.
  m5 [src E06] A wildfire is burning on a hillside, with flames visible. A large, dark-colored house with a black roof is in the foreground, surrounded by trees. The sky is filled with smoke.
  m6 [src E07] A group of people is standing near a truck, observing a large plume of black smoke rising from a wildfire on a hillside. The sky is filled with smoke, and a mountain is visible in the background. The scene is filled with flames and smoke, and the ground is covered in ash and debris. The image captures the destruction caused by the fire.
  m7 [src E08] A firefighter is using a hose to extinguish a wildfire in a forest. The scene shows a house and a fence in the foreground, with flames and smoke visible. The sky is filled with smoke, and a mountain is visible in the background.
  m8 [src E10] A firefighter is on top of a fire truck, extinguishing a wildfire in a forest. Flames and smoke are visible, and a house and a fence are in the foreground. The sky is filled with smoke, and a mountain is visible in the background.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 447 tokens; budget fallbacks 1).
OUTCOMES: abstained_evidence_missing=2, correct=2, wrong_answer_evidence_in_memory=1

PER QUESTION (asked after the last photo):
* abstained_evidence_missing | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence stored at step 1, deleted at step 9
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A car is on fire, surrounded by debris and smoke. There are emergency vehicles and a car in the foreground. The sky is clear, and there is a tree visible in the background.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* correct | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: B (Commercial) | evidence in memory (stored at step 4)
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/93; 2:2/175; 3:3/240; 4:4/325; 5:5/412; 6:5/412; 7:5/412; 8:6/479; 9:6/447/budget_evict_oldest; 10:6/447
FINAL MEMORY:
  m2 [src E02] A firefighter is standing on top of a fire truck, looking at a building on fire. The fire truck is parked on the street, and there are emergency vehicles and a car in the foreground. The sky is clear, and there is a tree visible in the background.
  m3 [src E03] A car is on fire, surrounded by debris and smoke. There are emergency vehicles and a car in the foreground. The sky is clear, and there is a tree visible in the background.
  m4 [src E04] A fire is burning on the roof of a building, with flames visible. Firefighters are present, and a fire truck is parked nearby. The building has signs for 'EZ Pay' and 'MetroPOS'. There is a sign with the number 1 in the foreground.
  m5 [src E05] A fire is burning on the roof of a multi-story building, with flames visible. Firefighters are present, and a fire truck is parked nearby. The building has signs for 'EZ Pay' and 'MetroPOS'. There is a sign with the number 1 in the foreground.
  m6 [src E08] A military person is standing in the foreground, observing a scene with smoke and fire. There are cars and debris in the background, and a sign with the number 1 is visible in the foreground.
  m7 [src E09] A large fire is burning on the roof of a multi-story building, with flames visible. There are emergency vehicles and a sign with the number 1 in the foreground.
