"""The strict reader: one blind reader sees a question and the net's twenty passages in shuffled order, with no ranks,
and picks the one passage that answers it, or none. Only a sure pick goes forward; an unsure pick counts as none."""
import random
from pathlib import Path

from . import texts

BRIEF = Path(__file__).resolve().parent / "briefs" / "strict_reader.txt"
LABELS = [f"P{n:02d}" for n in range(1, 41)]
PASSAGE_WORDS = 700


def request(question: dict, passage_ids: list[int], db: Path, seed: str, reader: str) -> tuple[dict, dict]:
    """The reader's request and the key from label to passage id, shuffled by a seed fixed per question."""
    order = list(passage_ids)
    random.Random(f"{seed}|{question['id']}").shuffle(order)
    key, shown = {}, []
    for label, pid in zip(LABELS, order):
        passage = texts.get(db, pid)
        words = passage.text.split()
        shown.append({"label": label, "heading": passage.division_title,
                      "text": " ".join(words[:PASSAGE_WORDS]) + (" [...]" if len(words) > PASSAGE_WORDS else "")})
        key[label] = passage.passage_id
    body = {"item_id": question["id"], "reader": reader, "question": question["wordings"][0], "passages": shown,
            "reply_format": {"item_id": "copy", "reader": "copy", "pick": "a passage label, or none",
                             "certainty": "sure|unsure", "why": "one sentence"}}
    return body, key


def pick(reply: dict, key: dict) -> str | None:
    """The passage id of a sure pick, or None."""
    label = str(reply.get("pick", "")).strip()
    if label.casefold() == "none" or str(reply.get("certainty", "")).strip().casefold() != "sure":
        return None
    if label not in key:
        raise ValueError(f"{reply.get('item_id')}: pick {label!r} is not a label in the request")
    return key[label]
