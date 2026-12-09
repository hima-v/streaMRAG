NODE SCORE: 0.16 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.1, m3r-living_room_23 0.15, m3r-office_01 0.15, m3r-study_18 0.15
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (2/10 questions correct with a valid citation; abstained on 0.8; final memory 2 lines / 120 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct=1, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (2 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (2 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: Living room | cited items: E15, E16, E17
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (2 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E15, E16, E17, E19
MEMORY PER STEP (lines / tokens / fallback): 1:5/200; 2:2/88; 3:2/120; 4:2/121; 5:2/126; 6:2/126; 7:2/126; 8:2/109; 9:3/225; 10:2/175; 11:2/173; 12:2/99; 13:2/126; 14:2/85; 15:2/122; 16:2/92; 17:2/112; 18:2/122; 19:2/120
FINAL MEMORY:
  m17 [src E15, E16, E17] Living room with a television on the right side displaying a blue screen. Coffee machine on countertop.
  m21 [src E19] Bedroom with two individuals sitting on a bed using smartphones.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 3 lines / 263 tokens; budget fallbacks 1).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (2 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE | cited items: E08
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (14 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (3 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (3 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (3 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E14, E16, E17, E19
* wrong_answer | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (3 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: Knife | cited items: E16, E17
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (3 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (3 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E16, E17, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/66; 2:1/41; 3:2/79; 4:2/101; 5:2/132; 6:2/151; 7:3/203; 8:2/145; 9:2/164; 10:2/163; 11:2/166; 12:9/418; 13:14/491/budget_evict_oldest; 14:12/430; 15:3/132; 16:3/195; 17:3/275; 18:3/284; 19:3/263
FINAL MEMORY:
  m18 [src E12, E14] m18 [src E12 @22:00-24:00 of the video] The text 'VIP' is visible on the light-colored walls, window with curtains.
  m32 [src E16, E17] A kitchen scene with two individuals. One person is standing near a refrigerator, while the other is standing at a counter. The kitchen has a modern design with white countertops, a red island, and stainless steel appliances. There is a cutting board, a knife, and a jar on the counter. The refrigerator has a red decorative item hanging on it. The room also features a chair with a red cushion and a small table with a remote control. The walls are painted.
  m35 [src E19] A person is holding a remote control and a small object.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 3 lines / 171 tokens; budget fallbacks 0).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (2 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (2 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: {}
* partially_correct | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: PARTIALLY_OPEN | cited items: E12, E15, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (3 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E15
MEMORY PER STEP (lines / tokens / fallback): 1:1/34; 2:2/73; 3:2/108; 4:2/116; 5:2/105; 6:2/135; 7:2/131; 8:2/117; 9:2/95; 10:2/132; 11:2/148; 12:1/53; 13:6/234; 14:13/504; 15:2/115; 16:5/265; 17:3/171
FINAL MEMORY:
  m12 [src E12, E15] The living room has a large flat-screen TV on the left wall, a chandelier, and a door leading to an outdoor area. There are two individuals in the living room.
  m25 [src E15, E17] Three individuals are present in the living room.
  m29 [src E17] Three individuals are sitting on a couch in the living room.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 2 lines / 156 tokens; budget fallbacks 0).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (1 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (1 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (2 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Floor near desk with laptop | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (2 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/63; 2:1/38; 3:1/43; 4:1/62; 5:2/144; 6:2/156
FINAL MEMORY:
  m4 [src E04, E05, E06] There are three people in the room: one sitting at a desk with a laptop and a monitor, another standing near a cabinet, and the third standing near a desk with a computer monitor. There is a large water bottle on the floor near the desk with the laptop.
  m6 [src E06] There is a large water bottle on the floor near the desk with the laptop.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 2 lines / 147 tokens; budget fallbacks 1).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (6 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (12 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (10 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (8 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: 15:00 | cited items: E17, E18, E19, E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Closed | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19, E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (2 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E17, E18, E19, E22
MEMORY PER STEP (lines / tokens / fallback): 1:6/214; 2:6/228; 3:6/223; 4:12/423; 5:11/483; 6:10/502; 7:8/349; 8:12/443/budget_evict_oldest; 9:10/380; 10:8/338; 11:11/439; 12:7/325; 13:7/287; 14:7/293; 15:7/292; 16:2/97; 17:2/105; 18:2/113; 19:2/132; 20:8/357; 21:8/357; 22:2/147
FINAL MEMORY:
  m33 [src E17, E18, E19, E22] The table is covered with a green tablecloth on one side and an orange tablecloth on the other, with a small plant on the table.
  m42 [src E22] There is a small plant on the table.
