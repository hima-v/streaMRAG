NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.15, m3r-kitchen_03 0.15, m3r-living_room_23 0.15, m3r-office_01 0.1, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 1 lines / 39 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (1 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E18
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE | cited items: E18
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (1 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E18
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:1/41; 3:1/35; 4:6/240; 5:6/265; 6:6/300; 7:6/318; 8:6/358; 9:6/459; 10:6/483; 11:5/481/budget_evict_oldest; 12:5/431; 13:1/35; 14:1/37; 15:1/42; 16:1/40; 17:1/33; 18:1/39; 19:1/39
FINAL MEMORY:
  m23 [src E18] Person wearing black gloves washing a yellow sponge in a stainless steel sink.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 2 lines / 114 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (3 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (8 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (9 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (2 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E17, E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:6/209; 2:2/93; 3:2/105; 4:2/105; 5:8/339; 6:11/469; 7:12/509; 8:3/162; 9:8/369; 10:4/214; 11:10/380; 12:9/391; 13:9/416; 14:6/274; 15:7/377; 16:7/377; 17:2/125; 18:2/119; 19:2/114
FINAL MEMORY:
  m51 [src E17, E18] A kitchen scene with two individuals. One person is standing near a refrigerator, while the other is standing at a counter. A person wearing black gloves is washing dishes in the kitchen sink.
  m53 [src E19] A person is holding a remote control.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 3 lines / 289 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (2 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:9/289; 2:2/95; 3:2/108; 4:2/102; 5:2/108; 6:2/126; 7:6/282; 8:3/196; 9:3/215; 10:3/215; 11:4/324; 12:2/193; 13:2/108; 14:3/228; 15:2/197; 16:2/187; 17:3/289
FINAL MEMORY:
  m26 [src E15, E16] A living room with two individuals. One person is holding a broom and appears to be sweeping the floor, while the other is bending over, possibly picking up or arranging items on a coffee table. The room is decorated with a chandelier, a large television, and various decorative items. The walls are adorned with marble-like wallpaper, and there are blue curtains on the windows. The room is well-lit, and there are several pillows and a stuffed animal on the coffee table.
  m27 [src E16] A person is bending over a table, possibly adjusting or setting up a black object.
  m28 [src E17] A living room with three people sitting on a couch. The room has a large TV on a stand, a coffee table with various items, and a door leading to another room. The walls are decorated with blue curtains and a red decorative item. There are several plush toys on the couch. The room has a modern and cozy atmosphere with a mix of blue and white colors.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 2 lines / 160 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (1 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (1 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/121; 2:1/38; 3:1/43; 4:1/43; 5:1/41; 6:2/160
FINAL MEMORY:
  m5 [src E05] There is a wooden cabinet with glass doors in the background, which contains various items.
  m6 [src E06] There is a small office or workspace with two individuals. One person is sitting at a desk with a laptop, while the other is standing near a desk with a computer monitor. The room contains various office supplies, including a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items. The walls are adorned with notes and a pegboard, and there is a whiteboard on the right side of the room.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 9 lines / 436 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (8 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E14, E15, E16, E19
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (9 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E22
MEMORY PER STEP (lines / tokens / fallback): 1:6/235; 2:6/251; 3:2/88; 4:2/129; 5:2/73; 6:2/82; 7:2/121; 8:2/121; 9:2/126; 10:4/193; 11:2/120; 12:2/121; 13:2/126; 14:2/122; 15:2/107; 16:2/143; 17:7/341; 18:7/334; 19:6/291; 20:8/397; 21:5/287; 22:9/436
FINAL MEMORY:
  m20 [src E14, E15, E16, E19] The room has a white curtain on the left side, a painting on the wall, and a pair of hands wearing black gloves reaching for a piece of paper on a metal shelf.
  m29 [src E19] The room has a white curtain on the left side.
  m34 [src E20] There are two individuals sitting at a table with two laptops.
  m35 [src E20, E21] The table is covered with a green and orange tablecloth.
  m40 [src E21] There is a green and orange tablecloth on the table.
  m41 [src E22] There is a printer, a laptop, and a small plant on the table.
  m42 [src E22] The room has a white floor.
  m43 [src E22] There is a small trash can on the floor near the table.
  m44 [src E22] The room appears to be a home office or a study area.
