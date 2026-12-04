NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.2, m3r-kitchen_03 0.15, m3r-living_room_23 0.15, m3r-office_01 0.1, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 7 lines / 455 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (6 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (7 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: Chinese error message | cited items: E06
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E03, E13
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (7 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E08, E13
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:2/159; 3:3/238; 4:3/238; 5:3/238; 6:4/288; 7:4/288; 8:5/369; 9:6/431; 10:6/431; 11:6/431; 12:6/431; 13:6/434/budget_evict_oldest; 14:6/434; 15:6/434; 16:7/482; 17:7/482; 18:7/455/budget_evict_oldest; 19:7/455
FINAL MEMORY:
  m3 [src E03] Two women are sitting on a bed in a bedroom. One woman is holding a tablet and the other is using a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room.
  m4 [src E06] Two hands wearing black gloves are typing on a MacBook Pro laptop on a bed. The laptop screen shows a Chinese error message.
  m5 [src E08] Two women are standing in a bedroom. One woman is holding a remote control and a phone, while the other is holding a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room.
  m6 [src E09] A robot camera is positioned in a doorway, capturing a view of a wall with a curtain. The camera is likely part of a disaster response effort, given the context of the video stream.
  m7 [src E13] Two women are standing in a bedroom. One woman is holding a phone and a white handbag, while the other is holding a phone. There is a wooden wardrobe with a clock on it in the background. The room has a wooden floor and a door leading to another room.
  m8 [src E16] Two hands wearing black gloves are holding a glass on a white countertop. The background shows a wall with a curtain.
  m9 [src E18] Two hands wearing black gloves are washing a yellow sponge in a sink. A steel wool is placed on the countertop next to a water bottle.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 6 lines / 485 tokens; budget fallbacks 11).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E07, E08, E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (5 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (6 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (6 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15, E16, E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/87; 2:1/87; 3:2/174; 4:3/261; 5:4/348; 6:5/435; 7:6/476; 8:6/467/budget_evict_oldest; 9:6/467/budget_evict_oldest; 10:6/467/budget_evict_oldest; 11:6/468/budget_evict_oldest; 12:6/469/budget_evict_oldest; 13:5/438/budget_evict_oldest; 14:5/439/budget_evict_oldest; 15:6/487; 16:6/488/budget_evict_oldest; 17:6/488/budget_evict_oldest; 18:6/484/budget_evict_oldest; 19:6/485/budget_evict_oldest
FINAL MEMORY:
  m13 [src E14] Two individuals are in a kitchen, one holding a plastic bag with groceries. A backpack is placed on the couch in the background. The scene is set on a white countertop with a red base. The time is between 26:00 and 28:00 of the video.
  m14 [src E15] A plastic bag with a green label is placed on a white countertop. There are stains on the countertop.
  m15 [src E16] Two individuals are in a kitchen, one holding a plastic bag with groceries. A backpack is placed on the couch in the background. The scene is set on a white countertop with a red base. The time is between 30:00 and 32:00 of the video.
  m16 [src E17] Two individuals are in a kitchen, one holding a plastic bag with groceries. A backpack is placed on the couch in the background. The scene is set on a white countertop with a red base. The time is between 32:00 and 34:00 of the video.
  m17 [src E18] A person wearing black gloves is washing dishes in a stainless steel sink. A roll of paper towels, a knife, a green bottle, and a sponge are visible on the countertop. The time is between 34:00 and 36:00 of the video.
  m18 [src E19] Two individuals are standing in a room, one holding a plastic bag with groceries. A backpack is placed on the couch in the background. The scene is set on a white countertop with a red base. The time is between 36:00 and 36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 5 lines / 405 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (1 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: {}
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E01, E11, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E10, E11, E14, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/81; 2:1/81; 3:1/81; 4:1/81; 5:1/81; 6:1/81; 7:1/81; 8:1/81; 9:1/81; 10:2/153; 11:3/226; 12:3/226; 13:3/226; 14:4/321; 15:5/405; 16:5/405; 17:5/405
FINAL MEMORY:
  m1 [src E01] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, and blue curtains. There is a coffee table in the center of the room with a red backpack on it. The room appears to be clean and well-lit.
  m2 [src E10] A man is cleaning a window in the living room. There is a red backpack on the coffee table, and a TV on the stand. The room has blue curtains and a chandelier. There is a door leading to the outside.
  m3 [src E11] Two women are sitting on a couch in a living room. There is a red backpack on the coffee table, and a TV on the stand. The room has blue curtains and a chandelier. There is a door leading to the outside.
  m4 [src E14] A robot camera is positioned in a kitchen area, with a stainless steel countertop, a window with blue curtains, and a door leading outside. There is a toaster, a coffee maker, and a plate of food on the counter. A phone is placed on the countertop near the window. The room appears to be clean and well-lit.
  m5 [src E15] Two women are cleaning the living room. One is holding a broom, and the other is cleaning a vacuum. There is a red backpack on the coffee table, and a TV on the stand. The room has blue curtains and a chandelier. There is a door leading to the outside.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 1 lines / 100 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct_abstention=1, wrong_answer=3

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (1 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (1 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: Floor near the bottom right corner | cited items: E01
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor near the bottom right | cited items: E01
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E01
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (1 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
MEMORY PER STEP (lines / tokens / fallback): 1:1/100; 2:1/100; 3:1/100; 4:1/100; 5:1/100; 6:1/100
FINAL MEMORY:
  m1 [src E01] A robot camera keyframe captures a scene in an office. There are three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The office has wooden furniture, a whiteboard, and various office supplies. A water bottle is visible on the floor near the bottom right corner of the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 4 lines / 321 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09, E10
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E01, E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E01, E09, E10
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (4 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/179; 3:2/179; 4:2/179; 5:2/179; 6:2/179; 7:2/179; 8:2/179; 9:3/250; 10:4/321; 11:4/321; 12:4/321; 13:4/321; 14:4/321; 15:4/321; 16:4/321; 17:4/321; 18:4/321; 19:4/321; 20:4/321; 21:4/321; 22:4/321
FINAL MEMORY:
  m1 [src E01] Two men are sitting at a table with a laptop and printer. There is a green tablecloth on the table, and a broom and dustpan are leaning against the wall. A painting is hanging on the wall behind them. There is a trash can under the table. The room appears to be a home office or study.
  m2 [src E02] A robot camera is positioned in the middle of the room, capturing the scene. The room has a white tiled floor, a green chair, a white refrigerator, and a black TV on a stand. There is a trash can on the floor near the refrigerator. The room appears to be a kitchen or living area.
  m3 [src E09] Two men are standing at a table with a laptop and printer. There is a green tablecloth on the table, and a trash can is on the floor near the refrigerator. The room appears to be a home office or study.
  m4 [src E10] Two men are sitting at a table with a laptop and printer. There is a green tablecloth on the table, and a trash can is on the floor near the refrigerator. The room appears to be a home office or study.
