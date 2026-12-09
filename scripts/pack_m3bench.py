"""Zip the M3-Bench stream files and the keyframes they use (no videos) for the GPU machine.

  python scripts/pack_m3bench.py                 # -> data/processed/m3bench_streams_w120.zip
  python scripts/pack_m3bench.py --window 120 --out m3.zip

Paths inside the zip are relative to the data directory, so on the other machine unzip into its
data/ folder (keyframe paths in the stream files are stored relative to data/ too):
  unzip -o m3bench_streams_w120.zip -d data                         # Linux
  Expand-Archive m3bench_streams_w120.zip -DestinationPath data -Force   # Windows PowerShell
"""
from __future__ import annotations

import argparse
import zipfile
from pathlib import Path

from streamrag.config import DATA_DIR, PROCESSED_DIR, load_yaml
from streamrag.data.streams import load_stream, m3_curation_path, stream_dir


def pack(window: int, out: Path) -> tuple[Path, int, int]:
    sdir = stream_dir("m3bench", f"w{window}")
    files = sorted(sdir.glob("*.json"))
    if not files:
        raise SystemExit(f"no streams in {sdir}; run: python scripts/build_streams.py m3bench")
    frames = set()
    for p in files:
        for it in load_stream(p)["items"]:
            for f in it["frames"]:
                fp = Path(f["path"])
                if not fp.exists():
                    raise SystemExit(f"{p.name}: keyframe missing: {fp}")
                frames.add(fp)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for fp in files + sorted(frames):
            z.write(fp, fp.relative_to(DATA_DIR).as_posix())
        cur = m3_curation_path()
        for c in sorted(cur.glob("*.csv")) if cur.is_dir() else []:    # provenance only; streams already apply it
            z.write(c, f"processed/streams/{load_yaml('streams')['version']}/m3bench/curation/{c.name}")
    return out, len(files), len(frames)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--window", type=int, default=None, help="window seconds of the stream pool (default: config)")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    w = a.window or int(load_yaml("streams")["m3bench"]["window_s"])
    out, n_s, n_f = pack(w, a.out or PROCESSED_DIR / f"m3bench_streams_w{w}.zip")
    print(f"{n_s} streams + {n_f} keyframes -> {out} ({out.stat().st_size / 1e6:.1f} MB)")
