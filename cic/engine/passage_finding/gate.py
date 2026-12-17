"""The gate a found passage passes before it may become a draft record.

A proposal names a passage, the words to quote from it, who speaks them, the setting, and the claim the passage supports.
It passes only when every code check passes and a blind reader, reading the passage in its setting, agrees on the
speaker, the setting and the claim. A proposal that fails is dropped, never repaired; narrowing.py gives a claim
failure one narrowing pass.

Code checks:
  quote_verbatim   the quote is in the vendored file, inside the passage's own lines, by the verbatim grammar the
                   records gate uses (engine/m1/quote_verbatim.py)
  quote_in_passage the quote's words are inside the passage the reader judged, not its neighbours
  work             the passage is bound to one tradition row of the world's corpus map, the proposal names that row,
                   and a named source record is shelved on that row
  dates            the proposal's years sit inside the world's window and overlap the row's own dated window
"""
import hashlib
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

from . import texts
from .paths import RECORDS_DIR, REPO_ROOT, TEXTS_DIR

BRIEF = Path(__file__).resolve().parent / "briefs" / "gate_reader.txt"
SETTING_FIELDS = ("said_by", "to_whom", "occasion", "answers")
YES, NO = "yes", "no"


@dataclass
class Proposal:
    proposal_id: str
    world: str
    passage_id: str
    file: str
    line_start: int
    line_end: int
    row_id: str
    work: str
    quote: str
    speaker: str
    setting: dict
    claim: str
    years: dict
    source_id: str | None = None
    question_id: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "Proposal":
        return cls(**{k: data.get(k) for k in cls.__dataclass_fields__})


@dataclass
class Check:
    name: str
    ok: bool
    detail: str = ""


@dataclass
class Verdict:
    speaker_agrees: bool
    setting_agrees: bool
    claim_supported: bool
    who_speaks: str = ""
    note: str = ""
    unsupported_part: str = ""

    @property
    def passed(self) -> bool:
        return self.speaker_agrees and self.setting_agrees and self.claim_supported


@dataclass
class Decision:
    proposal_id: str
    outcome: str
    checks: list = field(default_factory=list)
    verdict: dict | None = None


def brief_digest(path: Path = BRIEF) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def file_lines(file: str) -> list[str]:
    return (TEXTS_DIR / file).read_text(encoding="utf-8", errors="replace").split("\n")


def line_span(file: str, byte_start: int, byte_end: int) -> tuple[int, int]:
    """The 1-based first and last line of the file that a byte range touches."""
    data = (TEXTS_DIR / file).read_bytes()
    return data.count(b"\n", 0, byte_start) + 1, data.count(b"\n", 0, max(byte_end - 1, byte_start)) + 1


def _quote_verbatim(p: Proposal) -> Check:
    from engine.m1.quote_verbatim import strip_edition_apparatus, verify_quote_text

    lines = file_lines(p.file)
    if not (1 <= p.line_start <= p.line_end <= len(lines)):
        return Check("quote_verbatim", False, f"lines {p.line_start}-{p.line_end} are outside the file ({len(lines)} lines)")
    span = "\n".join(lines[p.line_start - 1:p.line_end])
    result = verify_quote_text(p.quote, strip_edition_apparatus(span, p.file), source_is_xml=p.file.endswith(".xml"))
    if result.verified:
        return Check("quote_verbatim", True, ", ".join(sorted(result.classes_used)))
    return Check("quote_verbatim", False, f"not found in lines {p.line_start}-{p.line_end}: {result.failed_segment!r}")


def _quote_in_passage(p: Proposal, passage: texts.Passage | None) -> Check:
    if passage is None:
        return Check("quote_in_passage", False, f"no passage {p.passage_id} in the index")
    if passage.file != p.file:
        return Check("quote_in_passage", False, f"passage is in {passage.file}, proposal names {p.file}")
    return Check("quote_in_passage", texts.holds(passage.text, p.quote), "" if texts.holds(passage.text, p.quote)
                 else "the quote's words are not one run inside the passage")


def source_records(world: str, records_dir: Path = RECORDS_DIR) -> dict[str, dict]:
    import yaml

    out = {}
    for path in sorted((records_dir / world / "source").glob("*.md")):
        head = path.read_text(encoding="utf-8").split("---", 2)[1]
        data = yaml.safe_load(head) or {}
        out[data.get("id")] = data
    return out


def _work(p: Proposal, passage: texts.Passage | None, rows: dict, sources: dict) -> Check:
    from .search.lens import bound_row

    if passage is None:
        return Check("work", False, "no passage")
    file_rows = rows.get(passage.file) or []
    bound = bound_row(file_rows, passage.division_locus)
    if not bound:
        return Check("work", False, "the passage is not bound to exactly one row of the world's corpus map")
    row = next(r for r in file_rows if r["row_id"] == bound)
    if row.get("role") != "tradition":
        return Check("work", False, f"row {bound} has role {row.get('role')}, not tradition")
    if p.row_id != bound:
        return Check("work", False, f"proposal names row {p.row_id}, the passage is bound to {bound}")
    if p.source_id:
        source = sources.get(p.source_id)
        if source is None:
            return Check("work", False, f"no source record {p.source_id}")
        if source.get("shelf_row") != bound:
            return Check("work", False, f"{p.source_id} is shelved on {source.get('shelf_row')}, not {bound}")
    return Check("work", True, bound)


def _dates(p: Proposal, rows: dict, window: dict) -> Check:
    years = p.years or {}
    start, end = years.get("from"), years.get("to")
    if not isinstance(start, int) or not isinstance(end, int) or start > end:
        return Check("dates", False, f"years {years} are not a span")
    if start < window["start"] or end > window["end"]:
        return Check("dates", False, f"years {start}-{end} fall outside the world's window {window['start']}-{window['end']}")
    row = next((r for rs in rows.values() for r in rs if r["row_id"] == p.row_id), None)
    dated = (row or {}).get("date") or {}
    if isinstance(dated.get("start"), int) and isinstance(dated.get("end"), int):
        if end < dated["start"] or start > dated["end"]:
            return Check("dates", False, f"years {start}-{end} miss the row's dated window {dated['start']}-{dated['end']}")
        return Check("dates", True, f"inside the row's window {dated['start']}-{dated['end']}")
    return Check("dates", True, "the row carries no dated window; the world's window holds")


def code_checks(p: Proposal, db: Path, rows: dict, window: dict, sources: dict) -> list[Check]:
    passage = texts.get(db, p.passage_id)
    return [_quote_verbatim(p), _quote_in_passage(p, passage), _work(p, passage, rows, sources), _dates(p, rows, window)]


def catalogued(passage: texts.Passage, rows: dict) -> dict:
    """The work and author the world's corpus map catalogues the passage under, or empty when no single row binds it."""
    from .search.lens import bound_row

    file_rows = rows.get(passage.file) or []
    bound = bound_row(file_rows, passage.division_locus)
    row = next((r for r in file_rows if r["row_id"] == bound), None) if bound else None
    if not row:
        return {}
    author = str(row.get("author") or "").replace("-", " ").title()
    return {"title": row.get("work") or "", "catalogued_author": author}


def reader_request(p: Proposal, db: Path, reader: str, rows: dict) -> dict:
    """What the blind reader sees: the work and its catalogued author, the passage in its setting, and the proposal's
    speaker, setting and claim. Never the question, the finder's rank, a record, a scholar or a note."""
    passage = texts.get(db, p.passage_id)
    return {
        "item_id": p.proposal_id,
        "reader": reader,
        "work": catalogued(passage, rows),
        **texts.setting_of(db, passage),
        "proposal": {"speaker": p.speaker, "setting": {k: v for k, v in (p.setting or {}).items() if v}, "claim": p.claim},
        "reply_format": {"item_id": "copy", "reader": "copy", "who_speaks": "text", "to_whom": "text", "occasion": "text",
                         "speaker_agrees": "yes|no", "setting_agrees": "yes|no", "claim_supported": "yes|no",
                         "unsupported_part": "the exact words of the claim or setting that the passage does not hold, or empty",
                         "note": "one sentence"},
    }


def parse_verdict(reply: dict) -> Verdict:
    def yes(name: str) -> bool:
        value = str(reply.get(name, "")).strip().casefold()
        if value not in (YES, NO):
            raise ValueError(f"{reply.get('item_id')}: {name} is {reply.get(name)!r}, not yes or no")
        return value == YES

    return Verdict(yes("speaker_agrees"), yes("setting_agrees"), yes("claim_supported"), str(reply.get("who_speaks", "")),
                   str(reply.get("note", "")), str(reply.get("unsupported_part", "")))


def decide(p: Proposal, checks: list[Check], verdict: Verdict | None) -> Decision:
    failed = [c for c in checks if not c.ok]
    if failed:
        outcome = "fail_code"
    elif verdict is None:
        outcome = "unread"
    elif verdict.passed:
        outcome = "pass"
    elif not verdict.speaker_agrees:
        outcome = "fail_speaker"
    else:
        outcome = "fail_claim"
    return Decision(p.proposal_id, outcome, [asdict(c) for c in checks], asdict(verdict) if verdict else None)


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def relative(path: Path) -> str:
    return str(Path(path).resolve().relative_to(REPO_ROOT))
