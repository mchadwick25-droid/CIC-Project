"""Pack checked folders into numbered archives for storage elsewhere, and send them to a private Cloudflare R2 bucket.

python -m hl.archive source --git REPO --commit SHA --to DIR PATH [PATH ...]
python -m hl.archive pack --to OUT --version NAME --commit SHA library=DIR assets=DIR source=DIR
python -m hl.archive send --from OUT --account ID --bucket NAME --version NAME      (needs R2_ACCESS_KEY_ID and R2_SECRET_ACCESS_KEY)

`source` takes the named files and folders from one commit, as they were committed. Each archive is an ordinary .tar.gz under 300 MB. `index.json` lists them with their fingerprints. A version is never written twice.
"""
import argparse
import gzip
import hashlib
import json
import subprocess
import sys
import tarfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

from .bag import Incomplete, digest, making, problems, stop_if

LIMIT = 270_000_000
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "portable"))


def source(repo: str, commit: str, out: Path, paths: list[str]) -> int:
    with making(out) as part:
        git = subprocess.Popen(["git", "-C", repo, "archive", commit, "--", *paths], stdout=subprocess.PIPE)
        with tarfile.open(fileobj=git.stdout, mode="r|") as tar:
            tar.extractall(part / "data", filter="data")
        if git.wait():
            raise Incomplete(f"FAILED: git could not give {commit}")
    return sum(p.is_file() for p in (out / "data").rglob("*"))


def one(job):
    """One archive. The same files always make the same archive."""
    folder, name, files, to = job
    target = to / f"{name}.tar.gz"
    with target.open("wb") as raw, gzip.GzipFile("", "wb", 6, raw, 0) as zipped, tarfile.open(fileobj=zipped, mode="w", format=tarfile.PAX_FORMAT) as tar:
        for f in files:
            about = tarfile.TarInfo(f"{name.rsplit('-', 1)[0]}/{f}")
            about.size, about.mode = (folder / f).stat().st_size, 0o644
            with (folder / f).open("rb") as h:
                tar.addfile(about, h)
    return {"name": target.name, "sha256": digest(target), "bytes": target.stat().st_size, "files": len(files)}


def pack(folders: dict[str, Path], out: Path, version: str, about: dict) -> dict:
    if out.exists():
        raise Incomplete(f"FAILED: {out} is already there, and is left as it is")
    jobs, bags = [], {}
    for name, folder in folders.items():
        stop_if(problems(folder), f"{name} did not pass its check")
        files = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
        groups, size = [[]], 0
        for f in files:
            n = (folder / f).stat().st_size
            if groups[-1] and size + n > LIMIT:
                groups.append([])
                size = 0
            groups[-1].append(f)
            size += n
        bags[name] = {"files": len(files), "bytes": sum((folder / f).stat().st_size for f in files), "manifest_sha256": digest(folder / "manifest-sha256.txt")}
        jobs += [(folder, f"{name}-{i:02d}", g, out) for i, g in enumerate(groups, 1)]
    out.mkdir(parents=True)
    with ProcessPoolExecutor() as pool:
        archives = list(pool.map(one, jobs))
    stop_if([a["name"] for a in archives if a["bytes"] >= 300_000_000], "archives too large to send")
    index = {"version": version, **about, "folders": bags, "archives": archives}
    (out / "index.json").write_text(json.dumps(index, indent=1))
    return index


def send(folder: Path, account: str, bucket: str, version: str) -> int:
    """Sends the archives first and the index last, so a version without an index is known to be unfinished."""
    index = json.loads((folder / "index.json").read_text())
    stop_if([a["name"] for a in index["archives"] if digest(folder / a["name"]) != a["sha256"]], "archives that do not match the index")
    from recover import Bucket
    store = Bucket(account, bucket, version)
    there = store.there()
    if f"{version}/index.json" in there:
        raise Incomplete(f"FAILED: {version} is already stored and complete. Use a new version name.")

    def put(name):
        data = (folder / name).read_bytes()
        mine, key = hashlib.md5(data).hexdigest(), f"{version}/{name}"
        if there.get(key) == mine:
            return
        stop_if([key] if key in there else [], "a different file is already stored under this name")
        stop_if([] if store.put(name, data) == mine else [key], "arrived changed")
        print("stored", key, len(data), flush=True)

    with ThreadPoolExecutor(3) as pool:
        list(pool.map(put, [a["name"] for a in index["archives"]]))
    first = {a["name"] for a in index["archives"]} | {"index.json"}
    for name in [p.name for p in sorted(folder.iterdir()) if p.name not in first] + ["index.json"]:
        put(name)
    return len(index["archives"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ways = ap.add_subparsers(dest="way", required=True)
    g = ways.add_parser("source")
    g.add_argument("--git", required=True)
    g.add_argument("--commit", required=True)
    g.add_argument("--to", type=Path, required=True)
    g.add_argument("paths", nargs="+")
    p = ways.add_parser("pack")
    p.add_argument("--to", type=Path, required=True)
    p.add_argument("--version", required=True)
    p.add_argument("--commit", required=True)
    p.add_argument("folders", nargs="+", metavar="NAME=FOLDER")
    s = ways.add_parser("send")
    s.add_argument("--from", dest="folder", type=Path, required=True)
    for n in ("account", "bucket", "version"):
        s.add_argument("--" + n, required=True)
    a = ap.parse_args()
    if a.way == "source":
        print(source(a.git, a.commit, a.to, a.paths), "files")
    elif a.way == "pack":
        done = pack({n: Path(f) for n, f in (x.split("=", 1) for x in a.folders)}, a.to, a.version, {"commit": a.commit})
        print(len(done["archives"]), "archives,", sum(x["bytes"] for x in done["archives"]), "bytes")
    else:
        print(send(a.folder, a.account, a.bucket, a.version), "archives stored")
