import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from library_search import store  # noqa: E402
from library_search.catalog import Row  # noqa: E402
from library_search.models import ModelSpec  # noqa: E402

LAPSED = """The bishop warns the lapsed that peace is not given in haste to those who sacrificed.

Fasting and tears become the penitent, and almsgiving helps him who mourns his fault.

The faithful bury the poor at the common cost and pray for the departed at the altar.
"""
LATIN = """Ieiunium et lacrimae paenitentem decent; eleemosynis quoque iuuatur qui delictum suum luget.

Episcopus lapsos monet ne pacem festinanter petant qui sacrificauerunt.
"""


class FakeEmbedder:
    """Counts letters: enough for equal texts to be nearest to each other."""
    spec = ModelSpec("fake", "embedder", "example/fake", "0" * 40, "none", "", "", 26)

    def __init__(self):
        self.texts = 0

    def embed_passages(self, texts):
        self.texts += len(texts)
        out = np.array([[t.lower().count(chr(97 + i)) + 0.01 for i in range(26)] for t in texts], dtype=np.float32)
        return out / np.linalg.norm(out, axis=1, keepdims=True)

    def embed_query(self, text):
        return self.embed_passages([text])[0]


def cut(file, texts_dir, rows):
    """One passage for each paragraph, in the segmenter's own record shape."""
    data, records, start = (texts_dir / file).read_bytes(), [], 0
    for n, part in enumerate(data.split(b"\n\n")):
        text = part.decode().strip()
        if text:
            records.append({"passage_id": f"cic:{file}:{n}#01", "division_locus": f"s{n}", "division_title": f"Section {n}", "text": text,
                            "language": "lat" if "-lat" in file else "eng", "apparatus": False, "speaker": {"state": "known"}, "ocr_score": 1.0,
                            "byte_start": start, "byte_end": start + len(part.rstrip())})
        start += len(part) + 2
    return records


@pytest.fixture
def shelf(tmp_path, monkeypatch):
    monkeypatch.setattr(store.segments, "cut", cut)
    monkeypatch.setattr(store.segments, "segmenter_version", lambda file: "test")
    texts = tmp_path / "texts"
    texts.mkdir()
    (texts / "lapsed_en.txt").write_text(LAPSED, encoding="utf-8")
    (texts / "lapsed-lat_x.txt").write_text(LATIN, encoding="utf-8")
    rows = {"lapsed_en.txt": [Row("carthage", "r1", "cyprian", "On the Lapsed", "tradition", "251", ())],
            "lapsed-lat_x.txt": [Row("carthage", "r2", "cyprian", "De lapsis", "tradition", "251", ("s1",))]}
    index = store.Index(tmp_path / "index.sqlite")
    index.build(sorted(rows), rows, texts)
    yield index, rows, texts
    index.close()
