"""Check one recorded narration chunk against its voice's reference loudness and pitch.

An ElevenLabs generation can drop at random into a quiet, low register (Tertullian's brief,
2026-11-28: one chunk fell about 11 dB and 20 Hz below the other two). This measures a chunk's
integrated loudness (ffmpeg ebur128), its true peak and its median F0 (parselmouth, pitch floor
75 Hz, ceiling 400 Hz) and compares them with the voice's reference in
tree-narration-voice-references.json. It prints one JSON object and exits:

- 0 when the chunk passes, or when the voice has no reference (reported, not gated);
- 1 when the chunk is more than LUFS_DROP_DB below the reference loudness, or its median F0 more
  than F0_DROP below the reference pitch;
- 2 on a usage or decoding error.

`score` is the distance from the reference: the absolute loudness and F0 deviations, each divided
by its threshold, added. The generator keeps the passing attempt with the lowest score.

With --per-minute the file is a whole brief recorded in one piece. Each minute is measured and
judged on its own (a last stretch shorter than MIN_WINDOW_SECONDS joins the minute before it),
under `minutes`. The brief passes only when every minute passes; its `score` is its worst
minute's, and its `reasons` name each failing minute. The whole-file measures are reported too.

Run:
    python Build/tools/check_narration_chunk.py <chunk.pcm|chunk.wav|any audio> --voice-id <id>
    python Build/tools/check_narration_chunk.py <file.mp3> --voice-id <id> --start 0 --end 149.7
    python Build/tools/check_narration_chunk.py <brief.pcm|brief.mp3> --voice-id <id> --per-minute

A .pcm or .raw file is read as 16-bit little-endian mono at --rate (default 44100).
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

REFERENCES = Path(__file__).resolve().parent / "tree-narration-voice-references.json"
LUFS_DROP_DB = 4.0
F0_DROP = 0.10
PITCH_FLOOR = 75.0
PITCH_CEILING = 400.0
PCM_SUFFIXES = {".pcm", ".raw"}
WINDOW_SECONDS = 60.0
MIN_WINDOW_SECONDS = 20.0


def load_references(path: Path = REFERENCES) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))["voices"]


def decode(src: Path, rate: int, start: float | None = None, end: float | None = None) -> tuple[np.ndarray, int]:
    """Mono float samples from -1 to 1, at `rate` for raw PCM and at the file's own rate otherwise."""
    args = ["ffmpeg", "-nostdin", "-v", "error"]
    if src.suffix.lower() in PCM_SUFFIXES:
        args += ["-f", "s16le", "-ar", str(rate), "-ac", "1"]
    if start is not None:
        args += ["-ss", str(start)]
    if end is not None:
        args += ["-to", str(end)]
    out_rate = rate if src.suffix.lower() in PCM_SUFFIXES else probe_rate(src)
    args += ["-i", str(src), "-f", "s16le", "-ac", "1", "-ar", str(out_rate), "-"]
    raw = subprocess.run(args, check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768.0, out_rate


def probe_rate(src: Path) -> int:
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=sample_rate",
                          "-of", "csv=p=0", str(src)], check=True, capture_output=True, text=True).stdout
    return int(out.strip().splitlines()[0])


def loudness(x: np.ndarray, rate: int) -> tuple[float, float]:
    """Integrated loudness (LUFS) and true peak (dBTP) of mono samples, from ffmpeg ebur128's summary."""
    pcm = (np.clip(x, -1, 32767 / 32768) * 32768).astype("<i2").tobytes()
    err = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "pipe:0",
                          "-af", "ebur128=peak=true", "-f", "null", "-"], input=pcm, capture_output=True, check=True).stderr.decode()
    summary = err[err.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", summary)
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    if not i or not tp:
        raise RuntimeError("ffmpeg ebur128 printed no summary")
    return float(i.group(1)), float(tp.group(1))


def median_f0(x: np.ndarray, rate: int) -> float | None:
    import parselmouth

    pitch = parselmouth.Sound(x, sampling_frequency=rate).to_pitch(time_step=0.01, pitch_floor=PITCH_FLOOR, pitch_ceiling=PITCH_CEILING)
    f = pitch.selected_array["frequency"]
    f = f[f > 0]
    return float(np.median(f)) if len(f) else None


def judge(lufs: float, f0: float | None, ref: dict | None) -> dict:
    """The verdict on a chunk's measures against a voice reference (None: reported, not gated)."""
    if ref is None:
        return {"gated": False, "pass": None, "score": None, "lufs_delta": None, "f0_delta_pct": None, "reasons": ["no reference for this voice"]}
    d_lufs = lufs - ref["integrated_lufs"]
    f0_limit = F0_DROP * ref["median_f0_hz"]
    d_f0 = (f0 if f0 is not None else 0.0) - ref["median_f0_hz"]
    reasons = []
    if d_lufs < -LUFS_DROP_DB:
        reasons.append(f"loudness {d_lufs:+.1f} dB from the reference, below the {LUFS_DROP_DB:.0f} dB limit")
    if f0 is None:
        reasons.append("no voiced frames")
    elif d_f0 < -f0_limit:
        reasons.append(f"median F0 {d_f0 / ref['median_f0_hz']:+.1%} from the reference, below the {F0_DROP:.0%} limit")
    return {"gated": True, "pass": not reasons, "score": round(abs(d_lufs) / LUFS_DROP_DB + abs(d_f0) / f0_limit, 4),
            "lufs_delta": round(d_lufs, 2), "f0_delta_pct": round(100 * d_f0 / ref["median_f0_hz"], 2), "reasons": reasons}


def minute_windows(seconds: float, window: float = WINDOW_SECONDS, min_window: float = MIN_WINDOW_SECONDS) -> list[tuple[float, float]]:
    """(start, end) of each minute; a last stretch shorter than min_window joins the minute before it."""
    out = []
    t = 0.0
    while t < seconds:
        out.append((t, min(seconds, t + window)))
        t += window
    if len(out) > 1 and out[-1][1] - out[-1][0] < min_window:
        out[-2] = (out[-2][0], out[-1][1])
        out.pop()
    return out


def fmt_time(t: float) -> str:
    m, sec = divmod(int(round(t)), 60)
    return f"{m}:{sec:02d}"


def per_minute(x: np.ndarray, rate: int, ref: dict | None) -> dict:
    """Each minute measured and judged; the brief passes only when every minute does."""
    minutes = []
    for n, (a, b) in enumerate(minute_windows(len(x) / rate), 1):
        seg = x[int(round(a * rate)):int(round(b * rate))]
        lufs, true_peak = loudness(seg, rate)
        f0 = median_f0(seg, rate)
        row = {"minute": n, "start": round(a, 3), "end": round(b, 3), "lufs": lufs, "true_peak_dbtp": true_peak,
               "f0_median_hz": None if f0 is None else round(f0, 1)}
        row.update(judge(lufs, f0, ref))
        minutes.append(row)
    if ref is None:
        return {"gated": False, "pass": None, "score": None, "reasons": ["no reference for this voice"], "minutes": minutes}
    failing = [m for m in minutes if not m["pass"]]
    return {"gated": True, "pass": not failing, "score": max(m["score"] for m in minutes),
            "reasons": [f"minute {m['minute']} ({fmt_time(m['start'])}-{fmt_time(m['end'])}): {r}" for m in failing for r in m["reasons"]],
            "minutes": minutes}


def check(src: Path, voice_id: str, *, rate: int = 44100, start: float | None = None, end: float | None = None,
          references: dict | None = None, by_minute: bool = False) -> dict:
    refs = load_references() if references is None else references
    ref = refs.get(voice_id)
    x, sr = decode(src, rate, start, end)
    if len(x) == 0:
        raise RuntimeError(f"{src}: no audio decoded")
    lufs, true_peak = loudness(x, sr)
    f0 = median_f0(x, sr)
    out = {"file": str(src), "voice_id": voice_id, "seconds": round(len(x) / sr, 3), "lufs": lufs, "true_peak_dbtp": true_peak,
           "f0_median_hz": None if f0 is None else round(f0, 1),
           "reference": None if ref is None else {"integrated_lufs": ref["integrated_lufs"], "median_f0_hz": ref["median_f0_hz"]},
           "thresholds": {"lufs_drop_db": LUFS_DROP_DB, "f0_drop": F0_DROP}}
    whole = judge(lufs, f0, ref)
    if by_minute:
        out.update({"lufs_delta": whole["lufs_delta"], "f0_delta_pct": whole["f0_delta_pct"]})
        out.update(per_minute(x, sr, ref))
    else:
        out.update(whole)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("chunk", type=Path)
    ap.add_argument("--voice-id", required=True)
    ap.add_argument("--rate", type=int, default=44100, help="sample rate of a raw .pcm/.raw chunk (default 44100)")
    ap.add_argument("--start", type=float, help="measure from this time, in seconds")
    ap.add_argument("--end", type=float, help="measure to this time, in seconds")
    ap.add_argument("--references", type=Path, default=REFERENCES)
    ap.add_argument("--per-minute", action="store_true", help="a whole brief: judge each minute, pass only when every minute passes")
    args = ap.parse_args(argv)
    try:
        report = check(args.chunk, args.voice_id, rate=args.rate, start=args.start, end=args.end, references=load_references(args.references),
                       by_minute=args.per_minute)
    except (OSError, RuntimeError, subprocess.CalledProcessError, ValueError, KeyError) as err:
        print(json.dumps({"file": str(args.chunk), "error": str(err)}))
        return 2
    print(json.dumps(report))
    return 1 if report["pass"] is False else 0


if __name__ == "__main__":
    sys.exit(main())
