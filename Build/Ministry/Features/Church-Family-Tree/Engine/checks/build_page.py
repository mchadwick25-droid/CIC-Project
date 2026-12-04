"""Build the page Mark sees for one brief, or for a batch, from the files alone.

    python checks/build_page.py <out.html> <brief folder> [<brief folder> ...]

Every word on the page is copied from a file in the brief's folder or printed
by `check_brief.py`. The page adds headings and nothing else.
"""
from __future__ import annotations

import html
import io
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_brief  # noqa: E402

FILES = [
    ("The plan", "Plan.md"),
    ("The plan, source-checked", "Plan-Check.md"),
    ("The source check", "Source-Check.md"),
    ("The evidence record", "Evidence.md"),
    ("The recheck of the mend", "Recheck.md"),
    ("The card check", "Final_Check.md"),
    ("Usage", "Usage.md"),
]
STYLE = (
    "body{font-family:system-ui,sans-serif;line-height:1.55;max-width:900px;margin:0 auto;padding:24px}"
    "table{border-collapse:collapse;font-size:.9rem}td,th{border:1px solid #9995;padding:4px 8px;vertical-align:top;text-align:left}"
    "details{margin:10px 0}summary{font-weight:700;cursor:pointer}.brief p{max-width:65ch}pre{white-space:pre-wrap}"
    ".scroll{overflow-x:auto}"
)


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", text)


def markdown(text: str) -> str:
    out: list[str] = []
    table: list[str] = []

    def flush() -> None:
        if table:
            rows = [r for r in table if not re.fullmatch(r"\|[\s:|-]+\|?", r.strip())]
            cells = [[inline(c.strip()) for c in r.strip().strip("|").split("|")] for r in rows]
            body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in cells)
            out.append(f'<div class="scroll"><table>{body}</table></div>')
            table.clear()

    for line in text.splitlines():
        if line.strip().startswith("|"):
            table.append(line)
            continue
        flush()
        heading = re.match(r"(#+)\s+(.*)", line)
        if heading:
            out.append(f"<h4>{inline(heading.group(2))}</h4>")
        elif line.strip():
            out.append(f"<p>{inline(line.strip())}</p>")
    flush()
    return "\n".join(out)


def section(title: str, body: str, opened: bool = False) -> str:
    return f"<details{' open' if opened else ''}><summary>{html.escape(title)}</summary>{body}</details>"


def brief_block(folder: Path) -> str:
    slug = folder.name
    counted = io.StringIO()
    with redirect_stdout(counted):
        check_brief.main(["check_brief", str(folder)])
    text = (folder / f"{slug}.brief.txt").read_text(encoding="utf-8")
    paragraphs = "".join(f"<p>{html.escape(p.strip())}</p>" for p in re.split(r"\n\s*\n", text) if p.strip())
    parts = [f"<h2>{html.escape(slug)}</h2>", section("The brief", f'<div class="brief">{paragraphs}</div>', True)]
    parts.append(section("The counts", f"<pre>{html.escape(counted.getvalue())}</pre>", True))
    for title, name in FILES:
        path = folder / name
        if path.exists():
            parts.append(section(title, markdown(path.read_text(encoding="utf-8"))))
    seats = sorted((folder / "seats").glob("*.md")) if (folder / "seats").is_dir() else []
    for path in seats:
        parts.append(section(f"Seat: {path.stem}", markdown(path.read_text(encoding="utf-8"))))
    return "\n".join(parts)


def build(folders: list[Path]) -> str:
    body = "\n<hr>\n".join(brief_block(folder) for folder in folders)
    title = folders[0].name if len(folders) == 1 else f"Batch of {len(folders)} briefs"
    return (
        f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{html.escape(title)}</title><style>{STYLE}</style></head><body><h1>{html.escape(title)}</h1>\n{body}\n</body></html>\n"
    )


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    Path(argv[1]).write_text(build([Path(a) for a in argv[2:]]), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
