"""Lead finder, run in order:

  python -m lead_finder.cli gather          # find the scholar's sections, read leads, resolve them
  python -m lead_finder.cli verify-export   # packets for the in-session readers
  python -m lead_finder.cli verify-import   # validated replies: which leads hold, what they bear on

No command calls a model. Readers are in-session subagents that read the
packets and write the replies beside them.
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
from lead_finder import gather, verify  # noqa: E402


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Lead finder: scholarship as signpost to primary passages")
    parser.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR))
    parser.add_argument("--world", default="lpc")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("gather", "verify-export", "verify-import"):
        sub.add_parser(name)
    args = parser.parse_args(argv)
    out = Path(args.out_dir)
    if args.command == "gather":
        result = gather.run(out, args.world)
    elif args.command == "verify-export":
        result = [str(p) for p in verify.export(out)]
    else:
        result = verify.import_all(out)
    print(json.dumps(result, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
