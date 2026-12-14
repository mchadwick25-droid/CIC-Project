"""Step 4 and 5: passage reading cards, written in-session from packets.

Which passages get a card: every passage of a kept target (for a whole
letter, the sections its reader named), and, to widen past the scholar's
choices, the passage just before and just after each one in the same letter
or treatise.

The card's lines that a writer composes (who speaks, what it says, what it is
doing, misuses, visitor questions, perspective) come back in a JSON reply.
The lines that are facts about the file (work, division, vendored file and
lines, the English counterpart where held) are written by code, never by the
writer. Import refuses a reply that names a passage not in its packet, leaves
one out, or echoes a text hash that differs; each card then gets the script
check (cardcheck) and is stored with its status.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from index.catalog import TEXTS_DIR

from . import cardcheck, gather, resolve, scholars, verify

BATCH = 10
EXCERPT_LINES = 5
CARD_FIELDS = ("passage_id", "text_hash", "who_speaks", "stance", "says", "doing", "not_for", "questions",
               "read_with_note", "perspective", "traces", "left_out")

INSTRUCTION = """You are writing passage reading cards for a library of early Christian sources. A card describes one passage of a primary source so that a search can find it and a later reader can use it in its right place. Cards are never shown as the source and never spoken as the source's own words.

Rules, all of them strict:
- Write only from the texts in this packet: the passage, its window (the passages just before and after), the letter's opening, and the work header. Never add a fact, name, date, number, place or event that is not in them. If you cannot support a line from the texts, leave it empty and say so in "left_out". Never guess.
- Every name, date or number you write must either appear in the texts in the same spelling, or be listed in "traces" as {{"your form": "the exact word(s) in the text"}} (for example {{"Carthage": "Carthagine"}}, {{"three": "tres"}}). A script checks this.
- Plain modern American English, short sentences, no jargon, no hedging filler. Do not quote the passage at length; describe it.
- The scholar's pages are a signpost only. Never quote the scholar and never carry the scholar's claims into the card's own lines. The scholar appears only in "perspective".

Fields:
- "who_speaks": who is speaking in this passage: the author, a quoted opponent, a bishop giving his vote, scripture being cited, a character. Name them as the texts do.
- "stance": the speaker's position toward the matter, from the texts (for example "writing to his own clergy as their bishop", "a bishop voting at the council", "writing in praise of his bishop; not an outside witness").
- "says": what the passage says, 1 or 2 sentences, at most 60 words.
- "doing": what the passage is doing in its argument (narrating, arguing, refuting, exhorting, instructing, ruling...) and toward what, one sentence.
- "not_for": 1 to 3 things this passage must not be used for (misreadings it invites, claims it does not support).
- "questions": 2 to 5 questions a modern visitor might ask in their own everyday words that this passage helps answer. Plain, short, first or second person is fine. No technical terms unless a visitor would use them.
- "read_with_note": one sentence on which neighboring passage it should be read with and why, or "".
- "perspective": for each LEAD listed under the passage: {{"lead_id": "...", "framing": "how the scholar uses this passage, in your own words, at most 30 words"}}. Use [] when the passage has no leads.
- "traces": as above. {{}} when every name and number appears as written.
- "left_out": list of field names you left empty and why, or [].
- "passage_id" and "text_hash": copy exactly from the packet.

Reply with one JSON object and nothing else, written to the reply path you were given:
{{"cards": [{{"passage_id": "...", "text_hash": "...", "who_speaks": "...", "stance": "...", "says": "...", "doing": "...", "not_for": ["..."], "questions": ["..."], "read_with_note": "...", "perspective": [], "traces": {{}}, "left_out": []}}]}}
One card per PASSAGE below, in any order, each exactly once.
"""


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def _line_span(file: str, start: int, end: int) -> tuple[int, int]:
    return scholars.byte_to_line(file, start), scholars.byte_to_line(file, max(start, end - 1))


def _family(passage) -> str:
    """The unit a window stays inside: a letter, or the whole treatise."""
    locus = passage.division_locus.split("/")[0]
    return locus.split(".")[0] if locus.startswith("letter") else passage.file


def neighbors(out_dir: Path, file: str, passage_id: str) -> tuple:
    seq = resolve.body(resolve.file_passages(str(out_dir), file))
    index = next(i for i, p in enumerate(seq) if p.passage_id == passage_id)
    here = seq[index]
    before = seq[index - 1] if index > 0 and _family(seq[index - 1]) == _family(here) else None
    after = seq[index + 1] if index + 1 < len(seq) and _family(seq[index + 1]) == _family(here) else None
    return before, here, after


def english_counterpart(work_key: str, locus: str) -> str | None:
    """Where the English of a letter is held: ANF 5 prints each letter in its
    own order and notes the Oxford (Hartel) number. Letter level only: the
    ANF chapter breaks are not matched to Hartel's sections."""
    if work_key != "epistulae" or not locus.startswith("letter"):
        return None
    number = int(re.match(r"letter(\d+)", locus).group(1))
    for div_id, oxford in anf_oxford_letters().items():
        if oxford == number:
            return f"{resolve.ANF05} div {div_id} (ANF's own numbering; Oxford/Hartel letter {number}; letter level only)"
    return None


_ROMAN_LOWER = re.compile(r"\b(?:Ep|Epistle)\.?\s*([ivxlc]+)\b", re.IGNORECASE)


def anf_oxford_letters() -> dict[str, int]:
    """ANF 5 letter div -> the Oxford number its note gives ("Oxford ed.: Ep. viii")."""
    if hasattr(anf_oxford_letters, "_cache"):
        return anf_oxford_letters._cache
    from .leads import roman
    data = (TEXTS_DIR / resolve.ANF05).read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<div3 id="(iv\.iv\.[ivxlc]+)"', data):
        chunk = data[m.end():m.end() + 2500]
        note = re.search(r"Oxford ed\.?[:;,]?\s*Ep\.?\s*([ivxlc]+)", chunk, re.IGNORECASE)
        if note:
            value = roman(note.group(1).upper())
            if value:
                out[m.group(1)] = value
    anf_oxford_letters._cache = out
    return out


def selection(out_dir: Path) -> dict[str, dict]:
    """passage_id -> {file, work, role ('cited' or 'neighbor'), targets, leads}."""
    rows = gather.read_leads(out_dir)
    all_targets = gather.targets(rows)
    chosen: dict[str, dict] = {}
    for key, item in verify.kept(out_dir).items():
        target = all_targets[key]
        if target["scope"] == "whole":
            by_locus = {p.division_locus.split("/")[0]: p.passage_id
                        for p in resolve.file_passages(str(out_dir), target["file"]) if p.passage_id in target["passage_ids"]}
            ids = [by_locus[s] for s in item["sections"] if s in by_locus]
        else:
            ids = list(target["passage_ids"])
        holding = [l["lead_id"] for l in item["leads"] if l["holds"] in ("yes", "partly")]
        for pid in ids:
            entry = chosen.setdefault(pid, {"file": target["file"], "work": target["work"], "role": "cited",
                                            "targets": [], "leads": [], "bears_on": set()})
            entry["role"] = "cited"
            entry["targets"].append(key)
            entry["leads"] += [l for l in holding if l not in entry["leads"]]
            entry["bears_on"] |= set(item["bears_on"])
    for pid, entry in list(chosen.items()):
        before, _, after = neighbors(out_dir, entry["file"], pid)
        for n in (before, after):
            if n is not None and n.passage_id not in chosen:
                chosen[n.passage_id] = {"file": entry["file"], "work": entry["work"], "role": "neighbor",
                                        "targets": [], "leads": [], "bears_on": set()}
    for entry in chosen.values():
        entry["bears_on"] = sorted(entry["bears_on"])
    return chosen


def where(out_dir: Path, passage, work_key: str) -> dict:
    work = resolve.WORKS[work_key]
    first, last = _line_span(passage.file, passage.byte_start, passage.byte_end)
    return {"work": work.title, "author": work.author, "division": passage.division_locus,
            "file": f"cic/texts/{passage.file}", "lines": [first, last],
            "english": english_counterpart(work_key, passage.division_locus)}


def supplied_text(out_dir: Path, pid: str, entry: dict) -> tuple[str, dict]:
    before, here, after = neighbors(out_dir, entry["file"], pid)
    work = resolve.WORKS[entry["work"]]
    opening = verify.letter_opening(out_dir, entry["file"], here.division_locus.split("/")[0])
    parts = {"header": f"{work.title}. {work.author}. {here.division_title}",
             "opening": opening or "", "before": " ".join(before.text.split()) if before else "",
             "passage": " ".join(here.text.split()), "after": " ".join(after.text.split()) if after else ""}
    return "\n".join(parts.values()), parts


def scholar_text(lead_rows: dict[str, dict], lead_ids: list[str]) -> str:
    texts = []
    for lead_id in lead_ids:
        lead = lead_rows[lead_id]
        first, last = scholars.page_span(lead["scholar_file"], lead["line"])
        s = scholars.SCHOLARS[lead["scholar"]]
        texts.append(f"{s.name} {s.title} {s.year}")
        texts.append("\n".join(scholars.lines_of(lead["scholar_file"])[first - 1:last]))
    return "\n".join(texts)


def export(out_dir: Path) -> list[Path]:
    chosen = selection(out_dir)
    lead_rows = {r["lead_id"]: r for r in gather.read_leads(out_dir)}
    directory = gather.work_dir(out_dir) / "cards"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "selection.json").write_text(json.dumps(chosen, indent=1), encoding="utf-8")
    cited_for = {l["lead_id"]: l["cited_for"] for item in json.loads(
        (gather.work_dir(out_dir) / "verify" / "verified.json").read_text(encoding="utf-8")) for l in item["leads"]}
    ordered = sorted(chosen, key=lambda pid: (chosen[pid]["file"], pid))
    paths = []
    for number, start in enumerate(range(0, len(ordered), BATCH), 1):
        batch = ordered[start:start + BATCH]
        parts = [INSTRUCTION]
        manifest = []
        for pid in batch:
            entry = chosen[pid]
            _, parts_text = supplied_text(out_dir, pid, entry)
            passage = neighbors(out_dir, entry["file"], pid)[1]
            parts.append(f"\n## PASSAGE {pid}\ntext_hash: {text_hash(passage.text)}\n"
                         f"Work header: {parts_text['header']}\nDivision: {passage.division_locus}")
            if parts_text["opening"]:
                parts.append(f"Opening of this letter (who writes to whom): {parts_text['opening']}")
            parts.append(f"WINDOW BEFORE: {parts_text['before'] or '(none in this work)'}")
            parts.append(f"PASSAGE: {parts_text['passage']}")
            parts.append(f"WINDOW AFTER: {parts_text['after'] or '(none in this work)'}")
            for lead_id in entry["leads"]:
                lead = lead_rows[lead_id]
                text = scholars.lines_of(lead["scholar_file"])
                lo, hi = max(1, lead["line"] - EXCERPT_LINES), min(len(text), lead["line"] + EXCERPT_LINES)
                excerpt = "\n".join(t.strip() for t in text[lo - 1:hi] if t.strip())
                s = scholars.SCHOLARS[lead["scholar"]]
                parts.append(f"LEAD {lead_id}: {s.name}, {s.year}, page {lead['page'] or '?'}, citation \"{lead['raw']}\". "
                             f"What the checker found the scholar cites it for: {cited_for.get(lead_id, 'unclear')}. "
                             f"Scholar's lines near the citation (OCR, signpost only, never quote):\n{excerpt}")
            manifest.append({"passage_id": pid, "text_hash": text_hash(passage.text), "leads": entry["leads"]})
        packet = directory / f"batch{number:02d}.in.md"
        packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
        (directory / f"batch{number:02d}.manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
        paths.append(packet)
    return paths


def import_all(out_dir: Path) -> dict:
    """Cards drafted for a passage the current selection no longer holds are
    not stored; they are counted as drafted_then_deselected."""
    directory = gather.work_dir(out_dir) / "cards"
    chosen = selection(out_dir)
    lead_rows = {r["lead_id"]: r for r in gather.read_leads(out_dir)}
    stored, refused, dropped = [], {}, []
    for manifest_path in sorted(directory.glob("batch*.manifest.json")):
        stem = manifest_path.name.replace(".manifest.json", "")
        manifest = {m["passage_id"]: m for m in json.loads(manifest_path.read_text(encoding="utf-8"))}
        reply = directory / f"{stem}.out.json"
        if not reply.is_file():
            refused[stem] = ["no answer file"]
            continue
        try:
            cards = json.loads(reply.read_text(encoding="utf-8"))["cards"]
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            refused[stem] = [f"unreadable reply: {error}"]
            continue
        deselected = [c for c in cards if c.get("passage_id") not in chosen]
        dropped += [c.get("passage_id") for c in deselected]
        cards = [c for c in cards if c.get("passage_id") in chosen]
        manifest = {k: v for k, v in manifest.items() if k in chosen}
        ids = [c.get("passage_id") for c in cards]
        problems = []
        if sorted(ids) != sorted(manifest):
            problems.append(f"passages {sorted(set(ids) ^ set(manifest))} missing or extra")
        if len(ids) != len(set(ids)):
            problems.append("a passage repeated")
        for c in cards:
            m = manifest.get(c.get("passage_id"))
            if m and c.get("text_hash") != m["text_hash"]:
                problems.append(f"{c.get('passage_id')}: text_hash differs")
        if problems:
            refused[stem] = problems
            continue
        for c in cards:
            pid = c["passage_id"]
            entry = chosen[pid]
            supplied, _ = supplied_text(out_dir, pid, entry)
            result = cardcheck.check_card(c, supplied, scholar_text(lead_rows, entry["leads"]), set(manifest),
                                          set(manifest[pid]["leads"]))
            passage = neighbors(out_dir, entry["file"], pid)[1]
            if not resolve.same_work(entry["work"], passage):
                result.status, result.reasons = "flagged", result.reasons + ["wrong_work"]
            perspective = []
            for item in c.get("perspective") or []:
                lead = lead_rows.get(item.get("lead_id"))
                if lead:
                    s = scholars.SCHOLARS[lead["scholar"]]
                    perspective.append({"scholar": s.name, "work": s.title, "year": s.year, "page": lead["page"],
                                        "dated": s.dated, "lead_id": lead["lead_id"], "framing": item.get("framing", "")})
            stored.append({**{k: c.get(k) for k in CARD_FIELDS if k != "perspective"}, "perspective": perspective,
                           "where": where(out_dir, passage, entry["work"]), "role": entry["role"],
                           "bears_on": entry["bears_on"], "batch": stem, "status": result.status,
                           "reasons": result.reasons})
    with open(directory / "cards.jsonl", "w", encoding="utf-8") as handle:
        for card in stored:
            handle.write(json.dumps(card, ensure_ascii=False) + "\n")
    return {"cards": len(stored), "status": {k: sum(c["status"] == k for c in stored) for k in ("ok", "form", "flagged")},
            "refused": refused, "drafted_then_deselected": dropped}


def read_cards(out_dir: Path) -> list[dict]:
    path = gather.work_dir(out_dir) / "cards" / "cards.jsonl"
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def card_text(card: dict) -> str:
    """The card's searchable column: never source text."""
    parts = [card.get("who_speaks") or "", card.get("stance") or "", card.get("says") or "", card.get("doing") or "",
             " ".join(card.get("questions") or [])]
    return " ".join(p for p in parts if p)
