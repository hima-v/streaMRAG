"""M3-Bench stream builder on tiny fake inputs (fake robot.json, .srt and a fake frame grabber; no video)."""
from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path

import pytest
from PIL import Image

import streamrag.data.streams as S

QA = [  # (id, timestamp, types)
    ("v_Q01", "01:30", ["Multi-Detail Reasoning"]),
    ("v_Q02", "05:00", ["Person Understanding"]),
    ("v_Q03", "03:10", ["Cross-Modal Reasoning", "Multi-Detail Reasoning"]),
    ("v_Q04", "06:40", ["General Knowledge Extraction"]),
    ("v_Q05", "02:00", ["Multi-Hop Reasoning"]),
    ("v_Q06", "04:05", ["Multi-Detail Reasoning"]),
    ("v_Q07", "07:59", ["Person Understanding", "Multi-Detail Reasoning"]),
]
SRT = """1
00:00:10,000 --> 00:00:12,000
Stella:Hello Lewis.

2
00:01:59,500 --> 00:02:01,000
Lewis:Put the bag in the wardrobe.

3
00:02:00,000 --> 00:02:03,000
just a line without speaker

4
00:06:30,000 --> 00:06:33,000
Stella:The keys are on the desk.

5
00:07:30,000 --> 00:07:31,000
Stella:Too late.
"""
CFG = {"videos": ["v"], "window_s": 120, "questions_per_stream": 5, "keyframe_max_side": 64, "keyframe_quality": 80}


class FakeGrab:
    def __init__(self):
        self.calls = []

    def __call__(self, video, times):
        self.calls.append(list(times))
        return [Image.new("RGB", (320, 180), (int(t) % 255, 0, 0)) for t in sorted(times)]


@pytest.fixture
def env(tmp_path, monkeypatch):
    data = tmp_path / "data"
    raw = data / "raw" / "m3bench"
    (raw / "subtitles" / "robot").mkdir(parents=True)
    (raw / "videos" / "robot").mkdir(parents=True)
    qa = [{"question": f"question {i}?", "answer": f"answer {i}", "question_id": i, "timestamp": ts, "type": ty,
           "reasoning": "理由", "before_clip": 0} for i, ts, ty in QA]
    (raw / "robot.json").write_text(json.dumps({"v": {"qa_list": qa}}, ensure_ascii=False), encoding="utf-8")
    (raw / "subtitles" / "robot" / "v.srt").write_text(SRT, encoding="utf-8")
    (raw / "videos" / "robot" / "v.mp4").write_bytes(b"not a real video")
    monkeypatch.setattr(S, "DATA_DIR", data)
    monkeypatch.setattr(S, "RAW_DIR", data / "raw")
    monkeypatch.setattr(S, "PROCESSED_DIR", data / "processed")
    real = S.load_yaml
    monkeypatch.setattr(S, "load_yaml", lambda n: {**real(n), "m3bench": dict(CFG)} if n == "streams" else real(n))
    return {"data": data, "raw": raw, "csv": tmp_path / "curation" / "m3bench", "grab": FakeGrab()}


def build(env, **kw):
    return S.build_m3bench(curation=env["csv"], grab=env["grab"], **kw)


def test_read_dialogue_speakers(env):
    d = S.read_dialogue(env["raw"] / "subtitles" / "robot" / "v.srt")
    assert [(l["speaker"], l["text"]) for l in d[:3]] == [
        ("Stella", "Hello Lewis."), ("Lewis", "Put the bag in the wardrobe."), ("", "just a line without speaker")]
    assert S.render_dialogue(d[:1]) == "[00:10] Stella: Hello Lewis."


def test_pick_is_seeded_stratified_and_time_ordered():
    qas = [{"question_id": i, "timestamp": ts, "type": ty} for i, ts, ty in QA]
    a, b = S.pick_m3_questions(qas, 5, "k"), S.pick_m3_questions(qas, 5, "k")
    assert [q["question_id"] for q in a] == [q["question_id"] for q in b]
    covered = {t for q in a for t in q["type"]}
    assert covered == {t for _, _, ty in QA for t in ty}          # all 5 types represented
    assert [S.ask_seconds(q) for q in a] == sorted(S.ask_seconds(q) for q in a)
    assert len(S.pick_m3_questions(qas[:2], 5, "k")) == 2


def test_stream_structure(env):
    [s] = build(env)
    S.check_m3_stream(s)
    t_end = max(S.ask_seconds(q) for q in [{"timestamp": q["ask_time"]} for q in s["questions"]])
    assert s["t_end"] == t_end and s["items"][-1]["t_end"] == t_end
    assert s["n_steps"] == -(-int(t_end) // 120)
    assert [it["t"] for it in s["items"]] == [120.0 * k for k in range(s["n_steps"])]
    assert len(s["questions"]) == 5 and all(q["format"] == "open" for q in s["questions"])
    assert all(q["answerability"][-1] == "answerable" for q in s["questions"])
    # dialogue: assigned by start time; 01:59.5 is in E01, 02:00 in E02; nothing after the cut
    e1, e2 = s["items"][0], s["items"][1]
    assert [l["t"] for l in e1["dialogue"]] == [10.0, 119.5] and e2["dialogue"][0]["t"] == 120.0
    assert "[01:59] Lewis: Put the bag in the wardrobe." in e1["text"]
    assert all(l["t"] <= t_end for it in s["items"] for l in it["dialogue"])
    # keyframe = window midpoint, a real JPG, stored relative to the data dir
    f = e1["frames"][0]
    assert f["t"] == 60.0 and not Path(f["path"]).is_absolute()
    assert Image.open(env["data"] / f["path"]).format == "JPEG"
    assert max(Image.open(env["data"] / f["path"]).size) <= CFG["keyframe_max_side"]


def test_question_scope_and_answerability(env):
    [s] = build(env)
    for q in s["questions"]:
        step = int(q["ask_item"][1:])
        assert q["evidence_scope"] == [f"E{k:02d}" for k in range(1, step + 1)]
        assert q["answerability"] == ["not_yet"] * (step - 1) + ["answerable"] * (s["n_steps"] - step + 1)
        assert q["question"].startswith(f"(Asked at {q['ask_time']} of the video) ")


def test_modality_switch_at_load_time(env):
    [s] = build(env)
    p = S.write_streams([s])[0]
    full, frames = S.load_stream(p, "frames+dialogue"), S.load_stream(p, "frames")
    assert any(it["text"] for it in full["items"]) and full["modality"] == "frames+dialogue"
    assert all(it["text"] == "" and it["dialogue"] == [] for it in frames["items"])
    assert all("dialogue" not in it["source"] for it in frames["items"]) and frames["modality"] == "frames"
    assert [it["frames"] for it in frames["items"]] == [it["frames"] for it in full["items"]]
    assert Path(full["items"][0]["frames"][0]["path"]).is_absolute()          # resolved on load
    with pytest.raises(ValueError):
        S.load_stream(p, "audio")


def test_keyframes_extracted_once_then_video_not_needed(env):
    build(env)
    n_calls = len(env["grab"].calls)
    (env["raw"] / "videos" / "robot" / "v.mp4").unlink()
    [s] = build(env)                                   # same choice -> all keyframes exist
    assert len(env["grab"].calls) == n_calls and s["n_steps"] > 0


def test_missing_video_without_frames_is_skipped(env):
    (env["raw"] / "videos" / "robot" / "v.mp4").unlink()
    assert build(env) == []


def test_curation_sheet_written_and_read_back(env):
    [s] = build(env)
    rows = list(csv.DictReader((env["csv"] / "v.csv").open(encoding="utf-8-sig")))
    assert len(rows) == len(QA) and rows[0].keys() >= {"evidence_source", "keep", "in_stream", "nearby_dialogue"}
    assert {r["qa_id"] for r in rows if r["in_stream"] == "yes"} == {q["qa_id"] for q in s["questions"]}
    md = (env["data"] / "processed" / "streams" / "v2" / "m3bench" / "curation.md").read_text(encoding="utf-8")
    assert "<img src=\"frames/v/" in md and "v_Q07" in md
    # a human keeps 3 questions and tags them; the next build uses only those, tags carried into the stream
    keep = {"v_Q01": "dialogue", "v_Q03": "frames", "v_Q04": "both"}
    for r in rows:
        r["keep"], r["evidence_source"] = ("keep", keep[r["qa_id"]]) if r["qa_id"] in keep else ("drop", "")
    with (env["csv"] / "v.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=S.CURATION_FIELDS)
        w.writeheader()
        w.writerows(rows)
    [s2] = build(env)
    assert {q["qa_id"]: q["evidence_source"] for q in s2["questions"]} == keep
    assert s2["t_end"] == 400.0                          # cut at the latest KEPT ask time (06:40)
    rows2 = {r["qa_id"]: r for r in csv.DictReader((env["csv"] / "v.csv").open(encoding="utf-8-sig"))}
    assert rows2["v_Q03"]["evidence_source"] == "frames" and rows2["v_Q02"]["keep"] == "drop"   # tags survive rebuild


def test_drop_only_marks_exclude_questions(env):
    build(env)
    rows = list(csv.DictReader((env["csv"] / "v.csv").open(encoding="utf-8-sig")))
    for r in rows:
        r["keep"] = "drop" if r["qa_id"] == "v_Q07" else ""
    with (env["csv"] / "v.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=S.CURATION_FIELDS)
        w.writeheader()
        w.writerows(rows)
    [s] = build(env)
    assert "v_Q07" not in {q["qa_id"] for q in s["questions"]} and len(s["questions"]) == 5


def test_bad_curation_value_rejected(env):
    build(env)
    rows = list(csv.DictReader((env["csv"] / "v.csv").open(encoding="utf-8-sig")))
    rows[0]["keep"] = "maybe"
    with (env["csv"] / "v.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=S.CURATION_FIELDS)
        w.writeheader()
        w.writerows(rows)
    with pytest.raises(ValueError, match="keep must be"):
        build(env)


def test_one_csv_per_video_and_other_videos_untouched(env):
    build(env)
    assert sorted(p.name for p in env["csv"].glob("*.csv")) == ["v.csv"]
    rows = list(csv.DictReader((env["csv"] / "v.csv").open(encoding="utf-8-sig")))
    other = {**rows[0], "video": "other", "qa_id": "other_Q01", "keep": "keep", "evidence_source": "frames"}
    with (env["csv"] / "other.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=S.CURATION_FIELDS)
        w.writeheader()
        w.writerows([other])
    before = (env["csv"] / "other.csv").read_bytes()
    build(env)                                           # rebuilds only video "v"
    assert (env["csv"] / "other.csv").read_bytes() == before
    assert S.read_curation(env["csv"])["other_Q01"]["evidence_source"] == "frames"   # builder reads every CSV
    md = (env["data"] / "processed" / "streams" / "v2" / "m3bench" / "curation.md").read_text(encoding="utf-8")
    assert "## other" in md and "## v" in md


def test_pack_zips_streams_and_used_keyframes_only(env, monkeypatch, tmp_path):
    import importlib.util
    [s] = build(env)
    S.write_streams([s])
    spec = importlib.util.spec_from_file_location("pack_m3bench", Path(__file__).parents[1] / "scripts" / "pack_m3bench.py")
    pack = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pack)
    monkeypatch.setattr(pack, "DATA_DIR", env["data"])
    monkeypatch.setattr(pack, "stream_dir", S.stream_dir)
    monkeypatch.setattr(pack, "m3_curation_path", lambda: env["csv"])
    out, n_s, n_f = pack.pack(120, tmp_path / "m3.zip")
    names = zipfile.ZipFile(out).namelist()
    assert n_s == 1 and n_f == s["n_steps"]
    assert "processed/streams/v2/m3bench/w120/m3r-v.json" in names
    assert "processed/streams/v2/m3bench/curation/v.csv" in names
    assert sum(n.endswith(".jpg") for n in names) == s["n_steps"]          # curation-only frames not shipped
    assert not any(n.endswith(".mp4") for n in names)
