# Generated questions for the M3-Bench streams: how to write and verify them

Each M3-Bench stream gets **10 questions**: all the original M3 questions you kept in
`configs/curation/m3bench/<video>.csv`, then generated questions from this folder to fill the rest.
Generated questions test whether the memory keeps what the camera saw. We know exactly which item
holds each answer, so we can measure retention and plot accuracy against evidence age.

In the report they appear as "drafted by Claude using our curation criteria, verified by a team
member", scored separately from the original questions.

Worked example: [`bedroom_03.csv`](bedroom_03.csv).

---

## 1. What the agent sees

The stream cuts the video into 2-minute windows, the items `E01`, `E02`, … Each item has **one
keyframe**, taken at the middle of the window (`E01` = 01:00, `E02` = 03:00, `E03` = 05:00, …;
the last item uses the middle of its shorter window). Each item also has the window's dialogue, but
the frames-only run drops it.

The keyframes are `data/processed/streams/v2/m3bench/frames/<video>/t<seconds>.jpg`. The stream file
`data/processed/streams/v2/m3bench/w120/m3r-<video>.json` lists which file belongs to which item
(`items[].frames[0].path`).

The same folder also holds **extra frames** that were extracted for curating the original questions
(for example `t00039.0.jpg`). **The agent never sees them.**

## 2. Rules

1. **The gold answer must be visible in the stream's own keyframes.** Open the keyframe of every
   item you list in `evidence_items` and check that the answer is there. Extra frames and the video
   are only for context and for checking ("is that object really a fish tank?").
   - Example: the bag being put in the wardrobe happens at 0:39, between keyframes. No keyframe
     shows it, so the question is not allowed.
2. **The answer comes from the image, not from what people say.** If you need the dialogue to
   answer it (names, plans, what something is "for"), it is not a generated question.
3. **Keep gold answers short and easy to score:** a noun phrase ("espresso machine", "a standing
   clock"). For lists, keep them short and fixed ("the living room").
4. **Ask late.** Set `ask_time` near the end of the stream (we used the stream's last ask time,
   e.g. `37:14`). The question is answered from the memory after the item that contains `ask_time`.
5. **Spread the evidence age.** Aim for a mix of evidence ages: a few under 5 minutes, several
   10–20 minutes, a few over 20 minutes.
6. **One question, one answer.** Avoid questions where a later keyframe changes the answer, unless
   it's a `state_change` question that asks for the *old* state on purpose.
7. **No identity from dialogue.** Refer to people by what is visible ("the woman in the navy
   cardigan"), never by name.
8. **Draft 8–10 per video.** The builder chooses how many it needs; see §5.

## 3. Question types (`type` column)

| type | what it tests | example (from bedroom_03 unless marked) |
|---|---|---|
| `stable_fact` | a static detail of the scene, seen early | "What stands on the floor to the left of the wardrobe?" → a standing clock |
| `time_anchored` | a detail tied to a moment ("around 26–28 minutes in") | "What was on the laptop screen around 26–28 min?" → "404 Not Found" |
| `state_change` | the OLD state of something that changed later | "What was the woman now in the black top wearing at the start?" → a cream hoodie |
| `count_across_items` | combining several items into a count | (made-up) "How many different people appear in the keyframes?" Use only if every keyframe is unambiguous. |
| `temporal_order` | which came before or after | "Which room did the camera visit right before the kitchen?" → the living room |
| `unanswerable` | control: the answer is in no keyframe; the agent should abstain | "What is the title of the movie they watched?" |

Every video needs **exactly one `unanswerable` control**. Check the subtitles too, so it really
can't be answered from dialogue either.

## 4. CSV columns (`generated/<video>.csv`, one row per question)

| column | what to write |
|---|---|
| `gen_id` | `G01`, `G02`, … (unique in the file; the stream id becomes `<video>_G01`) |
| `type` | one of the six types above |
| `question` | the question text (no "asked at" prefix; the builder adds it) |
| `gold` | the short answer; for `unanswerable`, say it can't be answered and the agent should abstain |
| `evidence_items` | the items whose keyframe shows the answer, `;`-separated (`E12` or `E10;E11`); **empty** only for `unanswerable` |
| `evidence_time` | `mm:ss` keyframe time of the **oldest item the agent still needs**: for a single fact, the last item that shows it; for count or order questions, the earliest item needed. Empty for `unanswerable`. Must fall inside one of the `evidence_items`. |
| `ask_time` | `mm:ss`, late in the stream |
| `evidence_age_min` | `ask_time − evidence_time` in minutes (for reading; the builder recomputes it) |
| `why` | one line: why the answer is visible, which items, anything to double-check |
| `verified` | `yes` after a human opened the keyframes and checked the answer (`no` / empty = not used) |
| `keep` | `keep` or `drop` (only `verified=yes` + `keep=keep` rows go into the stream) |

**Times must be `mm:ss`.** Excel silently turns `37:14` into `37:14:00`, and the builder then stops
with an error. If you edit in Excel: format the time columns as Text before typing, save as
**CSV UTF-8**, and run `git diff` on the file afterwards.

## 5. How the builder uses this file (10 questions per video)

1. **All kept originals** from `configs/curation/m3bench/<video>.csv` go in first, with no cap.
2. **The `unanswerable` control** is always added.
3. **The remaining slots up to 10** are filled from the verified + kept generated rows, chosen
   deterministically:
   - the type used least so far first;
   - then the evidence age farthest from the ages already chosen;
   - then the lowest `gen_id`.

So write more than you need. With 3 kept originals, 7 generated questions are used (bedroom_03: G03
was left out because `stable_fact` was already covered). If there are fewer than 10 in total, the
builder prints a warning.

Both runs (frames-only and frames+dialogue) use **the same question set**. Results are reported
by question set (`m3` / `generated`) and by evidence source. In frames-only runs, dialogue-only
originals are expected to be abstained.

Scoring: the M3 judge decides whether the answer is correct, and the citation must point to an
item before the ask time. For the `unanswerable` control, abstaining scores 1 and any answer scores 0.
For generated questions, the report also says whether a memory line from an `evidence_items` item
was still in memory at answer time (retention).

## 6. Checklist per video

- [ ] Open all keyframes of the stream (one per item) and note what's clearly visible in each.
- [ ] Draft 8–10 rows covering the types, with one `unanswerable` control and a spread of evidence ages.
- [ ] For every row, open the keyframe of each `evidence_items` item and confirm the gold answer is visible; then set `verified=yes` and `keep=keep` (or `drop`).
- [ ] Times are `mm:ss`; `git diff` looks clean.
- [ ] Rebuild: `python scripts/build_streams.py m3bench --videos <video>` (with `$env:PYTHONUTF8 = 1`).
      The output lists the video's questions: there should be 10, with no `only … questions` warning.
