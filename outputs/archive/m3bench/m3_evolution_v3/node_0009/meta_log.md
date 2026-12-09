NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.3, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 2 lines / 204 tokens; budget fallbacks 1).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (9 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (2 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E15, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E16, E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:1/43; 3:2/92; 4:6/271; 5:6/304; 6:6/304; 7:2/268; 8:2/233; 9:3/349; 10:2/194; 11:9/457; 12:11/415/budget_evict_oldest; 13:3/119; 14:2/72; 15:2/113; 16:2/111; 17:3/221; 18:2/177; 19:2/204
FINAL MEMORY:
  m28 [src E16, E17] A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
  m30 [src E19] A bedroom scene with two individuals sitting on a bed using their smartphones. The room has a wooden floor, red curtains, and a bed with a white sheet. There is a laptop on the bed, a glass of milk, and some other items.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 2 lines / 220 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (2 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (1 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE | cited items: E13
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (2 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* wrong_answer | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: A knife | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E19
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/118; 2:2/181; 3:2/189; 4:2/176; 5:2/182; 6:2/196; 7:3/268; 8:2/187; 9:2/184; 10:2/177; 11:2/143; 12:1/49; 13:1/44; 14:1/54; 15:1/69; 16:2/141; 17:2/254; 18:2/171; 19:2/220
FINAL MEMORY:
  m16 [src E16, E17] A kitchen scene with two individuals: one near a refrigerator and one at a counter. The kitchen has a modern design with white countertops, a red island, and stainless steel appliances. There is a cutting board, a knife, and a jar on the counter. The refrigerator has a red decorative item hanging on it. The room also features a chair with a red cushion and a small table with a remote control. The walls are painted.
  m19 [src E19] A room with a modern design, white walls, and a white ceiling. The room contains a brown sofa, a white table, a green chair, and a white shelf with various items on it. There is a basketball hanging on the wall, and a red decorative item is hanging on the wall as well.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 3 lines / 282 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (3 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E10, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:9/287; 2:2/95; 3:2/108; 4:7/318; 5:5/256; 6:5/385; 7:5/352; 8:5/395; 9:2/269; 10:2/165; 11:2/232; 12:2/245; 13:2/231; 14:3/351; 15:3/290; 16:2/180; 17:3/282
FINAL MEMORY:
  m21 [src E09, E10] A living room with a person standing near a window, cleaning or adjusting something. The room features a large flat-screen TV on a white entertainment unit, a chandelier, and blue curtains. The walls are decorated with a marble-like pattern and red decorations. The person is wearing a light-colored shirt and camouflage pants. The room is well-lit with natural light coming through the window.
  m28 [src E16] A person is bending over a table, possibly adjusting or setting up a black object, while the other person is standing nearby, looking down at the same object.
  m29 [src E17] A living room with three people sitting on a couch. The room has a large TV on a stand, a coffee table with various items, and a door leading to another room. The walls are decorated with blue curtains and a red decorative item. There are several plush toys on the couch. The room has a modern and cozy atmosphere with a mix of blue and white colors.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 2 lines / 194 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (2 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E02, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/119; 2:1/38; 3:2/75; 4:2/98; 5:2/134; 6:2/194
FINAL MEMORY:
  m2 [src E02, E04, E05, E06] The room has wooden furniture, including bookshelves and desks, and a wooden cabinet with glass doors in the background, which contains various items. The room also contains a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items.
  m6 [src E06] The room contains a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 2 lines / 102 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (3 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E21, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Closed | cited items: E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E21, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:6/235; 2:6/230; 3:2/88; 4:2/93; 5:2/120; 6:2/159; 7:2/102; 8:2/102; 9:2/107; 10:4/174; 11:2/120; 12:2/121; 13:2/126; 14:2/122; 15:1/46; 16:2/128; 17:5/251; 18:2/160; 19:2/184; 20:3/227; 21:3/227; 22:2/102
FINAL MEMORY:
  m30 [src E21, E22] The room has white walls and a door in the background.
  m31 [src E22] The room has a white floor, a white wall with a painting, and a door in the background.
