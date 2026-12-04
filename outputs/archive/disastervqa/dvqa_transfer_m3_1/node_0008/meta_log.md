NODE SCORE: 0.28 = mean over 5 evidence stream(s): dvqa-hurricane-len10-010 0.2, dvqa-flood-len10-024 0.2, dvqa-earthquake-len10-054 0.4, dvqa-wildfire-len10-064 0.4, dvqa-fire-len10-066 0.2
STREAM dvqa-hurricane-len10-010: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.4 of the questions; final memory 7 lines / 511 tokens; budget fallbacks 0).
OUTCOMES: correct=1, invalid_citation=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* correct | E01 (posted 2017-09-19 16:33 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Flood) | given: B (Flood) | evidence in memory (stored at step 1)
* invalid_citation | E03 (posted 2017-09-19 17:03 UTC): What type of area is affected? Answer with one or two words.
  gold: Residential | given: Flooded area | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles on the flooded road? Yes; Can emergency vehicles pass through this area? Yes; What type of area is affected? Residential
* wrong_answer_evidence_in_memory | E05 (posted 2017-09-19 18:05 UTC): What is the condition of the road? Select all that apply.
  gold: B (Partially blocked) | given: C (Fully blocked) | evidence in memory (stored at step 5)
  memory about E05: A fallen tree is blocking a street, with a house and trees in the background. The scene appears to be post-disaster recovery efforts.
  what the photo actually shows (dataset facts): Are there any visible emergency vehicles in the image? No; Is there any visible flooding on the road? No; What is the condition of the road? Partially blocked
* wrong_answer_evidence_missing | E06 (posted 2017-09-19 18:16 UTC): Is there a fallen tree blocking the road? Answer with Yes or No.
  gold: No | given: Yes | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a fallen tree blocking the road? No; Are there any power lines down in the image? Yes; What is the primary obstruction on the road? Broken power pole
* wrong_answer_evidence_missing | E08 (posted 2017-09-19 19:20 UTC): Are there any fallen trees visible in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: NOT_ENOUGH_EVIDENCE
  memory about E08: (none)
  what the photo actually shows (dataset facts): Are there any fallen trees visible in the image? Yes; Are there any collapsed buildings visible in the image? No
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:2/158; 3:2/158; 4:3/239; 5:4/294; 6:4/294; 7:5/362; 8:5/362; 9:6/436; 10:7/511
FINAL MEMORY:
  m1 [src E01] Aerial view of a flooded area with multiple buildings and vehicles submerged in water. The scene includes a parking lot with cars and a few trees visible. The water level is high, covering most of the ground and some buildings. There is no readable text in the image.
  m2 [src E02] A police SUV with its lights on is parked on a flooded road with a fallen power pole and wires in the background. The scene is dark and rainy, with a fence and trees visible in the distance. There is no readable text in the image.
  m3 [src E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are trees and a hill in the background, and a few buildings can be seen on the hillside. The scene appears to be post-disaster recovery efforts.
  m4 [src E05] A fallen tree is blocking a street, with a house and trees in the background. The scene appears to be post-disaster recovery efforts.
  m5 [src E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
  m6 [src E09] A large indoor facility with numerous cots covered with Red Cross blankets. People are sitting or lying on the cots, and there are bags and personal items on the floor. The scene appears to be a temporary shelter for disaster victims.
  m7 [src E10] A group of people are standing on a street near a damaged building. The building has a collapsed roof and debris on the ground. There are trees and power lines visible in the background. The scene appears to be post-disaster recovery efforts.

STREAM dvqa-flood-len10-024: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 452 tokens; budget fallbacks 2).
OUTCOMES: abstained_evidence_missing=1, correct=1, invalid_citation=1, unnecessary_abstention=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E03 (posted 2015-12-03 16:52 UTC): Are there any vehicles submerged in water? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  memory about E03: (none)
  what the photo actually shows (dataset facts): Is flooding visible in the image? Yes; Are there any vehicles submerged in water? Yes; What is the level of floodwater compared to the height of the submerged vehicle visible in the image? Up to the roof; What is the condition of the building in the background? Intact
* correct | E04 (posted 2015-12-03 17:20 UTC): What is the primary obstacle on the road? Answer with one or two words.
  gold: Floodwater | given: Flooded street | evidence in memory (stored at step 4)
* unnecessary_abstention | E06 (posted 2015-12-04 03:38 UTC): Are there any visible risks such as downed power lines or open manholes? Answer with Yes or No.
  gold: No | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 6)
  memory about E06: A group of people are walking through a flooded street. The water is brown and turbulent, indicating a recent flood. The street is lined with buildings and shops, and there are people walking on the sidewalks. No readable text in the image.
  what the photo actually shows (dataset facts): Are there any visible risks such as downed power lines or open manholes? No; Is the main road in the image navigable by emergency vehicles? Yes; How many vehicles appear to be stranded or damaged in the floodwaters? None
* invalid_citation | E08 (posted 2015-12-04 07:54 UTC): What infrastructure is affected by the flooding? Select all that apply.
  gold: A (Railway) | given: A (Railway) | evidence in memory (stored at step 8)
  cited memory line(s) that do not exist: E08
  memory about E08: A flooded train station with multiple train carriages submerged in water. The water is brown and turbulent, indicating a recent flood. The station is surrounded by trees and vegetation. There is no readable text in the image.
  what the photo actually shows (dataset facts): What infrastructure is affected by the flooding? Railway
* abstained_evidence_missing | E10 (posted 2015-12-04 17:45 UTC): What type of vehicle is partially submerged in the water? Select all that apply.
  gold: C (Auto-rickshaw) | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E10: (none)
  what the photo actually shows (dataset facts): Are there any vehicles partially submerged in water? Yes; What type of vehicle is partially submerged in the water? Auto-rickshaw; What is the condition of the road in the image? Flooded
MEMORY PER STEP (lines / tokens / fallback): 1:1/71; 2:2/154; 3:2/154; 4:3/231; 5:4/302; 6:5/379; 7:6/453; 8:6/452/budget_evict_oldest; 9:6/452/budget_evict_oldest; 10:6/452
FINAL MEMORY:
  m3 [src E04] A flooded street with multiple people walking through the water. The water is brown and turbulent, indicating a recent flood. The street is lined with buildings and shops, and there are people walking on the sidewalks. No readable text in the image.
  m4 [src E05] A man is swimming in a flooded area, holding onto a rope. The water is brown and turbulent, indicating a recent flood. The scene is surrounded by trees and vegetation. There is no readable text in the image.
  m5 [src E06] A group of people are walking through a flooded street. The water is brown and turbulent, indicating a recent flood. The street is lined with buildings and shops, and there are people walking on the sidewalks. No readable text in the image.
  m6 [src E07] A group of people, including soldiers, are rescuing civilians in a flooded area. The water is brown and turbulent, indicating a recent flood. The scene is surrounded by trees and vegetation. There is no readable text in the image.
  m7 [src E08] A flooded train station with multiple train carriages submerged in water. The water is brown and turbulent, indicating a recent flood. The station is surrounded by trees and vegetation. There is no readable text in the image.
  m8 [src E09] A group of people are walking through a flooded street, carrying items in buckets. A man is holding a child in a bucket. The water is brown and turbulent, indicating a recent flood. The street is lined with trees and vegetation. There is no readable text in the image.

STREAM dvqa-earthquake-len10-054: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.8 of the questions; final memory 6 lines / 460 tokens; budget fallbacks 4).
OUTCOMES: abstained_evidence_missing=1, correct=2, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1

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
  memory about E09: A large crowd of people, including rescue workers and civilians, are gathered around a collapsed building. Some are raising their hands, possibly signaling for help or giving instructions. The scene is illuminated by natural light, and there are trees and buildings in the background. The text on the image is not readable.
  what the photo actually shows (dataset facts): Is the debris mostly concrete? Yes; What is the primary activity of the people in the image? Rescuing; How many ladders are visible? Two
* wrong_answer_evidence_in_memory | E10 (posted 2017-09-21 10:48 UTC): What is the primary material visible in the debris? Select all that apply.
  gold: C (Concrete) | given: A (Wood) | evidence in memory (stored at step 10)
  cited memory line(s) that do not exist: E10
  memory about E10: A dog is searching for survivors in a collapsed building. There are clothes and debris on the ground. The scene is illuminated by natural light, and there are trees in the background. The text on the image is not readable.
  what the photo actually shows (dataset facts): What is the primary material visible in the debris? Concrete; How many dogs are visible? One
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/154; 3:3/240; 4:4/318; 5:5/395; 6:6/468; 7:6/464/budget_evict_oldest; 8:6/464/budget_evict_oldest; 9:6/465/budget_evict_oldest; 10:6/460/budget_evict_oldest
FINAL MEMORY:
  m5 [src E05] A group of rescue workers are carrying a stretcher with a person on it, likely a victim of the collapsed building. The scene is illuminated by natural light, and there are power lines in the foreground. The text on the image is not readable.
  m6 [src E06] A large crowd of people, including rescue workers and civilians, are gathered around a collapsed building. The scene is illuminated by natural light, and there are trees and buildings in the background. The text on the image is not readable.
  m7 [src E07] A silver car is partially buried under debris from a collapsed building. The scene is illuminated by natural light, and there are power lines in the foreground. The text on the image is not readable.
  m8 [src E08] A yellow excavator is working on a collapsed building, with debris and rubble around it. Rescue workers in hard hats and yellow helmets are present. The scene is illuminated by natural light, and there are power lines in the foreground. The text on the image is not readable.
  m9 [src E09] A large crowd of people, including rescue workers and civilians, are gathered around a collapsed building. Some are raising their hands, possibly signaling for help or giving instructions. The scene is illuminated by natural light, and there are trees and buildings in the background. The text on the image is not readable.
  m10 [src E10] A dog is searching for survivors in a collapsed building. There are clothes and debris on the ground. The scene is illuminated by natural light, and there are trees in the background. The text on the image is not readable.

STREAM dvqa-wildfire-len10-064: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.4 (2/5 questions correct with valid evidence; abstained on 0.0; evidence still in memory for 0.6 of the questions; final memory 5 lines / 463 tokens; budget fallbacks 4).
OUTCOMES: correct=2, unsupported=1, wrong_answer_evidence_missing=2

PER QUESTION (asked after the last photo):
* wrong_answer_evidence_missing | E01 (posted 2017-10-12 03:11 UTC): How many people are visible in the image? Select all that apply.
  gold: C (Two) | given: A (None) | evidence stored at step 1, deleted at step 6
  cited memory line(s) that do not exist: E01
  memory about E01: (none)
  what the photo actually shows (dataset facts): Is there any visible water source in the image? No; What type of disaster is depicted in the image? Wildfire; How many people are visible in the image? Two
* correct | E06 (posted 2017-10-18 07:23 UTC): What is the primary material burning? Answer with one or two words.
  gold: Trees | given: Forest | evidence in memory (stored at step 6)
* correct | E07 (posted 2017-10-18 20:21 UTC): What type of disaster is depicted in the image? Select all that apply.
  gold: B (Fire) | given: B (Fire) | evidence in memory (stored at step 7)
* unsupported | E09 (posted 2017-10-19 07:36 UTC): Are these people watching fireworks? Answer with Yes or No.
  gold: No | given: No | evidence in memory (stored at step 9)
  memory about E09: A social media photo from Twitter, received on 2017-10-19 at 07:36 UTC. The image shows a night scene with a large fire burning in a forest. The fire is creating a large plume of smoke. The scene is set during the day, with mountains visible in the background. The text is not available for this item.
  what the photo actually shows (dataset facts): Are these people watching fireworks? No; Are there emergency vehicles present in the image? Yes; What type of disaster is depicted in the image? Wildfire
  evaluator: unsupported - The image shows a wildfire, not fireworks.
* wrong_answer_evidence_missing | E10 (posted 2017-10-20 11:11 UTC): Are there any emergency responders present? Answer with Yes or No.
  gold: Yes | given: No | evidence never stored (no memory line ever cited this photo)
  cited memory line(s) that do not exist: m10
  memory about E10: (none)
  what the photo actually shows (dataset facts): Is there a fire visible in the image? Yes; Are there any emergency responders present? Yes
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:2/204; 3:3/306; 4:4/407; 5:5/508; 6:5/508/budget_evict_oldest; 7:5/490/budget_evict_oldest; 8:5/459/budget_evict_oldest; 9:5/463/budget_evict_oldest; 10:5/463
FINAL MEMORY:
  m5 [src E05] A social media photo from Twitter, received on 2017-10-17 at 16:04 UTC. The image shows a night scene with a truck with illuminated headlights and a fire in the background. The fire appears to be in a natural setting, possibly a forest or field. The text is not available for this item.
  m6 [src E06] A social media photo from Twitter, received on 2017-10-18 at 07:23 UTC. The image shows a night scene with a fire burning in a natural setting, possibly a forest or field. The fire appears to be in a natural setting, possibly a forest or field. The text is not available for this item.
  m7 [src E07] A group of people are gathered near a truck, observing a large plume of black smoke rising from a burning area in a natural setting, possibly a forest or field. The scene is set during the day, with mountains visible in the background. The text is not available for this item.
  m8 [src E08] A firefighter is using a hose to extinguish a fire in a forest. The fire is burning trees and creating a large plume of smoke. The scene is set during the day, with mountains visible in the background.
  m9 [src E09] A social media photo from Twitter, received on 2017-10-19 at 07:36 UTC. The image shows a night scene with a large fire burning in a forest. The fire is creating a large plume of smoke. The scene is set during the day, with mountains visible in the background. The text is not available for this item.

STREAM dvqa-fire-len10-066: 10 photos (E01-E10), memory budget 512 tokens. The memory agent never sees the questions; 5 questions were asked once, after the last photo.
SCORE: 0.2 (1/5 questions correct with valid evidence; abstained on 0.4; evidence still in memory for 0.6 of the questions; final memory 6 lines / 449 tokens; budget fallbacks 0).
OUTCOMES: abstained_evidence_missing=1, correct=1, unnecessary_abstention=1, wrong_answer_evidence_in_memory=1, wrong_answer_evidence_missing=1

PER QUESTION (asked after the last photo):
* unnecessary_abstention | E01 (posted 2017-02-25 03:14 UTC): How many emergency ladders are deployed? Answer with one or two words.
  gold: Four | given: NOT_ENOUGH_EVIDENCE | evidence in memory (stored at step 1)
  memory about E01: The firefighters are working to extinguish the fire and provide medical assistance. The scene is chaotic, with smoke and lights from the fire trucks. The building is a multi-story brick structure with balconies and windows. | A large fire is burning in a multi-story brick building. There are smoke and lights from the fire trucks. The building has balconies and windows. The scene is chaotic.
  what the photo actually shows (dataset facts): Is there visible smoke coming from the building? Yes; Are ladders deployed to access the building? Yes; How many emergency ladders are deployed? Four
* wrong_answer_evidence_in_memory | E03 (posted 2017-06-01 13:57 UTC): Are there damaged vehicles in the image? Answer with Yes or No.
  gold: Yes | given: No | evidence in memory (stored at step 3)
  memory about E03: A large fire is burning in a multi-story brick building. There are smoke and lights from the fire trucks. The building has balconies and windows. The scene is chaotic.
  what the photo actually shows (dataset facts): Is the road blocked in the image? Yes; Are there damaged vehicles in the image? Yes; Is debris scattered across the ground? Yes; Which object is blocking the road? Burning vehicles, Debris; What is the condition of the vehicles in the image? Burning, Damaged
* wrong_answer_evidence_missing | E04 (posted 2017-06-25 00:20 UTC): What type of building is affected by the fire? Select all that apply.
  gold: B (Commercial) | given: C (High-rise) | evidence never stored (no memory line ever cited this photo)
  memory about E04: (none)
  what the photo actually shows (dataset facts): Is there any water being sprayed on the fire? Yes; What is the object burning in the image? Rooftop; What type of building is affected by the fire? Commercial; How many fire trucks are visible? Two
* correct | E05 (posted 2017-06-25 21:15 UTC): What is the condition of the buildings in the image? Select all that apply.
  gold: B (Intact with smoke) | given: B (Intact with smoke) | evidence in memory (stored at step 5)
* abstained_evidence_missing | E06 (posted 2017-07-21 00:43 UTC): Are there residential buildings near the fire? Answer with Yes or No.
  gold: Yes | given: NOT_ENOUGH_EVIDENCE | evidence never stored (no memory line ever cited this photo)
  memory about E06: (none)
  what the photo actually shows (dataset facts): Is there a damaged vehicle visible in the image? Yes; Are there residential buildings near the fire? Yes; What is the primary source of danger in the image? Smoke, Fire; What type of building is on fire? Residential
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/142; 3:3/248; 4:3/248; 5:4/310; 6:4/310; 7:4/310; 8:5/391; 9:6/449; 10:6/449
FINAL MEMORY:
  m1 [src E01] The firefighters are working to extinguish the fire and provide medical assistance. The scene is chaotic, with smoke and lights from the fire trucks. The building is a multi-story brick structure with balconies and windows.
  m2 [src E02] A firefighter is standing on top of a fire truck, looking at a large fire in a multi-story brick building. The scene is chaotic with smoke and lights from the fire trucks. The building has balconies and windows.
  m3 [src E01, E02, E03] A large fire is burning in a multi-story brick building. There are smoke and lights from the fire trucks. The building has balconies and windows. The scene is chaotic.
  m4 [src E05] A large fire is burning in a multi-story brick building. There is smoke and lights from the fire trucks. The building has balconies and windows. The scene is chaotic.
  m5 [src E08] A large explosion has occurred in a building, causing significant damage. Smoke is billowing from the building, and there are cars and debris on the street. A soldier is standing in the foreground, and there are people in the background. The scene is chaotic and dangerous.
  m6 [src E09] A large fire is burning in an industrial area. The fire is intense and black smoke is rising. There are no visible people or objects in the image.
