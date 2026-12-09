NODE SCORE: 0.18 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.2, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.6; final memory 6 lines / 455 tokens; budget fallbacks 11).
OUTCOMES: abstained=5, correct=1, correct_abstention=1, partially_correct=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (8 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (8 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: A white handbag | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: Typing on keyboard | cited items: E14
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: living room | cited items: E15
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/79; 2:2/155; 3:3/234; 4:4/303; 5:5/382; 6:6/449; 7:6/436/budget_evict_oldest; 8:7/502; 9:7/473/budget_evict_oldest; 10:7/450/budget_evict_oldest; 11:8/506; 12:8/493/budget_evict_oldest; 13:8/488/budget_evict_oldest; 14:8/489/budget_evict_oldest; 15:8/502/budget_evict_oldest; 16:8/490/budget_evict_oldest; 17:7/471/budget_evict_oldest; 18:7/501/budget_evict_oldest; 19:6/455/budget_evict_oldest
FINAL MEMORY:
  m14 [src E14] A person wearing black gloves is typing on a laptop keyboard. The laptop is on a bed with a checkered blanket. The timestamp is 26:00-28:00 of the video.
  m15 [src E15] A robot camera is in a living room, capturing a scene. The room has a TV, a dresser, a bed with a checkered blanket, and a fan. The timestamp is 28:00-30:00 of the video.
  m16 [src E16] A person wearing black gloves is holding a glass in a kitchen. The background shows a white countertop with a red stripe and a blue sign.
  m17 [src E17] E17: A robot camera is in a kitchen, capturing a scene. The room has a coffee machine, a frying pan with a carton of milk, and a wall with a sign. The timestamp is 32:00-34:00 of the video.
  m18 [src E18] A person wearing black gloves is washing a yellow sponge in a kitchen sink. A steel wool is placed on the countertop next to a water faucet. A blue bottle is visible on the countertop. The timestamp is 34:00-36:00 of the video.
  m19 [src E19] E19: Two people are sitting on a bed in a bedroom, both holding phones and drinking milk. A laptop is open on the bed, and a white handbag is on the floor. The timestamp is 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 497 tokens; budget fallbacks 4).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (7 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: meat | cited items: E06, E07, E09
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E09, E11, E12, E16
MEMORY PER STEP (lines / tokens / fallback): 1:1/88; 2:1/88; 3:2/160; 4:3/229; 5:4/298; 6:5/367; 7:6/417; 8:6/417; 9:7/486; 10:7/486; 11:7/476/budget_evict_oldest; 12:7/463/budget_evict_oldest; 13:7/463; 14:7/463; 15:7/463; 16:7/484/budget_evict_oldest; 17:7/497/budget_evict_oldest; 18:7/497; 19:7/497
FINAL MEMORY:
  m5 [src E06] A woman is standing in a kitchen, cutting meat on a cutting board. There is a sink and a mirror in the room. The timestamp is 10:00-12:00 of the video.
  m6 [src E07] A woman is standing in a kitchen, cutting meat on a cutting board. There is a sink and a mirror in the room.
  m7 [src E09] A woman is standing in a kitchen, cutting meat on a cutting board. There is a sink and a mirror in the room. The timestamp is 16:00-18:00 of the video.
  m8 [src E11] A woman in a beige hoodie is standing at a table, reaching for a pen. There is a phone on the table, and a red string hanging from the ceiling. The timestamp is 20:00-22:00 of the video.
  m9 [src E12] A woman in a beige hoodie is standing at a table, reaching for a pen. There is a phone on the table, and a red string hanging from the ceiling.
  m10 [src E16] A woman in a white hoodie with the text 'To Fisso' is standing in a kitchen, reaching for a pen on a table. There is a phone on the table, and a red string hanging from the ceiling. The timestamp is 30:00-32:00 of the video.
  m11 [src E16] A woman in a white hoodie is standing in a kitchen, reaching for a pen on a table. There is a phone on the table, and a red string hanging from the ceiling. The timestamp is 30:00-32:00 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 3 lines / 465 tokens; budget fallbacks 3).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (4 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/84; 2:2/127; 3:2/127; 4:2/127; 5:3/227; 6:3/227; 7:3/227; 8:3/227; 9:4/320; 10:5/462; 11:5/462; 12:5/462; 13:5/462; 14:5/462; 15:4/487/budget_evict_oldest; 16:3/448/budget_evict_oldest; 17:3/465/budget_evict_oldest
FINAL MEMORY:
  m6 [src E15] Two women are standing in a living room. One is holding a broom, and the other is cleaning a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The women are wearing white shirts and camouflage pants. There is a teddy bear on the couch. The room has a marble wall with a red and gold decoration and blue curtains. There is a small table with a red and gold decoration and a white vase on it. The women are looking at each other.
  m7 [src E16] Two women are standing in a living room. One is holding a black bag, and the other is standing next to a coffee table. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The women are wearing white shirts and camouflage pants. There is a teddy bear on the couch. The room has a marble wall with a red and gold decoration and blue curtains. There is a small table with a red and gold decoration and a white vase on it. The women are looking at each other.
  m8 [src E17] E17: Two women are sitting on a couch in a living room. They are looking at a TV. There are several stuffed animals on the couch. The room has a large TV, a chandelier, and a door leading to an outdoor area. There is a coffee table in the center of the room with a book and a remote control. The women are wearing white shirts and camouflage pants. There is a teddy bear on the couch. The room has a marble wall with a red and gold decoration and blue curtains. There is a small table with a red and gold decoration and a white vase on it. The women are looking at each other.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.6; final memory 4 lines / 492 tokens; budget fallbacks 2).
OUTCOMES: abstained=5, correct=1, correct_abstention=1, wrong_answer=3

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* wrong_answer | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: on the hanger | cited items: E01, E02, E03
* wrong_answer | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: on the floor | cited items: E02, E03, E04, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Round | cited items: E03, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/119; 2:2/242; 3:3/365; 4:4/488; 5:4/492/budget_evict_oldest; 6:4/492/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] E03: A robot camera keyframe from 04:00-06:00 of the video. The scene shows a small office with two people, one sitting at a desk with a laptop and the other standing near a bookshelf. There is a water bottle on the floor and a small table with a cup and a bowl. The room has wooden furniture and a whiteboard on the wall. The text 'on the hanger' is visible on the wall.
  m4 [src E04] E04: A robot camera keyframe from 06:00-08:00 of the video. The scene shows a small office with two people, one sitting at a desk with a laptop and the other standing near a bookshelf. There is a water bottle on the floor and a small table with a cup and a bowl. The room has wooden furniture and a whiteboard on the wall. The text 'on the hanger' is visible on the wall.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video. The scene shows a small office with two people, one sitting at a desk with a laptop and the other standing near a bookshelf. There is a water bottle on the floor and a small table with a cup and a bowl. The room has wooden furniture and a whiteboard on the wall. The text 'on the hanger' is visible on the wall.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video. The scene shows a small office with two people, one sitting at a desk with a laptop and the other standing near a bookshelf. There is a water bottle on the floor and a small table with a cup and a bowl. The room has wooden furniture and a whiteboard on the wall. The text 'on the hanger' is visible on the wall.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 5 lines / 370 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (5 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E09, E10
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E10
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Trash can | cited items: E01, E09, E10
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (5 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E09, E10
MEMORY PER STEP (lines / tokens / fallback): 1:1/86; 2:2/158; 3:2/158; 4:2/158; 5:2/158; 6:2/158; 7:2/158; 8:2/158; 9:3/234; 10:4/310; 11:4/310; 12:4/310; 13:4/310; 14:4/310; 15:4/310; 16:5/370; 17:5/370; 18:5/370; 19:5/370; 20:5/370; 21:5/370; 22:5/370
FINAL MEMORY:
  m1 [src E01] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a broom and dustpan on the floor to the left, and a trash can is visible in the background. The room appears to be a workspace or study area.
  m2 [src E02] A robot camera is positioned in the middle of the room, capturing a view of the kitchen area. A refrigerator is visible in the background, along with a green chair. A trash can is on the floor to the left of the camera.
  m3 [src E09] Two individuals are standing at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can on the floor to the left of the table. The room appears to be a workspace or study area.
  m4 [src E10] Two individuals are seated at a table with a laptop and printer. The table is covered with a green and orange tablecloth. There is a trash can on the floor to the left of the table. The room appears to be a workspace or study area.
  m5 [src E16] A person is wearing black gloves and is interacting with a metal shelf. There are papers, a notebook, and a pen on the shelf. The person is wearing a red shirt.
