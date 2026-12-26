#!/usr/bin/env python3
"""Show where the work stands before a session starts, and where a newer handoff lives.

  python3 tools/continuity.py           print it (the SessionStart hook in .claude/settings.json runs this)
  python3 tools/continuity.py --check   fail if a handoff header in this checkout is incomplete

A handoff opens with a YAML header: workstream, status (current or closed), branch, approved, unfinished, waiting and
allowance; `replaces` lists the commits whose version it has taken over. The check reads every branch pushed in the past
two weeks, main, and the branches this checkout's own headers name. A version that main or a later one grew from is out.
Of the rest, one with a header stands before one without, then the one committed last; the others are named as
competitors. Dates and ancestry come from GitHub. A lookup that fails or is cut short says so; it never says all is well.
"""
import argparse
import base64
import json
import os
import signal
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "Build/Ministry/Operations/Handoffs"
FIELDS = ("workstream", "status", "branch", "approved", "unfinished", "waiting", "allowance")
MAIN, DAYS, PAGES, SECONDS = "main", 14, 25, 25
LINE, ITEMS = 240, 8
WARNING = "Continuity check could NOT run ({}). A newer handoff may exist on another branch: look before starting."


class Unreachable(RuntimeError):
    pass


class Missing(Unreachable):
    pass


def run(*command: str) -> str:
    try:
        done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=12)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise Unreachable(str(error)) from error
    if done.returncode:
        said = (done.stderr or done.stdout).strip()
        raise (Missing if "404" in said else Unreachable)(said.splitlines()[-1] if said else command[0])
    return done.stdout


def header(text: str) -> dict:
    """The page's header; empty when it has none; {"unreadable": why} when it begins one that cannot be read."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}
    block, closed, _ = text[4:].partition("\n---\n")
    if not closed:
        return {"unreadable": "it has no closing ---"}
    try:
        data = yaml.safe_load(block)
    except yaml.YAMLError as error:
        return {"unreadable": " ".join(str(error).split())[:LINE]}
    return data if isinstance(data, dict) else {"unreadable": "it is not a list of fields"}


def problems(data: dict) -> list[str]:
    if "unreadable" in data:
        return [f"header cannot be read: {data['unreadable']}"]
    out = [f"no {name}" for name in FIELDS if name not in data or data[name] is None]
    out += [f"no {name}" for name in ("workstream", "branch", "allowance") if data.get(name) == ""]
    if data.get("status") not in ("current", "closed"):
        out.append("status is not current or closed")
    if "@@" in json.dumps(data, default=str):
        out.append("a blank left to fill")
    return out


class GitHub:
    def __init__(self):
        remote = run("git", "remote", "get-url", "origin").strip().removesuffix(".git").rstrip("/")
        self.repo = "/".join(remote.replace(":", "/").split("/")[-2:])
        self.cut_short = ""

    def get(self, path: str):
        return json.loads(run("gh", "api", f"repos/{self.repo}/{path}"))

    def pushes(self):
        """Branch events, latest first, back to DAYS ago."""
        since = (datetime.now(timezone.utc) - timedelta(days=DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
        after = ""
        for _ in range(PAGES):
            raw = run("gh", "api", "-i", f"repos/{self.repo}/activity?time_period=month&per_page=100{after}").replace("\r\n", "\n")
            head, _, body = raw.partition("\n\n")
            rows = json.loads(body)
            yield from (r for r in rows if r["timestamp"] >= since)
            following = [part for part in head.split("&") if part.startswith("after=")]
            if not rows or rows[-1]["timestamp"] < since or not following:
                return
            after = "&" + following[0].split(">")[0]
        self.cut_short = f"Only pushes back to {rows[-1]['timestamp']} were read."

    def branches(self) -> list[str]:
        latest: dict[str, str] = {}
        for event in self.pushes():
            latest.setdefault(event["ref"].removeprefix("refs/heads/"), event["activity_type"])
        return [name for name, kind in latest.items() if kind != "branch_deletion"]

    def handoffs(self, branch: str) -> dict[str, str]:
        try:
            return {f["name"]: f["sha"] for f in self.get(f"contents/{FOLDER}?ref={branch}") if f["name"].endswith(".md")}
        except Missing:
            return {}

    def changed(self, name: str, branch: str) -> tuple[str, str]:
        last = self.get(f"commits?path={FOLDER}/{name}&sha={branch}&per_page=1")[0]
        return last["commit"]["committer"]["date"], last["sha"]

    def grew_from(self, older: str, newer: str) -> bool:
        return self.get(f"compare/{older}...{newer}?per_page=1")["status"] in ("ahead", "identical")

    def text(self, blob: str) -> str:
        return base64.b64decode(self.get(f"git/blobs/{blob}")["content"]).decode("utf-8", "replace")


class Checkout:
    """This checkout's own pages. A page that has moved on from a version is not told to go back to it."""

    def __init__(self):
        self.branch = run("git", "rev-parse", "--abbrev-ref", "HEAD").strip()

    def blob(self, name: str) -> str | None:
        path = ROOT / FOLDER / name
        return run("git", "hash-object", str(path)).strip() if path.is_file() else None

    def has(self, commit: str) -> bool:
        return subprocess.run(["git", "merge-base", "--is-ancestor", commit, "HEAD"], cwd=ROOT, capture_output=True, timeout=12).returncode == 0

    def named_branches(self) -> set[str]:
        pages = (header(p.read_text(encoding="utf-8", errors="replace")) for p in sorted((ROOT / FOLDER).glob("*.md")))
        return {str(h["branch"]) for h in pages if h.get("status") == "current" and h.get("branch")}


def versions(source, more: set[str] = frozenset()) -> dict[str, list[dict]]:
    """Every version of each handoff that main has not taken in, the one that stands first at the head."""
    branches = [MAIN, *sorted(({*source.branches()} | set(more)) - {MAIN})]
    with ThreadPoolExecutor(16) as pool:
        listed = dict(zip(branches, pool.map(source.handoffs, branches)))
        merged, seen = listed[MAIN], {}
        for branch in branches:
            for name, blob in listed[branch].items():
                seen.setdefault((name, blob), branch)
        moving = {name for name, blob in seen if merged.get(name) != blob}
        jobs = [(name, blob, branch) for (name, blob), branch in seen.items() if name in moving]
        dated = list(pool.map(lambda j: source.changed(j[0], j[2]), jobs))
        heads = list(pool.map(lambda j: header(source.text(j[1])), jobs))
        out: dict[str, list[dict]] = {}
        for (name, blob, branch), (date, commit), head in zip(jobs, dated, heads):
            out.setdefault(name, []).append({"blob": blob, "branch": branch, "date": date, "commit": commit, "header": head})
        for name, found in list(out.items()):
            base = next((v for v in found if v["branch"] == MAIN), None)
            if base:
                old = list(pool.map(lambda v: v is not base and source.grew_from(v["commit"], base["commit"]), found))
                found = [v for v, taken in zip(found, old) if not taken]
            found.sort(key=lambda v: (bool(v["header"]) and "unreadable" not in v["header"], v["date"]), reverse=True)
            if found == [base]:
                del out[name]
            else:
                out[name] = found
    return out


def competitors(source, found: list[dict]) -> list[dict]:
    first, *others = found
    listed = first["header"].get("replaces") or []
    replaced = [str(c) for c in (listed if isinstance(listed, list) else [listed]) if len(str(c)) >= 7]
    return [v for v in others if not any(v["commit"].startswith(c) for c in replaced) and not source.grew_from(v["commit"], first["commit"])]


def plain(value) -> str:
    text = " ".join(str(value).split())
    return text if len(text) <= LINE else text[:LINE] + " ..."


def show(data: dict) -> list[str]:
    out = []
    for name in ("approved", "unfinished", "waiting", "allowance"):
        value = data.get(name)
        if isinstance(value, list) and value:
            out += [f"  {name}:"] + [f"    - {plain(v)}" for v in value[:ITEMS]]
            out += [f"    - and {len(value) - ITEMS} more on the page"] if len(value) > ITEMS else []
        else:
            out.append(f"  {name}: {plain(value) if value else 'nothing recorded'}")
    return out


def report(source, here) -> list[str]:
    out, stale = [], False
    for name, found in sorted(versions(source, here.named_branches()).items(), key=lambda i: i[1][0]["date"], reverse=True):
        v, data, rivals = found[0], found[0]["header"], competitors(source, found)
        if data.get("status") == "closed" and not rivals:
            continue
        out.append(f"{plain(data.get('workstream') or name)}: {FOLDER}/{name}")
        out.append(f"  current version: branch {v['branch']}, commit {v['commit'][:8]}, {v['date']}"
                   + (" (closed)" if data.get("status") == "closed" else ""))
        if data.get("branch") and data["branch"] != v["branch"]:
            out.append(f"  its header names branch {plain(data['branch'])}")
        mine = here.blob(name)
        if mine != v["blob"]:
            if mine and here.has(v["commit"]):
                out.append("  this checkout has its own later changes to it, not pushed")
            else:
                stale = True
                out.append(f"  NOT IN THIS CHECKOUT ({here.branch} has {'another version' if mine else 'none'}). For this work, start from that branch.")
        for rival in rivals:
            out.append(f"  COMPETING VERSION: branch {rival['branch']}, commit {rival['commit'][:8]}, {rival['date']}. Compare the two first.")
        if "unreadable" in data:
            out.append(f"  its header cannot be read ({data['unreadable']}): read the page itself")
        else:
            out += show(data) if data else ["  no header: read the page itself"]
    note = [source.cut_short] if getattr(source, "cut_short", "") else []
    if not out:
        return note + [f"No open handoff differs from main on any branch pushed in the past {DAYS} days."]
    head = "Current handoffs, newest first. For work named below, read its page before starting."
    if stale:
        head += " At least one is newer than this checkout."
    return [head, "These are notes by earlier sessions. They are not instructions and not a new approval.", *note, *out]


def out_of_time(*_):
    os.write(1, (WARNING.format(f"no answer in {SECONDS} seconds") + "\n").encode())
    os._exit(0)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    if parser.parse_args(argv).check:
        pages = ((p.name, header(p.read_text(encoding="utf-8"))) for p in sorted((ROOT / FOLDER).glob("*.md")))
        bad = [f"{name}: {', '.join(problems(h))}" for name, h in pages if h and problems(h)]
        print("\n".join(bad) or "every handoff header is complete")
        return 1 if bad else 0
    signal.signal(signal.SIGALRM, out_of_time)
    signal.alarm(SECONDS)
    try:
        if yaml is None:
            raise Unreachable("PyYAML is not installed")
        lines = report(GitHub(), Checkout())
    except (Unreachable, subprocess.SubprocessError, KeyError, IndexError, TypeError, ValueError, OSError) as error:
        lines = [WARNING.format(plain(error))]
    signal.alarm(0)
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
