"""Build the conflict test set from the audit ledger, split by text with a fixed seed.

python Sandbox/library-conflicts/cases.py

Writes development.json and held_back.json. It prints counts only, never a held-back case.
"""
import json
import pathlib
import random
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
HOME = "Build/Ministry/Features/Library-Context"
OUT = ROOT / HOME / "conflicts"
SEED = 20261226
# Audits recorded up to this commit were not told to look for disputes, so an item they
# passed is not evidence that the item is sound.
UNTOLD = "3b380f4f"
DISPUTE = re.compile(
    r"disput|settled|contest|conflict|disagree|dissent|one.sided|rival"
    r"|(held|text|editor|witness).*(differ|contradict)|(differ|contradict).*(held|text)", re.I)


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True)


def item(record, ident):
    for group in ("claims", "passages"):
        for entry in record.get(group, []):
            if entry["id"] == ident:
                return entry
    return None


def wording(entry):
    return {k: entry.get(k) for k in ("statement", "establishes", "limit", "speaker", "confidence")}


def faulty(key, ident, now):
    """The latest committed form of the item that differs from today's mended form."""
    path = f"{HOME}/candidates/{key}.json"
    current = item(now, ident)
    for commit in git("log", "--format=%h", "HEAD", "--", path).split():
        entry = item(json.loads(git("show", f"{commit}:{path}")), ident)
        if entry and (current is None or wording(entry) != wording(current)):
            return entry, commit
    return None, None


def build():
    ledger = json.loads((ROOT / HOME / "Audit/ledger.json").read_text())
    untold = {k for k, v in json.loads(git("show", f"{UNTOLD}:{HOME}/Audit/ledger.json")).items() if "audit" in v}
    rng = random.Random(SEED)
    audited = sorted(k for k, v in ledger.items() if "audit" in v)
    by_text = {}
    for key in audited:
        by_text.setdefault(key.split("/")[0], []).append(key)
    serious = {t for t, ks in by_text.items() for k in ks for e in ledger[k]["audit"]["errors"]
               if e["severity"] == "serious" and DISPUTE.search(e["kind"])}
    side = {}
    for stratum in (sorted(serious), sorted(set(by_text) - serious)):
        rng.shuffle(stratum)
        for n, text in enumerate(stratum):
            side[text] = "development" if n % 2 else "held_back"
    out = {"development": [], "held_back": []}
    for key in audited:
        now = json.loads((ROOT / HOME / f"candidates/{key}.json").read_text())
        errors = ledger[key]["audit"]["errors"]
        named = {i for e in errors for i in re.findall(r"\b[cp]\d+\b", e["item"])}
        for n, error in enumerate(errors):
            if not DISPUTE.search(error["kind"]):
                continue
            ids = re.findall(r"\b[cp]\d+\b", error["item"])
            entry, commit = faulty(key, ids[0], now) if ids else (None, None)
            out[side[key.split("/")[0]]].append(
                {"id": f"{key}#{n}", "type": "dispute", "record": key, "item": ids[0] if ids else None,
                 "severity": error["severity"], "entry": entry, "commit": commit, "error": error})
        if key not in untold:
            for claim in now["claims"]:
                if claim["id"] not in named:
                    out[side[key.split("/")[0]]].append(
                        {"id": f"{key}#{claim['id']}", "type": "sound", "record": key, "item": claim["id"],
                         "entry": claim})
    return out


if __name__ == "__main__":
    for name, cases in build().items():
        (OUT / f"{name}.json").write_text(json.dumps(cases, ensure_ascii=False, indent=1) + "\n")
        disputes = [c for c in cases if c["type"] == "dispute"]
        print(name, "texts", len({c["record"].split("/")[0] for c in cases}),
              *(f"{s}: {sum(c['severity'] == s for c in disputes)} (wording recovered "
                f"{sum(c['severity'] == s and bool(c['entry']) for c in disputes)}, claims "
                f"{sum(c['severity'] == s and bool(c['entry']) and c['item'][0] == 'c' for c in disputes)})"
                for s in ("serious", "minor")),
              "sound claims", sum(c["type"] == "sound" for c in cases))
