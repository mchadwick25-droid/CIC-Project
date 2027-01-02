"""Cut a finished search file into compressed pieces for storage.

python -m hl.ready_search --library DIR --to OUT
"""
import argparse
import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from .bag import Incomplete, digest

SIZE = 256 << 20


def piece(job):
    db, start, to = job
    with open(db, "rb") as f:
        f.seek(start)
        data = f.read(SIZE)
    with to.open("wb") as raw, gzip.GzipFile("", "wb", 6, raw, 0) as out:
        out.write(data)
    return {"name": to.name, "start": start, "bytes": to.stat().st_size, "sha256": digest(to)}


def main(library: Path, out: Path) -> dict:
    if out.exists():
        raise Incomplete(f"FAILED: {out} is already there, and is left as it is")
    db = library / "data/library.db"
    size = db.stat().st_size
    out.mkdir(parents=True)
    with ProcessPoolExecutor() as pool:
        pieces = list(pool.map(piece, [(db, s, out / f"search-{i:02d}.gz") for i, s in enumerate(range(0, size, SIZE), 1)]))
    index = {"version": out.name, "bytes": size, "sha256": digest(db), "texts": digest(library / "manifest-sha256.txt"),
             "common": json.loads((library / "data/library.common.json").read_text()), "archives": pieces}
    (out / "index.json").write_text(json.dumps(index))
    return index


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--library", type=Path, required=True)
    ap.add_argument("--to", type=Path, required=True)
    a = ap.parse_args()
    got = main(a.library, a.to)
    print(len(got["archives"]), "pieces,", sum(p["bytes"] for p in got["archives"]), "bytes")
