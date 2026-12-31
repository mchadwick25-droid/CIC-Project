"""Fail when a page or script of the locked tradition engine changes without a change order Mark names (Lock.md).

    python checks/check_lock.py                  every locked file matches its line in Lock.md
    python checks/check_lock.py --base <ref>     and each line changed since <ref> names a ruling new in Rulings.md
    python checks/check_lock.py --write <id>     set Lock.md to the files as they are; changed lines take <id>

Locked: every file under Engine/ but Lock.md itself, the work, judged and models folders, and the
kind pages other than the tradition's.
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent
LOCK = ENGINE / "Lock.md"
RULINGS = ENGINE / "Rulings.md"
OPEN_FOLDERS = ("work/", "judged/", "models/", "kinds/")
STILL_LOCKED = ("kinds/tradition.md", "kinds/home.md")
SKIP = ("__pycache__", ".pytest_cache")
ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|\s*([0-9a-f]{16})\s*\|\s*([A-Z]\d+|V1)\s*\|$")
RULING_ID = re.compile(r"^\|\s*([A-Z]\d+)\s*\|", re.M)
HEAD = """# The tradition engine lock

The tradition engine is locked at version 1, as Mark ordered on 2026-12-07 (Decision-Log, the tradition engine lock). Each page and script a tradition run uses is listed with its fingerprint. A change to any of them passes only with a change order Mark names: its id is new in `Rulings.md` in the same change, and `python checks/check_lock.py --write <id>` sets it beside each changed line. `python checks/replay.py` must still pass, or be written again under the same order.

| File | Fingerprint | Change order |
|---|---|---|
"""


def locked(rel: str) -> bool:
    if rel == "Lock.md" or any(part in SKIP for part in rel.split("/")):
        return False
    return rel in STILL_LOCKED or not rel.startswith(OPEN_FOLDERS)


def fingerprints() -> dict[str, str]:
    files = sorted(p for p in ENGINE.rglob("*") if p.is_file())
    return {
        rel: hashlib.sha256(p.read_bytes()).hexdigest()[:16]
        for p in files
        if locked(rel := p.relative_to(ENGINE).as_posix())
    }


def read_lock(text: str) -> dict[str, tuple[str, str]]:
    return {m.group(1): (m.group(2), m.group(3)) for line in text.splitlines() if (m := ROW.match(line.strip()))}


def at(ref: str, path: Path) -> str:
    rel = path.relative_to(ENGINE.parents[4]).as_posix()
    done = subprocess.run(["git", "show", f"{ref}:{rel}"], capture_output=True, text=True, cwd=ENGINE)
    return done.stdout if done.returncode == 0 else ""


def check(base: str | None) -> list[str]:
    lock = read_lock(LOCK.read_text(encoding="utf-8"))
    now = fingerprints()
    faults = [f"{rel}: not in Lock.md" for rel in now if rel not in lock]
    faults += [f"{rel}: in Lock.md but gone" for rel in lock if rel not in now]
    faults += [f"{rel}: changed without a change order (Lock.md)" for rel, mark in now.items() if rel in lock and lock[rel][0] != mark]
    if base is not None and (before_text := at(base, LOCK)):
        before = read_lock(before_text)
        new_ids = set(RULING_ID.findall(RULINGS.read_text(encoding="utf-8"))) - set(RULING_ID.findall(at(base, RULINGS)))
        for rel, (mark, order) in lock.items():
            if before.get(rel, ("", ""))[0] != mark and order not in new_ids:
                faults.append(f"{rel}: changed under {order}, which is not a ruling new in Rulings.md in this change")
    return faults


def write(order: str) -> None:
    lock = read_lock(LOCK.read_text(encoding="utf-8")) if LOCK.exists() else {}
    rows = [
        f"| `{rel}` | {mark} | {lock[rel][1] if rel in lock and lock[rel][0] == mark else order} |"
        for rel, mark in fingerprints().items()
    ]
    LOCK.write_text(HEAD + "\n".join(rows) + "\n", encoding="utf-8")


def main(argv: list[str]) -> int:
    if argv[1:2] == ["--write"] and len(argv) == 3:
        write(argv[2])
        return 0
    base = argv[2] if argv[1:2] == ["--base"] and len(argv) == 3 else None
    faults = check(base)
    print("\n".join(faults) if faults else f"{len(fingerprints())} locked files match Lock.md")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
