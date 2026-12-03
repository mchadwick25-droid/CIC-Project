"""Fail when an instruction page of the brief engine runs past its word limit."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {"README.md": 400, "Standard.md": 600, "shapes": 300, "steps": 400}


def count_words(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"[A-Za-z0-9]", token))


def pages():
    for name, limit in LIMITS.items():
        target = ROOT / name
        if target.is_dir():
            for page in sorted(target.glob("*.md")):
                yield page, limit
        else:
            yield target, limit


def main() -> int:
    failed = False
    for page, limit in pages():
        words = count_words(page.read_text(encoding="utf-8"))
        over = words > limit
        failed = failed or over
        print(f"{'OVER' if over else 'ok':4} {words:4}/{limit:<4} {page.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
