"""Copies every picture, recording, film file and research paper on the lists out of git into one checked folder, ready to move.

python collections/carry.py --collections FOLDER --git REPO [--git OTHER] --to FOLDER

Files are named by their git object, so the same file is never carried twice. `assets.csv` says what each one is and where it came from.
If any listed file cannot be found, or any list is empty, the program fails: no folder is left under the final name and `assets.csv` is not touched.
"""
import argparse
import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hl.bag import Incomplete, making, stop_if  # noqa: E402


def objects(place):
    rows = {}

    def add(blob, collection, name, path, branch):
        rows.setdefault(blob, {"git": blob, "collection": collection, "id": name, "file": "", "sha256": "", "bytes": 0, "branch": branch, "path": path})

    for name in ("pictures", "recordings", "research", "site_images"):
        for line in open(place / (name + ".jsonl"), encoding="utf-8"):
            row = json.loads(line)
            add(row["git"], name, row["id"], row["path"], row["branch"])
            for blob in row.get("film_copies", []):
                add(blob, "pictures", row["id"], "the copy used in a film", row["branch"])
        stop_if([] if any(r["collection"] == name for r in rows.values()) else [name], "a list with nothing in it")
    for line in open(place / "films.jsonl", encoding="utf-8"):
        row = json.loads(line)
        for part, blob in row["parts"].items():
            add(blob, "films", row["id"], row["path"] + "/" + part, row["branch"])
    return rows


def fetch(repo, rows, left, out):
    """Copies what this repository holds, and takes it off the list of what is left."""
    git = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                           env={"GIT_NO_LAZY_FETCH": "1", "PATH": "/usr/bin:/bin:/usr/local/bin"})
    for blob in list(left):
        try:
            git.stdin.write((blob + "\n").encode())
            git.stdin.flush()
        except BrokenPipeError:
            break
        head = git.stdout.readline().split()
        if len(head) != 3:
            if head[1:] == [b"missing"]:
                continue
            break
        data = git.stdout.read(int(head[2]))
        git.stdout.read(1)
        if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() != blob:
            continue
        row = rows[blob]
        end = Path(row["path"]).suffix.lower() or ".jpg"
        row.update(file=f"data/{row['collection']}/{blob[:2]}/{blob}{end}", sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
        target = out / row["file"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        left.discard(blob)
    git.communicate()
    if git.returncode:
        raise Incomplete(f"FAILED: git could not read {repo}")


def main():
    ask = argparse.ArgumentParser()
    ask.add_argument("--collections", required=True)
    ask.add_argument("--git", action="append", required=True)
    ask.add_argument("--to", required=True)
    args = ask.parse_args()
    place, out = Path(args.collections), Path(args.to)
    rows = objects(place)
    with making(out) as part:
        left = set(rows)
        for repo in args.git:
            fetch(repo, rows, left, part)
        stop_if([f"{rows[b]['id']}  {rows[b]['path']}  {b}" for b in sorted(left)], "files on the lists that were not found whole")
        stop_if([r["file"] for r in rows.values() if hashlib.sha256((part / r["file"]).read_bytes()).hexdigest() != r["sha256"]], "files that differ when read back")
        with open(part / "data" / "assets.csv", "w", newline="", encoding="utf-8") as sheet:
            table = csv.DictWriter(sheet, next(iter(rows.values())).keys())
            table.writeheader()
            table.writerows(sorted(rows.values(), key=lambda r: (r["collection"], r["id"], r["git"])))
    shutil.copyfile(out / "data" / "assets.csv", place / "assets.csv.new")
    os.replace(place / "assets.csv.new", place / "assets.csv")
    for name in sorted({r["collection"] for r in rows.values()}):
        mine = [r for r in rows.values() if r["collection"] == name]
        print(f"{name}: {len(mine)} files, {sum(r['bytes'] for r in mine) / 1e6:,.1f} MB")
    print(len(rows), "files, all found and all the same when read back")


if __name__ == "__main__":
    main()
