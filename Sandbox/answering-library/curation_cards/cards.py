"""Step 4 and 5: passage cards, written in-session from packets.

A card is a build-time search aid for the people building records: it helps
them find a passage and read it in its place. It is never compiled into a
package, offered to a voice or shown to a visitor; every stored card carries
use = USE, and tools/check_card_containment.py holds that line in CI.

Which passages get a card: every passage of a kept target (for a whole
letter, the sections its reader named), and, to widen past the scholar's
choices, the passage just before and just after each one in the same letter
or treatise.

A card holds only what its passage says. Every claim the writer makes carries
an anchor: words copied from the passage that show it. The speaker is named
only as the text names them. There is no free characterization line.

Fields and who writes them:
  where         code: work, division, vendored file and lines, English counterpart
  read_with     code: the neighboring passages' ids
  speaker       writer: {"name", "anchor"}; "" when the passage does not name one
  claims        writer: 1 to 3 of {"text", "anchor"}: what the passage says
  doing         writer: {"mode", "toward", "anchor"}: what it is doing in its argument
  not_for       writer: 1 to 3 misuses it invites
  questions     writer: 4 to 8 visitor questions in everyday words (search only)
  plain_words   writer: 5 to 12 everyday words a visitor might use (search only)
  perspective   writer: the scholar's framing, build-time only, never indexed

Packets group a run of neighboring passages of one work, each printed once,
so a window is never sent twice. Import refuses a reply that names a passage
not in its packet, leaves one out, or echoes a text hash that differs; each
card then gets the script check (cardcheck).
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from index.catalog import TEXTS_DIR

from cic.engine.passage_finding.signposts import resolve, scholars

from . import cardcheck, gather, verify

USE = "curation-search-only"
BATCH = 28
EXCERPT_LINES = 4
CARD_FIELDS = ("passage_id", "text_hash", "speaker", "claims", "doing", "not_for", "questions", "plain_words",
               "perspective", "left_out")
MODES = ("narrating", "arguing", "refuting", "exhorting", "instructing", "ruling", "voting", "praying",
         "greeting", "reporting", "quoting scripture", "lamenting", "praising")

INSTRUCTION = """You are writing passage reading cards for a library of early Christian sources. A card describes one passage so that a search can find it and a later reader can use it in its right place. A card is never shown as the source and never spoken as the source's words.

The one rule above all: the card says only what its passage says. No characterization, relationship, role, title, epithet, motive or feeling that the passage does not state. Not "a fellow bishop", not "a friend", not "angry", not "imagined", not "famous", unless the passage itself says so. Where the passage is silent, the card is silent. No date, place, number or name that is not in the passage. Nothing from after the passage's own time, and no present-day framing ("today", "modern", "now", "still", "we").

Each PASSAGE below gets one card. Passages marked CONTEXT ONLY get no card; they are there so you can see the argument around a passage.

Fields:
- "speaker": {"name": the speaker exactly as the passage or the letter's opening names them (for example "Cyprian", "Firmilian", "Felix of Bamaccora"), or "" if the passage does not say, "anchor": the words in the passage or opening that name them, copied exactly}.
- "claims": 1 to 3 short sentences on what the passage says, each {"text": "...", "anchor": "3 to 12 words copied exactly from the passage that show it"}. Plain modern American English, at most 25 words each.
- "doing": {"mode": one of %(modes)s, "toward": "toward what, at most 12 words", "anchor": "words copied exactly from the passage"}.
- "not_for": 1 to 3 misuses the passage invites, each one short sentence, stated as what the passage does NOT show (for example "It does not say who laid on hands.").
- "questions": 4 to 8 questions a visitor might ask in their own everyday words that this passage helps answer. Use the plain words people really use (saved, forgiven, heaven, hell, sin, lose, earn, pay, church, baptism, born again, second chance), varied and short. These are for search only.
- "plain_words": 5 to 12 single everyday words or short phrases a visitor might type when looking for this passage (search only).
- "perspective": for each LEAD listed under the passage: {"lead_id": "copied exactly", "framing": "how the scholar uses this passage, your words, at most 25 words"}. [] if the passage has no leads. The scholar's page is a signpost only: never quote it, never carry its claims into the other fields.
- "left_out": field names you left empty because the passage gives nothing for them, or [].
- "passage_id" and "text_hash": copied exactly.

Anchors are checked by a script: they must appear word for word in the passage (or the letter's opening, for the speaker). Every claim is then checked by a reader against the passage; a claim the passage does not support is deleted.

Reply with one JSON object and nothing else, written to the reply path you were given:
{"cards": [{"passage_id": "...", "text_hash": "...", "speaker": {"name": "", "anchor": ""}, "claims": [{"text": "...", "anchor": "..."}], "doing": {"mode": "arguing", "toward": "...", "anchor": "..."}, "not_for": ["..."], "questions": ["..."], "plain_words": ["..."], "perspective": [], "left_out": []}]}
""" % {"modes": ", ".join(MODES)}


def text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def _line_span(file: str, start: int, end: int) -> tuple[int, int]:
    return scholars.byte_to_line(file, start), scholars.byte_to_line(file, max(start, end - 1))


def _family(passage) -> str:
    """The unit a window stays inside: a letter, or the whole treatise."""
    locus = passage.division_locus.split("/")[0]
    return locus.split(".")[0] if locus.startswith("letter") else passage.file


def _sequence(out_dir: Path, file: str) -> list:
    return resolve.body(resolve.file_passages(str(out_dir), file))


def neighbors(out_dir: Path, file: str, passage_id: str) -> tuple:
    seq = _sequence(out_dir, file)
    index = next(i for i, p in enumerate(seq) if p.passage_id == passage_id)
    here = seq[index]
    before = seq[index - 1] if index > 0 and _family(seq[index - 1]) == _family(here) else None
    after = seq[index + 1] if index + 1 < len(seq) and _family(seq[index + 1]) == _family(here) else None
    return before, here, after


_OXFORD = re.compile(r"Oxford ed\.?[:;,]?\s*Ep\.?\s*([ivxlc]+)", re.IGNORECASE)


def anf_oxford_letters() -> dict[str, int]:
    """ANF 5 letter div -> the Oxford (Hartel) number its own note gives."""
    if hasattr(anf_oxford_letters, "_cache"):
        return anf_oxford_letters._cache
    from cic.engine.passage_finding.signposts.leads import roman
    data = (TEXTS_DIR / resolve.ANF05).read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<div3 id="(iv\.iv\.[ivxlc]+)"', data):
        note = _OXFORD.search(data[m.end():m.end() + 2500])
        if note and roman(note.group(1).upper()):
            out[m.group(1)] = roman(note.group(1).upper())
    anf_oxford_letters._cache = out
    return out


def english_counterpart(work_key: str, locus: str) -> str | None:
    """Where the English of a letter is held, at letter level only: ANF 5
    prints the letters in its own order and notes each one's Oxford number;
    its chapter breaks are not matched to Hartel's sections."""
    if work_key != "epistulae" or not locus.startswith("letter"):
        return None
    number = int(re.match(r"letter(\d+)", locus).group(1))
    for div_id, oxford in anf_oxford_letters().items():
        if oxford == number:
            return f"{resolve.ANF05} div {div_id} (ANF's own numbering; Oxford/Hartel letter {number}; letter level only)"
    return None


def selection(out_dir: Path) -> dict[str, dict]:
    """passage_id -> {file, work, role ('cited' or 'neighbor'), targets, leads, bears_on}."""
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


def where(passage, work_key: str) -> dict:
    work = resolve.WORKS[work_key]
    first, last = _line_span(passage.file, passage.byte_start, passage.byte_end)
    return {"work": work.title, "author": work.author, "division": passage.division_locus,
            "file": f"cic/texts/{passage.file}", "lines": [first, last],
            "english": english_counterpart(work_key, passage.division_locus)}


def supplied(out_dir: Path, pid: str, entry: dict) -> dict:
    """What the writer was given for one passage: the edition's own title,
    the letter's opening, the passage, and its neighbors."""
    before, here, after = neighbors(out_dir, entry["file"], pid)
    opening = verify.letter_opening(out_dir, entry["file"], here.division_locus.split("/")[0])
    return {"header": f"{resolve.edition_title(entry['work'])}. {here.division_title}",
            "opening": opening or "", "before": " ".join(before.text.split()) if before else "",
            "passage": " ".join(here.text.split()), "after": " ".join(after.text.split()) if after else ""}


def _runs(out_dir: Path, chosen: dict[str, dict]) -> list[list[tuple[str, bool]]]:
    """Runs of neighboring passages, in file order: (passage_id, gets_card).
    A run holds every chosen passage of one letter or treatise stretch and the
    unchosen passage just outside each end, as context only."""
    by_file: dict[str, list[str]] = {}
    for pid, entry in chosen.items():
        by_file.setdefault(entry["file"], []).append(pid)
    runs = []
    for file in sorted(by_file):
        seq = _sequence(out_dir, file)
        index = {p.passage_id: i for i, p in enumerate(seq)}
        wanted = sorted(by_file[file], key=lambda pid: index[pid])
        current: list[tuple[str, bool]] = []
        last = None
        for pid in wanted:
            i = index[pid]
            if last is not None and (i != last + 1 or _family(seq[i]) != _family(seq[last])):
                runs.append(current)
                current = []
            if not current and i > 0 and _family(seq[i - 1]) == _family(seq[i]) and seq[i - 1].passage_id not in chosen:
                current.append((seq[i - 1].passage_id, False))
            current.append((pid, True))
            last = i
        if current:
            runs.append(current)
    closed = []
    for run in runs:
        last_id = run[-1][0]
        file = chosen[last_id]["file"]
        _, _, after = neighbors(out_dir, file, last_id)
        if after is not None and after.passage_id not in chosen:
            run = run + [(after.passage_id, False)]
        closed.append(run)
    return closed


def export(out_dir: Path) -> list[Path]:
    chosen = selection(out_dir)
    lead_rows = {r["lead_id"]: r for r in gather.read_leads(out_dir)}
    directory = gather.work_dir(out_dir) / "cards"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "selection.json").write_text(json.dumps(chosen, indent=1), encoding="utf-8")
    cited_for = {l["lead_id"]: l["cited_for"] for item in json.loads(
        (gather.work_dir(out_dir) / "verify" / "verified.json").read_text(encoding="utf-8")) for l in item["leads"]}
    batches: list[list[list[tuple[str, bool]]]] = [[]]
    for run in _runs(out_dir, chosen):
        if batches[-1] and sum(g for r in batches[-1] for _, g in r) + sum(g for _, g in run) > BATCH:
            batches.append([])
        batches[-1].append(run)
    paths = []
    for number, batch in enumerate(batches, 1):
        parts = [INSTRUCTION]
        manifest = []
        for run in batch:
            file = chosen[next(pid for pid, g in run if g)]["file"]
            work = chosen[next(pid for pid, g in run if g)]["work"]
            seq = {p.passage_id: p for p in _sequence(out_dir, file)}
            first = seq[run[0][0]]
            parts.append(f"\n# RUN: {resolve.edition_title(work)}")
            opening = verify.letter_opening(out_dir, file, first.division_locus.split("/")[0])
            if opening and not first.division_locus.endswith(".section1"):
                parts.append(f"Opening of this letter (who writes to whom): {opening}")
            for pid, gets_card in run:
                p = seq[pid]
                text = " ".join(p.text.split())
                if not gets_card:
                    parts.append(f"\n[CONTEXT ONLY, no card] {p.division_locus}: {text}")
                    continue
                parts.append(f"\n## PASSAGE {pid}\ntext_hash: {text_hash(p.text)}\nDivision: {p.division_locus}\n{text}")
                for lead_id in chosen[pid]["leads"]:
                    lead = lead_rows[lead_id]
                    lines = scholars.lines_of(lead["scholar_file"])
                    lo, hi = max(1, lead["line"] - EXCERPT_LINES), min(len(lines), lead["line"] + EXCERPT_LINES)
                    excerpt = " / ".join(t.strip() for t in lines[lo - 1:hi] if t.strip())
                    s = scholars.SCHOLARS[lead["scholar"]]
                    parts.append(f"LEAD {lead_id}: {s.name}, {s.year}, page {lead['page'] or '?'}, \"{lead['raw']}\". "
                                 f"Cited for: {cited_for.get(lead_id, 'unclear')}. Scholar's lines (OCR, signpost only): {excerpt}")
                manifest.append({"passage_id": pid, "text_hash": text_hash(p.text), "leads": chosen[pid]["leads"]})
        packet = directory / f"batch{number:02d}.in.md"
        packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
        (directory / f"batch{number:02d}.manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
        paths.append(packet)
    return paths


def scholar_text(lead_rows: dict[str, dict], lead_ids: list[str]) -> str:
    texts = []
    for lead_id in lead_ids:
        lead = lead_rows[lead_id]
        s = scholars.SCHOLARS[lead["scholar"]]
        first, last = scholars.page_span(lead["scholar_file"], lead["line"])
        texts.append(f"{s.name} {s.title} {s.year}")
        texts.append("\n".join(scholars.lines_of(lead["scholar_file"])[first - 1:last]))
    return "\n".join(texts)


def import_all(out_dir: Path, window_end: int) -> dict:
    """Cards for passages the selection no longer holds are not stored; they
    are counted as drafted_then_deselected."""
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
        dropped += [c.get("passage_id") for c in cards if c.get("passage_id") not in chosen]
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
            given = supplied(out_dir, pid, entry)
            result = cardcheck.check_card(c, given, scholar_text(lead_rows, entry["leads"]), set(manifest[pid]["leads"]),
                                          window_end)
            _, passage, _ = neighbors(out_dir, entry["file"], pid)
            if not resolve.same_work(entry["work"], passage):
                result.status, result.reasons = "flagged", result.reasons + ["wrong_work"]
            before, _, after = neighbors(out_dir, entry["file"], pid)
            perspective = []
            for item in c.get("perspective") or []:
                lead = lead_rows.get(item.get("lead_id"))
                if lead and lead["lead_id"] in manifest[pid]["leads"]:
                    s = scholars.SCHOLARS[lead["scholar"]]
                    perspective.append({"scholar": s.name, "work": s.title, "year": s.year, "page": lead["page"],
                                        "dated": s.dated, "lead_id": lead["lead_id"], "framing": item.get("framing", "")})
            stored.append({**{k: c.get(k) for k in CARD_FIELDS if k != "perspective"}, "use": USE, "perspective": perspective,
                           "where": where(passage, entry["work"]),
                           "read_with": [n.passage_id for n in (before, after) if n is not None],
                           "role": entry["role"], "bears_on": entry["bears_on"], "batch": stem,
                           "status": result.status, "reasons": result.reasons})
    with open(directory / "cards.jsonl", "w", encoding="utf-8") as handle:
        for card in stored:
            handle.write(json.dumps(card, ensure_ascii=False) + "\n")
    return {"cards": len(stored), "status": {k: sum(c["status"] == k for c in stored) for k in cardcheck.STATUSES},
            "refused": refused, "drafted_then_deselected": dropped}


def read_cards(out_dir: Path) -> list[dict]:
    path = gather.work_dir(out_dir) / "cards" / "cards.jsonl"
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def voice_fields(card: dict) -> list[tuple[str, str]]:
    """The card lines a voice could ever be shown: speaker, claims, doing and
    the misuse guards. Questions and plain words are search only; perspective
    is build-time only."""
    out = []
    speaker = card.get("speaker") or {}
    if speaker.get("name"):
        out.append(("speaker", speaker["name"]))
    for i, claim in enumerate(card.get("claims") or []):
        out.append((f"claims[{i}]", claim.get("text", "")))
    doing = card.get("doing") or {}
    if doing.get("toward"):
        out.append(("doing", f"{doing.get('mode', '')} {doing['toward']}"))
    for i, item in enumerate(card.get("not_for") or []):
        out.append((f"not_for[{i}]", item))
    return out


def card_text(card: dict) -> str:
    """The card's searchable column: never source text, never perspective."""
    parts = [text for _, text in voice_fields(card) if not _.startswith("not_for")]
    parts += card.get("questions") or []
    parts += card.get("plain_words") or []
    return " ".join(p for p in parts if p)
