"""The vendored editions the running engine can read, and nothing else.

At run time the engine reads cic/texts/ in three places: the voice's source
windows, the lead-in support check, and the quote apparatus lists. Each reads
only a file that a record names with a `cic/texts/<file>` path, or the registry
beside them. This module finds every such path under records/ and copies those
files, plus cic/texts/REGISTRY.yaml, into a destination tree, so a deployable
image can carry them without the rest of the Library.

    python -m engine.m2.runtime_texts <destination-dir>

The destination gets cic/texts/<file> for each named file that exists.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

from engine.m1.quote_verbatim import _extract_texts_filenames

REPO_ROOT = Path(__file__).resolve().parents[2]
ALWAYS = ("REGISTRY.yaml",)


def cited_files(records_root: Path) -> set[str]:
    """Every file name a `cic/texts/<file>` path under records_root names."""
    names: set[str] = set()
    for path in records_root.rglob("*"):
        if path.is_file():
            names.update(_extract_texts_filenames(path.read_text(encoding="utf-8", errors="replace")))
    return names


def runtime_files(repo_root: Path = REPO_ROOT) -> list[str]:
    """The names, sorted, of the files the engine can read that exist in cic/texts."""
    texts = repo_root / "cic" / "texts"
    wanted = cited_files(repo_root / "records") | set(ALWAYS)
    return sorted(name for name in wanted if (texts / name).is_file())


def copy_runtime_texts(destination: Path, repo_root: Path = REPO_ROOT) -> list[str]:
    target = destination / "cic" / "texts"
    target.mkdir(parents=True, exist_ok=True)
    names = runtime_files(repo_root)
    for name in names:
        shutil.copy2(repo_root / "cic" / "texts" / name, target / name)
    return names


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: python -m engine.m2.runtime_texts <destination-dir>", file=sys.stderr)
        return 2
    names = copy_runtime_texts(Path(argv[1]))
    size = sum((Path(argv[1]) / "cic" / "texts" / name).stat().st_size for name in names)
    print(f"runtime texts: {len(names)} files, {size / 1e6:.1f} MB -> {argv[1]}/cic/texts")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
