"""Second pass on the W1c candidates. Takes the first pass from git (commit 1714166c), applies corrections.py, and writes each candidate as the
smallest edit to its original record. Reads records/, writes candidates/. Run from the repository root."""
import copy
import pathlib
import subprocess
import sys

import yaml

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
import corrections as C
from render_minimal import render


FIRST = "1714166c"


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def parse(path):
    raw = git("show", path) if isinstance(path, str) else path.read_text(encoding="utf-8")
    front, body = raw[4:].split("\n---", 1)
    return raw, yaml.safe_load(front), body


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(str, lambda d, v: d.represent_scalar("tag:yaml.org,2002:str", v, style="|" if "\n" in v else None))


def field(rec, path):
    """Return (container, key) for a dotted path such as use_note.not_for or exchange.1.text."""
    parts = [int(p) if p.isdigit() else p for p in path.split(".")]
    for p in parts[:-1]:
        rec = rec[p]
    return rec, parts[-1]


def squash(s):
    return "\n".join(" ".join(x.split()) for x in s.strip().split("\n"))


def main():
    folder = HERE.resolve().relative_to(pathlib.Path.cwd().resolve()) / "candidates"
    ids = {pathlib.PurePath(p).stem: f"{FIRST}:{p}" for p in git("ls-tree", "-r", "--name-only", FIRST, f"{folder}/").split("\n") if p}
    n = 0
    for rid in sorted((set(ids) | set(C.EXTRA) | set(C.NEW)) - set(C.WITHDRAWN)):
        world = rid.split(".", 1)[0]
        orig = next(pathlib.Path("records", world).glob(f"*/{rid}.md"), None)
        raw, old, obody = parse(orig) if orig else (None, None, None)
        if rid in ids:
            _, rec, body = parse(ids[rid])
        elif rid in C.NEW:
            rec, body = copy.deepcopy(C.NEW[rid])
        else:
            rec, body = copy.deepcopy(old), obody
        for path, *change in C.EDITS.get(rid, []):
            box, key = field(rec, path)
            if change[0] == "=":
                box[key] = change[1]
            elif change[0] == "orig":
                obox, okey = field(old, path)
                box[key] = copy.deepcopy(obox[okey])
            elif change[0] == "+":
                if key not in box:
                    box[key] = []
                box[key] = (box[key] or []) + change[1:]
            elif change[0] == "drop":
                before = len(box[key])
                box[key] = [x for x in box[key] if change[1] not in str(x)]
                if len(box[key]) == before:
                    raise SystemExit(f"{rid}.{path}: nothing dropped for {change[1]!r}")
            else:
                a, b = change
                s = squash(box[key])
                if s.count(a) != 1:
                    raise SystemExit(f"{rid}.{path}: {s.count(a)} hits for {a!r}")
                box[key] = s.replace(a, b)
        if C.BODY.get(rid) == "orig":
            body = obody
        for a, b in C.BODY.get(rid, []) if C.BODY.get(rid) != "orig" else []:
            flat = "\n\n".join(" ".join(x.split()) for x in body.strip().split("\n\n"))
            if flat.count(a) != 1:
                raise SystemExit(f"{rid} body: {flat.count(a)} hits for {a!r}")
            body = flat.replace(a, b)
        rec["status"] = "draft"
        if "use_note" in rec:
            rec["use_note"]["status"] = "provisional"
        out = HERE / "candidates" / world / f"{rid}.md"
        out.parent.mkdir(parents=True, exist_ok=True)
        if raw:
            text = render(raw, rec, body)
        else:
            text = "---\n" + yaml.dump(rec, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100) + "---\n" + body.lstrip("\n")
        out.write_text(text, encoding="utf-8")
        n += 1
    print(n, "candidates written")


if __name__ == "__main__":
    main()
