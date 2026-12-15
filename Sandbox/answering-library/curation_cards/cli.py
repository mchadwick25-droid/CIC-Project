"""Curation cards for lpc: a build-time search aid for the people building
records. A card is never compiled into a package, never offered to a voice
and never shown to a visitor; tools/check_card_containment.py fails CI if one
reaches any of them. Run in order:

  python -m curation_cards.cli gather          # find sections, read leads, resolve
  python -m curation_cards.cli verify-export   # packets for the in-session readers
  python -m curation_cards.cli verify-import
  python -m curation_cards.cli cards-export
  python -m curation_cards.cli cards-import    # with the script check
  python -m curation_cards.cli claims-export / claims-import   # the per-claim reader check
  python -m curation_cards.cli reread-export / reread-import
  python -m curation_cards.cli compare-export / compare-import
  python -m curation_cards.cli search --plain-db P --cards-db C
  python -m curation_cards.cli card-contexts --ctx-dir D   # then: index.cli --out-dir D build-index

No command calls a model. Readers and writers are in-session subagents that
read the packets and write the replies beside them.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
sys.path[:] = [p for p in sys.path if Path(p or ".").resolve() != _HERE]
sys.path.insert(0, str(_HERE.parent))

from index.catalog import DEFAULT_OUT_DIR  # noqa: E402
from curation_cards import cards, claimcheck, gather, review, searchcheck, verify  # noqa: E402


WORLDS = ("lpc",)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Curation cards: a build-time search aid for record builders")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--world", default="lpc")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("gather", "verify-export", "verify-import", "cards-export", "cards-import", "claims-export", "claims-import", "reread-export",
                 "reread-import", "compare-export", "compare-import"):
        sub.add_parser(name)
    p = sub.add_parser("card-contexts")
    p.add_argument("--ctx-dir", required=True)
    p = sub.add_parser("search")
    p.add_argument("--plain-db", required=True)
    p.add_argument("--cards-db", required=True)
    p.add_argument("--json", default=None)
    args = parser.parse_args(argv)
    if args.world not in WORLDS:
        raise SystemExit(f"curation cards are built for {', '.join(WORLDS)} only, not {args.world}")
    out = Path(args.out_dir)
    if args.command == "gather":
        result = gather.run(out, args.world)
    elif args.command == "verify-export":
        result = [str(p) for p in verify.export(out)]
    elif args.command == "verify-import":
        result = verify.import_all(out)
    elif args.command == "cards-export":
        result = [str(p) for p in cards.export(out)]
    elif args.command == "cards-import":
        result = cards.import_all(out, gather.window_end(args.world))
    elif args.command == "claims-export":
        result = [str(p) for p in claimcheck.export(out)]
    elif args.command == "claims-import":
        result = claimcheck.import_all(out, gather.window_end(args.world))
    elif args.command == "reread-export":
        result = str(review.export_reread(out))
    elif args.command == "reread-import":
        result = {k: v for k, v in review.import_reread(out).items() if k != "reads"}
    elif args.command == "compare-export":
        packet, n = review.export_compare(out)
        result = {"packet": str(packet) if packet else None, "pairs": n}
    elif args.command == "compare-import":
        result = {k: v for k, v in review.import_compare(out).items() if k != "items"}
    elif args.command == "card-contexts":
        result = {"cards": searchcheck.write_card_contexts(out, Path(args.ctx_dir))}
    else:
        full = searchcheck.run(out, Path(args.plain_db), Path(args.cards_db), args.world)
        if args.json:
            Path(args.json).write_text(json.dumps(full, indent=1, ensure_ascii=False), encoding="utf-8")
        result = {g: {k: {m: v for m, v in d.items() if m != "items"} for k, d in per.items()} for g, per in full.items()}
    print(json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
