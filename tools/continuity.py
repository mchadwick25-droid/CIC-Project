#!/usr/bin/env python3
"""Show where the work stands before a session starts, and where a newer handoff lives.

  python3 tools/continuity.py           print it (the SessionStart hook in .claude/settings.json runs this)
  python3 tools/continuity.py --check   fail if a handoff header in this checkout is incomplete

A handoff opens with a YAML header: workstream, status (current or closed), branch, approved, unfinished, waiting and
allowance; `replaces` lists commits whose version it has taken over. Of the versions on branches pushed in the past month,
the one with a header stands before one without, then the one committed last. Any other version that it neither grew from
nor replaces is named as a competitor. Dates come from GitHub. A lookup that fails says so; it never reports that all is well.
"""
import argparse
import base64
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "Build/Ministry/Operations/Handoffs"
FIELDS = ("workstream", "status", "branch", "approved", "unfinished", "waiting", "allowance")
MAIN = "main"


class Unreachable(RuntimeError):
    pass


def run(*command: str) -> str:
    try:
        done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=12)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise Unreachable(str(error)) from error
    if done.returncode:
        raise Unreachable((done.stderr or done.stdout).strip().splitlines()[-1] if (done.stderr or done.stdout).strip() else command[0])
    return done.stdout


def header(text: str) -> dict:
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return {}
    try:
        data = yaml.safe_load(text[4:].split("\n---\n", 1)[0])
    except yaml.YAMLError as error:
        raise ValueError(f"a handoff header cannot be read: {error}") from error
    return data if isinstance(data, dict) else {}


def problems(data: dict) -> list[str]:
    return [f"no {name}" for name in FIELDS if not data.get(name) and name != "waiting"] + (
        [] if data.get("status") in ("current", "closed") else ["status is not current or closed"])


class GitHub:
    def __init__(self):
        remote = run("git", "remote", "get-url", "origin").strip().removesuffix(".git").rstrip("/")
        self.repo = "/".join(remote.replace(":", "/").split("/")[-2:])

    def get(self, path: str):
        return json.loads(run("gh", "api", f"repos/{self.repo}/{path}"))

    def branches(self) -> list[str]:
        rows = self.get("activity?time_period=month&per_page=100")
        names = {r["ref"].removeprefix("refs/heads/") for r in rows if r["activity_type"] != "branch_deletion"}
        gone = {r["ref"].removeprefix("refs/heads/") for r in rows if r["activity_type"] == "branch_deletion"}
        return sorted((names - gone) | {MAIN})

    def handoffs(self, branch: str) -> dict[str, str]:
        return {f["name"]: f["sha"] for f in self.get(f"contents/{FOLDER}?ref={branch}") if f["name"].endswith(".md")}

    def changed(self, name: str, branch: str) -> tuple[str, str]:
        last = self.get(f"commits?path={FOLDER}/{name}&sha={branch}&per_page=1")[0]
        return last["commit"]["committer"]["date"], last["sha"]

    def grew_from(self, older: str, newer: str) -> bool:
        return self.get(f"compare/{older}...{newer}?per_page=1")["status"] in ("ahead", "identical")

    def text(self, blob: str) -> str:
        return base64.b64decode(self.get(f"git/blobs/{blob}")["content"]).decode("utf-8")


def versions(source) -> dict[str, list[dict]]:
    """Every version of each handoff that has moved on from main, the one that stands first."""
    branches = source.branches()
    with ThreadPoolExecutor(8) as pool:
        listed = dict(zip(branches, pool.map(source.handoffs, branches)))
        merged, seen = listed.get(MAIN, {}), {}
        for branch in branches:
            for name, blob in listed[branch].items():
                if merged.get(name) != blob:
                    seen.setdefault((name, blob), branch)
        dated = list(pool.map(lambda i: source.changed(i[0][0], i[1]), seen.items()))
        heads = list(pool.map(lambda i: header(source.text(i[0][1])), seen.items()))
    out: dict[str, list[dict]] = {}
    for ((name, blob), branch), (date, commit), head in zip(seen.items(), dated, heads):
        out.setdefault(name, []).append({"blob": blob, "branch": branch, "date": date, "commit": commit, "header": head})
    for found in out.values():
        found.sort(key=lambda v: (bool(v["header"]), v["date"]), reverse=True)
    return out


def competitors(source, found: list[dict]) -> list[dict]:
    first, *others = found
    replaced = [str(c) for c in first["header"].get("replaces") or []]
    return [v for v in others if not any(v["commit"].startswith(c) for c in replaced) and not source.grew_from(v["commit"], first["commit"])]


def local_blob(name: str) -> str | None:
    path = ROOT / FOLDER / name
    return run("git", "hash-object", str(path)).strip() if path.is_file() else None


def show(data: dict) -> list[str]:
    out = []
    for name in ("approved", "unfinished", "waiting", "allowance"):
        value = data.get(name) or "nothing recorded"
        out += [f"  {name}:"] + [f"    - {v}" for v in value] if isinstance(value, list) else [f"  {name}: {value}"]
    return out


def report(source, blob_here=local_blob, branch_here: str = "") -> list[str]:
    out, stale = [], False
    for name, found in sorted(versions(source).items(), key=lambda i: i[1][0]["date"], reverse=True):
        v, data = found[0], found[0]["header"]
        if data.get("status") == "closed":
            continue
        out.append(f"{data.get('workstream') or name}: {FOLDER}/{name}")
        out.append(f"  current version: branch {v['branch']}, commit {v['commit'][:8]}, {v['date']}")
        if data.get("branch") and data["branch"] != v["branch"]:
            out.append(f"  work continues on branch {data['branch']}")
        if blob_here(name) != v["blob"]:
            stale = True
            out.append(f"  NOT IN THIS CHECKOUT ({branch_here or 'this branch'} has "
                       f"{'another version' if blob_here(name) else 'none'}). For this work, start from that branch.")
        for rival in competitors(source, found):
            out.append(f"  COMPETING VERSION: branch {rival['branch']}, commit {rival['commit'][:8]}, {rival['date']}. Compare the two first.")
        out += show(data) if data else ["  no header: read the page itself"]
    head = "Current handoffs, newest first. For work named below, read its page before starting."
    if stale:
        head += " At least one is newer than this checkout."
    return [head, *out] if out else ["No open handoff differs from main."]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args(argv).check:
        bad = [f"{p.name}: {', '.join(problems(h))}" for p in sorted((ROOT / FOLDER).glob("*.md"))
               if (h := header(p.read_text(encoding="utf-8"))) and problems(h)]
        print("\n".join(bad) or "every handoff header is complete")
        return 1 if bad else 0
    try:
        if yaml is None:
            raise Unreachable("PyYAML is not installed")
        print("\n".join(report(GitHub(), branch_here=run("git", "rev-parse", "--abbrev-ref", "HEAD").strip())))
    except (Unreachable, KeyError, IndexError, TypeError, ValueError) as error:
        print(f"Continuity check could NOT run ({error}). A newer handoff may exist on another branch: look before starting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
