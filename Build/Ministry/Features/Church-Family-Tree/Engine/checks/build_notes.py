"""Build a brief's sources-and-notes page from its record alone (templates/Card-Handover.md).

    python checks/build_notes.py <out.html> <brief folder>
    python checks/build_notes.py --paste <out.md> <brief folder>

Every word on the page is copied from `Card-Handover.md` or from the Quotes table of
`Evidence.md`. The page adds its headings and nothing else. A column that holds only the
engine's own references (rows, files, lines, the original's line, whether a home exists) is left off.

`--paste` writes the one file Mark gives an outside review (steps/outside-review.md): the
fixed request, the brief as heard, part by part, and the same notes, as plain text.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_page  # noqa: E402
import check_brief  # noqa: E402
import check_record  # noqa: E402

SECTIONS = [
    ("The old sources", "Card-Handover.md", "Sources this brief stands on"),
    ("The quotes", "Evidence.md", "Quotes"),
    ("What the sources leave open", "Card-Handover.md", "Qualifications and disputes the brief left out"),
    ("Rough dates in the brief", "Card-Handover.md", "Dates the brief told roughly"),
    ("Told elsewhere", "Card-Handover.md", "Told elsewhere"),
]
INTERNAL = re.compile(r"^(?:rows?|file\b.*|home exists\?|(?:the )?original\b.*)$", re.I)
REQUEST = (
    "Below is a short audio brief on church history, as a listener hears it once, and the notes page a visitor can open. "
    "List only each sentence after which a listener would believe something false or lose the thread, and anything the notes "
    "show the record holds that the brief lacks. Quote each sentence and say why. Leave out wording you would only prefer."
)
STYLE = build_page.STYLE + "h2{margin-top:2em;font-size:1.1rem}th{font-size:.8rem}"


def body_of(text: str, heading: str) -> str:
    found = re.search(rf"(?m)^#+\s+{re.escape(heading)}.*$", text)
    if not found:
        return ""
    rest = text[found.end():]
    return rest[: m.start()] if (m := re.search(r"(?m)^#+\s", rest)) else rest


def content(folder: Path, name: str, heading: str) -> tuple[list[list[str]], list[str]]:
    """The section's table, its engine columns left off, or else its list items."""
    path = folder / name
    text = body_of(path.read_text(encoding="utf-8"), heading) if path.exists() else ""
    rows = check_record.table_after(text, None)
    if len(rows) > 1:
        keep = [i for i, name in enumerate(rows[0]) if not INTERNAL.match(name)]
        return [[row[i] if i < len(row) else "" for i in keep] for row in rows], []
    return [], [line.strip()[2:] for line in text.splitlines() if line.strip().startswith("- ")]


def section(folder: Path, title: str, name: str, heading: str) -> str:
    rows, items = content(folder, name, heading)
    if rows:
        head = "".join(f"<th>{build_page.inline(c)}</th>" for c in rows[0])
        body = "".join("<tr>" + "".join(f"<td>{build_page.inline(c)}</td>" for c in row) + "</tr>" for row in rows[1:])
        return f'<h2>{html.escape(title)}</h2><div class="scroll"><table><tr>{head}</tr>{body}</table></div>'
    if items:
        return f"<h2>{html.escape(title)}</h2><ul>" + "".join(f"<li>{build_page.inline(i)}</li>" for i in items) + "</ul>"
    return ""


def subject(folder: Path) -> str:
    handover = (folder / "Card-Handover.md").read_text(encoding="utf-8")
    return re.sub(r"^#\s*Card handover:\s*", "", handover.splitlines()[0]).strip()


def build(folder: Path) -> str:
    body = "\n".join(part for part in (section(folder, *s) for s in SECTIONS) if part)
    page = build_page.page(subject(folder) + ": sources and notes", body)
    return page.replace(build_page.STYLE, STYLE)


def paste(folder: Path) -> str:
    """The brief as heard and its notes, as plain text under the fixed request (steps/outside-review.md)."""
    parts = check_brief.parts_of(folder)[1]
    titles_file = folder / f"{folder.name}.titles.txt"
    titles = titles_file.read_text(encoding="utf-8").splitlines() if titles_file.exists() else []
    out = [REQUEST, "", f"# {subject(folder)}"]
    for n, (_, text) in enumerate(parts, 1):
        if len(parts) > 1:
            out += ["", f"## Part {n}" + (f": {titles[n - 1].strip()}" if n <= len(titles) else "")]
        out += ["", text.strip()]
    out += ["", "# Sources and notes"]
    for title, name, heading in SECTIONS:
        rows, items = content(folder, name, heading)
        if rows or items:
            out += ["", f"## {title}", ""]
            out += ["| " + " | ".join(row) + " |" for row in rows[:1]] + (["|" + "---|" * len(rows[0])] if rows else [])
            out += ["| " + " | ".join(row) + " |" for row in rows[1:]] + [f"- {item}" for item in items]
    return "\n".join(out) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) == 4 and argv[1] == "--paste":
        Path(argv[2]).write_text(paste(Path(argv[3])), encoding="utf-8")
        return 0
    if len(argv) != 3:
        print(__doc__)
        return 2
    Path(argv[1]).write_text(build(Path(argv[2])), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
