"""Build a brief's sources-and-notes page from its record alone (templates/Card-Handover.md).

    python checks/build_notes.py <out.html> <brief folder>
    python checks/build_notes.py --paste <out.md> <brief folder>

Every word on the page is copied from `Card-Handover.md` or from the Quotes table of
`Evidence.md`. The page adds its headings and nothing else. A column that holds only the
engine's own references (rows, files, lines, the original's line, whether a home exists) is left off.
Told elsewhere lists only what a visitor can open: a row whose home is a live tree entry, by its census name, linked to its tree page.
The page wears the tree's look: its head, stylesheet, header and footer are read from the tree's own
files (`Build/tools/tree_chrome/`), and it opens with a link back to the brief's tree page, named by the page's own file name.

`--paste` writes the one file Mark gives an outside review (steps/outside-review.md): the
fixed request, the brief as heard, part by part, and the same notes, as plain text.
"""
from __future__ import annotations

import html
import json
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
    "List each sentence after which a listener would believe something false or lose the thread, and anything the notes "
    "show the record holds that the brief lacks. Then list where a first-time listener would lose the story: too many names "
    "at once, an idea left unexplained, a part that reads as a list of witnesses rather than people acting, a line that sounds "
    "stock or machine-made, an ending that falls flat. Quote each sentence and say why."
)
ROOT = Path(__file__).resolve().parents[6]
CENSUS = ROOT / "cic-website" / "data" / "world-census.json"
CHROME = ROOT / "Build" / "tools" / "tree_chrome"
UP = "../../"
HOME = re.compile(r"^its one home$", re.I)
HOME_TITLE = "Where it is told"
NOTES_STYLE = (
    ".notes-back{margin:0 0 1.2rem;font-family:var(--sans);font-size:.95rem}"
    ".notes-back a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none}"
    ".notes-scroll{overflow-x:auto;margin:0 0 1rem}"
    ".notes-scroll table{border-collapse:collapse;font-family:var(--sans);font-size:.92rem;line-height:1.45;min-width:36rem}"
    ".notes-scroll th,.notes-scroll td{border-bottom:1px solid var(--rule);padding:.55rem .7rem .55rem 0;vertical-align:top;text-align:left}"
    ".notes-scroll th{font-size:.8rem;font-weight:600;letter-spacing:.03em;color:var(--muted)}"
    "main.notes h2{margin-top:2.2rem}"
)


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


def names() -> dict[str, str]:
    """Each live tree entry's census id and name."""
    return {m["id"]: m["name"] for m in json.loads(CENSUS.read_text(encoding="utf-8"))["movements"]}


def live_homes(rows: list[list[str]]) -> tuple[list[list[str]], list[list[tuple[str, str]]]]:
    """Told elsewhere: only the rows whose every home is a live tree entry, each home as its census name; and each row's (id, name) homes."""
    at = next((i for i, c in enumerate(rows[0]) if HOME.match(c)), None) if rows else None
    if at is None:
        return [], []
    known = names()
    kept, homes = [[HOME_TITLE if i == at else c for i, c in enumerate(rows[0])]], [[]]
    for row in rows[1:]:
        ids = [h.strip() for h in row[at].split(",")] if at < len(row) else []
        if ids and all(h in known for h in ids):
            kept.append(row[:at] + ["; ".join(known[h] for h in ids)] + row[at + 1:])
            homes.append([(h, known[h]) for h in ids])
    return (kept, homes) if len(kept) > 1 else ([], [])


def table(rows: list[list[str]], homes: list[list[tuple[str, str]]] | None = None) -> str:
    def cell(n: int, i: int, c: str) -> str:
        if homes and homes[n] and rows[0][i] == HOME_TITLE:
            return "; ".join(f'<a href="../{html.escape(h)}.html">{html.escape(name)}</a>' for h, name in homes[n])
        return build_page.inline(c)

    head = "".join(f"<th>{build_page.inline(c)}</th>" for c in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{cell(n, i, c)}</td>" for i, c in enumerate(row)) + "</tr>" for n, row in enumerate(rows) if n)
    return f'<div class="scroll"><table><tr>{head}</tr>{body}</table></div>'


def section(folder: Path, title: str, name: str, heading: str) -> str:
    rows, items = content(folder, name, heading)
    homes = None
    if title == "Told elsewhere":
        (rows, homes), items = live_homes(rows), []
    if rows:
        return f"<h2>{html.escape(title)}</h2><div class=\"notes-scroll\">" + table(rows, homes) + "</div>"
    if items:
        return f"<h2>{html.escape(title)}</h2><ul>" + "".join(f"<li>{build_page.inline(i)}</li>" for i in items) + "</ul>"
    return ""


def subject(folder: Path) -> str:
    handover = (folder / "Card-Handover.md").read_text(encoding="utf-8")
    return re.sub(r"^#\s*Card handover:\s*", "", handover.splitlines()[0]).strip()


def chrome(name: str) -> str:
    return (CHROME / name).read_text(encoding="utf-8").rstrip("\n").replace("{up}", UP)


def build(folder: Path, entry: str) -> str:
    body = "\n".join(part for part in (section(folder, *s) for s in SECTIONS) if part)
    name = subject(folder)
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{html.escape(name)}: sources and notes</title>\n{chrome('head.html')}\n"
        f"<style>\n{chrome('page.css')}\n{NOTES_STYLE}\n</style>\n"
        f'<link rel="stylesheet" href="{UP}assets/feedback.css">\n<style>\n{chrome("feedback-gold.css")}\n</style>\n'
        f"</head>\n<body>\n{chrome('header.html')}\n"
        f'<main class="page notes" id="content">\n<p class="notes-back"><a href="../{entry}.html">\u2190 {html.escape(name)}</a></p>\n'
        f'<p class="ident">Sources and notes</p>\n<h1>{html.escape(name)}</h1>\n{body}\n</main>\n'
        f"{chrome('footer.html')}\n"
        f'<script src="{UP}assets/feedback.js" defer></script>\n</body>\n</html>\n'
    )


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
        if title == "Told elsewhere":
            rows, items = live_homes(rows)[0], []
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
    Path(argv[1]).write_text(build(Path(argv[2]), Path(argv[1]).stem), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
