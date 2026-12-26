"""Passages of a source file from the answering library's segmenter, in process or from a finished segmenter run."""
import hashlib
import json
from pathlib import Path

from . import paths
from .catalog import Row


def segmenter_version(file: str) -> str:
    """Changes when the segmenter's code changes, or when the file's own curation does."""
    digest = hashlib.sha256()
    for path in sorted((paths.SEGMENTER_DIR / "answering_library").glob("*.py")):
        digest.update(path.name.encode())
        digest.update(path.read_bytes())
    curation = paths.SEGMENTER_DIR / "curation" / f"{Path(file).stem}.yaml"
    if curation.is_file():
        digest.update(curation.read_bytes())
    return digest.hexdigest()[:16]


def cut(file: str, texts_dir: Path, rows: list[Row]) -> list[dict]:
    from answering_library import segment
    from answering_library.union import UnionEntry

    entry = UnionEntry(filename=file, size=(texts_dir / file).stat().st_size, row_ids=[r.row_id for r in rows],
                       authors=sorted({r.author for r in rows if r.author}))
    if texts_dir != paths.TEXTS_DIR:
        from answering_library.textio import Source

        return segment.segment(entry, None, Source.read(texts_dir / file), curation=None)[0]
    return segment.segment(entry, None)[0]


class FinishedRun:
    """Reuses `<folder>/passages/*.jsonl` for a file whose source hash in the run's manifest is still the file's hash."""

    def __init__(self, folder: Path):
        self.folder = folder
        manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        self._hashes = {f["file"]: f["source_sha256"] for f in manifest["per_file"]}

    def read(self, file: str, sha256: str) -> list[dict] | None:
        path = self.folder / "passages" / f"{Path(file).stem}.jsonl"
        if self._hashes.get(file) != sha256 or not path.is_file():
            return None
        with open(path, encoding="utf-8") as handle:
            return [json.loads(line) for line in handle if line.strip()]
