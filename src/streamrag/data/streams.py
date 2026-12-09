"""Rule-based evidence streams (codebase_plan.md §10), built only from dataset fields.

Currently implemented: DisasterVQA. A stream = 20 consecutive photos of one disaster type (dev
or test images with a recoverable posting time), split into block A (steps 1-10) and block B
(steps 11-20). 5 questions are drawn from each block's photos, so exactly 5 questions are
answerable after step 10 and all 10 after step 20.

What the memory agent receives per item: the photo, its posting time and platform. The
dataset's verified observations are stored as judge-only `reference_facts`.
"""
from __future__ import annotations

import collections
import csv
import datetime as dt
import hashlib
import json
import os
import random
import re
from pathlib import Path

from streamrag.config import DATA_DIR, PROCESSED_DIR, RAW_DIR, load_yaml

ABSTAIN = "NOT_ENOUGH_EVIDENCE"
_FORMAT = {"Binary": "yesno", "Multiple-Choice": "mc", "Open-Ended": "open"}
MODALITIES = ("frames+dialogue", "frames")       # what the memory agent receives per M3-Bench item


def stream_dir(dataset: str, split: str, version: str | None = None) -> Path:
    return PROCESSED_DIR / "streams" / (version or load_yaml("streams")["version"]) / dataset / split


def load_stream(path: str | Path, modality: str | None = None) -> dict:
    """Read a stream file. Relative frame paths (M3-Bench keyframes) are resolved against the data
    directory; `modality` (M3-Bench) optionally drops the dialogue at load time (see apply_modality)."""
    s = json.loads(Path(path).read_text(encoding="utf-8"))
    for it in s.get("items", []):
        for f in it.get("frames", []):
            if not Path(f["path"]).is_absolute():
                f["path"] = str(DATA_DIR / f["path"])
    return apply_modality(s, modality) if modality else s


def apply_modality(stream: dict, modality: str) -> dict:
    """frames+dialogue: the stream as built.  frames: same items without the dialogue text, so a
    frames-only run needs no rebuild."""
    if modality not in MODALITIES:
        raise ValueError(f"modality must be one of {MODALITIES}, not {modality!r}")
    if modality == "frames":
        stream = {**stream, "items": [{**it, "text": "", "dialogue": [],
                                       "source": it.get("source_frames_only", it["source"])}
                                      for it in stream["items"]]}
    return {**stream, "modality": modality}


def list_streams(dataset: str, split: str) -> list[Path]:
    return sorted(stream_dir(dataset, split).glob("*.json"))


# ----------------------------------------------------------------------------- DisasterVQA
def post_time(image_path: str) -> dt.datetime | None:
    """Posting time from a MEDIC file name (..._YYYY-MM-DD_HH-MM...) or a tweet snowflake id."""
    name = image_path.split("/")[-1]
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})_(\d{2})-(\d{2})", name)
    if m:
        return dt.datetime(*map(int, m.groups()))
    m = re.match(r"(\d{17,19})_", name)
    if m:
        ms = (int(m.group(1)) >> 22) + 1288834974657
        return dt.datetime.fromtimestamp(ms / 1000, dt.UTC).replace(tzinfo=None, second=0, microsecond=0)
    return None


def _stem(question: str) -> str:
    return question.split("?")[0].strip() + "?"


def _answer_text(r: dict) -> str:
    a = r["groundtruth_answer"]
    if r.get("choices"):
        return ", ".join(r["choices"][x] for x in (a if isinstance(a, list) else [a]))
    return a[0] if isinstance(a, list) else str(a)


def _question_record(r: dict, item_id: str, time_str: str, step: int, n_steps: int) -> dict:
    gold = r["groundtruth_answer"]
    if r.get("choices"):
        letters = gold if isinstance(gold, list) else [gold]
        fmt = "mc_multi" if len(letters) > 1 else "mc"
        gold_out = letters if fmt == "mc_multi" else letters[0]
        accepted = [r["choices"][x] for x in letters]
    else:
        fmt = _FORMAT[r["question_type"]] if r["question_type"] != "Multiple-Choice" else "open"
        accepted = gold if isinstance(gold, list) else [gold]
        gold_out = accepted[0]
    return {
        "qa_id": r["question_id"],
        "question": f"About the photo posted {time_str} (item {item_id}): {r['question']}",
        "original": r["question"], "gold": gold_out, "accepted_answers": accepted,
        "options": r.get("choices"), "format": fmt, "qtype": r["question_type"],
        "evidence_scope": [item_id],
        "answerability": ["answerable" if t >= step else "not_yet" for t in range(1, n_steps + 1)],
    }


def build_disastervqa(split: str = "all", length: int = 20) -> list[dict]:
    """Non-overlapping streams of `length` timestamped photos of one disaster type, in posting order.

    The stream is made of length/block_size blocks (block_size = 10); each block contributes
    questions_per_block (= 5) questions about photos inside it. So a short stream (10 photos) has
    5 questions and a long stream (20 photos) has 10, spread over both halves. split='all' uses every
    photo of the dataset (files go to the pool folder 'len<length>'); 'dev'/'test' use the old splits.
    """
    from streamrag.data import get_dataset
    from streamrag.eval.splits import split_units

    cfg_all = load_yaml("streams")
    cfg = cfg_all["disastervqa"]
    ds = get_dataset("disastervqa")
    root = ds._annotations_path().parent
    by_img = collections.defaultdict(list)
    for r in ds.load():
        by_img[r["image_id"]].append(r)
    if split == "all":                                   # every photo of the dataset (no dev/test split)
        split_imgs, pool = set(by_img), f"len{length}"
    else:
        units = split_units("disastervqa", split)
        split_imgs = {o.meta["image_id"] for s in ds.to_streams()
                      if s.meta["split_key"] in units and s.meta["ordering"] == 0 for o in s.observations}
        pool = split
    B, n_q = cfg["block_size"], cfg["questions_per_block"]
    assert length % B == 0, f"length must be a multiple of {B}"
    streams = []
    for dtype in cfg["disaster_types"]:
        timed = sorted(((post_time(by_img[i][0]["image_path"]), i) for i in split_imgs
                        if by_img[i][0]["disaster_type"] == dtype and post_time(by_img[i][0]["image_path"])),
                       key=lambda x: (x[0], x[1]))
        start = 0
        while start + length <= len(timed):
            window = timed[start:start + length]
            sid = (f"dvqa-{dtype}-len{length}-{len(streams):03d}" if split == "all"
                   else f"dvqa-{dtype}-{split}-{len(streams):03d}")
            s = _make_stream(window, by_img, root, dtype, pool, sid, B, n_q, cfg, cfg_all["seed"])
            if s is None:
                start += 1            # rule: slide by one photo until a valid window is found
                continue
            streams.append(s)
            start += length           # non-overlapping streams
    return streams


def _make_stream(window, by_img, root, dtype, pool, sid, B, n_q, cfg, seed) -> dict | None:
    N = len(window)
    t0 = window[0][0]
    items, refs, item_of = [], {}, {}
    for step, (t, img) in enumerate(window, 1):
        r0 = by_img[img][0]
        eid = f"E{step:02d}"
        item_of[img] = (eid, step, t.strftime("%Y-%m-%d %H:%M UTC"))
        platform = "Twitter" if re.match(r"\d{17,19}_", r0["image_path"].split("/")[-1]) else "web"
        items.append({"item_id": eid, "step": step, "t": (t - t0).total_seconds(),
                      "time_str": t.strftime("%Y-%m-%d %H:%M UTC"),
                      "source": f"social media photo ({platform})", "text": "",
                      "frames": [{"path": str(root / r0["image_path"]), "t": (t - t0).total_seconds()}],
                      "provenance": {"dataset": "DisasterVQA", "image_id": img,
                                     "image_path": r0["image_path"],
                                     "dataset_source": r0["dataset_source"]}})
        refs[eid] = [f"{_stem(r['question'])} {_answer_text(r)}" for r in by_img[img]]

    # non-distinctive (question, answer) pairs: occur on too many photos of this window
    pair_count = collections.Counter((_stem(r["question"]).lower(), _answer_text(r).lower())
                                     for _, img in window for r in by_img[img])
    cand = lambda img: [r for r in by_img[img]
                        if pair_count[(_stem(r["question"]).lower(), _answer_text(r).lower())]
                        < cfg["nondistinctive_min_photos"]]
    rng = random.Random(f"{seed}-{sid}")
    questions = []
    for bi in range(N // B):
        block = window[bi * B:(bi + 1) * B]
        imgs = [img for _, img in block if cand(img)]
        rng.shuffle(imgs)
        picked, used = [], set()
        fmt_cycle = cfg["format_order"]
        k = 0
        while len(picked) < n_q and k < 4 * len(imgs) * len(fmt_cycle):
            want = fmt_cycle[k % len(fmt_cycle)]
            for img in imgs:
                if img in used:
                    continue
                rs = [r for r in cand(img) if _FORMAT[r["question_type"]] == want]
                if rs:
                    picked.append(rng.choice(sorted(rs, key=lambda r: r["question_id"])))
                    used.add(img)
                    break
            k += 1
        for img in imgs:                          # fill with any format if still short
            if len(picked) >= n_q:
                break
            if img not in used:
                picked.append(rng.choice(sorted(cand(img), key=lambda r: r["question_id"])))
                used.add(img)
        if len(picked) < n_q:
            return None
        for r in sorted(picked, key=lambda r: item_of[r["image_id"]][1]):
            eid, step, tstr = item_of[r["image_id"]]
            q = _question_record(r, eid, tstr, step, N)
            q["block"] = "AB"[bi] if N // B <= 2 else str(bi + 1)
            questions.append(q)

    stream = {"stream_id": sid, "dataset": "disastervqa", "split": pool, "disaster_type": dtype,
              "n_steps": N, "boundary_step": B if N // B > 1 else None, "block_size": B,
              "items": items, "reference_facts": refs, "questions": questions}
    body = json.dumps(stream, sort_keys=True).encode()
    stream["manifest"] = {
        "builder": "streamrag.data.streams.build_disastervqa", "version": load_yaml("streams")["version"],
        "config_sha256": hashlib.sha256(json.dumps(load_yaml("streams"), sort_keys=True).encode()).hexdigest()[:16],
        "dataset": {"name": "DisasterVQA", "zenodo_md5": "4a3576c78a5d71a556ecc081bcc2cd28"},
        "content_sha256": hashlib.sha256(body).hexdigest()[:16],
    }
    check_stream(stream)
    return stream


def check_stream(s: dict) -> None:
    """Invariants of §10.8 (raises AssertionError)."""
    N = s["n_steps"]
    B = s.get("block_size") or s.get("boundary_step") or N
    assert len(s["items"]) == N and [it["step"] for it in s["items"]] == list(range(1, N + 1))
    ts = [it["t"] for it in s["items"]]
    assert ts == sorted(ts), "items not chronological"
    ids = {it["item_id"] for it in s["items"]}
    per_block = collections.Counter(q["block"] for q in s["questions"])
    assert len(set(per_block.values())) == 1, f"unequal questions per block: {per_block}"
    for q in s["questions"]:
        assert set(q["evidence_scope"]) <= ids and len(q["answerability"]) == N
        bi = "AB".index(q["block"]) if q["block"] in "AB" else int(q["block"]) - 1
        assert all(a == "not_yet" for a in q["answerability"][:bi * B]), q["qa_id"]
        assert q["answerability"][(bi + 1) * B - 1] == "answerable", q["qa_id"]
        assert q["answerability"][-1] == "answerable", q["qa_id"]
    facts = " ".join(f for fs in s["reference_facts"].values() for f in fs)
    assert all(it["text"] == "" or it["text"] not in facts for it in s["items"])


def write_streams(streams: list[dict]) -> list[Path]:
    out = []
    for s in streams:
        d = stream_dir(s["dataset"], s["split"])
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"{s['stream_id']}.json"
        p.write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
        out.append(p)
    return out


def segment_stream(stream: dict, length: int | None) -> list[dict]:
    """Split a base stream into consecutive, independent evidence streams of `length` items
    (None/0 = whole stream). Each evidence stream is relabelled from the start: items E01..EN at
    steps 1..N, with the questions (text, evidence scope, answerability) and reference facts
    remapped to the new ids. The base item id/step are kept in `base_item_id` / `base_step`.
    Segments without questions are dropped.
    """
    n = len(stream["items"])
    length = length or n
    n_seg = -(-n // length)
    out = []
    for k, start in enumerate(range(0, n, length), 1):
        chunk = stream["items"][start:start + length]
        rename = {it["item_id"]: f"E{i:02d}" for i, it in enumerate(chunk, 1)}
        qs = [q for q in stream["questions"] if set(q["evidence_scope"]) <= set(rename)]
        if not qs:
            continue
        t0 = chunk[0]["t"]
        items = [{**it, "item_id": rename[it["item_id"]], "step": i, "t": it["t"] - t0,
                  "base_item_id": it["item_id"], "base_step": it["step"],
                  "provenance": {**it["provenance"], "base_item_id": it["item_id"]}}
                 for i, it in enumerate(chunk, 1)]
        questions = []
        for q in qs:
            text = q["question"]
            for old in q["evidence_scope"]:
                text = text.replace(f"(item {old})", f"(item {rename[old]})")
            questions.append({**q, "question": text, "evidence_scope": [rename[e] for e in q["evidence_scope"]],
                              "answerability": q["answerability"][start:start + len(chunk)],
                              "base_evidence_scope": q["evidence_scope"]})
        sid = stream["stream_id"] if n_seg == 1 else f"{stream['stream_id']}-s{k}of{n_seg}"
        out.append({**stream, "stream_id": sid, "parent_stream": stream["stream_id"], "items": items,
                    "questions": questions, "n_steps": len(items), "base_steps": [chunk[0]["step"], chunk[-1]["step"]],
                    "boundary_step": None,
                    "reference_facts": {rename[i]: stream["reference_facts"][i] for i in rename}})
    return out


def select_streams(streams: list[dict], n, method: str = "stratified", seed: int = 0,
                   ids: list[str] | None = None) -> list[dict]:
    """Choose the evaluation streams of an experiment (deterministic).

    stratified: round-robin over disaster types (most streams first), seeded order within a type
    random:     seeded sample;   list: exactly `ids`;   n = 'all' or None: every stream
    """
    if method == "list":
        by_id = {s["stream_id"]: s for s in streams}
        missing = [i for i in ids or [] if i not in by_id]
        assert not missing, f"unknown stream ids: {missing}"
        return [by_id[i] for i in ids]
    if n in (None, "all") or int(n) >= len(streams):
        return list(streams)
    n = int(n)
    rng = random.Random(seed)
    if method == "random":
        return sorted(rng.sample(streams, n), key=lambda s: s["stream_id"])
    groups = collections.defaultdict(list)
    for s in sorted(streams, key=lambda s: s["stream_id"]):
        groups[s["disaster_type"]].append(s)
    for g in groups.values():
        rng.shuffle(g)
    order = sorted(groups, key=lambda t: (-len(groups[t]), t))
    out = []
    while len(out) < n:
        for t in order:
            if groups[t] and len(out) < n:
                out.append(groups[t].pop(0))
    return out


# ----------------------------------------------------------------------------- M3-Bench-Robot
# One stream per robot video, cut at the latest ask time of its chosen questions. Items are
# consecutive windows (configs/streams.yaml m3bench.window_s, default 2 min): the keyframe at the
# window midpoint (JPG, extracted once) + every subtitle line of the window with its speaker. The
# chosen questions are answered from the memory after the item holding their ask time (answer_at: ask_time). Candidate questions are listed in a curation
# sheet (one CSV per video, configs/curation/m3bench/<video>.csv); a human tags the evidence source and keep/drop, and the
# builder reads the sheet back so only kept questions go into the streams.
CURATION_FIELDS = ["video", "qa_id", "ask_time", "ask_window", "types", "question", "gold", "reasoning_zh",
                   "in_stream", "nearby_keyframes", "nearby_dialogue", "evidence_source", "keep", "note"]
HUMAN_FIELDS = ("evidence_source", "keep", "note")
EVIDENCE_TAGS = ("frames", "dialogue", "both", "neither")
_KEEP = {"keep", "yes", "y", "1", "true"}
_DROP = {"drop", "no", "n", "0", "false"}
_SPEAKER = re.compile(r"^\s*([^:：]{1,30}?)\s*[:：]\s*(.+)$")
_SRC = "robot camera keyframe (middle of the {w}-min window) + dialogue heard in the window"
_SRC_FRAMES = "robot camera keyframe (middle of the {w}-min window)"


def mmss(s: float) -> str:
    s = int(s)                                     # truncate: a line at 1:59.5 is shown as 01:59
    h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m:02d}:{sec:02d}"


def hms_seconds(ts: str) -> float:
    from streamrag.data._io import hms_to_s
    return hms_to_s(ts)


def ask_seconds(q: dict) -> float:
    return hms_seconds(q["timestamp"])


def m3_root() -> Path:
    return PROCESSED_DIR / "streams" / load_yaml("streams")["version"] / "m3bench"


def m3_curation_path() -> Path:
    """Folder of curation sheets, one CSV per video: configs/curation/m3bench/<video>.csv."""
    from streamrag.config import CONFIG_DIR
    return CONFIG_DIR / "curation" / "m3bench"


def _rel(p: Path) -> str:
    """Path stored in stream files: relative to the data dir (portable to other machines) if possible."""
    try:
        return Path(p).relative_to(DATA_DIR).as_posix()
    except ValueError:
        return str(p)


def read_dialogue(srt: Path) -> list[dict]:
    """Subtitle lines as [{t, t_end, speaker, text}] ('Stella:Hello' -> speaker Stella)."""
    from streamrag.data._io import parse_srt
    out = []
    for s, e, text in parse_srt(Path(srt)):
        m = _SPEAKER.match(text)
        spk, txt = (m.group(1).strip(), m.group(2).strip()) if m and len(m.group(1).split()) <= 3 else ("", text)
        out.append({"t": round(s, 3), "t_end": round(e, 3), "speaker": spk, "text": txt})
    return out


def render_dialogue(lines: list[dict]) -> str:
    return "\n".join(f"[{mmss(l['t'])}] {l['speaker'] + ': ' if l['speaker'] else ''}{l['text']}" for l in lines)


def ensure_keyframes(video: Path, times: list[float], out_dir: Path, max_side: int, quality: int,
                     grab=None) -> dict[float, Path]:
    """JPG keyframe for each time (seconds), named t<seconds>.jpg. Existing files are reused, so the
    video is only needed the first time. `grab(video_path, times) -> [PIL images, in sorted order]`."""
    path = {t: out_dir / f"t{t:07.1f}.jpg" for t in times}
    need = sorted({t for t in times if not path[t].exists()})
    if need:
        if not Path(video).exists():
            raise FileNotFoundError(f"video {video} not found and {len(need)} keyframes not extracted yet")
        if grab is None:
            from streamrag.video.frames import frames_at as grab
        out_dir.mkdir(parents=True, exist_ok=True)
        for t, im in zip(need, grab(str(video), need)):
            im = im.convert("RGB")
            im.thumbnail((max_side, max_side))
            im.save(path[t], "JPEG", quality=quality)
    return path


def pick_m3_questions(qas: list[dict], n: int, key: str) -> list[dict]:
    """Seeded, stratified by M3 question type: round-robin over the types present (rarest first);
    a question counts for every type it carries. Returned in ask-time order."""
    pool = sorted(qas, key=lambda q: q["question_id"])
    random.Random(key).shuffle(pool)
    types = sorted({t for q in pool for t in q["type"]}, key=lambda t: (sum(t in q["type"] for q in pool), t))
    picked: list[dict] = []
    while len(picked) < min(n, len(pool)):
        for t in types:
            q = next((q for q in pool if q not in picked and t in q["type"]), None)
            if q is not None and len(picked) < n:
                picked.append(q)
    return sorted(picked, key=lambda q: (ask_seconds(q), q["question_id"]))


def read_curation(path: Path) -> dict[str, dict]:
    """qa_id -> row of the curation sheets ({} if there are none). `path` is the folder of per-video
    CSVs (every *.csv in it is read) or a single CSV. Validates the human columns."""
    path = Path(path)
    files = sorted(path.glob("*.csv")) if path.is_dir() else [path] if path.exists() else []
    rows = {}
    for p in files:
        rows.update(_read_curation_csv(p))
    return rows


def _read_curation_csv(path: Path) -> dict[str, dict]:
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            keep, ev = (r.get("keep") or "").strip().lower(), (r.get("evidence_source") or "").strip().lower()
            if keep and keep not in _KEEP | _DROP:
                raise ValueError(f"{path}: {r['qa_id']}: keep must be keep/drop (or empty), not {r['keep']!r}")
            if ev and ev not in EVIDENCE_TAGS:
                raise ValueError(f"{path}: {r['qa_id']}: evidence_source must be one of {EVIDENCE_TAGS}, "
                                 f"not {r['evidence_source']!r}")
            rows[r["qa_id"]] = r
    return rows


# Generated, stream-grounded questions (configs/curation/m3bench/generated/<video>.csv; rules in GUIDE.md
# there). A stream holds `questions_per_stream` questions: every kept original first, then generated ones
# marked verified=yes and keep=keep, chosen deterministically (one unanswerable control always; then the
# least-used question type, then the evidence age farthest from those already chosen, then gen_id).
GEN_FIELDS = ["gen_id", "type", "question", "gold", "evidence_items", "evidence_time", "ask_time",
              "evidence_age_min", "why", "verified", "keep"]
GEN_TYPES = ("stable_fact", "time_anchored", "state_change", "count_across_items", "temporal_order", "unanswerable")
_MMSS = re.compile(r"^\d{1,3}:[0-5]\d$")


def m3_generated_path(curation: Path | None = None) -> Path:
    """Folder of generated-question sheets: <curation folder>/generated/<video>.csv."""
    return Path(curation or m3_curation_path()) / "generated"


def read_generated(path: Path, window_s: float | None = None) -> list[dict]:
    """Rows of one generated-question sheet ([] if missing), validated. Times must be mm:ss. With
    window_s, every row (chosen or not) is also checked against the item grid: evidence items lie at or
    before the ask item, and evidence_time falls in one of them."""
    path = Path(path)
    if not path.exists():
        return []
    rows = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            r = {k: (v or "").strip() for k, v in r.items() if k}
            gid = r.get("gen_id") or "?"
            if r.get("type") not in GEN_TYPES:
                raise ValueError(f"{path}: {gid}: type must be one of {GEN_TYPES}, not {r.get('type')!r}")
            for col in ("ask_time", "evidence_time"):
                if r.get(col) and not _MMSS.match(r[col]):
                    raise ValueError(f"{path}: {gid}: {col} must be mm:ss, not {r[col]!r} "
                                     f"(Excel turns 37:14 into 37:14:00)")
            if not r.get("ask_time"):
                raise ValueError(f"{path}: {gid}: ask_time is empty")
            ev = [e.strip() for e in r.get("evidence_items", "").split(";") if e.strip()]
            if (r["type"] == "unanswerable") != (not ev):
                raise ValueError(f"{path}: {gid}: evidence_items must be empty exactly for unanswerable questions")
            if ev and not r.get("evidence_time"):
                raise ValueError(f"{path}: {gid}: evidence_time is empty")
            for col, ok in (("verified", _KEEP | _DROP), ("keep", _KEEP | _DROP)):
                if r.get(col) and r[col].lower() not in ok:
                    raise ValueError(f"{path}: {gid}: {col} must be yes/no or keep/drop (or empty), not {r[col]!r}")
            if window_s and ev:
                ask_step = _window_index(hms_seconds(r["ask_time"]), window_s) + 1
                steps = [int(e[1:]) if re.fullmatch(r"E\d+", e) else 0 for e in ev]
                if min(steps) < 1 or max(steps) > ask_step:
                    raise ValueError(f"{path}: {gid}: evidence_items {ev} not all before the ask item E{ask_step:02d}")
                t = hms_seconds(r["evidence_time"])
                if not any((k - 1) * window_s <= t <= k * window_s for k in steps):
                    raise ValueError(f"{path}: {gid}: evidence_time {r['evidence_time']} is not inside any of {ev}")
            rows.append({**r, "evidence_items": ev})
    ids = [r["gen_id"] for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError(f"{path}: duplicate gen_id")
    return rows


def _gen_age(r: dict) -> float | None:
    return round((hms_seconds(r["ask_time"]) - hms_seconds(r["evidence_time"])) / 60, 1) if r["evidence_items"] else None


def choose_generated(rows: list[dict], slots: int) -> list[dict]:
    """Verified + kept rows, deterministic: the first unanswerable control always (even with no slot
    left), then up to `slots` in total by least-used type, farthest evidence age, gen_id."""
    pool = sorted((r for r in rows if r.get("verified", "").lower() in _KEEP and r.get("keep", "").lower() in _KEEP),
                  key=lambda r: r["gen_id"])
    control = next((r for r in pool if r["type"] == "unanswerable"), None)
    picked = [control] if control else []
    rest = [r for r in pool if r is not control]
    while rest and len(picked) < slots:
        ages = [_gen_age(p) for p in picked if _gen_age(p) is not None]
        def rank(r):
            used = sum(p["type"] == r["type"] for p in picked)
            a = _gen_age(r)
            spread = min((abs(a - x) for x in ages), default=float("inf")) if a is not None else 0.0
            return (used, -spread)
        best = min(rest, key=rank)                    # min() keeps the first (lowest gen_id) on ties
        picked.append(best)
        rest.remove(best)
    return picked


def choose_m3_questions(qas: list[dict], decisions: dict[str, dict], n: int, key: str) -> list[dict]:
    """If any question of the video is marked keep, choose only among kept ones; otherwise among
    all questions not marked drop."""
    mark = {q["question_id"]: (decisions.get(q["question_id"], {}).get("keep") or "").strip().lower() for q in qas}
    kept = [q for q in qas if mark[q["question_id"]] in _KEEP]
    return pick_m3_questions(kept or [q for q in qas if mark[q["question_id"]] not in _DROP], n, key)


def _windows(t_end: float, W: float) -> list[tuple[float, float]]:
    out, lo = [], 0.0
    while lo < t_end:
        out.append((lo, min(lo + W, t_end)))
        lo += W
    return out


def _window_index(ask: float, W: float) -> int:
    """0-based window holding the ask time (an ask time exactly on a boundary closes the earlier window)."""
    return max(0, int(-(-ask // W)) - 1)


def _m3_question(q: dict, items: list[dict], W: float, decision: dict) -> dict:
    ask = ask_seconds(q)
    N = len(items)
    step = min(_window_index(ask, W) + 1, N)
    ev = (decision.get("evidence_source") or "").strip().lower() or None
    return {"qa_id": q["question_id"], "question": f"(Asked at {mmss(ask)} of the video) {q['question']}",
            "original": q["question"], "gold": q["answer"], "accepted_answers": [q["answer"]], "options": None,
            "format": "open", "qtype": "; ".join(q["type"]), "m3_types": list(q["type"]),
            "ask_time": mmss(ask), "ask_s": ask, "ask_item": items[step - 1]["item_id"],
            "evidence_scope": [it["item_id"] for it in items[:step]],    # evidence lies somewhere before the ask time
            "evidence_source": ev, "reasoning_zh": q.get("reasoning"), "block": "A", "set": "m3",
            "answerability": ["answerable" if k >= step else "not_yet" for k in range(1, N + 1)]}


def _gen_question(vid: str, r: dict, items: list[dict], W: float) -> dict:
    """A generated question. Its gold is visible in the keyframes of `evidence_items`; evidence age =
    ask time - evidence_time (the keyframe of the oldest item the answer still needs)."""
    ask = hms_seconds(r["ask_time"])
    N = len(items)
    step = min(_window_index(ask, W) + 1, N)
    scope = [it["item_id"] for it in items[:step]]
    if not set(r["evidence_items"]) <= set(scope):
        raise ValueError(f"{vid} {r['gen_id']}: evidence_items {r['evidence_items']} not all before the ask item {scope[-1]}")
    unans = r["type"] == "unanswerable"
    return {"qa_id": f"{vid}_{r['gen_id']}", "question": f"(Asked at {mmss(ask)} of the video) {r['question']}",
            "original": r["question"], "gold": r["gold"], "accepted_answers": [r["gold"]], "options": None,
            "format": "open", "qtype": r["type"], "m3_types": [], "ask_time": mmss(ask), "ask_s": ask,
            "ask_item": scope[-1], "evidence_scope": scope, "evidence_items": r["evidence_items"],
            "evidence_time": r.get("evidence_time") or None, "evidence_age_min": _gen_age(r),
            "evidence_source": "neither" if unans else "frames", "block": "A", "set": "generated",
            "answerability": ["unanswerable"] * N if unans
                             else ["answerable" if k >= step else "not_yet" for k in range(1, N + 1)]}


def _make_m3_stream(vid: str, chosen: list[dict], dialogue: list[dict], video: Path, cfg: dict,
                    decisions: dict, seed, grab=None, generated: list[dict] = ()) -> dict:
    W = float(cfg["window_s"])
    t_end = max([ask_seconds(q) for q in chosen] + [hms_seconds(r["ask_time"]) for r in generated])
    wins = _windows(t_end, W)
    mids = [round((lo + hi) / 2, 1) for lo, hi in wins]
    kf = ensure_keyframes(video, mids, m3_root() / "frames" / vid, cfg["keyframe_max_side"],
                          cfg["keyframe_quality"], grab)
    w_min = f"{W / 60:g}"
    items = []
    for k, ((lo, hi), mid) in enumerate(zip(wins, mids), 1):
        last = k == len(wins)
        lines = [l for l in dialogue if lo <= l["t"] < hi or (last and l["t"] == hi)]
        items.append({"item_id": f"E{k:02d}", "step": k, "t": lo, "t_end": hi,
                      "time_str": f"{mmss(lo)}-{mmss(hi)} of the video",
                      "source": _SRC.format(w=w_min), "source_frames_only": _SRC_FRAMES.format(w=w_min),
                      "text": ("Dialogue heard in this window:\n" + render_dialogue(lines)) if lines
                              else "(no speech in this window)",
                      "dialogue": lines,
                      "frames": [{"path": _rel(kf[mid]), "t": mid}],
                      "provenance": {"dataset": "M3-Bench-Robot", "video": vid, "window": [lo, hi],
                                     "keyframe_t": mid}})
    questions = [_m3_question(q, items, W, decisions.get(q["question_id"], {})) for q in chosen]
    questions = sorted(questions + [_gen_question(vid, r, items, W) for r in generated],
                       key=lambda q: (q["ask_s"], q["set"] != "m3", q["qa_id"]))
    stream = {"stream_id": f"m3r-{vid}", "dataset": "m3bench", "split": f"w{int(W)}", "video": vid,
              "modality": "frames+dialogue", "window_s": W, "t_end": t_end, "n_steps": len(items),
              "boundary_step": None, "block_size": len(items), "items": items,
              "reference_facts": {it["item_id"]: [] for it in items}, "questions": questions}
    body = json.dumps(stream, sort_keys=True).encode()
    stream["manifest"] = {
        "builder": "streamrag.data.streams.build_m3bench", "version": load_yaml("streams")["version"],
        "config_sha256": hashlib.sha256(json.dumps({"seed": seed, **cfg}, sort_keys=True).encode()).hexdigest()[:16],
        "dataset": {"name": "M3-Bench-Robot", "annotations": "m3-agent data/annotations/robot.json"},
        "content_sha256": hashlib.sha256(body).hexdigest()[:16],
    }
    check_m3_stream(stream)
    return stream


def check_m3_stream(s: dict) -> None:
    """Invariants of an M3-Bench stream (raises AssertionError)."""
    N = s["n_steps"]
    assert len(s["items"]) == N and [it["step"] for it in s["items"]] == list(range(1, N + 1))
    assert all(a["t_end"] == b["t"] for a, b in zip(s["items"], s["items"][1:])), "windows not contiguous"
    assert s["items"][-1]["t_end"] == s["t_end"]
    ids = [it["item_id"] for it in s["items"]]
    for it in s["items"]:
        assert len(it["frames"]) == 1 and it["t"] <= it["frames"][0]["t"] <= it["t_end"]
        assert all(it["t"] <= l["t"] <= it["t_end"] for l in it["dialogue"])
    assert len({q["qa_id"] for q in s["questions"]}) == len(s["questions"]), "duplicate qa_id"
    for q in s["questions"]:
        ok = {"answerable"} if q.get("qtype") != "unanswerable" else {"unanswerable"}
        assert q["ask_s"] <= s["t_end"] and q["answerability"][-1] in ok, q["qa_id"]
        assert q["evidence_scope"] == ids[:len(q["evidence_scope"])] and q["ask_item"] == q["evidence_scope"][-1]
        assert set(q.get("evidence_items") or []) <= set(q["evidence_scope"]), q["qa_id"]


def _curation_rows(vid: str, qas: list[dict], chosen: list[dict], dialogue: list[dict], video: Path,
                   cfg: dict, decisions: dict, grab=None) -> list[dict]:
    """One row per candidate question, with the keyframes of the ask window (midpoint up to the ask
    time) and of the two windows before it, and the dialogue from the previous window's start up to
    the ask time."""
    W = float(cfg["window_s"])
    in_stream = {q["question_id"] for q in chosen}
    rows = []
    for q in sorted(qas, key=lambda q: (ask_seconds(q), q["question_id"])):
        ask = ask_seconds(q)
        k = _window_index(ask, W)
        mids = [round(j * W + W / 2, 1) for j in range(max(0, k - 2), k)] + [round((k * W + ask) / 2, 1)]
        kf = ensure_keyframes(video, mids, m3_root() / "frames" / vid, cfg["keyframe_max_side"],
                              cfg["keyframe_quality"], grab)
        lines = [l for l in dialogue if max(0.0, (k - 1) * W) <= l["t"] <= ask]
        prev = decisions.get(q["question_id"], {})
        rows.append({"video": vid, "qa_id": q["question_id"], "ask_time": mmss(ask),
                     "ask_window": f"E{k + 1:02d} ({mmss(k * W)}-{mmss(min((k + 1) * W, ask))})",
                     "types": "; ".join(q["type"]), "question": q["question"], "gold": q["answer"],
                     "reasoning_zh": q.get("reasoning", ""),
                     "in_stream": "yes" if q["question_id"] in in_stream else "",
                     "nearby_keyframes": " ".join(f"{mmss(t)}={_rel(kf[t])}" for t in mids),
                     "nearby_dialogue": render_dialogue(lines),
                     **{f: prev.get(f, "") for f in HUMAN_FIELDS}})
    return rows


def write_m3_curation(rows: list[dict], cur_dir: Path, md_path: Path) -> None:
    """Write one CSV per rebuilt video to `cur_dir`/<video>.csv (the editable sheets) and a markdown
    view of all sheets with the keyframes. CSVs of videos not in `rows` are left untouched, so a
    partial build never loses someone's tags; human columns of rebuilt videos are carried over by
    _curation_rows."""
    cur_dir, md_path = Path(cur_dir), Path(md_path)
    cur_dir.mkdir(parents=True, exist_ok=True)
    order = lambda r: (r["video"], hms_seconds(r["ask_time"]), r["qa_id"])
    for vid in sorted({r["video"] for r in rows}):
        with (cur_dir / f"{vid}.csv").open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=CURATION_FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted((r for r in rows if r["video"] == vid), key=order))
    done = {r["video"] for r in rows}
    old = [r for r in read_curation(cur_dir).values() if r["video"] not in done]
    allrows = sorted(old + rows, key=order)
    L = ["# M3-Bench-Robot question curation", "",
         f"Edit the CSVs, not this file: `configs/curation/{cur_dir.name}/<video>.csv`. For each question fill",
         "`evidence_source` = frames / dialogue / both / neither (where the answer can be found before the ask time)",
         "and `keep` = keep / drop, then rerun `python scripts/build_streams.py m3bench`.",
         "If any question of a video is marked keep, the stream uses only kept questions (up to 5, stratified by",
         "type); otherwise all questions not marked drop are candidates. `in_stream` = chosen by the last build.", "",
         "Each question is answered from the memory right after the 2-minute item that contains its ask time, so",
         "the memory may include up to one window after the ask time: drop questions answered or changed right after it.", ""]
    for vid in sorted({r["video"] for r in allrows}):
        vr = [r for r in allrows if r["video"] == vid]
        L += [f"## {vid}", "", "| qa_id | ask | types | in stream | evidence | keep |", "|---|---|---|---|---|---|"]
        L += [f"| {r['qa_id']} | {r['ask_time']} | {r['types']} | {r['in_stream']} | {r['evidence_source']} | "
              f"{r['keep']} |" for r in vr]
        L.append("")
        for r in vr:
            L += [f"### {r['qa_id']} — asked at {r['ask_time']} (window {r['ask_window']})", "",
                  f"- **Q:** {r['question']}", f"- **Gold:** {r['gold']}", f"- **Types:** {r['types']}",
                  f"- **Annotator reasoning (zh):** {r['reasoning_zh']}",
                  f"- **In stream:** {r['in_stream'] or 'no'} | **evidence_source:** {r['evidence_source'] or '—'} | "
                  f"**keep:** {r['keep'] or '—'}", ""]
            kvs = [kv.split("=", 1) for kv in r["nearby_keyframes"].split()]
            for t, p in kvs:
                full = Path(p) if Path(p).is_absolute() else DATA_DIR / p
                try:
                    src = Path(os.path.relpath(full, md_path.parent)).as_posix()
                except ValueError:
                    src = full.as_posix()
                L.append(f'<img src="{src}" width="280" title="{t}">')
            L += ["", "Keyframes at " + ", ".join(t for t, _ in kvs), "",
                  "<details><summary>Dialogue from the previous window up to the ask time</summary>", "", "```",
                  r["nearby_dialogue"] or "(none)", "```", "", "</details>", ""]
    md_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text("\n".join(L) + "\n", encoding="utf-8")


def build_m3bench(videos: list[str] | None = None, window_s: float | None = None, n_questions: int | None = None,
                  curation: Path | None = None, grab=None, write_sheet: bool = True) -> list[dict]:
    """One stream per video (default: configs/streams.yaml m3bench.videos); also refreshes the
    curation sheet. A video whose .mp4 is missing and whose keyframes are not extracted yet is skipped
    with a message."""
    cfg_all = load_yaml("streams")
    cfg = {**cfg_all["m3bench"]}
    if window_s:
        cfg["window_s"] = window_s
    n = n_questions or cfg["questions_per_stream"]
    raw = RAW_DIR / "m3bench"
    data = json.loads((raw / "robot.json").read_text(encoding="utf-8"))
    curation = Path(curation) if curation else m3_curation_path()
    decisions = read_curation(curation)
    streams, rows = [], []
    for vid in videos or cfg["videos"]:
        if vid not in data:
            raise SystemExit(f"unknown M3-Bench robot video '{vid}'")
        qas = data[vid]["qa_list"]
        srt = raw / "subtitles" / "robot" / f"{vid}.srt"
        dialogue = read_dialogue(srt) if srt.exists() else []
        if not dialogue:
            print(f"[m3bench] warning: no subtitles for {vid} ({srt})")
        kept = [q for q in qas if (decisions.get(q["question_id"], {}).get("keep") or "").strip().lower() in _KEEP]
        # all kept originals (no cap); an uncurated video falls back to a seeded stratified pick of n
        chosen = (sorted(kept, key=lambda q: (ask_seconds(q), q["question_id"])) if kept
                  else choose_m3_questions(qas, decisions, n, f"{cfg_all['seed']}-m3r-{vid}"))
        gen = choose_generated(read_generated(m3_generated_path(curation) / f"{vid}.csv", float(cfg["window_s"])), n - len(chosen))
        if len(chosen) + len(gen) < n:
            print(f"[m3bench] warning: {vid}: only {len(chosen)} original + {len(gen)} generated questions "
                  f"(wanted {n})")
        if not chosen and not gen:
            continue
        video = raw / "videos" / "robot" / f"{vid}.mp4"
        try:
            s = _make_m3_stream(vid, chosen, dialogue, video, cfg, decisions, cfg_all["seed"], grab, gen)
            rows += _curation_rows(vid, qas, chosen, dialogue, video, cfg, decisions, grab)
        except FileNotFoundError as e:
            print(f"[m3bench] skipping {vid}: {e}")
            continue
        streams.append(s)
    if write_sheet and rows:
        write_m3_curation(rows, curation, m3_root() / "curation.md")
    return streams
