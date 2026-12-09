NODE SCORE: 0.15 = mean over 5 evidence stream(s): m3r-bedroom_03 0.1, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 6 lines / 464 tokens; budget fallbacks 5).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (6 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/78; 2:2/153; 3:3/231; 4:3/231; 5:3/231; 6:4/307; 7:4/307; 8:5/382; 9:6/455; 10:6/455; 11:6/455; 12:6/455; 13:6/452/budget_evict_oldest; 14:6/452; 15:6/452; 16:6/450/budget_evict_oldest; 17:6/454/budget_evict_oldest; 18:6/456/budget_evict_oldest; 19:6/464/budget_evict_oldest
FINAL MEMORY:
  m6 [src E09] A robot camera is positioned in a bedroom, capturing a view of a person sitting on a bed. The room has a wooden wardrobe, a clock, and a table with books and a cup. The door is open in the background.
  m7 [src E13] Two individuals are standing in a bedroom. One person is holding a phone and the other is holding a bag. The room has a wooden wardrobe, a clock, and a table with books and a cup. The door is open in the background.
  m8 [src E16] A person wearing black gloves is holding a glass in a kitchen. The kitchen has a white countertop with a red stripe, a blue and white sign, and a wall socket. The person is wearing a gray sweater with a blue wristband.
  m9 [src E17] A robot camera is positioned in a kitchen, capturing a view of a person holding a glass on a stove. The kitchen has a white countertop with a red stripe, a blue and white sign, and a wall socket. The person is wearing a gray sweater with a blue wristband.
  m10 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. A steel wool is placed on the countertop next to a water bottle. The kitchen has a white countertop with a red stripe, a blue and white sign, and a wall socket.
  m11 [src E19] E19: Two individuals are sitting on a bed in a bedroom. One person is holding a phone and the other is holding a glass. The room has a wooden wardrobe, a clock, and a table with books and a cup. The door is open in the background.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 430 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E07, E08
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (5 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E13
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (5 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E07, E08, E13
MEMORY PER STEP (lines / tokens / fallback): 1:1/98; 2:2/175; 3:3/254; 4:3/254; 5:3/254; 6:3/254; 7:4/352; 8:5/450; 9:5/450; 10:5/450; 11:5/450; 12:5/450; 13:5/430/budget_evict_oldest; 14:5/430; 15:5/430; 16:5/430; 17:5/430; 18:5/430; 19:5/430
FINAL MEMORY:
  m2 [src E02] Two individuals are in a kitchen. One person is holding a plastic bag, and the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The text is not readable.
  m3 [src E03] Two individuals are preparing food in a kitchen. One person is holding a plastic bag, and the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The text is not readable.
  m4 [src E07] A robot camera keyframe from 12:00-14:00 of the video shows two individuals in a kitchen. One person is holding a plastic bag, and the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The text is not readable.
  m5 [src E08] A robot camera keyframe from 14:00-16:00 of the video shows two individuals in a kitchen. One person is holding a plastic bag, and the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The text is not readable.
  m6 [src E13] Two individuals are standing in a kitchen. One person is holding a plastic bag, and the other is standing next to a table with a bag on it. The room has a couch, a trash can, and some bags on the floor. The text is not readable.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 477 tokens; budget fallbacks 4).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E14, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (4 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/97; 2:2/190; 3:3/281; 4:3/281; 5:3/281; 6:3/281; 7:3/281; 8:3/281; 9:4/385; 10:5/489; 11:4/423/budget_evict_oldest; 12:4/423; 13:4/423; 14:4/439/budget_evict_oldest; 15:4/452/budget_evict_oldest; 16:4/452; 17:4/477/budget_evict_oldest
FINAL MEMORY:
  m6 [src E11] Two women are sitting on a couch in a living room. They are engaged in a conversation, and there is a small table with a book and a cup on it. The room has a large TV, a chandelier, and a marble floor. The door leads to an outdoor area with a red lantern hanging on the wall. There is a small table with a book and a cup on it. The room has a door leading to an outdoor area with a red lantern hanging on the wall.
  m7 [src E14] A robot camera is positioned in a kitchen area, capturing a view of the window and the outdoor area. The window has a curtain and a decorative item hanging on it. There is a table with various items, including a toaster, a plate with food, and a cup. The room has a white curtain and a blue curtain. The door leads to an outdoor area with a red lantern hanging on the wall.
  m8 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a robot camera. The room has a large TV, a chandelier, and a marble floor. There is a door leading to an outdoor area with a red lantern hanging on the wall. The room has a small table with a book and a cup on it. The room has a door leading to an outdoor area with a red lantern hanging on the wall.
  m9 [src E17] E17: Two women are sitting on a couch in a living room. They are engaged in a conversation, and there is a small table with a book and a cup on it. The room has a large TV, a chandelier, and a marble floor. The door leads to an outdoor area with a red lantern hanging on the wall. The room has a small table with a book and a cup on it. The room has a door leading to an outdoor area with a red lantern hanging on the wall.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 390 tokens; budget fallbacks 3).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: Whiteboard | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (3 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/130; 2:2/260; 3:3/390; 4:3/390/budget_evict_oldest; 5:3/390/budget_evict_oldest; 6:3/390/budget_evict_oldest
FINAL MEMORY:
  m4 [src E04] A robot camera keyframe was received from the middle of a 2-minute window between 06:00 and 08:00. The image shows an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, cabinets, and various office supplies. There is a water cooler on the floor and a whiteboard on the wall. The text is not readable in the image.
  m5 [src E05] A robot camera keyframe was received from the middle of a 2-minute window between 08:00 and 10:00. The image shows an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, cabinets, and various office supplies. There is a water cooler on the floor and a whiteboard on the wall. The text is not readable in the image.
  m6 [src E06] A robot camera keyframe was received from the middle of a 2-minute window between 10:00 and 11:05. The image shows an office environment with three people: one sitting at a desk with a laptop, another standing and walking, and a third standing and looking at a computer monitor. The room contains desks, chairs, cabinets, and various office supplies. There is a water cooler on the floor and a whiteboard on the wall. The text is not readable in the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 496 tokens; budget fallbacks 3).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E18
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E18, E19, E20, E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E19, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/70; 2:2/163; 3:2/163; 4:2/163; 5:2/163; 6:2/163; 7:2/163; 8:2/163; 9:3/233; 10:3/233; 11:3/233; 12:3/233; 13:3/233; 14:3/233; 15:3/233; 16:4/308; 17:4/308; 18:5/433; 19:6/507; 20:6/511/budget_evict_oldest; 21:6/492/budget_evict_oldest; 22:6/496/budget_evict_oldest
FINAL MEMORY:
  m4 [src E16] A person is wearing black gloves and is handling a piece of paper on a metal shelf. There are several books and a pen on the shelf. The room appears to be a study or office with a metal shelf and a wall socket visible in the background.
  m5 [src E18] E18: A person is standing near a table with a laptop and printer. The table is covered with a green and orange tablecloth. There are papers and a trash can nearby. The room appears to be a home office or study. A person is wearing black gloves and is handling a piece of paper on a metal shelf. There are several books and a pen on the shelf. The room appears to be a study or office with a metal shelf and a wall socket visible in the background.
  m6 [src E19] E19: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There are papers and a trash can nearby. The room appears to be a home office or study.
  m7 [src E20] E20: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There are papers and a trash can nearby. The room appears to be a home office or study.
  m8 [src E21] E21: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There are papers and a trash can nearby. The room appears to be a home office or study.
  m9 [src E22] E22: Two individuals are sitting at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There are papers and a trash can nearby. The room appears to be a home office or study.
