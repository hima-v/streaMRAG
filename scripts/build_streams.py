"""Build rule-based evidence streams (codebase_plan.md §10) and print a summary.

  python scripts/build_streams.py disastervqa --length 10     # short streams (10 photos, 5 questions)
  python scripts/build_streams.py disastervqa --length 20     # long streams (20 photos, 10 questions)
  python scripts/build_streams.py m3bench                     # M3-Bench-Robot transfer streams (configs/streams.yaml)
  python scripts/build_streams.py m3bench --videos bedroom_03 kitchen_03

DisasterVQA: by default every timestamped photo of every disaster type is used (--split all) and
streams never share photos. Files go to data/processed/streams/v2/disastervqa/len<length>/.

M3-Bench: one stream per video (2-minute items: midpoint keyframe + dialogue), files go to
data/processed/streams/v2/m3bench/w<window>/, keyframes to .../m3bench/frames/. Also refreshes the
curation sheets configs/curation/m3bench/<video>.csv (+ a markdown view with keyframes in .../m3bench/curation.md);
kept/dropped questions in that sheet are applied on the next build.
"""
from __future__ import annotations

import argparse
import collections

from streamrag.data.streams import build_disastervqa, build_m3bench, write_streams


def summarize_disastervqa(streams, paths, length):
    by_type = collections.Counter(s["disaster_type"] for s in streams)
    for s, p in zip(streams, paths):
        fmts = collections.Counter(q["format"] for q in s["questions"])
        print(f"{s['stream_id']}: {s['items'][0]['time_str']} -> {s['items'][-1]['time_str']} | "
              f"{len(s['questions'])} questions {dict(fmts)} | sha {s['manifest']['content_sha256']}")
    print(f"\n{len(streams)} streams of {length} photos, {sum(len(s['questions']) for s in streams)} questions; "
          f"by disaster type: {dict(by_type)}\n-> {paths[0].parent if paths else '(none)'}")


def summarize_m3bench(streams, paths):
    for s in streams:
        n_lines = sum(len(it["dialogue"]) for it in s["items"])
        print(f"{s['stream_id']}: {s['n_steps']} items to {s['items'][-1]['time_str']} | {n_lines} dialogue lines | "
              f"{len(s['questions'])} questions at {[q['ask_time'] for q in s['questions']]} | "
              f"sha {s['manifest']['content_sha256']}")
        for q in s["questions"]:
            print(f"    {q['qa_id']} [{q['qtype']}] {q['original']}  ->  {q['gold']}")
    print(f"\n{len(streams)} streams, {sum(len(s['questions']) for s in streams)} questions"
          f"\n-> {paths[0].parent if paths else '(none)'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", choices=["disastervqa", "m3bench"])
    g = ap.add_argument_group("disastervqa")
    g.add_argument("--length", type=int, default=10, choices=[10, 20], help="photos per stream")
    g.add_argument("--split", default="all", choices=["all", "dev", "test"])
    g = ap.add_argument_group("m3bench (defaults: configs/streams.yaml m3bench)")
    g.add_argument("--videos", nargs="+", help="robot video names, e.g. bedroom_03 kitchen_03")
    g.add_argument("--window", type=float, help="seconds per item")
    g.add_argument("--n-questions", type=int, help="questions per stream")
    a = ap.parse_args()
    if a.dataset == "disastervqa":
        streams = build_disastervqa(a.split, a.length)
        summarize_disastervqa(streams, write_streams(streams), a.length)
    else:
        streams = build_m3bench(a.videos, a.window, a.n_questions)
        summarize_m3bench(streams, write_streams(streams))
