NODE SCORE: 0.17 = mean over 5 evidence stream(s): m3r-bedroom_03 0.3, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.2
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (2/10 questions correct with a valid citation; abstained on 0.7; final memory 2 lines / 180 tokens; budget fallbacks 0).
OUTCOMES: abstained=6, correct=1, correct_abstention=1, partially_correct=2

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (4 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (1 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: Coffee machine | cited items: E17, E18
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E19
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:5/200; 2:2/97; 3:2/130; 4:2/142; 5:2/149; 6:2/109; 7:2/150; 8:2/103; 9:3/219; 10:3/162; 11:4/267; 12:4/212; 13:4/212; 14:1/37; 15:1/40; 16:1/44; 17:2/154; 18:2/170; 19:2/180
FINAL MEMORY:
  m20 [src E17, E18] A kitchen scene with a countertop and a stove. On the countertop, there is a coffee machine, a black container, a glass container, and a red-handled pan with a box inside it. The stove has a black burner with a pot on it. The wall behind the stove has a sign with Chinese text. The scene is well-lit, and the colors are predominantly white, black, and red.
  m22 [src E19] Two individuals are sitting on a bed in a bedroom. They are both using their smartphones and appear to be engaged in a conversation.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 2 lines / 128 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (3 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (3 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (2 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (2 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E17, E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (2 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/67; 2:2/108; 3:2/128; 4:2/121; 5:2/139; 6:2/168; 7:3/219; 8:3/243; 9:3/247; 10:2/165; 11:2/165; 12:2/171; 13:2/164; 14:2/162; 15:3/254; 16:2/189; 17:2/130; 18:2/116; 19:2/128
FINAL MEMORY:
  m17 [src E17, E18] The kitchen has a modern design with white countertops, a red island, and stainless steel appliances. A person wearing black gloves is washing dishes in the kitchen sink.
  m19 [src E19] Two people are standing in a room. One person is holding a remote control, and the other is holding a small object.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 2 lines / 176 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (2 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (2 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E07, E17
MEMORY PER STEP (lines / tokens / fallback): 1:9/292; 2:2/96; 3:2/108; 4:2/177; 5:2/157; 6:2/161; 7:2/179; 8:2/176; 9:2/181; 10:2/187; 11:2/224; 12:2/178; 13:2/171; 14:2/182; 15:2/170; 16:2/190; 17:2/176
FINAL MEMORY:
  m11 [src E03, E04, E05, E07] The living room is decorated with a large TV on a stand, a coffee table, and a sofa with a large stuffed animal on it. The walls are adorned with blue curtains and a marble-like wallpaper.
  m25 [src E17] The living room has a large TV on a stand, a coffee table with various items, and a door leading to another room.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 2 lines / 156 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, wrong_answer=2

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (2 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E05
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E01, E02, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/124; 2:2/231; 3:2/266; 4:6/459; 5:2/123; 6:2/156
FINAL MEMORY:
  m1 [src E01, E02, E06] The image shows a small office or workspace with two individuals. One person is sitting at a desk with a laptop, while the other is standing near a desk with a computer monitor.
  m9 [src E06] The room contains various office supplies, including a large water bottle on the floor, a desk with a computer setup, and a bookshelf filled with books and other items.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.2 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 349 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (4 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (4 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E06, E07, E11, E13, E18
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E18, E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (3 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E18, E20, E21, E22
MEMORY PER STEP (lines / tokens / fallback): 1:6/235; 2:6/228; 3:4/166; 4:4/185; 5:2/102; 6:2/103; 7:2/102; 8:5/224; 9:4/201; 10:2/122; 11:6/299; 12:6/329; 13:6/361; 14:3/258; 15:2/178; 16:2/181; 17:5/304; 18:2/198; 19:3/292; 20:4/335; 21:3/330; 22:3/349
FINAL MEMORY:
  m11 [src E06, E07, E11, E13, E18] Two individuals are sitting at a table with laptops and other items on the table. The table is covered with a green tablecloth on one side and an orange tablecloth on the other.
  m31 [src E18, E20, E21] A room with a table covered in a green and orange tablecloth. On the table, there are two laptops, a printer, a cup, and some papers. There is a broom and a dustpan leaning against the wall, a small table with a lamp, and a trash can nearby. The room has white walls and a door in the background. The colors in the image are predominantly green, orange, and white.
  m36 [src E22] A room with a table covered by a green and orange tablecloth. On the table, there is a printer, a laptop, and a small plant.
