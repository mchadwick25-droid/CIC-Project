"""The accuracy check on every card: a reader compares each line a voice could
ever see with its passage.

Every card's items (the speaker, each claim, the doing line, each misuse
guard) are numbered and set beside the passage and its neighbors. The reader
marks each item "supported" only when the passage says it, with nothing
added: no characterization, relationship, role, title, motive, date, place,
number or name the passage does not give. Anything else is "unsupported", with
the words that go beyond the passage.

Pruning is mechanical: an unsupported item is deleted from the card, and the
deletion is kept in the log. A card left with no claim is dropped. A
horizon backstop then deletes any remaining voice item with present-day or
later framing. What is left is the final card, and only final cards are
indexed.
"""
from __future__ import annotations

import json
from pathlib import Path

from . import cardcheck, cards, gather

VERDICTS = ("supported", "unsupported")
BATCH = 30

INSTRUCTION = """You check passage reading cards against their passages. A card may say only what its passage says.

For each CARD below, read its PASSAGE (and the context around it), then judge every numbered ITEM on the card:
- "supported": the passage itself states this, with nothing added.
- "unsupported": the item adds anything the passage does not state: a characterization, relationship, role, title or epithet ("a fellow bishop", "a friend", "an imagined opponent"), a motive or feeling, a date, place, number or name, a judgment about the text (for example that it "breaks off"), or something true only of another passage. Also unsupported: a wrong speaker, a wrong reading of the Latin, or present-day framing.
Be strict. When in doubt, it is unsupported. For an unsupported item, give "beyond": the words in the item that go beyond the passage.
SCRIPT NOTES under a card list words a name-and-number script could not find in the text; look at them, but judge for yourself.

Reply with one JSON object and nothing else, written to the reply path you were given:
{"cards": [{"passage_id": "...", "items": [{"item": "claims[0]", "verdict": "supported", "beyond": ""}]}]}
Every card and every item below must appear exactly once.
"""


def items(card: dict) -> list[tuple[str, str]]:
    return cards.voice_fields(card)


def export(out_dir: Path) -> list[Path]:
    rows = cards.read_cards(out_dir)
    chosen = json.loads((gather.work_dir(out_dir) / "cards" / "selection.json").read_text(encoding="utf-8"))
    directory = gather.work_dir(out_dir) / "claims"
    directory.mkdir(parents=True, exist_ok=True)
    rows.sort(key=lambda c: (c["where"]["file"], c["where"]["lines"][0]))
    paths = []
    for number, start in enumerate(range(0, len(rows), BATCH), 1):
        batch = rows[start:start + BATCH]
        parts = [INSTRUCTION]
        manifest = []
        shown: set[str] = set()
        for card in batch:
            pid = card["passage_id"]
            given = cards.supplied(out_dir, pid, chosen[pid])
            parts.append(f"\n## CARD {pid}\nWork: {given['header']}")
            if given["opening"]:
                parts.append(f"Opening of this letter: {given['opening']}")
            before, _, _ = cards.neighbors(out_dir, chosen[pid]["file"], pid)
            if given["before"] and (before is None or before.passage_id not in shown):
                parts.append(f"Context before: {given['before']}")
            parts.append(f"PASSAGE: {given['passage']}")
            shown.add(pid)
            listed = items(card)
            parts.append("ITEMS:\n" + "\n".join(f"- {name}: {text}" for name, text in listed))
            notes = [r for r in card["reasons"] if "untraced" in r or "anchor" in r]
            if notes:
                parts.append("SCRIPT NOTES: " + "; ".join(notes))
            manifest.append({"passage_id": pid, "items": [name for name, _ in listed]})
        packet = directory / f"batch{number:02d}.in.md"
        packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
        (directory / f"batch{number:02d}.manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
        paths.append(packet)
    return paths


def validate(manifest: list[dict], answer: dict) -> list[str]:
    problems = []
    expected = {m["passage_id"]: m["items"] for m in manifest}
    seen = set()
    for card in answer.get("cards", []):
        pid = card.get("passage_id")
        if pid not in expected:
            problems.append(f"unknown card {pid}")
            continue
        if pid in seen:
            problems.append(f"card {pid} repeated")
        seen.add(pid)
        got = [i.get("item") for i in card.get("items", [])]
        if sorted(got) != sorted(expected[pid]):
            problems.append(f"{pid}: items {sorted(set(got) ^ set(expected[pid]))}")
        for i in card.get("items", []):
            if i.get("verdict") not in VERDICTS:
                problems.append(f"{pid}: verdict {i.get('verdict')}")
    problems += [f"card {pid} missing" for pid in set(expected) - seen]
    return problems


def prune(card: dict, verdicts: dict[str, str]) -> dict:
    """The card with every unsupported item deleted."""
    final = json.loads(json.dumps(card))
    if verdicts.get("speaker") == "unsupported":
        final["speaker"] = {"name": "", "anchor": ""}
    final["claims"] = [c for i, c in enumerate(card.get("claims") or []) if verdicts.get(f"claims[{i}]") != "unsupported"]
    if verdicts.get("doing") == "unsupported":
        final["doing"] = {"mode": "", "toward": "", "anchor": ""}
    final["not_for"] = [x for i, x in enumerate(card.get("not_for") or []) if verdicts.get(f"not_for[{i}]") != "unsupported"]
    return final


def horizon_verdicts(card: dict, window_end: int) -> dict[str, str]:
    """The backstop: any voice item with present-day or later framing, or a
    year after the window, is marked unsupported whatever the reader said."""
    return {name: "unsupported" for name, text in cards.voice_fields(card) if cardcheck.horizon(text, window_end)}


def import_all(out_dir: Path, window_end: int) -> dict:
    directory = gather.work_dir(out_dir) / "claims"
    by_id = {c["passage_id"]: c for c in cards.read_cards(out_dir)}
    refused, finals, log = {}, [], []
    for manifest_path in sorted(directory.glob("batch*.manifest.json")):
        stem = manifest_path.name.replace(".manifest.json", "")
        reply = directory / f"{stem}.out.json"
        if not reply.is_file():
            refused[stem] = ["no answer file"]
            continue
        try:
            answer = json.loads(reply.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            refused[stem] = [f"not JSON: {error}"]
            continue
        problems = validate(json.loads(manifest_path.read_text(encoding="utf-8")), answer)
        if problems:
            refused[stem] = problems
            continue
        for item in answer["cards"]:
            card = by_id[item["passage_id"]]
            verdicts = {i["item"]: i["verdict"] for i in item["items"]}
            backstop = {k: v for k, v in horizon_verdicts(card, window_end).items() if verdicts.get(k) != "unsupported"}
            final = prune(card, {**verdicts, **backstop})
            removed = [{"item": i["item"], "beyond": i.get("beyond", ""), "by": "reader"}
                       for i in item["items"] if i["verdict"] == "unsupported"]
            removed += [{"item": k, "beyond": "horizon", "by": "horizon_backstop"} for k in backstop]
            final["claim_check"] = {"items": len(verdicts), "removed": removed}
            final["indexed"] = bool(final["claims"])
            finals.append(final)
            log += [{"passage_id": card["passage_id"], **r} for r in removed]
    with open(directory / "final_cards.jsonl", "w", encoding="utf-8") as handle:
        for card in finals:
            handle.write(json.dumps(card, ensure_ascii=False) + "\n")
    items_total = sum(c["claim_check"]["items"] for c in finals)
    return {"cards": len(finals), "indexed": sum(c["indexed"] for c in finals), "items": items_total,
            "removed": len(log), "cards_with_removal": sum(1 for c in finals if c["claim_check"]["removed"]),
            "refused": refused}


def read_final(out_dir: Path) -> list[dict]:
    path = gather.work_dir(out_dir) / "claims" / "final_cards.jsonl"
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
