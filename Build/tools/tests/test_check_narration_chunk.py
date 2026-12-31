import json
import shutil
import tempfile
import unittest
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parents[1]
import sys

sys.path.insert(0, str(TOOLS))

import check_narration_chunk as c  # noqa: E402

RATE = 44100
REFS = {"ref-voice": {"integrated_lufs": -25.2, "median_f0_hz": 175.5, "measured_from": "test"}}


def voiced(f0: float, amp: float, seconds: float = 4.0) -> np.ndarray:
    """A harmonic tone at f0 with a slow tremolo, a stand-in for a voiced stretch."""
    t = np.arange(int(seconds * RATE)) / RATE
    x = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 6))
    return amp * x / np.abs(x).max() * (0.8 + 0.2 * np.sin(2 * np.pi * 3 * t))


def write_pcm(path: Path, x: np.ndarray) -> Path:
    path.write_bytes((np.clip(x, -1, 32767 / 32768) * 32768).astype("<i2").tobytes())
    return path


@unittest.skipUnless(shutil.which("ffmpeg"), "needs ffmpeg")
class ChunkCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.dir, ignore_errors=True)
        cls.refs_file = cls.dir / "refs.json"
        cls.refs_file.write_text(json.dumps({"voices": REFS}))
        # Scale the tone so its integrated loudness lands at the reference.
        probe = voiced(175.5, 0.1)
        lufs, _ = c.loudness(probe, RATE)
        cls.amp = 0.1 * 10 ** ((REFS["ref-voice"]["integrated_lufs"] - lufs) / 20)

    def run_main(self, x, voice="ref-voice", name="chunk.pcm"):
        f = write_pcm(self.dir / name, x)
        return c.main([str(f), "--voice-id", voice, "--references", str(self.refs_file)])

    def test_a_chunk_at_the_reference_passes(self):
        r = c.check(write_pcm(self.dir / "ok.pcm", voiced(175.5, self.amp)), "ref-voice", references=REFS)
        self.assertTrue(r["pass"])
        self.assertAlmostEqual(r["lufs"], -25.2, delta=0.3)
        self.assertAlmostEqual(r["f0_median_hz"], 175.5, delta=2)
        self.assertLess(r["score"], 0.3)
        self.assertEqual(self.run_main(voiced(175.5, self.amp)), 0)

    def test_quieter_by_more_than_4_db_fails(self):
        r = c.check(write_pcm(self.dir / "quiet.pcm", voiced(175.5, self.amp * 10 ** (-5 / 20))), "ref-voice", references=REFS)
        self.assertFalse(r["pass"])
        self.assertAlmostEqual(r["lufs_delta"], -5, delta=0.3)
        self.assertEqual(self.run_main(voiced(175.5, self.amp * 10 ** (-5 / 20))), 1)

    def test_louder_is_not_a_failure(self):
        self.assertTrue(c.check(write_pcm(self.dir / "loud.pcm", voiced(175.5, self.amp * 2)), "ref-voice", references=REFS)["pass"])

    def test_pitch_more_than_10_percent_low_fails(self):
        r = c.check(write_pcm(self.dir / "low.pcm", voiced(150, self.amp)), "ref-voice", references=REFS)
        self.assertFalse(r["pass"])
        self.assertLess(r["f0_delta_pct"], -10)
        self.assertTrue(c.check(write_pcm(self.dir / "near.pcm", voiced(165, self.amp)), "ref-voice", references=REFS)["pass"])

    def test_a_voice_with_no_reference_is_reported_not_gated(self):
        r = c.check(write_pcm(self.dir / "other.pcm", voiced(120, self.amp * 0.1)), "unknown-voice", references=REFS)
        self.assertFalse(r["gated"])
        self.assertIsNone(r["pass"])
        self.assertIsNotNone(r["lufs"])
        self.assertEqual(self.run_main(voiced(120, self.amp * 0.1), voice="unknown-voice"), 0)

    def test_a_wav_chunk_reads_like_pcm(self):
        wav = self.dir / "chunk.wav"
        import subprocess

        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", str(write_pcm(self.dir / "w.pcm", voiced(175.5, self.amp))), str(wav)], check=True)
        self.assertTrue(c.check(wav, "ref-voice", references=REFS)["pass"])

    def test_per_minute_fails_a_brief_whose_one_minute_drops(self):
        good = voiced(175.5, self.amp, 60.0)
        drop = voiced(150, self.amp * 10 ** (-6 / 20), 60.0)
        tail = voiced(175.5, self.amp, 25.0)
        r = c.check(write_pcm(self.dir / "brief.pcm", np.concatenate([good, drop, tail])), "ref-voice", references=REFS, by_minute=True)
        self.assertEqual([(m["start"], m["end"]) for m in r["minutes"]], [(0, 60), (60, 120), (120, 145)])
        self.assertEqual([m["pass"] for m in r["minutes"]], [True, False, True])
        self.assertFalse(r["pass"])
        self.assertTrue(all(reason.startswith("minute 2 (1:00-2:00)") for reason in r["reasons"]))
        self.assertEqual(r["score"], max(m["score"] for m in r["minutes"]))
        f = write_pcm(self.dir / "brief2.pcm", np.concatenate([good, drop, tail]))
        self.assertEqual(c.main([str(f), "--voice-id", "ref-voice", "--references", str(self.refs_file), "--per-minute"]), 1)

    def test_per_minute_passes_a_steady_brief(self):
        r = c.check(write_pcm(self.dir / "steady.pcm", voiced(175.5, self.amp, 130.0)), "ref-voice", references=REFS, by_minute=True)
        self.assertTrue(r["pass"])
        self.assertEqual(len(r["minutes"]), 2, "a last 10 s joins the minute before it")


class Windows(unittest.TestCase):
    def test_minutes_with_a_short_tail_joined(self):
        self.assertEqual(c.minute_windows(321.6), [(0, 60), (60, 120), (120, 180), (180, 240), (240, 300), (300, 321.6)])
        self.assertEqual(c.minute_windows(130.0), [(0, 60), (60, 130.0)])
        self.assertEqual(c.minute_windows(45.0), [(0, 45.0)])


class Judge(unittest.TestCase):
    def test_score_is_each_deviation_over_its_threshold_added(self):
        v = c.judge(-27.2, 166.725, REFS["ref-voice"])  # 2 dB quieter, 5% lower
        self.assertTrue(v["pass"])
        self.assertAlmostEqual(v["score"], 2 / 4 + 0.5, places=3)

    def test_the_real_references_name_their_source(self):
        refs = c.load_references()
        sally = refs["kBag1HOZlaVBH7ICPE8x"]
        self.assertEqual((sally["integrated_lufs"], sally["median_f0_hz"]), (-25.2, 175.5))
        self.assertTrue(sally["measured_from"])
        alice = refs["Xb7hH8MSUJpSbSDYk0k2"]
        self.assertEqual((alice["integrated_lufs"], alice["median_f0_hz"]), (-22.1, 208))


if __name__ == "__main__":
    unittest.main()
