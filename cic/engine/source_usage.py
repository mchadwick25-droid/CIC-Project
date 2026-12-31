#!/usr/bin/env python3
"""Source usage: what a Library text is known to be used for, and what a page or record is known to rest on.

One lookup, two directions. Name a text and see what we hold, whose voice it is
and every record and page known to use it. Name a page, story, record or world
and see its known sources, and each source it names without saying which file.

    python cic/engine/source_usage.py anf04                  # a text, by file name or words of its title or author
    python cic/engine/source_usage.py origen                 # a page, by id, name or address
    python cic/engine/source_usage.py lpc.story.the-plague-and-the-enemies    # a record
    python cic/engine/source_usage.py lpc                    # a world, by its code
    python cic/engine/source_usage.py --counts               # known and unknown, for everything
    python cic/engine/source_usage.py --list unknown         # every source named without a file
    python cic/engine/source_usage.py --list broken          # every file or record named that does not exist
    python cic/engine/source_usage.py --list no-known-use    # every text nothing is known to use
Add --full to print every line instead of the first few of each group.

NOTHING IS STORED. Every answer is read from the live files at the moment it is
asked, so there is no index to rebuild and no list to keep by hand.

KNOWN MEANS AN IDENTIFIER ON FILE SAYS SO: the file name of a text in cic/texts/,
the id of a source record whose edition names one, or the row_id of a shelf row.
Each answer says where that identifier stands. Titles and authors are never
matched to files, because a title fits several editions and a match would be a
guess.

HOW A SOURCE ROW IS SORTED
  library    names a Library text, itself or through one source record
  part       cites a source record that names several texts, without saying which
  record     cites another record, whose own sources are shown there
  online     names a web address and no Library text
  not-held   cites a source record for an edition the Library does not hold
  unknown    names a work in words only
  broken     names a file or record that does not exist. Reported for its own sake,
             also when the same row names a text we hold

WHAT A LIBRARY TEXT IS THERE FOR
  evidence      tied to a claim: a timeline line, a quotation, a person's own words,
                a link's or story's source with its lines, a river card's reason, a
                brief's reference, or a source row of a record that states a claim
  listed        on a page's list of sources or writings, tied to no claim
  unclassified  the data doesn't say. A note may support its line, differ from it or
                describe a scan; a record of what the sources don't tell us may cite
                a text because it was searched and is silent
  shelf         a named voice joined to a text by its shelf row, not by a claim
  mention       shapes a speaker's voice, or is named in passing
Each text is counted once, under the first of these that applies to it.

WHAT IS READ
  records/<world>/                       each record's `sources` rows
  cic-website/data/world-census.json     the source lists, timelines, quotations,
                                         stories, links, river cards and named
                                         voices behind the Church Family Tree
  cic/corpus-map/                        whose voice each text is
  Build/                                 working papers in a folder or file named
                                         for a page or a world. They show what a
                                         writer consulted or weighed, not what
                                         reached the page, so they are reported
                                         apart.

WHAT IT CANNOT SEE. A use nobody wrote down; whether a named text was read well;
which edition a title in words refers to; a second work named in words beside a file
in the same row; a use of one edition when the question
names another edition of the same work. "No known use" is never "unused". Lists
of modern books for further reading, and of works a person wrote, are not
sources and are not counted.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
from corpus_map import NON_BUCKET_FILES  # noqa: E402

REPO = HERE.parents[1]
YAML_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

FILE_NAME = re.compile(r"([A-Za-z0-9][\w.\-]*\.(?:txt|xml))\b")
TEXT_PATH = re.compile(r"cic/texts/(\w[\w.\-]*)")
WEB_ADDRESS = re.compile(r"https?://\S+|\b(?:[a-z0-9\-]+\.)+(?:org|com|net|edu|gov|int|va|de|fr|uk|ru)/\S+", re.I)
LINES = re.compile(r"[\s,;:(]*lines?\s+(\d[\d,\s\-\u2013]*\d|\d)")

LIBRARY, PART, RECORD, ONLINE, NOT_HELD, UNKNOWN, BROKEN = (
    "library", "part", "record", "online", "not-held", "unknown", "broken")
STATUSES = (LIBRARY, PART, RECORD, ONLINE, NOT_HELD, UNKNOWN, BROKEN)

EVIDENCE, LISTED, UNCLASSIFIED, SHELF, MENTION = "evidence", "listed", "unclassified", "shelf", "mention"
BASES = {
    EVIDENCE: "EVIDENCE FOR A CLAIM",
    LISTED: "LISTED AS A SOURCE, tied to no claim",
    UNCLASSIFIED: "UNCLASSIFIED, named beside a claim without saying whether it supports it",
    SHELF: "SHELF LINK ONLY, a named voice whose writing we hold",
    MENTION: "MENTION ONLY, not evidence for a claim",
}

# The census lists whose items are sources, with the words a reader sees for each.
SOURCE_LISTS = {
    "sources": "source list",
    "briefSources": "sources of the brief",
    "ownWords": "listed under their own words",
    "about": "listed under writings about them",
    "fromTheCouncil": "listed under writings from the council",
    "fromThoseThere": "listed under writings by those there",
    "writtenLater": "listed under later writings",
    "quotationOriginals": "quotation",
    "lines": "timeline",
    "people": "person named",
    "traditions": "tradition named",
    "briefReferences": "references of the brief",
    "source": "words of a person named",
}
# The lists whose items are each tied to one claim. An item of `sources` is tied to
# its story or link when it gives lines or a quotation. Every list not named here or in
# PAGE_LISTS is unclassified.
CLAIM_LISTS = {"quotationOriginals", "lines", "people", "traditions", "briefReferences", "source"}
PAGE_LISTS = {"briefSources", "ownWords", "about", "fromTheCouncil", "fromThoseThere", "writtenLater"}
# The record types whose sources aren't evidence for a claim, or may not be.
RECORD_BASIS = {"honest_limit": UNCLASSIFIED, "voice_craft": MENTION}
# Each file field of a census row, with the field that gives its lines.
FILE_FIELDS = (("file", "lines"), ("originalFile", "originalLines"), ("englishFile", "englishLines"))
KIND_WORDS = {None: "tradition", "person": "person", "major-council": "council",
              "cross-church movement": "cross-church movement"}
ROLE_WORDS = {"tradition": "own voice of", "context": "view from outside", "antecedent": "authority argued from by",
              "transmission": "kept and passed on by"}


@dataclass(frozen=True)
class Owner:
    """Whatever carries a source row: a record, a page, a story on a page, a link."""
    kind: str
    id: str
    name: str
    page: str | None = None   # the census entry whose page shows it
    world: str | None = None  # the world code, for a record


@dataclass(frozen=True)
class Row:
    owner: Owner
    where: str                # where the identifier, or the words, stand
    label: str                # what that place is, in plain words
    status: str
    words: str = ""
    file: str | None = None
    lines: str = ""
    via: str | None = None    # the record the answer came through
    basis: str = UNCLASSIFIED  # what the text is there for


def squeeze(text: object, limit: int = 0) -> str:
    out = " ".join(str(text or "").split())
    return out if not limit or len(out) <= limit else out[: limit - 1].rstrip() + "\u2026"


def read_front_matter(text: str) -> tuple[dict, str]:
    """A record file's front matter and body."""
    parts = re.match(r"---\n(.*?)\n---[ \t]*(?:\n(.*))?\Z", text, re.S)
    if not parts:
        return {}, text
    return yaml.load(parts[1], Loader=YAML_LOADER) or {}, parts[2] or ""  # noqa: S506 - a SafeLoader


class Usage:
    def __init__(self, repo: Path = REPO):
        self.repo = repo
        texts = repo / "cic" / "texts"
        self.texts = {p.name for p in texts.iterdir() if p.suffix in (".txt", ".xml")}
        self.census = json.loads((repo / "cic-website/data/world-census.json").read_text(encoding="utf-8"))
        self.entries = {m["id"]: m for m in self.census.get("movements", [])}

    # ---- what is on file -------------------------------------------------

    @cached_property
    def worlds(self) -> dict[str, dict]:
        out = {}
        for path in sorted((self.repo / "records" / "worlds").glob("*.yaml")):
            world = yaml.load(path.read_text(encoding="utf-8"), Loader=YAML_LOADER) or {}  # noqa: S506
            if world.get("kind") != "fixture":
                out[path.stem] = world
        return out

    @cached_property
    def records(self) -> dict[str, dict]:
        out = {}
        for code in self.worlds:
            for path in sorted((self.repo / "records" / code).glob("*/*.md")):
                text = path.read_text(encoding="utf-8")
                record, body = read_front_matter(text)
                if record.get("id"):
                    out[record["id"]] = {**record, "_path": path.relative_to(self.repo).as_posix(),
                                         "_text": text, "_world": code}
        return out

    @cached_property
    def shelf(self) -> list[dict]:
        """Every corpus-map row, with the entry it is shelved on."""
        out = []
        for path in sorted((self.repo / "cic" / "corpus-map").glob("*.yaml")):
            if path.name in NON_BUCKET_FILES:
                continue
            bucket = yaml.load(path.read_text(encoding="utf-8"), Loader=YAML_LOADER) or {}  # noqa: S506
            out += [{**row, "entry": path.stem} for row in bucket.get("works") or []]
        return out

    # ---- sorting a row ---------------------------------------------------

    def named(self, value: object) -> tuple[list[tuple[str, str]], list[str]]:
        """The Library texts a string names, each with the lines given after it, and the
        cic/texts/ paths in it that name no text."""
        text = squeeze(value)
        held = []
        for m in FILE_NAME.finditer(text):
            if m[1] in self.texts:
                lines = LINES.match(text, m.end())
                held.append((m[1], squeeze(lines[1]).strip(", ") if lines else ""))
        paths = (m[1].rstrip(".") for m in TEXT_PATH.finditer(text))
        return held, [p for p in paths if p not in self.texts and not (self.repo / "cic" / "texts" / p).exists()]

    def elsewhere(self, record_id: str) -> bool:
        """Whether a record kept outside records/<world>/ has this id: the fleet's own
        records and each world's log of searches."""
        homes = [*(self.repo / "engine").glob("*/records"), *(self.repo / "Build" / "worlds").glob("*/build/records")]
        return any(True for home in homes for _ in home.rglob(f"{record_id}.md"))

    def through_record(self, source_id: str) -> tuple[str, list[str]]:
        """The status a cited record gives, and the texts it names."""
        record = self.records.get(source_id)
        if record is None:
            return (RECORD if self.elsewhere(source_id) else BROKEN), []
        if record.get("record_type") != "source":
            return RECORD, []
        if record.get("kind") != "vendored":
            return NOT_HELD, []
        files = sorted({name for name, _ in self.named(record.get("edition"))[0]})
        return (UNKNOWN if not files else LIBRARY if len(files) == 1 else PART), files

    def sort_row(self, owner: Owner, where: str, label: str, words: str, held: list[tuple[str, str]],
                 missing: list[str], source_id: str | None = None, url: str | None = None,
                 basis: str = UNCLASSIFIED) -> list[Row]:
        """The rows one source row gives: what it names, and apart from that every file
        or record it names that does not exist."""
        words = squeeze(words)

        def row(status: str, name: str | None = None, lines: str = "", via: str | None = None) -> Row:
            return Row(owner, where, label, status, words, name, lines, via, basis)

        lost = [row(BROKEN, name) for name in dict.fromkeys(missing)]
        status, files = self.through_record(source_id) if source_id else (None, [])
        if status == BROKEN:
            lost.append(row(BROKEN, via=source_id))
        if held:
            return [row(LIBRARY, name, lines) for name, lines in dict.fromkeys(held)] + lost
        if source_id and status != BROKEN:
            return [row(status, name, via=source_id) for name in files or [None]] + lost
        if url or WEB_ADDRESS.search(words):
            words = squeeze(f"{words} {url or ''}")
            return [row(ONLINE)] + lost
        return lost or [row(UNKNOWN)]

    # ---- the conversation records ----------------------------------------

    def record_owner(self, record: dict) -> Owner:
        return Owner("record", record["id"], record["id"], world=record["_world"])

    @staticmethod
    def _source_row_lines(text: str) -> list[int]:
        """The line of the record file on which each `sources` row opens."""
        out, inside = [], False
        for n, line in enumerate(text.splitlines(), 1):
            if inside and re.match(r"[A-Za-z_-]+:|---", line) and not line.startswith("- "):
                break
            if inside and re.match(r" {0,2}- ", line):
                out.append(n)
            inside = inside or line.startswith("sources:")
        return out

    @cached_property
    def record_rows(self) -> list[Row]:
        out = []
        for record in self.records.values():
            if record.get("record_type") == "source":
                continue
            owner = self.record_owner(record)
            starts = self._source_row_lines(record["_text"])
            for i, row in enumerate(record.get("sources") or []):
                held, missing = self.named(row.get("locus"))
                where = f"{record['_path']}{f':{starts[i]}' if i < len(starts) else ''} sources[{i}]"
                words = f"{row.get('source_id') or ''} {row.get('locus') or ''}"
                out += self.sort_row(owner, where, "source row", words, held, missing, row.get("source_id"),
                                     basis=RECORD_BASIS.get(record.get("record_type"), EVIDENCE))
        return out

    @cached_property
    def record_notes(self) -> dict[str, list[str]]:
        """Text -> records that name it only outside their source rows, and source
        records for an edition we don't hold that name it in passing. Not a use:
        a check, a search that found nothing, a remark."""
        used = {(r.owner.id, r.file) for r in self.record_rows}
        out = defaultdict(list)
        for record in self.records.values():
            source = record.get("record_type") == "source"
            if source and record.get("kind") == "vendored":
                continue
            unwrapped = re.sub(r"-\n\s*", "-", record["_text"])  # a file name can break at a hyphen
            for name in {name for name, _ in self.named(unwrapped)[0]}:
                if source or (record["id"], name) not in used:
                    out[name].append(record["id"])
        return out

    @cached_property
    def source_records(self) -> dict[str, list[str]]:
        """Text -> the source records of an edition we hold in it."""
        out = defaultdict(list)
        for record in self.records.values():
            if record.get("record_type") == "source" and record.get("kind") == "vendored":
                for name in {name for name, _ in self.named(record.get("edition"))[0]}:
                    out[name].append(record["id"])
        return out

    # ---- the Church Family Tree ------------------------------------------

    @cached_property
    def owners(self) -> list[tuple[Owner, dict, str]]:
        """Everything in the census that carries sources, with its data and its place in the file."""
        out = []
        for entry in self.entries.values():
            eid = entry["id"]
            kind = KIND_WORDS.get(entry.get("kind"), str(entry.get("kind")))
            data = {k: v for k, v in entry.items() if k != "documentedStories"}
            out.append((Owner(kind, eid, entry.get("name", eid), page=eid), data, f"movements[{eid}]"))
            for i, story in enumerate(entry.get("documentedStories") or []):
                out.append((Owner("story", f"{eid}#{i}", story.get("title", ""), page=eid), story,
                            f"movements[{eid}].documentedStories[{i}]"))
        for story in self.census.get("stories") or []:
            out.append((Owner("map story", story["id"], story.get("title", "")), story, f"stories[{story['id']}]"))
        for edge in self.census.get("edges") or []:
            ends = " to ".join(self.entries.get(edge[k], {}).get("name", edge[k]) for k in ("from", "to"))
            out.append((Owner("link", edge["id"], ends), edge, f"edges[{edge['id']}]"))
        for card in self.census.get("riverCards") or []:
            out.append((Owner("river card", card["id"], card.get("title", "")), card, f"riverCards[{card['id']}]"))
        for era in self.census.get("eras") or []:
            out.append((Owner("era", str(era.get("no")), era.get("title", "")), era, f"eras[{era.get('no')}]"))
        return out

    @cached_property
    def shelf_rows_by_id(self) -> dict[str, dict]:
        return {row["row_id"]: row for row in self.shelf if row.get("row_id")}

    @cached_property
    def tree_rows(self) -> list[Row]:
        out = []
        for owner, data, base in self.owners:
            out += self._walk(owner, data, base, "")
        return out

    def _walk(self, owner: Owner, node: object, where: str, field: str) -> list[Row]:
        if isinstance(node, list):
            return [row for i, item in enumerate(node) for row in self._walk(owner, item, f"{where}[{i}]", field)]
        if isinstance(node, str):
            held, missing = self.named(node)
            if field == "briefReferences" or held or missing:
                return self.sort_row(owner, where, SOURCE_LISTS.get(field, f"named in {field}"), node, held, missing,
                                     basis=EVIDENCE if field in CLAIM_LISTS else UNCLASSIFIED)
            return []
        if not isinstance(node, dict):
            return []
        if node.get("held"):
            row = self.shelf_rows_by_id.get(node["held"])
            name = (row or {}).get("source_file")
            return [Row(owner, f"{where}.held", "named voice whose writing we hold", LIBRARY if name in self.texts else BROKEN,
                        squeeze(node.get("name")), name if name in self.texts else node["held"], via=node["held"], basis=SHELF)]
        if any(node.get(f) for f, _ in FILE_FIELDS) or (
                field in SOURCE_LISTS and any(node.get(k) for k in ("work", "title", "reference"))):
            return self._census_row(owner, node, where, field)
        return [row for key, value in node.items() if key != "modernWorks"
                for row in self._walk(owner, value, f"{where}.{key}", key)]

    def _census_row(self, owner: Owner, node: dict, where: str, field: str) -> list[Row]:
        label = SOURCE_LISTS.get(field, field)
        cited = field in CLAIM_LISTS or (field == "sources" and bool(node.get("lines") or node.get("quote")))
        basis = EVIDENCE if cited else LISTED if field in PAGE_LISTS else UNCLASSIFIED
        words = ", ".join(squeeze(node[k]) for k in ("author", "work", "title", "reference") if node.get(k))
        if node.get("when") and label == "timeline":
            label = f"timeline, {squeeze(node['when'])}"
        if node.get("type"):
            label = f"{label}, {node['type']}"
        held, missing = [], []
        for file_field, lines_field in FILE_FIELDS:
            found, lost = self.named(node.get(file_field))
            held += [(name, squeeze(node.get(lines_field)) or lines) for name, lines in found]
            missing += lost or ([squeeze(node[file_field])] if node.get(file_field) and not found else [])
        for key in ("work", "title", "reference", "locus"):
            found, lost = self.named(node.get(key))
            held += [pair for pair in found if pair[0] not in {name for name, _ in held}] if held else found
            missing += lost
        rows = []
        for key, value in node.items():
            if key not in {"work", "title", "reference", "locus"} | {f for pair in FILE_FIELDS for f in pair}:
                known = {name for name, _ in held}
                found, lost = self.named(value) if isinstance(value, str) else ([], [])
                noted = [pair for pair in found if pair[0] not in known]
                if noted or lost:
                    rows += self.sort_row(owner, f"{where}.{key}", f"{label}, in a note on it", words, noted, lost)
        if any(row.status == LIBRARY for row in rows) and not held and not missing:
            return rows
        return self.sort_row(owner, where, label, words, held, missing, node.get("source_id"), node.get("url"), basis) + rows

    # ---- the working papers ----------------------------------------------

    def paper_owner(self, path: str) -> str | None:
        """The page or world a working paper's own path names."""
        parts = path.split("/")
        for part in reversed(parts):
            if part.split(".")[0] in self.entries:
                return part.split(".")[0]
        if parts[:2] == ["Build", "worlds"] and len(parts) > 3 and parts[2] in self.worlds:
            return self.worlds[parts[2]].get("census_id") or parts[2]
        return None

    def papers(self, text: str | None = None, page: str | None = None) -> dict[str, dict[str, set[str]]]:
        """Text -> page or world -> the working papers that name the text, with "" for
        papers tied to neither. Naming a text or a page reads only the papers that
        could answer."""
        what = ["-F", "-e", text] if text else ["-E", "-e", r"[A-Za-z0-9][A-Za-z0-9_.-]*\.(txt|xml)"]
        where = ["Build"]
        if page:
            where = [f"Build/*{page}*"] + [f"Build/worlds/{code}/" for code, w in self.worlds.items() if w.get("census_id") == page]
        found = subprocess.run(["git", "grep", "--untracked", "-Io", *what, "--", *where],
                               cwd=self.repo, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if found.returncode > 1:
            raise SystemExit(f"could not search the working papers: {found.stderr.strip()}")
        out: dict = defaultdict(lambda: defaultdict(set))
        for line in set(found.stdout.splitlines()):
            path, _, name = line.partition(":")
            if name not in self.texts:
                continue
            owner = self.paper_owner(path) or ""
            if page in (None, owner):
                out[name][owner].add(path)
        return out

    # ---- finding what was asked about ------------------------------------

    @cached_property
    def rows(self) -> list[Row]:
        return self.record_rows + self.tree_rows

    def find(self, query: str) -> dict[str, list]:
        """What a query names: {"text": [...], "entry": [...], "story": [...], "record": [...], "world": [...]}.
        An exact name gives that one thing; otherwise everything holding all the words."""
        query = query.strip()
        slug = re.sub(r"\.html$", "", query.split("?")[0].split("#")[0].rstrip("/").rsplit("/", 1)[-1])
        if slug in self.texts:
            return {"text": [slug]}
        by_stem = [t for t in self.texts if t.rsplit(".", 1)[0] == slug]
        if by_stem:
            return {"text": by_stem}
        if slug in self.entries:
            return {"entry": [slug]}
        if slug in self.worlds:
            return {"world": [slug]}
        if slug in self.records or slug.removesuffix(".md") in self.records:
            return {"record": [slug if slug in self.records else slug.removesuffix(".md")]}
        words = query.lower().split()
        shelved = defaultdict(str)
        for row in self.shelf:
            shelved[row.get("source_file")] += f" {row.get('work')} {row.get('author')}".lower()

        def holds(text: str) -> bool:
            return all(w in text for w in words)

        exact = [e for e, m in self.entries.items() if m.get("name", "").lower() == query.lower()]
        if exact:
            return {"entry": exact}
        others = [o for o, _, _ in self.owners if o.kind in ("story", "map story", "river card")]
        out = {
            "text": sorted(t for t in self.texts if holds(t.lower() + shelved[t])),
            "entry": [e for e, m in self.entries.items()
                      if holds(" ".join(str(m.get(k) or "") for k in ("id", "name", "shortName", "informalName")).lower())],
            "story": [o for o in others if holds(o.name.lower())],
            "record": [r for r in self.records if holds(r.lower())],
        }
        return {k: v for k, v in out.items() if v}


# ---- printing ------------------------------------------------------------

def some(items: list[str], full: bool, limit: int = 8, indent: str = "    ") -> list[str]:
    shown = items if full else items[:limit]
    rest = len(items) - len(shown)
    return [indent + line for line in shown] + ([f"{indent}... and {rest} more (--full)"] if rest else [])


def count_of(n: int, one: str, many: str | None = None) -> str:
    return f"{n:,} {one if n == 1 else many or one + 's'}"


def site(entry_id: str) -> str:
    return f"churchfamilytree.com/tree/{entry_id}.html"


def summarise(rows: list[Row]) -> str:
    """The places of several rows on one line, each with its lines."""
    places: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        places[re.sub(r"^timeline, .*", "timeline", row.label)].append(row.lines)
    out = []
    for label, lines in places.items():
        given = [x for x in dict.fromkeys(lines) if x]
        times = f" x{len(lines)}" if len(lines) > 1 else ""
        out.append(f"{label}{times}" + (f" (lines {'; '.join(given[:3])}{'; ...' if len(given) > 3 else ''})" if given else ""))
    return ", ".join(out)


def show_text(u: Usage, name: str, full: bool = False) -> str:
    import texts_registry as registry
    header = registry.read_header(u.repo / "cic" / "texts" / name)
    out = [name, "", "WHAT WE HOLD",
           f"  {registry.title_declared(header) or 'no title line in the file'}",
           f"  language: {registry.language_declared(header)}; rights: {registry.rights_declared(header) or 'not stated in the file'}",
           f"  cic/texts/{name}"]

    shelf = [r for r in u.shelf if r.get("source_file") == name]
    out += ["", "WHOSE VOICE IT IS  (cic/corpus-map/)"]
    out += some([f"{ROLE_WORDS.get(r['role'], r['role'])} {u.entries.get(r['entry'], {}).get('name', r['entry'])}: "
                 f"{squeeze(r.get('work'), 90)}" for r in shelf], full, indent="  ") or ["  on no shelf"]

    known = [r for r in u.rows if r.file == name and r.status == LIBRARY]
    by_owner: dict[Owner, list[Row]] = defaultdict(list)
    for r in sorted(known, key=lambda r: list(BASES).index(r.basis)):
        by_owner[r.owner].append(r)
    out += ["", "KNOWN USES, each under the strongest thing it is there for"]
    for basis, heading in BASES.items():
        owners = {o: rows for o, rows in by_owner.items() if rows[0].basis == basis}
        if not owners:
            continue
        kinds = Counter(o.kind for o in owners)
        pages = {o.page for o in owners if o.page}
        out.append(f"  {heading}: " + ", ".join(
            [count_of(kinds["record"], "record")] * bool(kinds["record"]) + [count_of(len(pages), "Tree page")] * bool(pages)
            + [count_of(n, k) for k, n in kinds.items() if k in ("link", "river card", "era", "map story")]))
        groups: dict[str, list[str]] = defaultdict(list)
        for o, rows in sorted(owners.items(), key=lambda kv: -len(kv[1]) if kv[0].kind != "record" else 0):
            if o.kind == "record":
                direct = [r for r in rows if not r.via]
                given = "; ".join(dict.fromkeys(r.lines for r in direct if r.lines))
                how = f"lines {squeeze(given, 60)}" if given else "names the file" if direct else f"through {rows[0].via}"
                groups[f"{u.worlds[o.world].get('display_name', o.world)} ({o.world}), records"].append(
                    f"{o.id}: {how}  [{(direct or rows)[0].where}]")
            else:
                groups[o.kind].append(f"{o.name}{f' [{o.page}.html]' if o.page else ''}: {summarise(rows)}  [{rows[0].where}]")
        for group, lines in groups.items():
            out += [f"    {group}: {len(lines)}"] + some(lines, full, indent="      ")

    part = {r.owner.id: r for r in u.rows if r.file == name and r.status == PART}
    if part:
        out += ["", f"KNOWN IN PART: {count_of(len(part), 'record or page cites', 'records or pages cite')} a source record "
                    "that names this text and others, without saying which"]
        out += some([f"{i}: through {r.via}  [{r.where}]" for i, r in part.items()], full)
    named_in = dict(u.papers(text=name).get(name, {}))
    untied = named_in.pop("", set())
    papers = {o: p for o, p in named_in.items()
              if o not in {r.owner.page for r in known} | {u.worlds[r.owner.world].get("census_id") for r in known if r.owner.world}}
    if papers:
        out += ["", f"NAMED ONLY IN WORKING PAPERS, for {count_of(len(papers), 'page or world', 'pages or worlds')} "
                    "whose finished text doesn't name it"]
        out += some([f"{u.entries.get(o, {}).get('name', o)}: {sorted(p)[0]}{f' and {len(p) - 1} more' if len(p) > 1 else ''}"
                     for o, p in sorted(papers.items())], full)
    if name in u.source_records:
        out += ["", f"SOURCE RECORDS FOR IT: {', '.join(u.source_records[name])}"]
    if name in u.record_notes:
        out += ["", "NAMED IN A RECORD'S NOTES, not among its sources"]
        out += some(u.record_notes[name], full)

    out += ["", "NOT KNOWN"]
    if not any(r.basis == EVIDENCE for r in known):
        out.append("  Nothing on file ties this text to a claim. That isn't proof that it is unused.")
    if untied:
        out.append(f"  {count_of(len(untied), 'other project file names', 'other project files name')} it, such as catalogs and "
                   "sweeps, but no page or world owns them.")
    shelved_on = {r["entry"] for r in shelf}
    near = [r for r in u.tree_rows if r.status == UNKNOWN and r.owner.page in shelved_on]
    if near:
        pages = Counter(r.owner.page for r in near)
        out.append(f"  The pages it is shelved for name {count_of(len(near), 'source')} in words only. Some may be this text; "
                   "the lookup doesn't guess:")
        out += some([f"{u.entries[p]['name']}: {n}  (source_usage.py {p})" for p, n in pages.most_common()], full)
    else:
        out.append("  No page it is shelved for names a source in words only.")
    return "\n".join(out)


def show_owners(u: Usage, title: str, rows: list[Row], full: bool = False, papers: str | None = None,
                shelf: str | None = None) -> str:
    out = [title]
    by_file: dict[str, list[Row]] = defaultdict(list)
    for r in rows:
        if r.status == LIBRARY:
            by_file[r.file].append(r)
    single = len({r.owner for r in rows}) <= 1

    def places(items: list[Row]) -> str:
        if single:
            return summarise(items)
        by_owner: dict[Owner, list[Row]] = defaultdict(list)
        for r in items:
            by_owner[r.owner].append(r)
        if items[0].owner.kind == "record":
            return count_of(len(by_owner), "record") + ": " + squeeze(", ".join(o.id for o in by_owner), 0 if full else 160)
        return "; ".join((f"story \"{o.name}\": " if o.kind == "story" else "") + summarise(v) for o, v in by_owner.items())

    out += ["", f"KNOWN SOURCES: {count_of(len(by_file), 'Library text')}, from "
                f"{count_of(sum(map(len, by_file.values())), 'identifier')} on file"]
    for basis, heading in BASES.items():
        best = {name: items for name, items in by_file.items() if min(list(BASES).index(r.basis) for r in items) == list(BASES).index(basis)}
        if best:
            out.append(f"  {heading}: {len(best)}")
            for name, items in best.items():
                items.sort(key=lambda r: list(BASES).index(r.basis))
            out += some([f"{name}: {places(items)}  [{items[0].where}{f', through {items[0].via}' if items[0].via else ''}]"
                         for name, items in sorted(best.items(), key=lambda kv: -len(kv[1]))], full, 12)

    def listing(heading: str, status: str, limit: int = 8) -> None:
        found = [r for r in rows if r.status == status]
        if found:
            out.extend(["", f"{heading}: {len(found)}"])
            out.extend(some([(f"{r.owner.name}, " if not single else "") + f"{r.label}: {squeeze(r.words, 0 if full else 150)}"
                             + (f"  -> {r.file or r.via}" if r.file or r.status == BROKEN else "") + f"  [{r.where}]" for r in found], full, limit, "  "))

    listing("KNOWN IN PART, one of several texts its source record names", PART)
    listing("KNOWN TO REST ON ANOTHER RECORD, look that record up", RECORD)
    listing("KNOWN, AN ONLINE SOURCE", ONLINE)
    listing("KNOWN, AN EDITION WE DON'T HOLD", NOT_HELD)
    listing("NOT KNOWN, a source named in words only", UNKNOWN, 12)
    listing("BROKEN, a file or record named here that does not exist", BROKEN)
    if not rows:
        out += ["", "NOT KNOWN: no source of any kind is on file here."]
    if papers:
        found = {t: owners[papers] for t, owners in u.papers(page=papers).items() if t not in by_file}
        if found:
            out += ["", f"NAMED ONLY IN ITS WORKING PAPERS: {count_of(len(found), 'text')}. Whether "
                        "the finished text rests on them isn't recorded"]
            out += some([f"{t}: {sorted(p)[0]}{f' and {len(p) - 1} more' if len(p) > 1 else ''}"
                         for t, p in sorted(found.items())], full, indent="  ")
    on_shelf = {r["source_file"] for r in u.shelf if r["entry"] == shelf}
    if on_shelf:
        rest = sorted(on_shelf - set(by_file))
        out += ["", f"ON ITS SHELF: {count_of(len(on_shelf), 'Library text')}, {len(rest)} of them not among the known sources above"]
        out += some(rest, full, indent="  ")
    return "\n".join(out)


def show(u: Usage, query: str, full: bool = False) -> str:
    found = u.find(query)
    if sum(len(v) for v in found.values()) != 1:
        if not found:
            return f"Nothing in the Library, the records or the Church Family Tree matches {query!r}."
        out = [f"{query!r} matches several things. Ask again with one of these:"]
        for kind, items in found.items():
            names = [i.name if isinstance(i, Owner) else f"{i}  ({u.entries[i]['name']})" if kind == "entry" else i for i in items]
            out += ["", f"{kind}: {len(items)}"] + some(names, full, 15, "  ")
        return "\n".join(out)
    (kind, (item,)), = found.items()
    if kind == "text":
        return show_text(u, item, full)
    if kind == "entry":
        entry = u.entries[item]
        code = next((c for c, w in u.worlds.items() if w.get("census_id") == item), None)
        title = f"{entry['name']}, {KIND_WORDS.get(entry.get('kind'), entry.get('kind'))}\n{site(item)}"
        if code and (n := sum(r["_world"] == code for r in u.records.values())):
            title += f"\nIts conversation has {count_of(n, 'record')} of its own: source_usage.py {code}"
        return show_owners(u, title, [r for r in u.tree_rows if r.owner.page == item], full, item, item)
    if kind == "story":
        title = f"{item.name}, {item.kind}" + (f"\n{site(item.page)}" if item.page else "")
        return show_owners(u, title, [r for r in u.tree_rows if r.owner == item], full)
    if kind == "world":
        n = sum(r["_world"] == item for r in u.records.values())
        census_id = u.worlds[item].get("census_id")
        return show_owners(u, f"{u.worlds[item].get('display_name', item)} ({item}), {count_of(n, 'record')}",
                           [r for r in u.record_rows if r.owner.world == item], full, census_id, census_id)
    record = u.records[item]
    if record.get("record_type") == "source":
        status, files = u.through_record(item)
        users = sorted({r.owner.id for r in u.rows if r.via == item} | {
            r["id"] for r in u.records.values() for s in r.get("sources") or [] if s.get("source_id") == item})
        return "\n".join([f"{item}, source record  [{record['_path']}]", "",
                          "Library texts its edition names: " + (", ".join(files) or f"none ({status})"), "",
                          f"CITED BY: {len(users)}", *some(users, full, 15, "  ")])
    return show_owners(u, f"{item}, {record.get('record_type')} record  [{record['_path']}]",
                       [r for r in u.record_rows if r.owner.id == item], full)


def tally(u: Usage) -> dict:
    """The figures --counts prints. Each text falls in the first group that holds it."""
    held_rows = [r for r in u.rows if r.status == LIBRARY]
    of_basis = {b: {r.file for r in held_rows if r.basis == b} for b in BASES}
    in_place = {b: ({r.file for r in held_rows if r.basis == b and r.owner.kind == "record"},
                    {r.file for r in held_rows if r.basis == b and r.owner.kind != "record"}) for b in BASES}
    groups, taken = {}, set()
    for group, found in [*of_basis.items(),
                         ("part", {r.file for r in u.rows if r.status == PART}),
                         ("notes", set(u.record_notes)),
                         ("papers", {t for t, owners in u.papers().items() if any(owners)}),
                         ("none", set(u.texts))]:
        groups[group] = found - taken
        taken |= found
    by_kind: dict[str, Counter] = defaultdict(Counter)
    seen: dict[str, dict[str, set]] = defaultdict(lambda: defaultdict(set))
    counted = set()
    for r in u.rows:
        seen[r.owner.kind][r.status].add(r.owner)
        if (r.where, r.status) not in counted:
            counted.add((r.where, r.status))
            by_kind[r.owner.kind][r.status] += 1
    totals = Counter(o.kind for o, _, _ in u.owners)
    totals["record"] = sum(r.get("record_type") != "source" for r in u.records.values())
    return {"texts": len(u.texts), "groups": groups, "in_place": in_place, "bases": Counter(r.basis for r in held_rows),
            "shelved": {r.get("source_file") for r in u.shelf}, "rows": by_kind, "owners": totals, "seen": seen}


def show_counts(u: Usage) -> str:
    t = tally(u)
    g = t["groups"]
    out = ["LIBRARY TEXTS, each counted once under the first line that fits", f"  {t['texts']:>6,} held"]
    for basis, heading in BASES.items():
        records, tree = (len(x & g[basis]) for x in t["in_place"][basis])
        out.append(f"  {len(g[basis]):>6,} {heading[0] + heading[1:].lower()}" + (f": {records:,} in records, {tree:,} in the Tree" if g[basis] else ""))
    out += [f"  {len(g['part']):>6,} known only through a source record that names several texts",
            f"  {len(g['notes']):>6,} named only in a record's notes",
            f"  {len(g['papers']):>6,} named only in the working papers of a page or world",
            f"  {len(g['none']):>6,} with no known use, {len(g['none'] & t['shelved']):,} of them on a tradition's shelf", "",
            "IDENTIFIERS THAT NAME A LIBRARY TEXT, by what the text is there for",
            "  " + ", ".join(f"{b} {t['bases'][b]:,}" for b in BASES), "",
           "SOURCE ROWS, by what carries them",
           f"  {'':22}{'library':>9}{'part':>7}{'record':>8}{'online':>8}{'not held':>10}{'unknown':>9}{'broken':>8}"]
    total: Counter = Counter()
    for kind, counts in t["rows"].items():
        total += counts
        out.append(f"  {kind:22}" + "".join(f"{counts[s]:>{w},}" for s, w in zip(STATUSES, (9, 7, 8, 8, 10, 9, 8))))
    out.append(f"  {'all':22}" + "".join(f"{total[s]:>{w},}" for s, w in zip(STATUSES, (9, 7, 8, 8, 10, 9, 8))))
    marks = Counter((re.search(r", (primary|secondary|reference|tradition)$", r.label) or [None, "unmarked"])[1]
                    for r in u.rows if r.status == UNKNOWN)
    out += ["", "  The unknown rows are marked: " + ", ".join(f"{k} {n:,}" for k, n in marks.most_common())]
    out += ["", "HOW MANY NAME A LIBRARY TEXT AT ALL"]
    for kind, n in t["owners"].items():
        named = len(t["seen"][kind][LIBRARY])
        evidence = len({r.owner for r in u.rows if r.owner.kind == kind and r.status == LIBRARY and r.basis == EVIDENCE})
        any_row = len(set().union(*t["seen"][kind].values())) if t["seen"][kind] else 0
        out.append(f"  {kind:22}{named:>6,} of {n:,}, {evidence:,} as evidence; {n - any_row:,} carry no source row")
    return "\n".join(out)


def show_list(u: Usage, which: str) -> str:
    if which == "no-known-use":
        return "\n".join(sorted(tally(u)["groups"]["none"]))
    if which == "broken":
        return "\n".join(f"{r.owner.kind}\t{r.owner.page or r.owner.id}\t{r.file or r.via}\t{r.words}\t{r.where}"
                         for r in u.rows if r.status == BROKEN)
    return "\n".join(f"{r.owner.kind}\t{r.owner.page or r.owner.id}\t{r.owner.name}\t{r.label}\t{r.words}\t{r.where}"
                     for r in u.rows if r.status == UNKNOWN)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="What a Library text is known to be used for, and what a page or record rests on.")
    parser.add_argument("query", nargs="*", help="a text, a page, a story, a record or a world code")
    parser.add_argument("--counts", action="store_true", help="known and unknown, for everything")
    parser.add_argument("--list", choices=("unknown", "broken", "no-known-use"), help="print one whole list")
    parser.add_argument("--full", action="store_true", help="print every line")
    args = parser.parse_args(argv)
    if not (args.query or args.counts or args.list):
        parser.print_help()
        return 2
    u = Usage()
    print(show_counts(u) if args.counts else show_list(u, args.list) if args.list else show(u, " ".join(args.query), args.full))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
