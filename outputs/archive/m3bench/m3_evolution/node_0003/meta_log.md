NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 6 lines / 444 tokens; budget fallbacks 4).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E09, E13, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E09, E13, E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E09, E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13
MEMORY PER STEP (lines / tokens / fallback): 1:1/96; 2:2/189; 3:3/285; 4:3/285; 5:3/285; 6:4/391; 7:5/474; 8:5/474; 9:5/432/budget_evict_oldest; 10:5/432; 11:5/432; 12:5/432; 13:6/509; 14:6/509; 15:6/509; 16:6/509; 17:6/482/budget_evict_oldest; 18:6/448/budget_evict_oldest; 19:6/444/budget_evict_oldest
FINAL MEMORY:
  m5 [src E07] A woman is standing in a bedroom, holding a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
  m6 [src E09] A robot camera is positioned in a bedroom, capturing a scene with a wooden door and a curtain. The robot is likely observing the room's activities.
  m7 [src E13] Two women are standing in a bedroom, both holding phones. They are near a wooden door and a bed. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.
  m8 [src E17] A robot camera is positioned in a kitchen, capturing a scene with a coffee machine, a pan with a box on it, and a wall with a sign. The robot is likely observing the kitchen's activities.
  m9 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the countertop and a blue bottle on the sink. The scene is in a kitchen.
  m10 [src E19] Two people are sitting on a bed in a bedroom. They are both holding phones. There is a laptop on the bed with a checkered blanket. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room. There is a small table with a box and a cup on it in the foreground.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 477 tokens; budget fallbacks 5).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E15, E17, E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/104; 2:2/171; 3:2/171; 4:3/277; 5:4/383; 6:5/468; 7:5/451/budget_evict_oldest; 8:6/512; 9:6/512; 10:6/512; 11:5/407/budget_evict_oldest; 12:6/487; 13:6/487; 14:6/487; 15:6/429/budget_evict_oldest; 16:7/507; 17:7/491/budget_evict_oldest; 18:7/477/budget_evict_oldest; 19:7/477
FINAL MEMORY:
  m7 [src E08] A person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 14:00-16:00.
  m8 [src E11] Two people are in a kitchen. One person is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 20:00-22:00.
  m9 [src E12] Two women are standing at a table in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
  m10 [src E15] A green bag of light soy sauce is on a white surface, with a stain and a ring from a glass.
  m11 [src E12] Two women are standing in a kitchen. One woman is holding a phone, and the other is holding a notebook. There is a bottle on the table and a couch in the background. The timestamp is 22:00-24:00.
  m12 [src E17] Two women are in a kitchen. One woman is reaching into a refrigerator, which contains two containers of yogurt and a carton of milk. The timestamp is 32:00-34:00.
  m13 [src E18] A person is washing dishes in a kitchen sink. There is a roll of paper towels, a bottle of green liquid, and a sponge on the counter. The timestamp is 34:00-36:00.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 449 tokens; budget fallbacks 5).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E07, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:1/79; 3:1/79; 4:1/79; 5:1/79; 6:1/79; 7:2/162; 8:2/162; 9:3/245; 10:4/366; 11:5/482; 12:4/436/budget_evict_oldest; 13:4/469/budget_evict_oldest; 14:4/469; 15:4/464/budget_evict_oldest; 16:4/460/budget_evict_oldest; 17:4/449/budget_evict_oldest
FINAL MEMORY:
  m7 [src E13] E13: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. A person is cleaning the window, and there are various items on the coffee table, including a remote and a book. The room has a modern design with blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m8 [src E15] E15: Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m9 [src E16] Two women are cleaning the living room. One is holding a broom, and the other is cleaning the coffee table. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.
  m10 [src E17] E17: Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a couch. There are various items on the coffee table, including a remote and a book. The room has blue curtains and a marble wall. There is a door leading to the outside, and a red decoration with Chinese characters is visible on the wall.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 441 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Desk with water bottle | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/143; 2:2/290; 3:3/437; 4:3/441/budget_evict_oldest; 5:3/441/budget_evict_oldest; 6:3/441/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 06:00-08:00.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 08:00-10:00.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. There is a table with a bowl of snacks, a cup, and a water bottle. The room has wooden furniture and a whiteboard on the wall. The text on the whiteboard is not readable. The frame is timestamped at 10:00-11:05.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 3 lines / 450 tokens; budget fallbacks 1).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (3 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E04, E09
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E04, E09, E16
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Trash can | cited items: E04, E09, E16
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E09, E16
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/174; 3:2/174; 4:3/324; 5:3/324; 6:3/324; 7:3/324; 8:3/324; 9:4/474; 10:4/474; 11:4/474; 12:4/474; 13:4/474; 14:4/474; 15:4/474; 16:3/450/budget_evict_oldest; 17:3/450; 18:3/450; 19:3/450; 20:3/450; 21:3/450; 22:3/450
FINAL MEMORY:
  m3 [src E04] Two people are sitting at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
  m4 [src E09] Two people are standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
  m5 [src E16] A person is standing at a table with a laptop, printer, and papers. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left of the table. The room has a painting on the wall and a door in the background. A robot camera is keyframed in the middle of the 2-minute window. The room has a white floor, a green chair, a white refrigerator, and a black TV. There is a trash can on the floor to the left of the room. The room appears to be a kitchen or living area.
