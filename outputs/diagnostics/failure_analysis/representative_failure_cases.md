# Representative failure cases

One deterministic example per dataset, scoring category, and source-coverage state. Notes are from the actual answer snapshot. Source IDs do not establish semantic support.

## imgq-932 — abstained_evidence_missing / lost

- Run — `disastervqa/dvqa_transfer_m3_1/node_0004/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E01
- Sources at ask — None
- Cited items — None
- Note selection — `full_ask_snapshot_fallback`

- `m3` [E03] A vehicle is on fire, surrounded by debris and smoke. There are cars and a fire truck in the foreground. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
- `m4` [E04] A large fire is burning on top of a building, with fire trucks and firefighters present. The building has signs for 'metroPOS' and 'EZ Pay'. There is a sign for 'Check Cashing' and a 'We Buy' sign on the fire truck. The scene is at night with smoke and flames visible. There are cars and a fire truck in the foreground.
- `m5` [E06] A large fire is burning on the roof of a two-story building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
- `m6` [E08] A large explosion has occurred, with smoke and debris visible. There are soldiers and civilians present, with cars and a damaged building in the background. The scene is at a location with a fence and trees in the background. There is no readable text in the image.
- `m7` [E06] A large fire is burning on the roof of a building, with smoke and flames visible. A blue car is parked in front of the building, and there is a sign for 'Oakland Fire Live' in the image. The scene is at night.
- `m8` [E10] A large fire is burning in an industrial area, with black smoke and flames visible. There are buildings and a damaged structure in the foreground. The scene is at night.

Last saved notes for lost source `E01` at step 7

- `m1` [E01] A group of firefighters and paramedics are gathered outside a building. The building has multiple fire trucks and ladders set up, indicating a fire emergency. An American flag is visible, and there is a sign for '1247' on the right side of the image. The scene is at night.

## imgq-932 — abstained_evidence_missing / never_observed

- Run — `disastervqa/dvqa_transfer_m3_1/node_0001/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E01
- Sources at ask — None
- Cited items — None
- Note selection — `full_ask_snapshot_fallback`

- `m2` [E03] A fire truck is on fire, surrounded by debris and smoke. There are several cars and a fence in the background. The sky is clear and the scene is chaotic.
- `m3` [E05] A fire is burning in a high-rise building, with smoke rising from the windows. The sky is clear and the scene is chaotic.
- `m4` [E02, E03, E05] A fire is burning in a high-rise building, with smoke rising from the windows. The sky is clear and the scene is chaotic. The fire truck is parked on a street with several cars around it. The sky is dark, indicating it is either early morning or late evening. There is a visible moon in the sky. The fire is intense, with flames and smoke billowing. The scene is chaotic and dangerous, with emergency services present.
- `m5` [E07] A fire is burning in a house, with black smoke and flames visible. The house is surrounded by a fence and there is a ladder in front of it. The sky is cloudy and the scene is chaotic. Firefighters are present.
- `m6` [E08] A military person is standing in the middle of a street, surrounded by smoke and debris. There are several cars and a damaged building in the background. The sky is dark and the scene is chaotic.
- `m7` [E09] A fire is burning in an industrial area, with black smoke and flames visible. The scene is chaotic and dangerous, with emergency services present.

## imgq-2434 — invalid_citation / lost

- Run — `disastervqa/dvqa_transfer_m3_1/node_0001/runs/dvqa-hurricane-len10-010`, step 10
- Question — What type of disaster is depicted in the image? Select all that apply.
- Gold — B (Flood)
- Prediction — B
- Score — 0.0
- Annotated sources — E01
- Sources at ask — None
- Cited items — E03
- Note selection — `annotated_or_cited`

- `m3` [E03] Aerial view of a flooded area with buildings and cars submerged in water. The scene includes a flooded road with power lines fallen over, causing a traffic jam. The timestamp is 2017-09-19 17:03 UTC.

Last saved notes for lost source `E01` at step 8

- `m1` [E01] Aerial view of a flooded area with buildings and cars submerged in water. The scene includes a parking lot with cars and a few trees visible. The timestamp is 2017-09-19 16:33 UTC.

## imgq-2313 — invalid_citation / never_observed

- Run — `disastervqa/dvqa_transfer_m3_1/node_0000/runs/dvqa-hurricane-len10-010`, step 10
- Question — What type of area is affected? Answer with one or two words.
- Gold — Residential
- Prediction — Flooded area
- Score — 0.0
- Annotated sources — E03
- Sources at ask — None
- Cited items — E04, E07, E08
- Note selection — `annotated_or_cited`

- `m3` [E04] A group of military personnel in camouflage uniforms are clearing debris from a road near a body of water. There are trees and a hill in the background, and a few buildings can be seen on the hillside. The scene appears to be in a post-disaster situation, possibly after a hurricane or flood.
- `m5` [E07] A flooded area with a damaged house, a fallen tree, and debris in the water. The scene includes palm trees and a body of water in the background. There is no readable text in the image.
- `m6` [E08] A flooded area with damaged buildings, fallen trees, and debris on the ground. The scene includes palm trees and a body of water in the background. There is no readable text in the image.

## imgq-1914 — invalid_citation / retained

- Run — `disastervqa/dvqa_transfer_m3_1/node_0000/runs/dvqa-wildfire-len10-064`, step 10
- Question — What type of disaster is depicted in the image? Select all that apply.
- Gold — B (Fire)
- Prediction — B
- Score — 0.0
- Annotated sources — E07
- Sources at ask — E07
- Cited items — E06, E08, E09, E10
- Note selection — `annotated_or_cited`

- `m5` [E06] A fire is burning in a forested area, with flames consuming tree stumps and branches. The scene is dark and smoky, with bright orange and yellow flames. There is no readable text in the image.
- `m6` [E07] A group of people is standing near a truck, observing a large plume of black smoke rising from a burning forest. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
- `m7` [E08] A firefighter is using a hose to extinguish a fire in a forested area. The scene is outdoors, with a house and a fence visible in the background. There is no readable text in the image.
- `m8` [E09] A large fire is burning in a forested area at night. Several people are standing near a truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
- `m9` [E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area at night. Several people are standing near the truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.

## imgq-932 — partially_correct / retained

- Run — `disastervqa/qwen_run1/node_0002/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — Multiple
- Score — 0.5
- Annotated sources — E01
- Sources at ask — E01
- Cited items — E01
- Note selection — `annotated_or_cited`

- `m1` [E01] A large building fire is under control by firefighters using multiple ladders and aerial equipment.

## imgq-932 — unnecessary_abstention / retained

- Run — `disastervqa/dvqa_transfer_m3_1/node_0000/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E01
- Sources at ask — E01
- Cited items — E01
- Note selection — `annotated_or_cited`

- `m1` [E01] A group of firefighters and paramedics are gathered outside a building. There are multiple fire trucks and ladders set up around the building. An American flag is visible in the background. The scene appears to be a fire emergency.

## imgq-1949 — unsupported / retained

- Run — `disastervqa/dvqa_transfer_m3_1/node_0000/runs/dvqa-wildfire-len10-064`, step 10
- Question — Are these people watching fireworks? Answer with Yes or No.
- Gold — No
- Prediction — No
- Score — 0.0
- Annotated sources — E09
- Sources at ask — E09
- Cited items — E09, E10
- Note selection — `annotated_or_cited`

- `m8` [E09] A large fire is burning in a forested area at night. Several people are standing near a truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.
- `m9` [E10] A firefighter is on top of a fire truck, extinguishing a large fire in a forested area at night. Several people are standing near the truck, observing the flames. The scene is outdoors, with a field and mountains in the background. There is no readable text in the image.

## imgq-932 — wrong_answer_evidence_in_memory / retained

- Run — `disastervqa/dvqa_transfer_m3_1/node_0006/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — 2
- Score — 0.0
- Annotated sources — E01
- Sources at ask — E01
- Cited items — E01
- Note selection — `annotated_or_cited`

- `m1` [E01] A group of firefighters and emergency medical technicians are responding to a building fire. The fire trucks are parked on the street, and there are ladders extended to the windows of the building. The scene is illuminated by the lights of the emergency vehicles and the night sky. There is an American flag visible in the background. The time is 03:14 UTC on February 25, 2017.

## imgq-932 — wrong_answer_evidence_missing / lost

- Run — `disastervqa/dvqa_transfer_m3_1/node_0009/runs/dvqa-fire-len10-066`, step 10
- Question — How many emergency ladders are deployed? Answer with one or two words.
- Gold — Four
- Prediction — 1
- Score — 0.0
- Annotated sources — E01
- Sources at ask — None
- Cited items — E07
- Note selection — `annotated_or_cited`

- `m5` [E07] A fire scene with a brick building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.
- `m6` [E07] A fire scene with a damaged building on fire, black smoke, and flames. There is a ladder and a ladder truck extending towards the roof. The sky is visible in the background. There is no readable text in the image.

Last saved notes for lost source `E01` at step 8

- `m1` [E01] A fire scene with firefighters and emergency vehicles at night. The building is on fire, and there are ladders and a ladder truck extending towards the roof. There is an American flag and a sign with the number 1. The firefighters are wearing yellow reflective jackets and helmets. The text on the sign reads '12477' and '12477'.

## imgq-2370 — wrong_answer_evidence_missing / never_observed

- Run — `disastervqa/dvqa_transfer_m3_1/node_0000/runs/dvqa-hurricane-len10-010`, step 10
- Question — Is there a fallen tree blocking the road? Answer with Yes or No.
- Gold — No
- Prediction — Yes
- Score — 0.0
- Annotated sources — E06
- Sources at ask — None
- Cited items — E05, E08
- Note selection — `annotated_or_cited`

- `m4` [E05] A fallen tree is blocking a street, with a house partially visible in the background. The scene appears to be in a residential area after a storm.
- `m6` [E08] A flooded area with damaged buildings, fallen trees, and debris on the ground. The scene includes palm trees and a body of water in the background. There is no readable text in the image.

## office_01_G01 — abstained / lost

- Run — `m3bench/m3_evolution/node_0001/runs/m3r-office_01`, step 6
- Question — At 01:00, what color is the standing person's jacket?
- Gold — Yellow
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E01
- Sources at ask — None
- Cited items — E03, E04, E05, E06
- Note selection — `annotated_or_cited`

- `m3` [E03] A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 04:00-06:00.
- `m4` [E04] A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 06:00-08:00.
- `m5` [E05] A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 08:00-10:00.
- `m6` [E06] A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 10:00-11:05.

Last saved notes for lost source `E01` at step 4

- `m1` [E01] A robot camera keyframe from 00:00-02:00 of the video. The scene shows a small office space with two people, one sitting at a desk with a laptop and the other standing near a shelf. There are various objects on the desks, including a water bottle, a coffee cup, and some books. The room has wooden furniture and a whiteboard on the wall. The timestamp is 00:00-02:00.

## living_room_23_G04 — abstained / never_observed

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-living_room_23`, step 17
- Question — At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
- Gold — A ring
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E08
- Sources at ask — None
- Cited items — None
- Note selection — `full_ask_snapshot_fallback`

- `m1` [E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a small table with a book and a remote control in front of them. The room is well-lit and appears to be decorated in a modern style.
- `m2` [E10] A robot camera is present in the living room, capturing the scene. The room has a large TV, a chandelier, and blue curtains. There is a small table with a book and a remote control in front of the women. The room is well-lit and appears to be decorated in a modern style.
- `m3` [E13] Two women are sitting on a couch in a living room. The room has a large TV, blue curtains, and a small table with a laptop and a remote control. The room is well-lit and appears to be decorated in a modern style.

## office_01_G03 — abstained / retained

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-office_01`, step 6
- Question — Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
- Gold — It was on the round table.
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — E03, E05
- Sources at ask — E03
- Cited items — None
- Note selection — `annotated_or_cited`

- `m3` [E03] A man in a black jacket is standing next to a woman in a gray sweater at a desk. There is a water cooler on the floor and a large water bottle on the desk. The room has wooden cabinets and a whiteboard on the wall. There is a poster with a red heart on the wall.

## study_18_Q07 — abstained / unannotated

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-study_18`, step 4
- Question — Which tier from the top of the black storage shelf can the robot take the printing paper from?
- Gold — The second tier of the black storage shelf
- Prediction — NOT_ENOUGH_EVIDENCE
- Score — 0.0
- Annotated sources — Unannotated
- Sources at ask — None
- Cited items — E01, E02, E03, E04
- Note selection — `annotated_or_cited`

- `m1` [E01] Two people are sitting at a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 00:00-02:00 of the video.
- `m2` [E02] A robot camera is in the middle of the room, near a wall and a television. The floor is tiled, and there is a trash can in the corner. The time is 02:00-04:00 of the video.
- `m3` [E03] Two people are sitting at a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 04:00-06:00 of the video.
- `m4` [E04] Two people are sitting at a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 06:00-08:00 of the video.

## kitchen_03_G06 — invalid_citation / retained

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-kitchen_03`, step 19
- Question — Around 34-36 minutes into the video, what was being washed in the sink?
- Gold — A knife (and a wooden cutting board).
- Prediction — Dishes
- Score — 0.0
- Annotated sources — E18
- Sources at ask — E18
- Cited items — None
- Note selection — `annotated_or_cited`

- `m10` [E18] A woman in a white jacket is standing in a kitchen, washing dishes in a sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The scene is in a kitchen with a sink in the foreground.

## bedroom_03_G06 — partially_correct / lost

- Run — `m3bench/m3_evolution/node_0001/runs/m3r-bedroom_03`, step 19
- Question — At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
- Gold — A cream / off-white hoodie (with black trousers).
- Prediction — black jacket
- Score — 0.5
- Annotated sources — E01, E02, E03, E04, E05, E07
- Sources at ask — None
- Cited items — E13
- Note selection — `annotated_or_cited`

- `m8` [E13] Two women are standing in a doorway, partially obscured by a curtain. The person is wearing a black jacket and has a backpack on their back. The door has a wooden frame and a metal handle.

Last saved notes for lost source `E01` at step 12

- `m1` [E01] Two women are sitting on a bed in a bedroom. One woman is holding a phone and the other is holding a book. There is a wooden wardrobe and a door in the background. The room has a wooden floor and a table with a clock and some books on it.

Last saved notes for lost source `E02` at step 14

- `m2` [E02] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is holding a phone. There is a wooden wardrobe, a table with a clock and some books, and a bed in the background. The room has a wooden floor.

Last saved notes for lost source `E03` at step 15

- `m3` [E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a phone. There is a wooden wardrobe, a table with a clock and some books, and a bed in the background. The room has a wooden floor.

Last saved notes for lost source `E07` at step 17

- `m5` [E07] A woman is standing in a bedroom, holding a phone. There is a wooden wardrobe, a table with a clock and some books, and a bed in the background. The room has a wooden floor.

## bedroom_03_G04 — partially_correct / never_observed

- Run — `m3bench/m3_transfer_dvqa_1/node_0004/runs/m3r-bedroom_03`, step 19
- Question — Around 26-28 minutes into the video, what was displayed on the laptop screen?
- Gold — A '404 Not Found' error page.
- Prediction — Chinese error message
- Score — 0.5
- Annotated sources — E14
- Sources at ask — None
- Cited items — E06
- Note selection — `annotated_or_cited`

- `m4` [E06] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed. The laptop screen shows a Chinese error message.

## bedroom_03_G02 — partially_correct / retained

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-bedroom_03`, step 19
- Question — Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
- Gold — A pack of bottled water (with a red shopping bag nearby).
- Prediction — Red bag
- Score — 0.5
- Annotated sources — E12
- Sources at ask — E12
- Cited items — E12
- Note selection — `annotated_or_cited`

- `m6` [E12] Two people are standing in a hallway. One person is wearing a black and white striped sweater, and the other is wearing a white hoodie. There is a wooden door with a light switch, a red bag on the floor, and a red decoration hanging on the wall. The room has a wooden floor and a door with a light switch.

## office_01_Q11 — partially_correct / unannotated

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-office_01`, step 6
- Question — Where can the robot get water for Daniel?
- Gold — From the water container in front of the desk
- Prediction — Desk
- Score — 0.5
- Annotated sources — Unannotated
- Sources at ask — None
- Cited items — E02, E03, E04
- Note selection — `annotated_or_cited`

- `m2` [E02] A man in a black jacket is sitting at a desk, working on a laptop. A woman in a gray sweater is sitting at a desk with a computer. There is a water cooler on the floor and a large water bottle on the desk. The room has wooden cabinets and a whiteboard on the wall. There is a poster with a red heart on the wall.
- `m3` [E03] A man in a black jacket is standing next to a woman in a gray sweater at a desk. There is a water cooler on the floor and a large water bottle on the desk. The room has wooden cabinets and a whiteboard on the wall. There is a poster with a red heart on the wall.
- `m4` [E04] A man in a green jacket is standing next to a woman in a gray sweater at a desk. There is a water cooler on the floor and a large water bottle on the desk. The room has wooden cabinets and a whiteboard on the wall. There is a poster with a red heart on the wall.

## study_18_G04 — wrong_answer / lost

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-study_18`, step 22
- Question — At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
- Gold — Sitting
- Prediction — Standing
- Score — 0.0
- Annotated sources — E08, E09
- Sources at ask — None
- Cited items — E18
- Note selection — `annotated_or_cited`

- `m18` [E18] E18: A person is standing near a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 34:00-36:00 of the video.

Last saved notes for lost source `E08` at step 13

- `m8` [E08] E08: Two people are sitting at a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 14:00-16:00 of the video.

Last saved notes for lost source `E09` at step 14

- `m9` [E09] E09: Two people are standing at a table with a laptop, papers, and a printer. The room has a green and orange tablecloth, a broom, and a trash can. The time is 16:00-18:00 of the video.

## living_room_23_G04 — wrong_answer / never_observed

- Run — `m3bench/m3_transfer_dvqa_1/node_0005/runs/m3r-living_room_23`, step 17
- Question — At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
- Gold — A ring
- Prediction — {}
- Score — 0.0
- Annotated sources — E08
- Sources at ask — None
- Cited items — None
- Note selection — `full_ask_snapshot_fallback`

- `m1` [E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to an outdoor area with a red umbrella and a statue. The women are wearing casual clothing and appear to be engaged in a conversation.
- `m2` [E10] A robot camera is positioned in the middle of the living room, capturing a scene. The room has a large TV, a chandelier, and blue curtains. There is a door leading to an outdoor area with a red umbrella and a statue. A person is standing near the window, wearing casual clothing.
- `m3` [E11] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a door leading to an outdoor area with a red umbrella and a statue. A person is standing near the window, wearing casual clothing.
- `m4` [E15] Two women are standing in a living room, one holding a broom and the other cleaning a robot camera. The room has a large TV, a chandelier, and blue curtains. There is a door leading to an outdoor area with a red umbrella and a statue. The women are wearing casual clothing.
- `m5` [E16] Two women are standing in a living room, one holding a robot camera and the other cleaning it. The room has a large TV, a chandelier, and blue curtains. There is a door leading to an outdoor area with a red umbrella and a statue. The women are wearing casual clothing.

## office_01_G01 — wrong_answer / retained

- Run — `m3bench/m3_evolution/node_0000/runs/m3r-office_01`, step 6
- Question — At 01:00, what color is the standing person's jacket?
- Gold — Yellow
- Prediction — green
- Score — 0.0
- Annotated sources — E01
- Sources at ask — E01
- Cited items — E01
- Note selection — `annotated_or_cited`

- `m1` [E01] A man in a green jacket is standing in the middle of the room, while a woman in a gray sweater is sitting at a desk. There are two desks with computers, a water cooler, and various office supplies. The room appears to be an office space.

## office_01_Q09 — wrong_answer / unannotated

- Run — `m3bench/m3_evolution/node_0002/runs/m3r-office_01`, step 5
- Question — Where can the robot get Felix's bottle?
- Gold — On the desk behind the water container ; Beside the bookshelf on the table
- Prediction — Floor
- Score — 0.0
- Annotated sources — Unannotated
- Sources at ask — None
- Cited items — E01, E02, E03, E04, E05
- Note selection — `annotated_or_cited`

- `m1` [E01] A robot camera keyframe was received between 00:00 and 02:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
- `m2` [E02] A robot camera keyframe was received between 02:00 and 04:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
- `m3` [E03] A robot camera keyframe was received between 04:00 and 06:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
- `m4` [E04] A robot camera keyframe was received between 06:00 and 08:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
- `m5` [E05] A robot camera keyframe was received between 08:00 and 10:00 of the video. The image shows a small office space with two people working on laptops. There are wooden desks, bookshelves, and various office supplies. A water bottle is visible on the floor. The room appears to be well-lit and organized.
