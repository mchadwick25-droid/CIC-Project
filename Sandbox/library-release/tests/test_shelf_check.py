"""The shelf check finds an opponent's book shelved as a tradition's own, and leaves one shelved as an outside view alone."""
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build
import shelf_check


def test_it_catches_an_opponents_book_given_as_the_traditions_own(tmp_path):
    names = ("donatism", "latin-pastoral-congregational-christianity")
    held = {n: build.read_yaml(build.MAP / f"{n}.yaml") for n in names}
    his = {r["row_id"] for r in held["donatism"]["works"] if r["author"] == "augustine"}
    caught = lambda: {f["row"] for f in shelf_check.find(tmp_path)[0] if f["shelf"] == "donatism" and not f["signs"].startswith("two roles")}
    for turn, role in (("as it stands", None), ("shelved as its own", "tradition")):
        for r in held["donatism"]["works"]:
            if role and r["row_id"] in his:
                r["role"] = role
        for n in names:
            (tmp_path / f"{n}.yaml").write_text(yaml.safe_dump(held[n], allow_unicode=True), encoding="utf-8")
        assert caught() == (his if role else set()), turn
