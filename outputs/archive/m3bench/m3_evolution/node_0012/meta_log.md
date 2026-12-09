NODE SCORE: 0.19 = mean over 5 evidence stream(s): m3r-bedroom_03 0.25, m3r-kitchen_03 0.15, m3r-living_room_23 0.1, m3r-office_01 0.15, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.25 (1/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 495 tokens; budget fallbacks 8).
OUTCOMES: abstained=6, correct_abstention=1, partially_correct=3

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (5 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (5 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE | cited items: E08, E09, E12, E14, E15
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE | cited items: E09, E12, E14, E15, E18, E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: Red bag | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE | cited items: E12
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: NOT_ENOUGH_EVIDENCE | cited items: E14, E15
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: black top | cited items: E19
* partially_correct | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: bedroom | cited items: E09, E12, E14, E15
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (6 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/179; 3:3/270; 4:4/361; 5:5/452; 6:5/452/budget_evict_oldest; 7:5/452/budget_evict_oldest; 8:5/449/budget_evict_oldest; 9:5/427/budget_evict_oldest; 10:5/427; 11:5/427; 12:5/427/budget_evict_oldest; 13:5/427; 14:5/425/budget_evict_oldest; 15:5/426/budget_evict_oldest; 16:5/426; 17:5/426; 18:6/499; 19:6/495/budget_evict_oldest
FINAL MEMORY:
  m9 [src E09] Two women are standing in a bedroom. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background.
  m10 [src E12] Two women are standing in a hallway. One woman is holding a phone and the other is holding a tablet. There is a red door, a white wall, a red frame, a clock, and a red bag on the floor. The timestamp is 22:00-24:00 of the video.
  m11 [src E14] Two women are standing in a bedroom. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The timestamp is 26:00-28:00 of the video.
  m12 [src E15] Two women are standing in a bedroom. One woman is holding a phone and the other is holding a tablet. There is a wooden wardrobe, a clock, and a table with books and a cup in the background. The timestamp is 28:00-30:00 of the video.
  m13 [src E18] A person is washing dishes in a kitchen sink. There is a sponge, a steel wool, and a bottle of blue liquid on the counter. The timestamp is 34:00-36:00 of the video.
  m14 [src E19] Two women are sitting on a bed in a bedroom. They are using laptops and holding drinks. There is a laptop on the bed, a glass of milk, and a laptop on the floor. The timestamp is 36:00-37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 7 lines / 490 tokens; budget fallbacks 10).
OUTCOMES: abstained=8, correct_abstention=1, partially_correct=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (7 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (6 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (7 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* partially_correct | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: Dishes | cited items: E18
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (7 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E12, E13, E14, E17, E19
MEMORY PER STEP (lines / tokens / fallback): 1:1/91; 2:2/182; 3:3/256; 4:4/311; 5:5/366; 6:6/433; 7:7/488; 8:7/452/budget_evict_oldest; 9:7/452/budget_evict_oldest; 10:7/466/budget_evict_oldest; 11:7/483/budget_evict_oldest; 12:7/504/budget_evict_oldest; 13:6/477/budget_evict_oldest; 14:6/482/budget_evict_oldest; 15:6/437/budget_evict_oldest; 16:6/437; 17:7/512; 18:7/503/budget_evict_oldest; 19:7/490/budget_evict_oldest
FINAL MEMORY:
  m12 [src E12] A person in a beige hoodie is standing in a kitchen, holding a plastic bag. Another person is standing near a table with a backpack and a couch in the background. The timestamp is 22:00-24:00.
  m13 [src E13] Two individuals are standing in a kitchen, one wearing a beige hoodie and the other in a white jacket with the text 'Hello There Tooba Fisoso Hero'. They are holding plastic bags and standing near a table with a backpack and a couch in the background. The timestamp is 24:00-26:00.
  m14 [src E14] A person in a beige hoodie is standing in a kitchen, holding a plastic bag. Another person is standing near a table with a backpack and a couch in the background.
  m15 [src E15] A plastic bag with Chinese characters is placed on a white surface. There are coffee stains on the surface.
  m16 [src E17] A person in a white jacket is standing in a kitchen, holding a plastic bag. Another person is standing near a table with a backpack and a couch in the background. The timestamp is 32:00-34:00.
  m17 [src E18] A person wearing black gloves is washing dishes in a kitchen sink. A roll of paper towels, a knife, a bottle of green liquid, and a sponge are visible on the counter. The timestamp is 34:00-36:00.
  m18 [src E19] A person in a white jacket is standing in a kitchen, holding a plastic bag. Another person is standing near a table with a backpack and a couch in the background.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 5 lines / 512 tokens; budget fallbacks 12).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (4 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06, E07, E08, E09
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (5 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E11, E12, E13, E14, E15
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (5 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E13, E14, E15, E16, E17
MEMORY PER STEP (lines / tokens / fallback): 1:1/107; 2:2/214; 3:3/321; 4:4/428; 5:4/428/budget_evict_oldest; 6:4/428/budget_evict_oldest; 7:4/428/budget_evict_oldest; 8:4/428/budget_evict_oldest; 9:4/428/budget_evict_oldest; 10:4/419/budget_evict_oldest; 11:5/512; 12:5/498/budget_evict_oldest; 13:5/484/budget_evict_oldest; 14:5/475/budget_evict_oldest; 15:5/491/budget_evict_oldest; 16:5/512/budget_evict_oldest; 17:5/512/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table with a book and a remote control. The timestamp is 24:00-26:00 of the video.
  m14 [src E14] A robot camera is positioned in the middle of the living room, capturing the scene. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table with a book and a remote control. The timestamp is 26:00-28:00 of the video.
  m15 [src E15] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a coffee table with a duster. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table with a book and a remote control. The timestamp is 28:00-30:00 of the video.
  m16 [src E16] Two women are cleaning the living room. One is sweeping the floor with a red broom, and the other is dusting a coffee table with a duster. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table with a book and a remote control. The timestamp is 30:00-32:00 of the video.
  m17 [src E17] Two women are sitting on a couch in a living room. The room has a large TV, a chandelier, blue curtains, and a door leading to an outdoor area. There is a coffee table with a book and a remote control. The timestamp is 32:00-32:06 of the video.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.15 (1/10 questions correct with a valid citation; abstained on 0.8; final memory 4 lines / 500 tokens; budget fallbacks 2).
OUTCOMES: abstained=7, correct_abstention=1, partially_correct=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (4 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E02, E03, E04, E05
* partially_correct | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: Water cooler | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE | cited items: E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
* wrong_answer | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: Square | cited items: E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E03, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/123; 2:2/246; 3:3/369; 4:4/492; 5:4/496/budget_evict_oldest; 6:4/500/budget_evict_oldest
FINAL MEMORY:
  m3 [src E03] A robot camera keyframe from 04:00-06:00 of the video, showing a middle of the 2-min window. The scene is an office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is no readable text in the image.
  m4 [src E04] A robot camera keyframe from 06:00-08:00 of the video, showing a middle of the 2-min window. The scene is an office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is no readable text in the image.
  m5 [src E05] E05: A robot camera keyframe from 08:00-10:00 of the video, showing a middle of the 2-min window. The scene is an office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is no readable text in the image.
  m6 [src E06] E06: A robot camera keyframe from 10:00-11:05 of the video, showing a middle of the 2-min window. The scene is an office with three people: one sitting at a desk with a laptop, another standing near a bookshelf, and a third standing near a desk with a computer. The room contains various office items such as desks, chairs, a water cooler, and a whiteboard. There is no readable text in the image.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.7; final memory 6 lines / 478 tokens; budget fallbacks 16).
OUTCOMES: abstained=6, correct=2, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (3 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (4 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02, E03, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (6 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E09
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (6 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE | cited items: E22
* wrong_answer | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Standing | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: Printer | cited items: E22
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (6 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E22
MEMORY PER STEP (lines / tokens / fallback): 1:1/74; 2:2/157; 3:3/231; 4:4/305; 5:5/379; 6:6/453; 7:6/453/budget_evict_oldest; 8:6/448/budget_evict_oldest; 9:6/452/budget_evict_oldest; 10:6/457/budget_evict_oldest; 11:6/462/budget_evict_oldest; 12:6/463/budget_evict_oldest; 13:6/468/budget_evict_oldest; 14:6/469/budget_evict_oldest; 15:6/470/budget_evict_oldest; 16:6/461/budget_evict_oldest; 17:6/461/budget_evict_oldest; 18:6/465/budget_evict_oldest; 19:6/461/budget_evict_oldest; 20:6/461/budget_evict_oldest; 21:6/461/budget_evict_oldest; 22:6/478/budget_evict_oldest
FINAL MEMORY:
  m17 [src E17] E17: Two men are sitting at a table with laptops and papers. There is a printer, a broom, and a trash can in the room. The scene is from 32:00-34:00 of the video.
  m18 [src E18] E18: Two men are sitting at a table with laptops and papers. There is a printer, a broom, and a trash can in the room. The scene is from 34:00-36:00 of the video.
  m19 [src E19] Two men are sitting at a table with laptops and papers. There is a printer, a broom, and a trash can in the room. The scene is from 36:00-38:00 of the video.
  m20 [src E20] E20: Two men are sitting at a table with laptops and papers. There is a printer, a broom, and a trash can in the room. The scene is from 38:00-40:00 of the video.
  m21 [src E21] E21: Two men are sitting at a table with laptops and papers. There is a printer, a broom, and a trash can in the room. The scene is from 40:00-42:00 of the video.
  m22 [src E22] E22: A robot camera is positioned in the middle of the room, capturing a view of the table with a green and orange tablecloth, a printer, a laptop, and a broom. The scene is from 42:00-43:19 of the video.
