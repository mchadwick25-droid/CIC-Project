"""Bring the preserved Library back, and check it. Python 3.12 or later, nothing to install.

python3 recover.py fetch --to DIR --account ID --bucket NAME --version NAME
                                                                                (needs R2_ACCESS_KEY_ID and R2_SECRET_ACCESS_KEY)
python3 recover.py fetch --to DIR --from FOLDER                                 (archives already downloaded)
python3 recover.py check --in DIR --baseline baseline.json
python3 recover.py film --in DIR --film film:the-wells --to DIR                 (one film's working folder, and the program that renders it)

`fetch` stops at the first archive that is missing or damaged. `check` compares what came back with the counts and
fingerprints taken from the original project before anything was packed.
"""
import argparse
import csv
import datetime
import hashlib
import hmac
import json
import os
import re
import shutil
import sys
import tarfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree
from multiprocessing import Pool
from pathlib import Path


def digest(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


class Folder:
    def __init__(self, place):
        self.place = Path(place)

    def get(self, name, to):
        if not (self.place / name).is_file():
            sys.exit(f"FAILED: {name} is missing")
        shutil.copyfile(self.place / name, to)


class Bucket:
    """A private R2 bucket, read and written with an R2 access key (the S3 way of signing requests)."""

    def __init__(self, account, bucket, version):
        self.host, self.base = f"{account}.r2.cloudflarestorage.com", f"/{bucket}"
        self.version = version
        self.key, self.secret = os.environ.get("R2_ACCESS_KEY_ID", ""), os.environ.get("R2_SECRET_ACCESS_KEY", "")
        if not self.key or not self.secret:
            sys.exit("FAILED: set R2_ACCESS_KEY_ID and R2_SECRET_ACCESS_KEY first")

    def ask(self, path="", method="GET", data=b"", query="", extra=None):
        now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        scope = f"{now[:8]}/auto/s3/aws4_request"
        path, body = self.base + urllib.parse.quote(path), hashlib.sha256(data).hexdigest()
        head = {"host": self.host, "x-amz-content-sha256": body, "x-amz-date": now, **(extra or {})}
        names = ";".join(sorted(head))
        plain = "\n".join([method, path, query, *(f"{k}:{head[k]}" for k in sorted(head)), "", names, body])
        sign = ("AWS4" + self.secret).encode()
        for part in (now[:8], "auto", "s3", "aws4_request"):
            sign = hmac.new(sign, part.encode(), "sha256").digest()
        text = f"AWS4-HMAC-SHA256\n{now}\n{scope}\n{hashlib.sha256(plain.encode()).hexdigest()}"
        mark = hmac.new(sign, text.encode(), "sha256").hexdigest()
        head["Authorization"] = f"AWS4-HMAC-SHA256 Credential={self.key}/{scope}, SignedHeaders={names}, Signature={mark}"
        url = f"https://{self.host}{path}" + (f"?{query}" if query else "")
        return urllib.request.urlopen(urllib.request.Request(url, data if method == "PUT" else None, head, method=method), timeout=600)

    def get(self, name, to):
        try:
            with self.ask(f"/{self.version}/{name}") as r, open(to, "wb") as out:
                shutil.copyfileobj(r, out, 1 << 20)
        except OSError as wrong:
            sys.exit(f"FAILED: {name} could not be fetched: {wrong}")

    def there(self):
        with self.ask(query="list-type=2&max-keys=1000&prefix=" + urllib.parse.quote(self.version + "/", safe="")) as r:
            listed = xml.etree.ElementTree.fromstring(r.read())
        return {x.find("{*}Key").text: x.find("{*}ETag").text.strip('"') for x in listed.findall("{*}Contents")}

    def put(self, name, data):
        """Stores one file, and is refused by the bucket itself if anything already has that name."""
        with self.ask(f"/{self.version}/{name}", "PUT", data, extra={"if-none-match": "*"}) as r:
            return r.headers["ETag"].strip('"')


def fetch(store, to):
    to = Path(to)
    if to.exists() and any(to.iterdir()):
        sys.exit(f"FAILED: {to} is not empty")
    to.mkdir(parents=True, exist_ok=True)
    store.get("index.json", to / "index.json")
    index = json.loads((to / "index.json").read_text())
    for a in index["archives"]:
        here = to / a["name"]
        store.get(a["name"], here)
        if digest(here) != a["sha256"]:
            sys.exit(f"FAILED: {a['name']} is damaged")
        with tarfile.open(here) as tar:
            tar.extractall(to, filter="data")
        here.unlink()
        print("recovered", a["name"], flush=True)
    for name, want in index["folders"].items():
        have = sum(p.is_file() for p in (to / name).rglob("*"))
        if have != want["files"] or digest(to / name / "manifest-sha256.txt") != want["manifest_sha256"]:
            sys.exit(f"FAILED: {name} has {have} files and should have {want['files']}")
    return index


def same(job):
    path, want = job
    return path.is_file() and digest(path) == want


def lines(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for x in f if x.strip())


def check(home, baseline):
    """Each thing the original project held, against what came back."""
    home, base = Path(home), json.loads(Path(baseline).read_text())
    got, wrong = {}, []
    with Pool() as pool:
        for name in ("library", "assets", "source"):
            sheet = [x.split("  ", 1) for x in (home / name / "manifest-sha256.txt").read_text(encoding="utf-8").splitlines()]
            wrong += [f"{name}: {n}" for (_, n), ok in zip(sheet, pool.map(same, [(home / name / n, s) for s, n in sheet], 16)) if not ok]
        originals = home / "library/data/originals"
        wrong += [f"original: {n}" for n, ok in zip(base["originals"], pool.map(same, [(originals / n, s) for n, s in base["originals"].items()], 16)) if not ok]
        files = [(home / "assets/data" / p, s) for p, s in base["assets"].items()]
        wrong += [f"asset: {p}" for p, ok in zip(base["assets"], pool.map(same, files, 16)) if not ok]
    got["original files"] = sum(p.is_file() for p in originals.iterdir())
    got["assets"] = len(list(csv.DictReader(open(home / "assets/data/assets.csv", encoding="utf-8"))))
    data = home / "library/data"
    for name, place in {"catalogue entries": data / "catalogue.jsonl", "witnesses": data / "witnesses.jsonl",
                        **{f"list: {p.stem}": p for p in sorted((data / "collections").glob("*.jsonl"))}}.items():
        got[name] = lines(place)
    for name, want in base["counts"].items():
        if got.get(name) != want:
            wrong.append(f"{name}: {got.get(name)} came back, {want} expected")
        print(f"{'ok ' if got.get(name) == want else 'BAD'} {name}: {got.get(name)}")
    for x in wrong[:20]:
        print("  ", x)
    print("FAILED:" if wrong else "Everything came back whole.", len(wrong) or "")
    return not wrong


def film(home, name, to):
    """Put one film's pictures, sound, words and shot list back under their own names."""
    home, to = Path(home), Path(to)
    table = lambda p: csv.DictReader(open(p, encoding="utf-8"))
    place = {r["git"]: home / "assets" / r["file"] for r in table(home / "assets/data/assets.csv")}
    source = home / "source/data"
    mine = [r for r in table(next(source.rglob("preservation/film_files.csv"))) if r["film"] == name]
    if not mine:
        sys.exit(f"FAILED: no film is called {name}")
    shutil.copytree(source / "Sandbox/Brief-Videos", to / "Sandbox/Brief-Videos")
    for r in mine:
        target = to / r["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(place[r["git"]], target)
    named = {r["path"]: place[r["git"]] for r in table(home / "assets/data/assets.csv") if r["collection"] == "recordings"}
    for script in to.glob("Sandbox/Brief-Videos/episodes/*/shots.py"):
        for path in re.findall(r"""^AUDIO = ['"](.+?)['"]""", script.read_text(encoding="utf-8"), re.M):
            if not (to / path).exists() and path in named:
                (to / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(named[path], to / path)
    print(len(mine), "files")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ways = ap.add_subparsers(dest="way", required=True)
    f = ways.add_parser("fetch")
    f.add_argument("--to", required=True)
    f.add_argument("--from", dest="folder")
    for n in ("account", "bucket", "version"):
        f.add_argument("--" + n)
    c = ways.add_parser("check")
    c.add_argument("--in", dest="home", required=True)
    c.add_argument("--baseline", required=True)
    m = ways.add_parser("film")
    m.add_argument("--in", dest="home", required=True)
    m.add_argument("--film", required=True)
    m.add_argument("--to", required=True)
    a = ap.parse_args()
    if a.way == "film":
        film(a.home, a.film, a.to)
    elif a.way == "fetch":
        fetch(Folder(a.folder) if a.folder else Bucket(a.account, a.bucket, a.version), a.to)
    else:
        sys.exit(not check(a.home, a.baseline))
