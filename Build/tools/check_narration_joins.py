"""Check the joins in a brief recorded in chunks by generate_tree_narration.mjs.

A chunked brief is several ElevenLabs segments joined into one MP3. Its sidecar JSON
(<id>.joins.json, written to the generator's segment cache, Build/tools/.narration-cache/<id>/) gives the time of each join, the pause target and the
pause threshold the generator used. For each join this reports:

- the largest sample-to-sample jump within 10 ms of the join, against the same measure over the
  whole file (a click shows as an outlier);
- the pause at the join, against the target.

It exits non-zero if any join has a jump above the file's 99.9th percentile, or a pause more than
25% away from the target.

Run:
    python Build/tools/check_narration_joins.py cft-website/audio/tree/<id>.mp3
    python Build/tools/check_narration_joins.py <file.mp3> --joins <sidecar.json>
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

WINDOW = 0.010
FRAME = 0.010
MIN_SOUND_FRAMES = 3
PAUSE_TOLERANCE = 0.25
JUMP_PERCENTILE = 99.9
CACHE = Path(__file__).resolve().parent / ".narration-cache"


def default_sidecar(mp3: Path, cache: Path = CACHE) -> Path:
    """Where the generator writes a brief's sidecar: <cache>/<id>/<id>.joins.json."""
    return cache / mp3.stem / f"{mp3.stem}.joins.json"


def decode(mp3: Path, rate: int) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(rate), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768.0


def frame_levels(x: np.ndarray, rate: int) -> np.ndarray:
    w = round(rate * FRAME)
    n = len(x) // w
    return 10 * np.log10((x[: n * w].reshape(n, w) ** 2).mean(1) + 1e-12)


def pause_at(levels: np.ndarray, t: float, threshold: float) -> float:
    """Seconds of pause around time t: frames at or below the threshold, ended on each side by
    MIN_SOUND_FRAMES frames of sound in a row. Zero when the join itself is not in a pause."""
    loud = levels > threshold
    f = min(int(t / FRAME), len(loud) - 1)
    if loud[f]:
        return 0.0

    def edge(step: int) -> int:
        i = f
        while 0 <= i + step < len(loud):
            nxt = i + step
            run = loud[nxt: nxt + MIN_SOUND_FRAMES] if step > 0 else loud[max(0, nxt - MIN_SOUND_FRAMES + 1): nxt + 1]
            if len(run) == MIN_SOUND_FRAMES and run.all():
                return i
            i = nxt
        return i

    return (edge(1) - edge(-1) + 1) * FRAME


def check(mp3: Path, sidecar: dict) -> tuple[list[dict], float, float]:
    rate = int(sidecar["sample_rate"])
    x = decode(mp3, rate)
    jumps = np.abs(np.diff(x))
    limit = float(np.percentile(jumps, JUMP_PERCENTILE))
    file_max = float(jumps.max())
    levels = frame_levels(x, rate)
    target = float(sidecar["pause_target"])
    half = round(rate * WINDOW)
    rows = []
    for k, j in enumerate(sidecar["joins"], 1):
        c = round(j["at"] * rate)
        local = float(jumps[max(0, c - half): c + half].max())
        pause = pause_at(levels, j["at"], float(j["threshold_db"]))
        rows.append({"join": k, "at": j["at"], "jump": local, "pause": pause,
                     "click": local > limit, "pause_off": abs(pause - target) > PAUSE_TOLERANCE * target})
    return rows, limit, file_max


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("mp3", type=Path)
    ap.add_argument("--joins", type=Path, help="sidecar JSON (default: Build/tools/.narration-cache/<id>/<id>.joins.json)")
    args = ap.parse_args(argv)
    side_path = args.joins or default_sidecar(args.mp3)
    sidecar = json.loads(side_path.read_text(encoding="utf-8"))
    rows, limit, file_max = check(args.mp3, sidecar)
    target = float(sidecar["pause_target"])
    print(f"{args.mp3.name}: {len(rows)} joins; whole file: largest jump {file_max:.4f}, 99.9th percentile {limit:.4f}; "
          f"pause target {target:.2f} s (+/-{PAUSE_TOLERANCE:.0%})")
    bad = 0
    for r in rows:
        verdict = []
        if r["click"]:
            verdict.append("CLICK")
        if r["pause_off"]:
            verdict.append("PAUSE OFF TARGET")
        bad += bool(verdict)
        print(f"  join {r['join']} at {r['at']:.3f} s: jump {r['jump']:.4f} ({r['jump'] / limit:.2f}x the 99.9th percentile), "
              f"pause {r['pause']:.2f} s ({(r['pause'] - target) / target:+.0%}) {' '.join(verdict) or 'ok'}")
    print("all joins pass" if not bad else f"{bad} join(s) fail")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
