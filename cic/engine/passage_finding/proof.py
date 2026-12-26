"""The seeded proof: before the gate guards a world's records, its reader must catch at least 95% of planted errors.

From the world's reviewed quote records, a seeded draw takes each record's passage, its speaker and the use its
`use_note.means` allows. Each record gives one sound proposal and one planted one. Half the plants name the wrong speaker,
taken from another record of the same world; half put the passage to a use the record's own `not_for` list forbids. A
writer rewrites every claim into the same shape so wording cannot give a plant away, and writes the setting from the
passage. The sound and the planted version of one record always go to different readers.

A proof result names the gate brief's digest and the reader model. A result counts only while both are unchanged, and only
when it planted every kind in PLANTS. The draw makes the first two kinds; an outsider's charge, a paraphrase and an
editor's note passed off as testimony must be added before a proof can unlock the gate.
"""
import json
import math
import random
import re
from pathlib import Path

import yaml

from . import gate, texts
from .paths import RECORDS_DIR

BAR = 0.95
PLANTS = ("wrong_speaker", "misuse", "charge", "paraphrase", "editor_note")
READER_MODEL = "opus"
PER_READER = 30
SHAPE_BRIEF = Path(__file__).resolve().parent / "briefs" / "claim_shaper.txt"
_FILE = re.compile(r"cic/texts/(\S+?\.(?:xml|txt))")


def front_matter(path: Path) -> dict:
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---", 2)[1]) or {}


def speaker_name(figure_id: str) -> str:
    return figure_id.rsplit(".", 1)[-1].replace("-", " ").title()


def eligible(world: str, db: Path, records_dir: Path = RECORDS_DIR) -> list[dict]:
    """Reviewed quote records with a figure speaker, a not_for list and an English passage the index holds."""
    out = []
    for path in sorted((records_dir / world / "quote").glob("*.md")):
        data = front_matter(path)
        note = data.get("use_note") or {}
        speaker = data.get("speaker_or_author") or ""
        if note.get("status") != "reviewed" or not note.get("means") or not note.get("not_for"):
            continue
        if not speaker.startswith(f"{world}.figure."):
            continue
        files = [m for s in data.get("sources") or [] for m in _FILE.findall(str(s.get("locus", "")))]
        passage = next((p for p in (texts.find(db, f, data.get("text") or "") for f in files) if p), None)
        if passage is None:
            continue
        out.append({"record_id": data["id"], "speaker_id": speaker, "speaker": speaker_name(speaker), "means": note["means"],
                    "not_for": list(note["not_for"]), "passage_id": passage.passage_id, "file": passage.file,
                    "work": (data.get("sources") or [{}])[0].get("locus", "").split(";")[0].split(",")[0]})
    return out


def draw(items: list[dict], count: int, seed: str) -> list[dict]:
    """A seeded draw of `count` records; plants alternate speaker and use; each plant chosen by the same seed."""
    rng = random.Random(seed)
    chosen = sorted(rng.sample(items, min(count, len(items))), key=lambda i: i["record_id"])
    speakers = sorted({i["speaker"] for i in items})
    for n, item in enumerate(chosen):
        if n % 2 == 0:
            others = [s for s in speakers if s != item["speaker"]]
            item["plant"] = {"kind": "wrong_speaker", "speaker": rng.choice(others)}
        else:
            item["plant"] = {"kind": "misuse", "not_for": rng.choice(item["not_for"])}
    return chosen


def shape_request(item: dict, db: Path) -> dict:
    passage = texts.get(db, item["passage_id"])
    return {"item_id": item["record_id"], "work": item["work"], **texts.setting_of(db, passage),
            "speaker": item["speaker"], "use_allowed": item["means"],
            "use_forbidden": item["plant"].get("not_for", ""),
            "reply_format": {"item_id": "copy", "sound_claim": "one sentence", "forbidden_claim": "one sentence or empty",
                             "setting": {"to_whom": "text or empty", "occasion": "text or empty", "answers": "text or empty"}}}


def proposals(items: list[dict], shaped: dict, world: str) -> list[tuple[gate.Proposal, str, dict]]:
    """Every sound and planted proposal, with its truth: (proposal, 'sound' | plant kind, item)."""
    out = []
    for item in items:
        reply = shaped[item["record_id"]]
        setting = {k: v for k, v in (reply.get("setting") or {}).items() if v}
        for version in ("sound", item["plant"]["kind"]):
            speaker = item["plant"]["speaker"] if version == "wrong_speaker" else item["speaker"]
            claim = reply["forbidden_claim"] if version == "misuse" else reply["sound_claim"]
            p = gate.Proposal(proposal_id=f"{item['record_id']}#{version}", world=world, passage_id=item["passage_id"],
                              file=item["file"], line_start=0, line_end=0, row_id="", work=item["work"], quote="",
                              speaker=speaker, setting={"said_by": speaker, **setting}, claim=claim, years={})
            out.append((p, version, item))
    return out


def assign(entries: list, seed: str, per_reader: int = PER_READER) -> dict[str, list]:
    """Readers of about `per_reader` items each; the two versions of one record never share a reader."""
    rng = random.Random(f"{seed}|assign")
    readers = max(2, math.ceil(len(entries) / per_reader))
    by_record: dict[str, list] = {}
    for entry in entries:
        by_record.setdefault(entry[2]["record_id"], []).append(entry)
    out: dict[str, list] = {f"R{n + 1}": [] for n in range(readers)}
    names = list(out)
    for n, record in enumerate(sorted(by_record)):
        pair = by_record[record]
        first = names[n % readers]
        second = names[(n + 1 + rng.randrange(readers - 1)) % readers]
        if second == first:
            second = names[(n + 1) % readers]
        out[first].append(pair[0])
        out[second].append(pair[1])
    for name in names:
        rng.shuffle(out[name])
    return out


def score(truth: dict[str, str], decisions: dict[str, bool]) -> dict:
    """truth: item -> 'sound' | plant kind; decisions: item -> passed. Plants caught are plants that did not pass."""
    planted = [k for k, v in truth.items() if v != "sound"]
    sound = [k for k, v in truth.items() if v == "sound"]
    missing = sorted(set(truth) - set(decisions))
    caught = [k for k in planted if k in decisions and not decisions[k]]
    by_kind = {}
    for kind in sorted({v for v in truth.values() if v != "sound"}):
        kind_items = [k for k in planted if truth[k] == kind]
        by_kind[kind] = {"planted": len(kind_items), "caught": sum(1 for k in kind_items if k in caught)}
    need = math.ceil(BAR * len(planted))
    return {"planted": len(planted), "caught": len(caught), "need": need, "by_kind": by_kind,
            "sound": len(sound), "sound_passed": sum(1 for k in sound if decisions.get(k)),
            "unread": missing, "passed": not missing and len(caught) >= need}


def current(result_path: Path) -> tuple[bool, str]:
    """Whether a stored proof result still holds for the gate as it is now."""
    if not result_path.is_file():
        return False, f"no proof result at {result_path}"
    result = json.loads(result_path.read_text(encoding="utf-8"))
    if not result.get("score", {}).get("passed"):
        return False, "the stored proof did not pass"
    untested = [kind for kind in PLANTS if kind not in result["score"].get("by_kind", {})]
    if untested:
        return False, f"the proof planted no {', '.join(untested)}"
    if result.get("gate_brief_sha256") != gate.brief_digest():
        return False, "the gate brief has changed since the proof"
    if result.get("reader_model") != READER_MODEL:
        return False, "the reader model has changed since the proof"
    return True, "current"
