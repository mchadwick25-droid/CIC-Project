"""Checked folders (BagIt, RFC 8493): made beside their final place, verified, and only then moved into it.

python -m hl.bag FOLDER    checks a finished folder and fails if anything is missing, changed or unlisted
"""
import hashlib
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path


class Incomplete(SystemExit):
    """Stops the program with a message and a failing exit status."""


def digest(path: Path) -> str:
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def seal(folder: Path) -> int:
    """Write the list of fingerprints for everything in `data`."""
    every = sorted(p for p in (folder / "data").rglob("*") if p.is_file())
    with ThreadPoolExecutor(4) as pool:
        sums = list(pool.map(digest, every))
    (folder / "bagit.txt").write_text("BagIt-Version: 1.0\nTag-File-Character-Encoding: UTF-8\n")
    (folder / "manifest-sha256.txt").write_text("".join(f"{s}  {p.relative_to(folder).as_posix()}\n" for s, p in zip(sums, every)), encoding="utf-8")
    return len(every)


def problems(folder: Path) -> list[str]:
    """Everything wrong with a folder: no list, an empty list, files missing, changed or not on the list."""
    sheet = folder / "manifest-sha256.txt"
    if not sheet.is_file():
        return ["there is no manifest"]
    listed = {name: s for s, name in (line.split("  ", 1) for line in sheet.read_text(encoding="utf-8").splitlines())}
    if not listed:
        return ["the manifest is empty"]
    there = {p.relative_to(folder).as_posix() for p in (folder / "data").rglob("*") if p.is_file()}
    with ThreadPoolExecutor(4) as pool:
        same = dict(zip(listed, pool.map(lambda n: n in there and digest(folder / n) == listed[n], listed)))
    return [f"missing: {n}" for n in listed if n not in there] + [f"changed: {n}" for n in listed if n in there and not same[n]] \
        + [f"not listed: {n}" for n in sorted(there - listed.keys())]


def stop_if(wrong: list[str], what: str):
    if wrong:
        raise Incomplete(f"FAILED: {what}: {len(wrong)}\n" + "\n".join(f"  {x}" for x in wrong[:20]))


@contextmanager
def making(final: Path):
    """Gives a folder to fill. It takes its final name only if it is sealed and passes its own check.

    A finished folder is never replaced: a new package needs a new name.
    """
    if final.exists() and (not final.is_dir() or any(final.iterdir())):
        raise Incomplete(f"FAILED: {final} already holds something, and is left as it is. Choose a new folder.")
    part = final.with_name(final.name + ".incomplete")
    if part.exists():
        raise Incomplete(f"FAILED: {part} is left from an earlier run. Look at it and remove it first.")
    (part / "data").mkdir(parents=True)
    yield part
    seal(part)
    stop_if(problems(part), "the folder did not pass its own check")
    if final.exists():
        final.rmdir()
    os.replace(part, final)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    stop_if(problems(folder), str(folder))
    print("complete and unchanged:", len((folder / "manifest-sha256.txt").read_text(encoding="utf-8").splitlines()), "files")
