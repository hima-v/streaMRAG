# streaMRAG session handoff

## Latest checkpoint · December 9, 2026

Ketki's ECS 282 contribution is complete. Recover the work on `integrationv3-ketki`, based on Shawn's `integrationv3` at `4f7ed1094cd91f53dd1cfddbbd99b050887c0da5`. Start with the [final research handoff](docs/research/FINAL_RESEARCH_HANDOFF.md), [timeline](docs/research/RESEARCH_TIMELINE.md), and [future research plan](docs/research/FUTURE_RESEARCH_DIRECTIONS.md). Use the [final Overleaf guide](docs/research/final_paper/OVERLEAF_INSERTION_GUIDE.md) for the committed paper inserts and figure locations.

The CPU archive audit reconstructed 3,525 repeated question evaluations across 116 scored nodes and 19 archives with zero saved ESQA mismatches. Seven acceptance checks and 13 focused tests pass. The earlier full CPU suite had one verified pre-existing prompt-test failure. The final team manuscript is on Overleaf, and Ketki reported integration of both figures and completion of her report contribution. Hima and Shawn own the remaining abstract, corrections, formatting, and submission.

Run `git status --short --branch`, `git rev-parse HEAD`, and `git ls-remote --heads origin refs/heads/integrationv3-ketki` to verify the current checkout and remote tip. Avoid rerunning experiments during handoff recovery. The earlier curation notes below describe a historical integration workflow.

## Historical checkpoint · December 3, 2026

Ketki and Hima handled M3-Bench curation and integration work. The curation for Ketki's three videos was pushed to `origin/integration`. Hima was responsible for rebuilding and packaging all five videos, and Shawn was responsible for running experiments.

### Branch and archive at that checkpoint

- Repository: `hima-v/streaMRAG`. Curation was completed on Windows with PowerShell and VS Code.
- The curation workflow used `integration`. The team reported that `m3-transfer-2` was merged and retired. At that handoff, local and remote-tracking `integration` were aligned at `6650438`, which includes curation commit `5fe8792`.
- `ketki_keyframes.zip` is a local untracked archive in the repository root. It contains 75 files from the three assigned keyframe folders and passed an archive integrity and file-list check. The archive is ready to share with the teammate who will rebuild all five videos and package them for Shoon. Delivery has not been confirmed.

## Research and dataset context

streaMRAG is a UC Davis ECS 282 Advanced NLP research project on self-improving memory agents for timestamped multimodal streams. An agent processes visual and textual items sequentially, applies structured edits to a token-limited memory, and saves snapshots. A fixed answerer answers from the relevant snapshot and cites memory lines. DisasterVQA is the initial experimentation dataset. M3-Bench Robot provides longer video and dialogue streams for transfer evaluation. The five selected videos are `bedroom_03`, `kitchen_03`, `living_room_23`, `office_01`, and `study_18`.

## Completed curation

| Video | Originals kept | Generated candidates approved | Generated selected | Total |
|---|---:|---:|---:|---:|
| `living_room_23` | 5 | 7 | 5 | 10 |
| `study_18` | 5 | 7 | 5 | 10 |
| `office_01` | 4 | 8 | 6 | 10 |

- `51393e3` fixes 23 Excel-corrupted original ask times. `dd71cba` caps the originals. Office keeps Q01, Q06, Q09, and Q11. Q02 is dropped with the note `names only from dialogue; over cap`.
- `5fe8792` adds the three generated CSVs and the refreshed original curation CSVs. Codex inspected the stream keyframes and, at Ketki's direction, set all 22 candidates to `verified=yes` and `keep=keep`. Each video has two spares and one unanswerable control. The control's evidence fields are empty by design.
- The final rebuild produced 30 questions across the three streams with no warnings. Earlier post-merge tests reported 83 passed and 1 expected failure using the available Windows Python. The requested `.venv/Scripts/python.exe` was missing. That test run preceded the final integration changes.

## Files and rebuild

- Original decisions: `configs/curation/m3bench/<video>.csv`.
- Generated questions: `configs/curation/m3bench/generated/<video>.csv`. Read `GUIDE.md` in that directory and use `bedroom_03.csv` and `kitchen_03.csv` as finished examples.
- Runtime streams: `data/processed/streams/v2/m3bench/w120/m3r-<video>.json`. Use `items[].frames[0].path` to identify the actual evidence files in `data/processed/streams/v2/m3bench/frames/<video>/`. The folder also contains extra curation frames. Base generated gold answers on the runtime keyframes. Keep timestamps in `mm:ss` and edit CSVs in VS Code.
- M3-Bench uses 120-second windows with one midpoint frame plus dialogue. The final window ends at the latest selected ask time. An ask-time answer uses the snapshot after its containing item, so the same item can supply evidence after the ask time.

```powershell
$env:PYTHONUTF8 = '1'
python scripts/build_streams.py m3bench --videos living_room_23 study_18 office_01
```

The three-video rebuild refreshes the original CSVs' `in_stream` fields. Local data and archives are outside the tracked curation changes. Keep the keyframe archive available for the team handoff.
