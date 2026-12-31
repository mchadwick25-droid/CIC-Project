import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import check_narration_joins as c  # noqa: E402

# Two made-up segments (room tone at about -60 dBFS around a tone), joined twice by the generator's
# own joiner and encoded once; then a hard cut with a step between the two tones.
BUILD = r"""
import fs from 'fs';
import { joinSegments, encodeOnce, soundBounds, SEGMENT_SAMPLE_RATE as R, JOIN_PAUSE_SECONDS, JOIN_CROSSFADE_SECONDS } from '%s';
const dir = process.argv[2];
let x = 7;
const noise = () => { x = (x * 1103515245 + 12345) %% 2147483648; return (x / 2147483648 - 0.5) * 0.0034; };
function seg(lead, tone, tail, f) {
  const out = new Float32Array(Math.round((lead + tone + tail) * R));
  for (let i = 0; i < out.length; i++) { const t = i / R; out[i] = noise() + (t >= lead && t < lead + tone ? 0.3 * Math.sin(2 * Math.PI * f * t) * (0.7 + 0.3 * Math.sin(2 * Math.PI * 4 * t)) : 0); }
  return out;
}
const a = seg(0.4, 2.0, 1.6, 220), b = seg(0.3, 1.8, 0.35, 330);
const { samples, joins } = joinSegments([a, b, a]);
encodeOnce(samples, 'mp3_44100_64', `${dir}/joined.mp3`);
fs.writeFileSync(`${dir}/joined.joins.json`, JSON.stringify({ sample_rate: R, pause_target: JOIN_PAUSE_SECONDS, crossfade: JOIN_CROSSFADE_SECONDS, joins }));
const sa = soundBounds(a), sb = soundBounds(b);
const cutA = a.slice(0, Math.round((sa.start + sa.end) / 2));
const cutB = b.slice(Math.round((sb.start + sb.end) / 2)).map((v) => v + 0.25);
const hard = new Float32Array(cutA.length + cutB.length); hard.set(cutA); hard.set(cutB, cutA.length);
encodeOnce(hard, 'mp3_44100_64', `${dir}/hardcut.mp3`);
fs.writeFileSync(`${dir}/hardcut.joins.json`, JSON.stringify({ sample_rate: R, pause_target: JOIN_PAUSE_SECONDS, crossfade: 0, joins: [{ at: cutA.length / R, threshold_db: -48 }] }));
"""


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("node"), "needs ffmpeg and node")
class Joins(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, cls.dir, ignore_errors=True)
        script = cls.dir / "build.mjs"
        script.write_text(BUILD % (TOOLS / "generate_tree_narration.mjs").as_posix(), encoding="utf-8")
        subprocess.run(["node", str(script), str(cls.dir)], check=True)

    def test_segments_joined_by_the_generator_pass(self):
        self.assertEqual(c.main([str(self.dir / "joined.mp3"), "--joins", str(self.dir / "joined.joins.json")]), 0)
        rows, limit, _ = c.check(self.dir / "joined.mp3", json.loads((self.dir / "joined.joins.json").read_text()))
        self.assertEqual(len(rows), 2)
        for r in rows:
            self.assertLessEqual(r["jump"], limit)
            self.assertAlmostEqual(r["pause"], 1.04, delta=0.26)

    def test_a_hard_cut_with_a_step_fails(self):
        self.assertEqual(c.main([str(self.dir / "hardcut.mp3"), "--joins", str(self.dir / "hardcut.joins.json")]), 1)
        rows, _, _ = c.check(self.dir / "hardcut.mp3", json.loads((self.dir / "hardcut.joins.json").read_text()))
        self.assertTrue(rows[0]["click"])
        self.assertTrue(rows[0]["pause_off"])


class SidecarPlace(unittest.TestCase):
    def test_the_default_sidecar_is_in_the_segment_cache_not_beside_the_mp3(self):
        mp3 = Path("cft-website/audio/tree/tertullian-s-voice.mp3")
        self.assertEqual(c.default_sidecar(mp3), TOOLS / ".narration-cache" / "tertullian-s-voice" / "tertullian-s-voice.joins.json")
        self.assertNotEqual(c.default_sidecar(mp3).parent, mp3.parent)


if __name__ == "__main__":
    unittest.main()
