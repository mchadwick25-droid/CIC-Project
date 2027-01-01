"""The definitive list of what the Library holds, taken from the project itself and never from a package.

python inventory/baseline.py --lists FOLDER --git REPO [--git OTHER] --out FOLDER

Writes `baseline.json` (every original and every asset with its fingerprint, and the count of each list), `film_files.csv`
(every file in each film's working folder, by name) and `branches.csv` (each branch the assets were taken from, and its commit).
"""
import argparse
import collections
import csv
import hashlib
import json
import platform
import sqlite3
import subprocess
from pathlib import Path

ENV = {"GIT_NO_LAZY_FETCH": "1", "PATH": "/usr/bin:/bin:/usr/local/bin"}
NOTES = {"README.md", "AUTHORS.md", "INTAKE.md", "STRUCTURE.md", "REGISTRY.yaml"}


def git(repo, *what):
    done = subprocess.run(["git", "-C", repo, *what], capture_output=True, text=True, env=ENV)
    return done.stdout.strip() if done.returncode == 0 else ""


def sums(repos, blobs):
    """The sha256 and size of each git object, read straight from git."""
    left, out = set(blobs), {}
    for repo in repos:
        job = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, env=ENV)
        for blob in sorted(left):
            job.stdin.write((blob + "\n").encode())
            job.stdin.flush()
            head = job.stdout.readline().split()
            if len(head) == 3:
                data = job.stdout.read(int(head[2]))
                job.stdout.read(1)
                out[blob] = (hashlib.sha256(data).hexdigest(), len(data))
        job.communicate()
        left -= out.keys()
    if left:
        raise SystemExit(f"FAILED: {len(left)} files are in none of the repositories: {sorted(left)[:5]}")
    return out


def main():
    ask = argparse.ArgumentParser()
    ask.add_argument("--lists", type=Path, required=True)
    ask.add_argument("--git", action="append", required=True)
    ask.add_argument("--out", type=Path, required=True)
    a = ask.parse_args()
    home = Path(git(a.git[0], "rev-parse", "--show-toplevel"))
    read = lambda p: [json.loads(x) for x in p.open(encoding="utf-8") if x.strip()]
    tree = [x.split("\t") for x in git(home, "ls-tree", "HEAD", "cic/texts/").splitlines()]
    texts = {Path(n).name: m.split()[2] for m, n in tree if m.split()[1] == "blob" and Path(n).name not in NOTES}
    text_sums = sums(a.git, texts.values())

    places = a.lists / "collections"
    assets = {}
    for name in ("pictures", "recordings", "research", "site_images"):
        for r in read(places / f"{name}.jsonl"):
            for blob in ([r["git"]] if r.get("git") else []) + r.get("film_copies", []):
                assets.setdefault(blob, (name, r["path"], r["branch"]))
    films = read(places / "films.jsonl")
    for f in films:
        for part, blob in f["parts"].items():
            assets.setdefault(blob, ("films", f"{f['path']}/{part}", f["branch"]))
    asset_sums = sums(a.git, assets)

    def commit(branch):
        for repo in a.git:
            for ref in (f"refs/remotes/origin/{branch}", f"refs/heads/{branch}"):
                if got := git(repo, "rev-parse", "-q", "--verify", ref):
                    return got, repo, ref
        return "", "", ""

    a.out.mkdir(parents=True, exist_ok=True)
    with (a.out / "film_files.csv").open("w", newline="", encoding="utf-8") as h:
        sheet = csv.writer(h)
        sheet.writerow(["film", "path", "git"])
        outside = []
        for f in films:
            _, repo, ref = commit(f["branch"])
            for line in git(repo, "ls-tree", "-r", ref, f["path"] + "/").splitlines():
                kind, path = line.split("\t")
                blob = kind.split()[2]
                outside += [path] if blob not in assets else []
                sheet.writerow([f["id"], path, blob])
    if outside:
        raise SystemExit(f"FAILED: {len(outside)} film files are not among the assets: {outside[:5]}")
    used = collections.Counter(b for _, _, b in assets.values())
    with (a.out / "branches.csv").open("w", newline="", encoding="utf-8") as h:
        sheet = csv.writer(h)
        sheet.writerow(["branch", "commit", "assets"])
        sheet.writerows([b, commit(b)[0], n] for b, n in used.most_common())

    lines = lambda p: sum(1 for x in p.open(encoding="utf-8") if x.strip())
    kinds = collections.defaultdict(lambda: [0, 0])
    for blob, (name, _, _) in assets.items():
        kinds[name][0] += 1
        kinds[name][1] += asset_sums[blob][1]
    links = collections.Counter(r["state"] for r in read(places / "relationships.jsonl"))
    witnesses = read(a.lists / "catalogue/witnesses.jsonl")
    entries = read(a.lists / "catalogue/entries.jsonl")
    base = {
        "environment": {"python": platform.python_version(), "sqlite": sqlite3.sqlite_version, "git": git(home, "--version"), "system": platform.platform()},
        "counts": {"original files": len(texts), "assets": len(assets), "catalogue entries": len(entries), "witnesses": len(witnesses),
                   **{f"list: {p.stem}": lines(p) for p in sorted(places.glob("*.jsonl"))}},
        "sizes": {"originals": sum(s for _, s in text_sums.values()), "assets": sum(s for _, s in asset_sums.values())},
        "detail": {"assets by kind": {k: {"files": n, "bytes": b} for k, (n, b) in sorted(kinds.items())}, "links": dict(links),
                   "finds": sum(len(e.get("finds", [])) for e in entries), "books with witnesses": len({w["book"] for w in witnesses})},
        "originals": {n: text_sums[b][0] for n, b in sorted(texts.items())},
        "assets": {f"{assets[b][0]}/{b[:2]}/{b}{Path(assets[b][1]).suffix.lower() or '.jpg'}": asset_sums[b][0] for b in sorted(assets)},
    }
    (a.out / "baseline.json").write_text(json.dumps(base, indent=0, ensure_ascii=False))
    print(json.dumps({k: base[k] for k in ("environment", "counts", "sizes", "detail")}, indent=1))


if __name__ == "__main__":
    main()
