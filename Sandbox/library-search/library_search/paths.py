import sys
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
REPO_ROOT = PACKAGE.parents[2]
TEXTS_DIR = REPO_ROOT / "cic" / "texts"
SEGMENTER_DIR = REPO_ROOT / "Sandbox" / "answering-library"
CORPUS_TOOLS = REPO_ROOT / "cic" / "engine"
VOCABULARY = PACKAGE / "vocabulary.yaml"

for _entry in (str(SEGMENTER_DIR), str(CORPUS_TOOLS), str(REPO_ROOT)):
    if _entry not in sys.path:
        sys.path.append(_entry)
