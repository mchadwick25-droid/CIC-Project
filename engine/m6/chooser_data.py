"""Builds the small data file the landing and table choosers load.

cic-website/assets/chooser.js draws its cards from a handful of fields of the
census: the eras, and the "Built & Live" movements with a Representative. The
full census is far larger (cards, stories, timelines and edges for the Family
Tree), so the choosers load this subset instead. It is generated from the
census, never edited by hand; `python -m engine.m6.cli check` fails if it
drifts.

Pure function, no filesystem I/O: whether a thumbnail exists is passed in.
"""
import json
import re

LIVE_STATUS = "Built & Live"

ERA_FIELDS = ("no", "num", "title", "dates", "chooserTint")
MOVEMENT_FIELDS = ("id", "era", "name", "informalName", "dates", "region", "start", "end", "status")
ENTRY_FIELDS = (
    "representativeName", "worldName", "subtitle", "portrait", "icon", "intro", "shaped",
    "summary", "tile", "matches", "topics", "aliases", "keywords",
)

_PORTRAIT = re.compile(r"portraits/([^/]+)\.[a-z]+$")


def _small_path(entry: dict, folder: str) -> str:
    image = entry.get("portrait") or entry.get("icon") or ""
    return _PORTRAIT.sub(rf"portraits/{folder}/\1.webp", image) if _PORTRAIT.search(image) else ""


def thumb_path(entry: dict) -> str:
    """The 192 px webp that goes with a card's portrait, or "" if it has none."""
    return _small_path(entry, "thumb")


def card_path(entry: dict) -> str:
    """The 480 px webp for the face of a card, or "" if it has none."""
    return _small_path(entry, "card")


def _pick(source: dict, fields: tuple[str, ...]) -> dict:
    return {k: source[k] for k in fields if k in source}


def build_chooser(census: dict, thumb_exists) -> dict:
    """The chooser subset of the census. `thumb_exists(path)` says whether a
    file is present; a card without a thumbnail keeps its full image, and one
    without a 480 px file uses its thumbnail on the card face."""
    movements = []
    for m in census.get("movements", []):
        entry = m.get("entry")
        if m.get("status") != LIVE_STATUS or not isinstance(entry, dict) or not entry.get("representativeName"):
            continue
        out = _pick(m, MOVEMENT_FIELDS)
        out["voices"] = [v for v in m.get("voices", []) if isinstance(v, str)]
        out["entry"] = _pick(entry, ENTRY_FIELDS)
        thumb = thumb_path(entry)
        if thumb and thumb_exists(thumb):
            out["entry"]["thumb"] = thumb
        card = card_path(entry)
        if card and thumb_exists(card):
            out["entry"]["card"] = card
        movements.append(out)
    return {"eras": [_pick(e, ERA_FIELDS) for e in census.get("eras", [])], "movements": movements}


def serialize(chooser: dict) -> bytes:
    return (json.dumps(chooser, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
