"""Where the passage-finding step reads from."""
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
TEXTS_DIR = REPO_ROOT / "cic" / "texts"
RECORDS_DIR = REPO_ROOT / "records"
