"""Where the texts are. Everything else asks here, so another home for the texts means another version of this file."""
from __future__ import annotations

import functools
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TEXTS = REPO / "cic" / "texts"
CODES = re.compile(r"-((?:[a-z]{3}-)*[a-z]{3})_")


def names() -> list[str]:
    return sorted(p.name for p in TEXTS.iterdir() if p.suffix in (".txt", ".xml"))


def data(name: str) -> bytes:
    return (TEXTS / name).read_bytes()


@functools.lru_cache(maxsize=12)
def lines(name: str) -> tuple[str, ...]:
    return tuple(data(name).decode("utf-8", errors="replace").split("\n"))


def plain(line: str) -> str:
    return " ".join(re.sub(r"<[^>]*>", " ", line).split())


def languages(name: str) -> str:
    """The codes in a file's name. A name without one is an English text by the Library's naming."""
    found = CODES.search(name)
    return found.group(1) if found else "eng"
