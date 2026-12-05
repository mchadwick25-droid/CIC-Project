"""Build a brief's sources-and-notes page from its record alone (templates/Card-Handover.md).

    python checks/build_notes.py <out.html> <brief folder>

Every word on the page is copied from `Card-Handover.md` or from the Quotes table of
`Evidence.md`. The page adds its headings and nothing else. A column that holds only the
engine's own references (rows, files, lines, whether a home exists) is left off.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_page  # noqa: E402
import check_record  # noqa: E402

SECTIONS = [
    ("The old sources", "Card-Handover.md", "Sources this brief stands on"),
    ("The quotes", "Evidence.md", "Quotes"),
    ("What the sources leave open", "Card-Handover.md", "Qualifications and disputes the brief left out"),
    ("Rough dates in the brief", "Card-Handover.md", "Dates the brief told roughly"),
    ("Told elsewhere", "Card-Handover.md", "Told elsewhere"),
]
INTERNAL = re.compile(r"^(?:rows?|file\b.*|home exists\?|original-language line)$", re.I)
STYLE = build_page.STYLE + "h2{margin-top:2em;font-size:1.1rem}th{font-size:.8rem}"


def body_of(text: str, heading: str) -> str:
    found = re.search(rf"(?m)^#+\s+{re.escape(heading)}.*$", text)
    if not found:
        return ""
    rest = text[found.end():]
    return rest[: m.start()] if (m := re.search(r"(?m)^#+\s", rest)) else rest


def table(rows: list[list[str]]) -> str:
    keep = [i for i, name in enumerate(rows[0]) if not INTERNAL.match(name)]
    head = "".join(f"<th>{build_page.inline(rows[0][i])}</th>" for i in keep)
    body = "".join(
        "<tr>" + "".join(f"<td>{build_page.inline(row[i]) if i < len(row) else ''}</td>" for i in keep) + "</tr>" for row in rows[1:]
    )
    return f'<div class="scroll"><table><tr>{head}</tr>{body}</table></div>'


def section(folder: Path, title: str, name: str, heading: str) -> str:
    path = folder / name
    text = body_of(path.read_text(encoding="utf-8"), heading) if path.exists() else ""
    rows = check_record.table_after(text, None)
    if len(rows) > 1:
        return f"<h2>{html.escape(title)}</h2>{table(rows)}"
    items = [line.strip()[2:] for line in text.splitlines() if line.strip().startswith("- ")]
    if items:
        return f"<h2>{html.escape(title)}</h2><ul>" + "".join(f"<li>{build_page.inline(i)}</li>" for i in items) + "</ul>"
    return ""


def build(folder: Path) -> str:
    handover = (folder / "Card-Handover.md").read_text(encoding="utf-8")
    title = re.sub(r"^#\s*Card handover:\s*", "", handover.splitlines()[0]).strip() + ": sources and notes"
    body = "\n".join(part for part in (section(folder, *s) for s in SECTIONS) if part)
    page = build_page.page(title, body)
    return page.replace(build_page.STYLE, STYLE)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    Path(argv[1]).write_text(build(Path(argv[2])), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
