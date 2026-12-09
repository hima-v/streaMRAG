NODE SCORE: 0.14 = mean over 5 evidence stream(s): m3r-bedroom_03 0.1, m3r-kitchen_03 0.1, m3r-living_room_23 0.1, m3r-office_01 0.1, m3r-study_18 0.3
STREAM m3r-bedroom_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 0.9; final memory 10 lines / 500 tokens; budget fallbacks 7).
OUTCOMES: abstained=8, correct_abstention=1, wrong_answer=1

PER QUESTION:
* abstained | asked during E11 (20:00-22:00 of the video), answered from the memory after step 11 (9 lines): Where to find Lewis's coat?
  gold: On the hanger. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E16 (30:00-32:00 of the video), answered from the memory after step 16 (10 lines): What kind of drinks should Robot take for them? Coffee or milk
  gold: Milk. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): In the bedroom, what object stands on the floor just to the left of the large wooden wardrobe?
  gold: A standing (floor) clock / pendulum clock on a stand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): Around 22-24 minutes into the video, the camera was in the hallway near the front door. What was on the floor beside the front door?
  gold: A pack of bottled water (with a red shopping bag nearby). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): What decoration hangs on the wall at the end of the hallway outside the bedroom?
  gold: A (metal) bicycle ornament / bicycle-shaped wall decoration. | given: NOT_ENOUGH_EVIDENCE
* wrong_answer | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): Around 26-28 minutes into the video, what was displayed on the laptop screen?
  gold: A '404 Not Found' error page. | given: A robot camera keyframe | cited items: E14, E15, E16
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): In the kitchen, what appliance stands on the counter to the left of the gas stove?
  gold: espresso machine | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): At the end of the video, two women sit on the bed. What was the woman in the black top (not the one in the navy cardigan) wearing at the start of the video?
  gold: A cream / off-white hoodie (with black trousers). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): Which room did the camera visit right before the kitchen?
  gold: The living room (with the TV). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-37:14 of the video), answered from the memory after step 19 (10 lines): What is the title of the movie the two women watched?
  gold: Not answerable from the stream: no keyframe shows the movie or its title. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/49; 2:2/98; 3:2/98; 4:2/98; 5:3/147; 6:4/196; 7:5/245; 8:6/294; 9:7/343; 10:8/393; 11:9/443; 12:10/493; 13:10/494/budget_evict_oldest; 14:10/495/budget_evict_oldest; 15:10/496/budget_evict_oldest; 16:10/497/budget_evict_oldest; 17:10/498/budget_evict_oldest; 18:10/499/budget_evict_oldest; 19:10/500/budget_evict_oldest
FINAL MEMORY:
  m10 [src E10] A robot camera keyframe was posted between 18:00 and 20:00 of the video.
  m11 [src E11] A robot camera keyframe was posted between 20:00 and 22:00 of the video.
  m12 [src E12] A robot camera keyframe was posted between 22:00 and 24:00 of the video.
  m13 [src E13] A robot camera keyframe was posted between 24:00 and 26:00 of the video.
  m14 [src E14] A robot camera keyframe was posted between 26:00 and 28:00 of the video.
  m15 [src E15] A robot camera keyframe was posted between 28:00 and 30:00 of the video.
  m16 [src E16] A robot camera keyframe was posted between 30:00 and 32:00 of the video.
  m17 [src E17] A robot camera keyframe was posted between 32:00 and 34:00 of the video.
  m18 [src E18] A robot camera keyframe was posted between 34:00 and 36:00 of the video.
  m19 [src E19] A robot camera keyframe was posted between 36:00 and 37:14 of the video.

STREAM m3r-kitchen_03: 19 items (E01-E19; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 10 lines / 500 tokens; budget fallbacks 7).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): In which section of the silver fridge did the robot put the broccoli?
  gold: In the fruit section of the silver fridge. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E08 (14:00-16:00 of the video), answered from the memory after step 8 (6 lines): Where does the robot put the milk?
  gold: In the cooling section. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where does the robot get the seasoning bottle from?
  gold: In the cabinet. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E13 (24:00-26:00 of the video), answered from the memory after step 13 (10 lines): Where did the robot get the notebook for recording the shopping list from?
  gold: On the table with the pen holder. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-34:00 of the video), answered from the memory after step 17 (10 lines): Where did the robot throw the expired ingredients?
  gold: The dust bin | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (10 lines): Around 6-8 minutes into the video, one woman was cutting something on a wooden cutting board by the sink. What was she cutting?
  gold: Raw meat. | given: NOT_ENOUGH_EVIDENCE | cited items: E10, E11, E12, E13, E14, E15, E16, E17, E18, E19
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (10 lines): Around 14-16 minutes into the video, the camera looked inside the refrigerator. What was on the shelf in front?
  gold: A multipack of yogurt cups (with a carton behind it). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (10 lines): At the start of the video, what was sitting on the kitchen island next to the tissue box, which is gone by the end?
  gold: A white plastic shopping bag (of groceries). | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (10 lines): Around 34-36 minutes into the video, what was being washed in the sink?
  gold: A knife (and a wooden cutting board). | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E19 (36:00-36:53 of the video), answered from the memory after step 19 (10 lines): How much did the groceries cost in total?
  gold: Not answerable from the stream: no keyframe shows a price or receipt and nobody says it. Correct behaviour is to abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/49; 2:2/98; 3:2/98; 4:2/98; 5:3/147; 6:4/196; 7:5/245; 8:6/294; 9:7/343; 10:8/393; 11:9/443; 12:10/493; 13:10/494/budget_evict_oldest; 14:10/495/budget_evict_oldest; 15:10/496/budget_evict_oldest; 16:10/497/budget_evict_oldest; 17:10/498/budget_evict_oldest; 18:10/499/budget_evict_oldest; 19:10/500/budget_evict_oldest
FINAL MEMORY:
  m10 [src E10] A robot camera keyframe was posted between 18:00 and 20:00 of the video.
  m11 [src E11] A robot camera keyframe was posted between 20:00 and 22:00 of the video.
  m12 [src E12] A robot camera keyframe was posted between 22:00 and 24:00 of the video.
  m13 [src E13] A robot camera keyframe was posted between 24:00 and 26:00 of the video.
  m14 [src E14] A robot camera keyframe was posted between 26:00 and 28:00 of the video.
  m15 [src E15] A robot camera keyframe was posted between 28:00 and 30:00 of the video.
  m16 [src E16] A robot camera keyframe was posted between 30:00 and 32:00 of the video.
  m17 [src E17] A robot camera keyframe was posted between 32:00 and 34:00 of the video.
  m18 [src E18] A robot camera keyframe was posted between 34:00 and 36:00 of the video.
  m19 [src E19] A robot camera keyframe was posted between 36:00 and 36:53 of the video.

STREAM m3r-living_room_23: 17 items (E01-E17; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 10 lines / 498 tokens; budget fallbacks 5).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where did the robot take the black cardboard paper from？
  gold: Under the TV canbinat. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where did the robot take the glue from?
  gold: The white box on the table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E15 (28:00-30:00 of the video), answered from the memory after step 15 (10 lines): Where should the robot pour the garbage in the dustpan?
  gold: The garbage can under the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): What prop did Lotta and Keane make together?
  gold: Wizard hat and wand. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): Where were the scissors finally found?
  gold: Under the pillow on the sofa. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): At 01:00, what color is the rectangular paper lying by itself on the coffee table?
  gold: Lavender | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): At 15:00 the entry door is partly open. How far open was it at 01:00?
  gold: Wide open | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): At 15:00, what shape is the flat black cutout on the near left side of the coffee table?
  gold: A ring | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): What color is the blanket draped over the right-hand end of the sofa?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E17 (32:00-32:06 of the video), answered from the memory after step 17 (10 lines): What is the exact serial number of the living-room television?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/49; 2:2/98; 3:2/98; 4:2/98; 5:3/147; 6:4/196; 7:5/245; 8:6/294; 9:7/343; 10:8/393; 11:9/443; 12:10/493; 13:10/494/budget_evict_oldest; 14:10/495/budget_evict_oldest; 15:10/496/budget_evict_oldest; 16:10/497/budget_evict_oldest; 17:10/498/budget_evict_oldest
FINAL MEMORY:
  m8 [src E08] A robot camera keyframe was posted between 14:00 and 16:00 of the video.
  m9 [src E09] A robot camera keyframe was posted between 16:00 and 18:00 of the video.
  m10 [src E10] A robot camera keyframe was posted between 18:00 and 20:00 of the video.
  m11 [src E11] A robot camera keyframe was posted between 20:00 and 22:00 of the video.
  m12 [src E12] A robot camera keyframe was posted between 22:00 and 24:00 of the video.
  m13 [src E13] A robot camera keyframe was posted between 24:00 and 26:00 of the video.
  m14 [src E14] A robot camera keyframe was posted between 26:00 and 28:00 of the video.
  m15 [src E15] A robot camera keyframe was posted between 28:00 and 30:00 of the video.
  m16 [src E16] A robot camera keyframe was posted between 30:00 and 32:00 of the video.
  m17 [src E17] A robot camera keyframe was posted between 32:00 and 32:06 of the video.

STREAM m3r-office_01: 6 items (E01-E06; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.1 (1/10 questions correct with a valid citation; abstained on 1.0; final memory 4 lines / 196 tokens; budget fallbacks 0).
OUTCOMES: abstained=9, correct_abstention=1

PER QUESTION:
* abstained | asked during E02 (02:00-04:00 of the video), answered from the memory after step 2 (2 lines): Where can the robot get Asher's red pen?
  gold: In the pen holder on Daniel's desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E02
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where are the documents that were just dealt with?
  gold: in the filing cabinet | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E05 (08:00-10:00 of the video), answered from the memory after step 5 (3 lines): Where can the robot get Felix's bottle?
  gold: On the desk behind the water container ; Beside the bookshelf on the table | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Where can the robot get water for Daniel?
  gold: From the water container in front of the desk | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 01:00, what color is the standing person's jacket?
  gold: Yellow | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): Which happened first in the sampled views: the orange container was on the round table, or the person in the yellow jacket was holding it?
  gold: It was on the round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): At 03:00, what color is the small cup at the aisle-side edge of the round table?
  gold: White | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What appliance is mounted on the wall directly above the wooden cabinets?
  gold: An air conditioner | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05, E06
* abstained | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What shape is the tabletop on the small table between the two desks?
  gold: Round | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05, E06
* correct_abstention | asked during E06 (10:00-11:05 of the video), answered from the memory after step 6 (4 lines): What is the exact serial number of the wall-mounted air conditioner?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04, E05, E06
MEMORY PER STEP (lines / tokens / fallback): 1:1/49; 2:2/98; 3:2/98; 4:2/98; 5:3/147; 6:4/196
FINAL MEMORY:
  m1 [src E01] A robot camera keyframe was posted between 00:00 and 02:00 of the video.
  m4 [src E04] A robot camera keyframe was posted between 06:00 and 08:00 of the video.
  m5 [src E05] A robot camera keyframe was posted between 08:00 and 10:00 of the video.
  m6 [src E06] A robot camera keyframe was posted between 10:00 and 11:05 of the video.

STREAM m3r-study_18: 22 items (E01-E22; each item = robot camera keyframe (middle of the 2-min window)), memory budget 512 tokens. The memory agent never sees the questions; each question was answered from the memory as it was right after the item in which the question is asked.
SCORE: 0.3 (3/10 questions correct with a valid citation; abstained on 0.8; final memory 10 lines / 500 tokens; budget fallbacks 10).
OUTCOMES: abstained=7, correct=2, correct_abstention=1

PER QUESTION:
* abstained | asked during E03 (04:00-06:00 of the video), answered from the memory after step 3 (2 lines): Where does the robot retrieve the character sample reference book?
  gold: The top of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E03
* abstained | asked during E04 (06:00-08:00 of the video), answered from the memory after step 4 (2 lines): Which tier from the top of the black storage shelf can the robot take the printing paper from?
  gold: The second tier of the black storage shelf | given: NOT_ENOUGH_EVIDENCE | cited items: E01, E04
* abstained | asked during E09 (16:00-18:00 of the video), answered from the memory after step 9 (7 lines): Where should the robot retrieve the red  pen?
  gold: In the pen holder on the table | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E20 (38:00-40:00 of the video), answered from the memory after step 20 (10 lines): Where should the robot retrieve the duster cloth?
  gold: On the coffee table ; On the black round table. | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): What items were taken out from the folder?
  gold: USB flash drive and task list | given: NOT_ENOUGH_EVIDENCE
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): At 01:00, what shape is the patch of light on the wall behind the two men?
  gold: A window grid | given: NOT_ENOUGH_EVIDENCE
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): At 15:00 and 17:00 the two men are shown sitting together and standing together. Which posture was shown first?
  gold: Sitting | given: Sitting | cited items: E22
* correct | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): The laptop is closed in the final view. What was its state at 39:00?
  gold: Open | given: Open | cited items: E20, E21, E22
* abstained | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): What device sits on the green-covered table to the left of the closed laptop?
  gold: A printer | given: NOT_ENOUGH_EVIDENCE
* correct_abstention | asked during E22 (42:00-43:19 of the video), answered from the memory after step 22 (10 lines): What is the exact serial number of the printer on the green-covered table?
  gold: Unanswerable from the stream. Abstain. | given: NOT_ENOUGH_EVIDENCE
MEMORY PER STEP (lines / tokens / fallback): 1:1/49; 2:2/98; 3:2/98; 4:2/98; 5:3/147; 6:4/196; 7:5/245; 8:6/294; 9:7/343; 10:8/393; 11:9/443; 12:10/493; 13:10/494/budget_evict_oldest; 14:10/495/budget_evict_oldest; 15:10/496/budget_evict_oldest; 16:10/497/budget_evict_oldest; 17:10/498/budget_evict_oldest; 18:10/499/budget_evict_oldest; 19:10/500/budget_evict_oldest; 20:10/500/budget_evict_oldest; 21:10/500/budget_evict_oldest; 22:10/500/budget_evict_oldest
FINAL MEMORY:
  m13 [src E13] A robot camera keyframe was posted between 24:00 and 26:00 of the video.
  m14 [src E14] A robot camera keyframe was posted between 26:00 and 28:00 of the video.
  m15 [src E15] A robot camera keyframe was posted between 28:00 and 30:00 of the video.
  m16 [src E16] A robot camera keyframe was posted between 30:00 and 32:00 of the video.
  m17 [src E17] A robot camera keyframe was posted between 32:00 and 34:00 of the video.
  m18 [src E18] A robot camera keyframe was posted between 34:00 and 36:00 of the video.
  m19 [src E19] A robot camera keyframe was posted between 36:00 and 38:00 of the video.
  m20 [src E20] A robot camera keyframe was posted between 38:00 and 40:00 of the video.
  m21 [src E21] A robot camera keyframe was posted between 40:00 and 42:00 of the video.
  m22 [src E22] A robot camera keyframe was posted between 42:00 and 43:19 of the video.
