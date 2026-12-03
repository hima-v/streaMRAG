NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 7 lines / 474 tokens; budget fallbacks 5).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (7 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E16
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/82; 2:2/170; 3:3/252; 4:3/252; 5:3/252; 6:4/307; 7:5/400; 8:5/400; 9:6/450; 10:7/505; 11:7/505; 12:7/505; 13:7/478/budget_evict_oldest; 14:7/478; 15:7/478; 16:7/448/budget_evict_oldest; 17:7/474/budget_evict_oldest; 18:7/486/budget_evict_oldest; 19:7/474/budget_evict_oldest
FINAL MEMORY:
  m6 [src E09] A person is sitting on a bed with a curtain in the foreground. The room has a wooden door and a wooden headboard.
  m7 [src E10] A person is standing in a doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a white wall.
  m8 [src E13] Two women are standing in a doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a white wall.
  m9 [src E16] A person wearing black gloves is standing in a doorway, facing a room with a wooden door and a light fixture. The room has a wooden floor and a white wall.
  m10 [src E17] A robot camera is positioned in the middle of a 2-minute window at 32:00-34:00 of the video. The camera is placed in a kitchen setting, with a coffee machine, a pan on a stove, and a box of milk on the counter. There is a sign on the wall with text in Chinese. The room has a wooden door and a light fixture.
  m11 [src E18] A person wearing black gloves is washing a yellow sponge in a sink. There is a steel wool on the counter and a blue bottle in the background. The room has a white wall and a stainless steel sink.
  m12 [src E19] Two women are sitting on a bed in a bedroom. They are using laptops and holding glasses of milk. There is a wooden wardrobe, a bed with a wooden headboard, and a door in the background. The room has a wooden floor and a white wall.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 452 tokens; budget fallbacks 2).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E07
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E07
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (5 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E07, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E07, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06, E07, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/110; 2:1/110; 3:2/224; 4:3/338; 5:4/452; 6:4/456/budget_evict_oldest; 7:5/509; 8:5/509; 9:5/509; 10:5/509; 11:5/509; 12:5/509; 13:5/509; 14:5/509; 15:5/509; 16:5/509; 17:5/509; 18:5/509; 19:5/452/budget_evict_oldest
FINAL MEMORY:
  m3 [src E04] A woman in a white jacket is standing in a kitchen, holding a white bag. There is a table with a plastic bag on it, and a couch in the background. The woman is wearing a white jacket and has long hair. There is a trash can on the floor and a backpack on the couch. The scene appears to be from a video, and the timestamp is between 06:00 and 08:00.
  m4 [src E05] A woman in a white jacket is standing in a kitchen, holding a white bag. There is a table with a plastic bag on it, and a couch in the background. The woman is wearing a white jacket and has long hair. There is a trash can on the floor and a backpack on the couch. The scene appears to be from a video, and the timestamp is between 08:00 and 10:00.
  m5 [src E06] A woman in a white jacket is standing in a kitchen, holding a white bag. There is a table with a plastic bag on it, and a couch in the background. The woman is wearing a white jacket and has long hair. There is a trash can on the floor and a backpack on the couch. The scene appears to be from a video, and the timestamp is between 10:00 and 12:00.
  m6 [src E07] A robot camera is positioned in the middle of the 2-minute window between 12:00 and 14:00.
  m7 [src E19] E19: A robot camera is positioned in the middle of the 2-minute window between 12:00 and 14:00.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 379 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (3 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
* wrong_answer | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: {}
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E15, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:1/97; 3:1/97; 4:1/97; 5:1/97; 6:1/97; 7:1/97; 8:1/97; 9:2/179; 10:2/179; 11:2/179; 12:2/179; 13:2/179; 14:2/179; 15:3/283; 16:3/283; 17:4/379
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a marble floor. There is a coffee table in the center of the room with a book and a remote control. The room has large windows with blue curtains and a door leading to an outdoor area. The women are engaged in a conversation.
  m2 [src E09] A robot camera is present in the middle of the room, capturing the scene. The room has a coffee table with a book and a remote control. There is a door leading to an outdoor area with a red lantern hanging on the window. The room has blue curtains and a marble floor.
  m3 [src E15] Two women are standing in a living room. One woman is holding a broom, and the other is cleaning a robot camera. The room has a large TV, a chandelier, and a marble floor. There is a coffee table with a robot camera on it. The room has large windows with blue curtains and a door leading to an outdoor area. The women are engaged in cleaning activities.
  m4 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a marble floor. There is a coffee table in the center of the room with a robot camera on it. The room has large windows with blue curtains and a door leading to an outdoor area. The women are engaged in cleaning activities.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 448 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/112; 2:2/224; 3:3/336; 4:4/448; 5:4/448/budget_evict_oldest; 6:4/448/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A robot camera keyframe was received between 04:00-06:00. The image shows a room with three people: one sitting at a desk with a laptop, another standing near a shelf, and a third standing near a desk with a computer. There is a water bottle on the floor, a whiteboard on the wall, and various office supplies and furniture. The text is not available for this item.
  m4 [src E04] A robot camera keyframe was received between 06:00-08:00. The image shows a room with three people: one sitting at a desk with a laptop, another standing near a shelf, and a third standing near a desk with a computer. There is a water bottle on the floor, a whiteboard on the wall, and various office supplies and furniture. The text is not available for this item.
  m5 [src E05] A robot camera keyframe was received between 08:00-10:00. The image shows a room with three people: one sitting at a desk with a laptop, another standing near a shelf, and a third standing near a desk with a computer. There is a water bottle on the floor, a whiteboard on the wall, and various office supplies and furniture. The text is not available for this item.
  m6 [src E06] A robot camera keyframe was received between 10:00-11:05. The image shows a room with three people: one sitting at a desk with a laptop, another standing near a shelf, and a third standing near a desk with a computer. There is a water bottle on the floor, a whiteboard on the wall, and various office supplies and furniture. The text is not available for this item.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 480 tokens; budget fallbacks 15).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E08, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E19, E20, E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/98; 2:2/200; 3:2/200; 4:3/298; 5:4/396; 6:5/494; 7:5/494/budget_evict_oldest; 8:5/494/budget_evict_oldest; 9:5/498/budget_evict_oldest; 10:5/502/budget_evict_oldest; 11:5/507/budget_evict_oldest; 12:5/512/budget_evict_oldest; 13:4/411/budget_evict_oldest; 14:5/510; 15:5/511/budget_evict_oldest; 16:5/480/budget_evict_oldest; 17:5/480/budget_evict_oldest; 18:5/449/budget_evict_oldest; 19:5/453/budget_evict_oldest; 20:5/453/budget_evict_oldest; 21:5/484/budget_evict_oldest; 22:5/480/budget_evict_oldest
FINAL MEMORY:
  m17 [src E18] E18: A person is wearing gloves and is interacting with a metal shelf. There are papers and a pen on the shelf. The scene is from 34:00-36:00 of the video.
  m18 [src E19] E19: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The scene is from 36:00-38:00 of the video.
  m19 [src E20] E20: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The scene is from 38:00-40:00 of the video.
  m20 [src E21] E21: Two men are sitting at a table with a laptop and a printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. The room has a painting on the wall and a trash can on the floor. The scene is from 40:00-42:00 of the video.
  m21 [src E22] E22: A robot camera is positioned in the middle of the room, capturing a view of the table with a green and orange tablecloth, a laptop, and a printer. The room has a painting on the wall and a trash can on the floor. The scene is from 42:00-43:19 of the video.
