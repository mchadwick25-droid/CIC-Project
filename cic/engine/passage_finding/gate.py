"""The gate a found passage passes before it may become a draft record.

A proposal names a passage, the words to quote from it, who speaks them, the setting, and the claim the passage supports.
It holds only when every code check passes and a blind reader, reading the passage in its setting, agrees on the
speaker, the setting and the claim. A proposal that fails is dropped, never repaired; narrowing.py gives a claim
failure one narrowing pass.

A proposal that holds is evidence, and `settle` says what kind: the reader names whose testimony it is, and the shelf
says whose book carries it. It ends as `pass` when permission.py finds nothing against a Representative using it, and
otherwise as `evidence`, kept with its kind, its carrier, both dates and the reasons it is held. A speaker the reader
cannot settle is kept with the doubt and without a name.

Code checks:
  quote_verbatim   the quote is in the vendored file, inside the passage's own lines, by the verbatim grammar the
                   records gate uses (engine/m1/quote_verbatim.py)
  quote_in_passage the quote's words are inside the passage the reader judged, not its neighbours
  work             the passage is bound to one row of the world's corpus map, the proposal names that row, and a named
                   source record is shelved on that row
  dates            the years of the testimony, where given, are a span no later than the book that carries it
"""
import hashlib
import json
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path

from . import permission, texts
from .paths import RECORDS_DIR, REPO_ROOT, TEXTS_DIR

BRIEF = Path(__file__).resolve().parent / "briefs" / "gate_reader.txt"
SETTING_FIELDS = ("said_by", "to_whom", "occasion", "answers")
YES, NO = "yes", "no"
CANNOT_TELL = "cannot tell"
TESTIMONY = {
    permission.OWN_WORDS: "direct testimony",
    permission.QUOTED: "preserved quotation",
    "retold": "reported testimony",
    "charge": "accusation",
    "outside description": "outside observation",
    "editor or scholar": "scholarship",
    CANNOT_TELL: "uncertain",
}
OUTSIDE_AUTHOR = "outside author's own words"
UNDATED = "undated"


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
    testimony: str = ""

    @property
    def passed(self) -> bool:
        return self.speaker_agrees and self.setting_agrees and self.claim_supported


@dataclass
class Decision:
    proposal_id: str
    outcome: str
    checks: list = field(default_factory=list)
    verdict: dict | None = None
    evidence: dict | None = None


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
    if p.row_id != bound:
        return Check("work", False, f"proposal names row {p.row_id}, the passage is bound to {bound}")
    if p.source_id:
        source = sources.get(p.source_id)
        if source is None:
            return Check("work", False, f"no source record {p.source_id}")
        if source.get("shelf_row") != bound:
            return Check("work", False, f"{p.source_id} is shelved on {source.get('shelf_row')}, not {bound}")
    return Check("work", True, bound)


def carrier_date(row: dict) -> dict | None:
    """The span the shelf gives the book that carries the words, or None when it gives none."""
    dated = row.get("date") or {}
    if isinstance(dated.get("start"), int) and isinstance(dated.get("end"), int):
        return {"start": dated["start"], "end": dated["end"]}
    return None


def shelf_row(p: Proposal, rows: dict) -> dict:
    return next((r for rs in rows.values() for r in rs if r["row_id"] == p.row_id), {})


def _dates(p: Proposal, rows: dict) -> Check:
    years = p.years or {}
    if not years:
        return Check("dates", True, "the testimony is undated")
    start, end = years.get("from"), years.get("to")
    if not isinstance(start, int) or not isinstance(end, int) or start > end:
        return Check("dates", False, f"years {years} are not a span")
    carrier = carrier_date(shelf_row(p, rows))
    if carrier is None:
        return Check("dates", True, "the book that carries it is undated")
    if end > carrier["end"]:
        return Check("dates", False, f"years {start}-{end} run later than the book that carries them, {carrier['start']}-{carrier['end']}")
    return Check("dates", True, f"no later than its carrier, {carrier['start']}-{carrier['end']}")


def code_checks(p: Proposal, db: Path, rows: dict, sources: dict) -> list[Check]:
    passage = texts.get(db, p.passage_id)
    return [_quote_verbatim(p), _quote_in_passage(p, passage), _work(p, passage, rows, sources), _dates(p, rows)]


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
    speaker, setting and claim. Never the question, the finder's rank, a record, the shelf's role or date, or a note."""
    passage = texts.get(db, p.passage_id)
    return {
        "item_id": p.proposal_id,
        "reader": reader,
        "work": catalogued(passage, rows),
        **texts.setting_of(db, passage),
        "proposal": {"speaker": p.speaker, "setting": {k: v for k, v in (p.setting or {}).items() if v}, "claim": p.claim},
        "reply_format": {"item_id": "copy", "reader": "copy", "who_speaks": "text", "to_whom": "text", "occasion": "text",
                         "testimony": "|".join(TESTIMONY), "speaker_agrees": "yes|no", "setting_agrees": "yes|no", "claim_supported": "yes|no",
                         "unsupported_part": "the exact words of the claim or setting that the passage does not hold, or empty",
                         "note": "one sentence"},
    }


def parse_verdict(reply: dict) -> Verdict:
    def yes(name: str) -> bool:
        value = str(reply.get(name, "")).strip().casefold()
        if value not in (YES, NO):
            raise ValueError(f"{reply.get('item_id')}: {name} is {reply.get(name)!r}, not yes or no")
        return value == YES

    testimony = str(reply.get("testimony", "")).strip().casefold()
    if testimony and testimony not in TESTIMONY:
        raise ValueError(f"{reply.get('item_id')}: testimony is {testimony!r}, not one of {', '.join(TESTIMONY)}")
    return Verdict(yes("speaker_agrees"), yes("setting_agrees"), yes("claim_supported"), str(reply.get("who_speaks", "")),
                   str(reply.get("note", "")), str(reply.get("unsupported_part", "")), testimony)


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


def _attribution(testimony: str, speaker: str, said_by: str, author: str) -> str:
    carrier = author or "an unnamed author"
    if testimony == CANNOT_TELL:
        return f"speaker not certain, in a work catalogued under {carrier}"
    if testimony == permission.QUOTED:
        return f"{speaker}, as quoted by {carrier}"
    if testimony == "retold":
        return said_by if said_by and said_by != speaker else f"as retold by {carrier}"
    return speaker


def settle(p: Proposal, decision: Decision, verdict: Verdict | None, row: dict, rules: permission.Rules) -> Decision:
    """What a proposal that holds is evidence of, and whether a Representative may use it. Other outcomes stand."""
    doubtful = verdict is not None and verdict.testimony == CANNOT_TELL
    if not (decision.outcome == "pass" or decision.outcome == "fail_speaker" and doubtful and verdict.claim_supported):
        return decision
    if not verdict.testimony:
        raise ValueError(f"{p.proposal_id}: the reader did not say what kind of testimony this is")
    carrier, years = carrier_date(row), p.years or {}
    own = verdict.testimony == permission.OWN_WORDS
    if own and years and carrier and years["to"] < carrier["start"]:
        return replace(decision, outcome="fail_dates")
    kind = OUTSIDE_AUTHOR if own and row.get("role") != "tradition" else TESTIMONY[verdict.testimony]
    author = str(row.get("author") or "").replace("-", " ").title()
    held = permission.held_for(verdict.testimony, p.speaker, years, row, rules)
    evidence = {
        "kind": kind,
        "speaker": "" if doubtful else p.speaker,
        "attribution": _attribution(verdict.testimony, p.speaker, (p.setting or {}).get("said_by", ""), author),
        "setting": {} if doubtful else p.setting,
        "doubt": (verdict.note or "the reader could not settle who speaks") if doubtful else "",
        "own_words_survive": verdict.testimony in (permission.OWN_WORDS, permission.QUOTED),
        "testimony_years": years or UNDATED,
        "carrier": {"row_id": p.row_id, "role": row.get("role"), "work": row.get("work"), "author": row.get("author"),
                    "date": carrier or UNDATED, "edition_date": row.get("edition_date") or UNDATED},
        "representative": {"may_use": not held, "held_for": held},
    }
    return replace(decision, outcome="evidence" if held else "pass", evidence=evidence)


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def relative(path: Path) -> str:
    return str(Path(path).resolve().relative_to(REPO_ROOT))
