"""Fail when a page of the brief engine runs past its word limit (README.md, Limits)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {
    "README.md": 400,
    "Foundation.md": 600,
    "standard": 600,
    "Focus.md": 610,
    "Length.md": 600,
    "Bar.md": 1144,
    "steps": 400,
    "kinds": 500,
}
PAGE_LIMITS = {
    "standard/craft.md": 630,
    "standard/telling.md": 672,
    "steps/claims-check.md": 460,
    "steps/research.md": 420,
    "steps/card.md": 410,
    "steps/plan.md": 419,
    "steps/seats.md": 420,
    "kinds/person.md": 550,
    "kinds/story.md": 550,
}


def count_words(text: str) -> int:
    return sum(1 for token in text.split() if re.search(r"[A-Za-z0-9]", token))


def pages():
    for name, limit in LIMITS.items():
        target = ROOT / name
        if target.is_dir():
            for page in sorted(target.glob("*.md")):
                yield page, PAGE_LIMITS.get(f"{name}/{page.name}", limit)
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
