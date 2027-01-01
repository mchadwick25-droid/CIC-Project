"""Copies every picture, recording, film file and research paper on the lists out of git into one checked folder, ready to move.

python collections/carry.py --collections FOLDER --git REPO [--git OTHER] --to FOLDER

Files are named by their git object, so the same file is never carried twice. `assets.csv` says what each one is and where it came from.
"""
import argparse
import csv
import hashlib
import json
import subprocess
from pathlib import Path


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
    for line in open(place / "films.jsonl", encoding="utf-8"):
        row = json.loads(line)
        for part, blob in row["parts"].items():
            add(blob, "films", row["id"], row["path"] + "/" + part, row["branch"])
    return rows


def main():
    ask = argparse.ArgumentParser()
    ask.add_argument("--collections", required=True)
    ask.add_argument("--git", action="append", required=True)
    ask.add_argument("--to", required=True)
    args = ask.parse_args()
    place, out = Path(args.collections), Path(args.to)
    rows, missing = objects(place), []
    left = dict(rows)
    for repo in args.git:
        ask_for = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env={"GIT_NO_LAZY_FETCH": "1", "PATH": "/usr/bin:/bin:/usr/local/bin"})
        for blob in list(left):
            ask_for.stdin.write((blob + "\n").encode())
            ask_for.stdin.flush()
            head = ask_for.stdout.readline().split()
            if head[1:] == [b"missing"]:
                continue
            data = ask_for.stdout.read(int(head[2]))
            ask_for.stdout.read(1)
            row = left.pop(blob)
            end = Path(row["path"]).suffix.lower() or ".jpg"
            row.update(file=f"data/{row['collection']}/{blob[:2]}/{blob}{end}", sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
            target = out / row["file"]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        ask_for.stdin.close()
    missing = list(left.values())
    with open(place / "assets.csv", "w", newline="", encoding="utf-8") as sheet:
        table = csv.DictWriter(sheet, next(iter(rows.values())).keys())
        table.writeheader()
        table.writerows(sorted(rows.values(), key=lambda r: (r["collection"], r["id"], r["git"])))
    bad = [r["file"] for r in rows.values() if r["file"] and hashlib.sha256((out / r["file"]).read_bytes()).hexdigest() != r["sha256"]]
    (out / "bagit.txt").write_text("BagIt-Version: 1.0\nTag-File-Character-Encoding: UTF-8\n")
    (out / "manifest-sha256.txt").write_text("".join(f"{r['sha256']}  {r['file']}\n" for r in sorted(rows.values(), key=lambda r: r["file"]) if r["file"]))
    for name in sorted({r["collection"] for r in rows.values()}):
        mine = [r for r in rows.values() if r["collection"] == name]
        print(f"{name}: {len(mine)} files, {sum(r['bytes'] for r in mine) / 1e6:,.1f} MB")
    print(len(rows), "files;", len(missing), "missing;", len(bad), "differ when read back")


if __name__ == "__main__":
    main()
