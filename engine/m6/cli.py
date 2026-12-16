"""Thin CLI over the pure census_sync. Same shape as engine/m2/cli.py's
build/staleness-check pair: `sync` writes, `check` only diffs (the CI gate).
"""
import argparse
import json
import sys
from pathlib import Path

from engine.m1.registry import load_registry

from . import atlas_html
from .census_atlas_sync import edges_out_of_sync, eras_out_of_sync, river_cards_out_of_sync, stories_out_of_sync, sync_atlas, sync_roster
from .census_sync import sync_census
from .chooser_data import build_chooser, serialize as serialize_chooser

REPO_ROOT = Path(__file__).resolve().parents[2]
CENSUS_PATH = REPO_ROOT / "cic-website" / "data" / "world-census.json"
ATLAS_PATH = REPO_ROOT / "cft-website" / "index.html"
CHOOSER_PATH = REPO_ROOT / "cic-website" / "data" / "chooser.json"
SITE_ROOT = REPO_ROOT / "cic-website"


def _serialize(census: dict) -> bytes:
    # Matches the committed file's own formatting exactly (verified by
    # round-tripping it byte-for-byte before this module was written) -
    # indent=1, non-ASCII characters written literally, one trailing newline.
    return (json.dumps(census, indent=1, ensure_ascii=False) + "\n").encode("utf-8")


def _load_census(path: Path = CENSUS_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _expected_chooser(census: dict) -> bytes:
    return serialize_chooser(build_chooser(census, lambda p: (SITE_ROOT / p).is_file()))


def cmd_sync(args: argparse.Namespace) -> int:
    registry = load_registry()
    census = _load_census()
    new_census, changes = sync_census(registry, census)
    if changes:
        CENSUS_PATH.write_bytes(_serialize(new_census))
    chooser_changed = _write_chooser(new_census)
    print(json.dumps({"changed": bool(changes) or chooser_changed, "chooser_changed": chooser_changed, "changes": changes}, indent=2))
    return 0


def _write_chooser(census: dict) -> bool:
    expected = _expected_chooser(census)
    if CHOOSER_PATH.exists() and CHOOSER_PATH.read_bytes() == expected:
        return False
    CHOOSER_PATH.write_bytes(expected)
    return True


def cmd_check(args: argparse.Namespace) -> int:
    registry = load_registry()
    census = _load_census()
    new_census, changes = sync_census(registry, census)
    chooser_stale = not CHOOSER_PATH.exists() or CHOOSER_PATH.read_bytes() != _expected_chooser(new_census)
    passed = not changes and not chooser_stale
    print(json.dumps({"pass": passed, "chooser_stale": chooser_stale, "changes": changes}, indent=2))
    return 0 if passed else 1


def _summarize_changes(changes: list[dict]) -> list[dict]:
    # Full old/new values can be entire documentedStories arrays - too long
    # to usefully print to a terminal. The CLI output is a human-readable
    # summary; sync_atlas's own return value (used by callers and tests)
    # still carries the full old/new.
    def brief(v):
        if isinstance(v, (list, dict)):
            return f"<{type(v).__name__}, {len(v)} item(s)>"
        if isinstance(v, str) and len(v) > 80:
            return v[:77] + "..."
        return v

    return [{"id": c["id"], "field": c["field"], "old": brief(c["old"]), "new": brief(c["new"])} for c in changes]


def cmd_atlas_sync(args: argparse.Namespace) -> int:
    census = _load_census()
    roster, added, removed = sync_roster(census, atlas_html.read_movements(ATLAS_PATH))
    if added or removed:
        atlas_html.write_roster(ATLAS_PATH, roster)
    atlas_movements = atlas_html.read_movements(ATLAS_PATH)
    new_movements, changes = sync_atlas(census, atlas_movements)
    updates: dict[str, dict] = {}
    for c in changes:
        updates.setdefault(c["id"], {})[c["field"]] = atlas_html.REMOVE if c.get("removed") else c["new"]
    if updates:
        atlas_html.apply_movement_updates(ATLAS_PATH, updates)
    eras_changed = atlas_html.write_eras(ATLAS_PATH, census.get("eras", []))
    river_cards_changed = atlas_html.write_river_cards(ATLAS_PATH, census.get("riverCards", []))
    edges_changed = atlas_html.write_edges(ATLAS_PATH, census.get("edges", []))
    stories_changed = atlas_html.write_stories(ATLAS_PATH, census.get("stories", []))
    print(json.dumps({"changed": bool(added or removed or changes) or eras_changed or river_cards_changed or edges_changed or stories_changed,
                      "added": added, "removed": removed, "eras_changed": eras_changed,
                      "river_cards_changed": river_cards_changed, "edges_changed": edges_changed,
                      "stories_changed": stories_changed, "changes": _summarize_changes(changes)}, indent=2))
    return 0


def cmd_atlas_check(args: argparse.Namespace) -> int:
    census = _load_census()
    atlas_movements = atlas_html.read_movements(ATLAS_PATH)
    _, added, removed = sync_roster(census, atlas_movements)
    _, changes = sync_atlas(census, atlas_movements)
    eras_differ = eras_out_of_sync(census, atlas_html.read_eras(ATLAS_PATH))
    river_cards_differ = river_cards_out_of_sync(census, atlas_html.read_river_cards(ATLAS_PATH))
    edges_differ = edges_out_of_sync(census, atlas_html.read_edges(ATLAS_PATH))
    stories_differ = stories_out_of_sync(census, atlas_html.read_stories(ATLAS_PATH))
    if args.edges_only:
        added, removed, changes, eras_differ, river_cards_differ, stories_differ = [], [], [], False, False, False
    passed = not (added or removed or changes or eras_differ or river_cards_differ or edges_differ or stories_differ)
    print(json.dumps({"pass": passed, "added": added, "removed": removed, "eras_differ": eras_differ,
                      "river_cards_differ": river_cards_differ, "edges_differ": edges_differ,
                      "stories_differ": stories_differ, "changes": _summarize_changes(changes)}, indent=2))
    return 0 if passed else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m engine.m6.cli")
    sub = parser.add_subparsers(dest="command", required=True)

    sync = sub.add_parser("sync", help="sync world-census.json's registry-derivable fields from records/worlds.yaml, and rebuild the chooser's data/chooser.json from it, writing each file if it changed")
    sync.set_defaults(func=cmd_sync)

    check = sub.add_parser("check", help="report drift between world-census.json, data/chooser.json and what sync would produce, without writing - the CI gate")
    check.set_defaults(func=cmd_check)

    atlas_sync = sub.add_parser("atlas-sync", help="sync the map's embedded movements, eras, links and gap stories from world-census.json (census.json is authoritative), writing the file if it changed")
    atlas_sync.set_defaults(func=cmd_atlas_sync)

    atlas_check = sub.add_parser("atlas-check", help="report drift between atlas-v3.html and world-census.json without writing - the CI gate")
    atlas_check.add_argument("--edges-only", action="store_true", help="check only the lineage links")
    atlas_check.set_defaults(func=cmd_atlas_check)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
