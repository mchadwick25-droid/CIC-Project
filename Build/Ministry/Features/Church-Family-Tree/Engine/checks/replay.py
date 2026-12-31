"""Replay the engine's scripts on the locked standard briefs and compare with what they printed when locked (Lock.md).

The standards are frozen copies in `checks/replay/standards/`, so a brief's own work folder may go on changing.

    python checks/replay.py           compare; fail on any difference
    python checks/replay.py --write   write the replay files again (only under a change order Mark names)

Each standard's work folder is copied first, since the scripts rewrite the joined brief.
"""

from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check_brief  # noqa: E402
import check_record  # noqa: E402
import tally  # noqa: E402

STANDARDS = ("syriac-edessa-nisibis", "post-apostolic-house-church")
STAGES = ("plan", "brief", "recheck", "outside")
REPLAY = HERE / "replay"


def replay(slug: str) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / slug
        shutil.copytree(REPLAY / "standards" / slug, folder)
        out = [f"# {slug}", "", "## check_brief.py"]
        failed, lines = check_brief.run(folder)
        out += [f"hard limit broken: {failed}", *lines, "", "## check_record.py"]
        out += check_record.run(folder) or ["the record is in step"]
        for stage in STAGES:
            out += ["", f"## tally.py judge {stage}"]
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    word, lines = tally.judge(folder, stage)
                out += [word, *lines]
            except SystemExit as stop:
                out.append(f"stopped: {stop}")
        return "\n".join(out).replace(tmp, "<tmp>") + "\n"


def main(argv: list[str]) -> int:
    write = argv[1:] == ["--write"]
    different = []
    for slug in STANDARDS:
        path = REPLAY / f"{slug}.txt"
        now = replay(slug)
        if write:
            REPLAY.mkdir(exist_ok=True)
            path.write_text(now, encoding="utf-8")
        elif not path.exists() or path.read_text(encoding="utf-8") != now:
            different.append(slug)
    for slug in different:
        print(f"{slug}: the scripts now judge this standard differently from when it was locked (Lock.md)")
    if not different and not write:
        print(f"{len(STANDARDS)} standards replay exactly as locked")
    return 1 if different else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
