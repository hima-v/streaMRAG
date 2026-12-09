NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 7 lines / 487 tokens; budget fallbacks 3).
OUTCOMES: abstained=6, correct_abstention=1, partially_correct=2, wrong_answer=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: A glass of milk | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06, E07, E12, E16, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/76; 2:2/154; 3:3/230; 4:3/230; 5:4/306; 6:5/362; 7:6/431; 8:6/431; 9:6/431; 10:6/431; 11:6/431; 12:7/500; 13:7/500; 14:7/500; 15:7/500; 16:7/486/budget_evict_oldest; 17:7/486; 18:7/482/budget_evict_oldest; 19:7/487/budget_evict_oldest
FINAL MEMORY:
  m4 [src E05] Two women are sitting on a bed in a bedroom. One woman is holding a book and the other is holding a tablet. There is a wooden wardrobe and a clock on the wall. The room has a wooden floor and a door in the background.
  m5 [src E06] Two hands wearing black gloves are typing on a laptop keyboard. The laptop is on a bed with a checkered blanket. The screen shows a message in Chinese.
  m6 [src E07] Two women are standing in a bedroom. One woman is holding a phone and a tablet, while the other is standing in front of a wooden wardrobe. The room has a wooden floor and a door in the background.
  m7 [src E12] Two women are standing in a bathroom. One woman is holding a phone and a tablet, while the other is standing in front of a wooden wardrobe. The room has a wooden floor and a door in the background.
  m8 [src E16] Two hands wearing black gloves are holding a glass and a bottle in a kitchen. The kitchen has a white countertop with a red stripe, and a blue and white sign on the wall.
  m9 [src E18] Two hands wearing black gloves are washing a yellow sponge in a kitchen sink. A steel wool and a blue bottle are on the countertop. The kitchen has a white countertop with a red stripe, and a blue and white sign on the wall.
  m10 [src E19] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is holding a glass of milk. There is a laptop on the bed and a glass of milk on the floor. The room has a wooden floor and a door in the background.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 446 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (5 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E07
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (5 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E07
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E04
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E07
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E10, E16
MEMORY PER STEP (lines / tokens / fallback): 1:1/84; 2:2/172; 3:2/172; 4:3/240; 5:3/240; 6:4/324; 7:5/382; 8:5/382; 9:5/382; 10:6/458; 11:6/458; 12:6/458; 13:6/458; 14:6/458; 15:6/458; 16:6/446/budget_evict_oldest; 17:6/446; 18:6/446; 19:6/446
FINAL MEMORY:
  m2 [src E02] A woman in a white jacket is standing in a kitchen, holding a plastic bag. There is a table with a bag of groceries on it, and a couch in the background. The woman is wearing a white jacket and has long hair. The scene is well-lit with natural light coming from a window.
  m3 [src E04] A woman in a white jacket is standing in a kitchen, cutting meat on a cutting board. There is a sink and a refrigerator in the background. The scene is well-lit with natural light coming from a window.
  m4 [src E06] A woman in a white jacket with blue text on it is standing in a kitchen. The text on her jacket says 'Hello There Tooba FisoSOheto'. There is a red wall and a refrigerator in the background. The scene is well-lit with natural light coming from a window.
  m5 [src E07] A robot camera is positioned in the middle of the 2-minute window, capturing a plain white wall. There is no readable text or other objects visible in the image.
  m6 [src E10] A woman in a white jacket is standing in a kitchen, holding a plastic bag. There is a table with a bag of groceries on it, and a couch in the background. The scene is well-lit with natural light coming from a window.
  m7 [src E16] A woman in a white jacket with blue text on it is standing in a kitchen, holding a plastic bag. There is a red wall and a refrigerator in the background. The scene is well-lit with natural light coming from a window.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 467 tokens; budget fallbacks 1).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (1 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E14, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/102; 2:1/102; 3:1/102; 4:1/102; 5:1/102; 6:1/102; 7:1/102; 8:1/102; 9:1/102; 10:2/204; 11:2/204; 12:2/204; 13:2/204; 14:3/289; 15:4/391; 16:5/474; 17:5/467/budget_evict_oldest
FINAL MEMORY:
  m2 [src E10] A robot camera is keyframing a scene in a living room. The room has a large TV, a chandelier, and a door leading to a patio. There is a coffee table in the center of the room with a book and a remote control. The room is decorated with blue curtains and a marble floor. A person is standing near the window, wearing casual clothing.
  m3 [src E14] A robot camera is keyframing a scene in a kitchen. The kitchen has a window with blue curtains, a door leading to a patio, and a table with a toaster, a coffee maker, and a plate of watermelon. A person is standing near the window, wearing casual clothing.
  m4 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is picking up a vacuum cleaner. The room has a large TV, a chandelier, and a door leading to a patio. There is a coffee table with a vacuum cleaner and a broom. The room is decorated with blue curtains and a marble floor. The women are wearing casual clothing.
  m5 [src E16] Two women are standing in a living room, folding a black cloth on a coffee table. The room has a large TV, a chandelier, and a door leading to a patio. There is a coffee table with a vacuum cleaner and a broom. The women are wearing casual clothing.
  m6 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and a door leading to a patio. There is a coffee table in the center of the room with a vacuum cleaner and a broom. The room is decorated with blue curtains and a marble floor. The women are wearing casual clothing.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.9; final memory 4 lines / 435 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct=1, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E06
* correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Round | cited items: E02, E03, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/120; 2:2/241; 3:3/336; 4:3/336; 5:3/336; 6:4/435
FINAL MEMORY:
  m1 [src E01] A robot camera keyframe from 00:00-02:00 of the video, showing a middle-aged man in a green jacket and a young woman in a gray sweater standing in an office. The office has wooden desks, a computer, a whiteboard, and various office supplies. There is a water bottle on the floor and a small table with a bowl and a cup. The scene is well-lit with natural light coming from the windows.
  m2 [src E02] A robot camera keyframe from 02:00-04:00 of the video, showing a man in a black jacket and a woman in a gray sweater working at their desks in an office. The office has wooden desks, a computer, a whiteboard, and various office supplies. There is a water bottle on the floor and a small table with a bowl and a cup. The scene is well-lit with natural light coming from the windows.
  m3 [src E03] A man in a black jacket and a woman in a gray sweater are standing in an office. The office has wooden desks, a computer, a whiteboard, and various office supplies. There is a water bottle on the floor and a small table with a bowl and a cup. The scene is well-lit with natural light coming from the windows.
  m4 [src E06] A man in a black jacket and a woman in a gray sweater are working at their desks in an office. The office has wooden desks, a computer, a whiteboard, and various office supplies. There is a water bottle on the floor and a small table with a bowl and a cup. The scene is well-lit with natural light coming from the windows.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 478 tokens; budget fallbacks 4).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (3 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E16, E17, E18, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E17, E18, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E10, E17, E18
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E10, E17, E18, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E17, E18, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E17, E18, E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/101; 2:2/176; 3:3/277; 4:3/277; 5:3/277; 6:3/277; 7:3/277; 8:3/277; 9:4/378; 10:5/479; 11:5/479; 12:5/479; 13:5/479; 14:5/479; 15:5/479; 16:5/440/budget_evict_oldest; 17:5/470/budget_evict_oldest; 18:5/474/budget_evict_oldest; 19:5/474; 20:5/474; 21:5/474; 22:5/478/budget_evict_oldest
FINAL MEMORY:
  m5 [src E10] Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a trash can, and a door in the background. The scene is well-lit with artificial light from the ceiling.
  m6 [src E16] A person is wearing black gloves and is interacting with a metal shelf. There are papers, a pen, and a notebook on the shelf. The background shows a wall and a light switch.
  m7 [src E17] E17: Two men are sitting at a table in a room. One man is wearing a white shirt and the other is wearing a black shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a trash can, and a door in the background. The scene is well-lit with artificial light from the ceiling.
  m8 [src E18] E18: Two men are standing at a table in a room. One man is wearing a black shirt and the other is wearing a white shirt. There is a laptop, a printer, and some papers on the table. The room has a green and orange tablecloth, a trash can, and a door in the background. The scene is well-lit with artificial light from the ceiling.
  m9 [src E22] E22: A robot camera is positioned in the middle of the room, capturing a view of the table with a green and orange tablecloth. The table has a laptop, a printer, and some papers on it. There is a trash can and a small table with a broom and a dustpan nearby. The room has a white curtain on the left and a door in the background.
