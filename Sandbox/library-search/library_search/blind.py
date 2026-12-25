"""Blind grading: pool the top passages of several systems, shuffle them, hide which system found them, and score the grades."""
import json
import random
from pathlib import Path
from typing import Mapping, Sequence

from .bench import sign_test

SCALE = {
    3: "answers the question, or a real part of it, directly",
    2: "does not answer outright, but gives a reader evidence that really bears on the question",
    1: "touches the same subject, but would not help someone who asked this question",
    0: "has nothing to do with the question",
}


def pool(question_id: str, question: str, systems: Mapping[str, Sequence[str]], texts: Mapping[str, str], depth: int, seed: str) -> dict:
    """One item for a reader. The passages carry numbers only; which system ranked them is kept in the key."""
    passages = sorted({p for ranking in systems.values() for p in ranking[:depth]})
    random.Random(f"{seed}:{question_id}").shuffle(passages)
    return {"item": {"question_id": question_id, "question": question, "passages": [{"n": n, "text": texts[p]} for n, p in enumerate(passages, 1)]},
            "key": {"question_id": question_id, "passages": {str(n): p for n, p in enumerate(passages, 1)},
                    "systems": {name: list(ranking[:depth]) for name, ranking in systems.items()}}}


def write_batches(pooled: Sequence[dict], folder: Path, batch: int) -> list[Path]:
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    for start in range(0, len(pooled), batch):
        path = folder / f"batch_{start // batch + 1:02d}.json"
        path.write_text(json.dumps({"scale": SCALE, "items": [p["item"] for p in pooled[start:start + batch]]}, ensure_ascii=False, indent=1), encoding="utf-8")
        out.append(path)
    (folder.parent / "key.json").write_text(json.dumps([p["key"] for p in pooled], indent=1), encoding="utf-8")
    return out


def read_grades(folder: Path, keys: Sequence[dict]) -> dict[str, dict[str, int]]:
    """question id -> passage id -> grade. A missing, extra or off-scale grade is refused."""
    given: dict[str, dict[str, int]] = {}
    for path in sorted(folder.glob("*.json")):
        for item in json.loads(path.read_text(encoding="utf-8"))["grades"]:
            given[item["question_id"]] = {str(k): int(v) for k, v in item["grades"].items()}
    out = {}
    for key in keys:
        grades = given.get(key["question_id"])
        if grades is None or set(grades) != set(key["passages"]) or not set(grades.values()) <= set(SCALE):
            raise ValueError(f"{key['question_id']}: the grades do not match the passages given out")
        out[key["question_id"]] = {key["passages"][n]: g for n, g in grades.items()}
    return out


def summarise(keys: Sequence[dict], grades: Mapping[str, Mapping[str, int]], a: str, b: str, depths: Sequence[int] = (1, 5, 10)) -> dict:
    """For systems a and b: how many questions have a passage graded 2 or more in the top k, how many such passages there are,
    and a sign test by question on the number of them."""
    out: dict = {"questions": len(keys)}
    for k in depths:
        counts = {name: [sum(grades[key["question_id"]][p] >= 2 for p in key["systems"][name][:k]) for key in keys] for name in (a, b)}
        wins, losses = sum(x > y for x, y in zip(counts[a], counts[b])), sum(x < y for x, y in zip(counts[a], counts[b]))
        out[f"top {k}"] = {name: {"questions_with_a_useful_passage": sum(c > 0 for c in values), "useful_passages": sum(values)}
                           for name, values in counts.items()}
        out[f"top {k}"][f"{a} against {b}"] = {"wins": wins, "losses": losses, "p": round(sign_test(wins, losses), 4)}
    return out
