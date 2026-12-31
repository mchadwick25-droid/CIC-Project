#!/usr/bin/env python3
"""The scheduled check on the production engine (.github/workflows/live-watch.yml).

Fails, so GitHub emails the repository owner, when any of these holds:
- /health does not answer twice in a row, on the Render address or on the public
  domain, or the public domain serves a different commit from the Render address;
- /health/deep reports a database that does not answer or a world package that
  does not load, or does not answer twice in a row;
- two gate turns in a row degraded in one session in the last hour, or any
  admission fault (the grant check failed and the free allowance was granted)
  in the last hour;
- the engine runs a commit other than the head of the `live` branch, and that
  head is older than a deploy normally takes;
- the last database backup did not reach the bucket, or is more than a day old;
- the disk holding the databases is DISK_ALERT_PERCENT full or more.

Reads only the public /health and /health/deep routes and the public GitHub
API. Makes no model call and sends the engine nothing but those two GETs.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

DEPLOY_GRACE = timedelta(minutes=30)
BACKUP_MAX_AGE = timedelta(hours=26)
DISK_ALERT_PERCENT = 70
HEALTH_ATTEMPTS = 2
HEALTH_RETRY_SECONDS = 30
TIMEOUT_SECONDS = 20


def fetch_json(url: str, headers: dict | None = None) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "cic-live-watch", **(headers or {})})
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_health(engine_url: str, attempts: int = HEALTH_ATTEMPTS, wait: float = HEALTH_RETRY_SECONDS) -> dict | None:
    for attempt in range(attempts):
        try:
            return fetch_json(f"{engine_url.rstrip('/')}/health")
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            if attempt + 1 < attempts:
                time.sleep(wait)
    return None


def fetch_deep_health(engine_url: str, attempts: int = HEALTH_ATTEMPTS, wait: float = HEALTH_RETRY_SECONDS) -> dict | None:
    """The /health/deep body, which the engine sends with status 503 when
    something fails. {} means this build has no such route: a 404, or the
    front end's index.html, which the SPA catch-all in engine/api/app.py
    serves with status 200 for any path the build does not route. None means
    no usable answer."""
    url = f"{engine_url.rstrip('/')}/health/deep"
    for attempt in range(attempts):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "cic-live-watch"})
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                content_type = (response.headers.get("Content-Type") or "") if response.headers else ""
                if content_type.lower().startswith("text/html"):
                    return {}  # the SPA catch-all: a build from before the route existed
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return {}
            try:
                return json.loads(err.read().decode("utf-8"))
            except (ValueError, OSError):
                pass
        except (urllib.error.URLError, TimeoutError, ValueError, OSError):
            pass
        if attempt + 1 < attempts:
            time.sleep(wait)
    return None


def deep_problems(deep: dict | None) -> list[str]:
    if deep is None:
        return [f"The engine did not answer /health/deep on {HEALTH_ATTEMPTS} tries."]
    if not deep:
        return []  # a build from before the route existed
    found: list[str] = []
    for name, answered in (deep.get("databases") or {}).items():
        if not answered:
            found.append(f"The {name} database did not answer.")
    failed = deep.get("worlds_failed") or []
    if failed:
        found.append(f"{len(failed)} of {deep.get('worlds_checked')} world packages did not load: {', '.join(failed)}.")
    if deep.get("operator_page"):
        found.append(
            f"A session had two gate turns in a row degraded in the last hour "
            f"({deep.get('degraded_turns_last_hour')} degraded turns in all). The Facilitator's gate is failing."
        )
    faults = deep.get("admission_faults_last_hour") or 0
    if faults:
        found.append(
            f"The grant check faulted {faults} time(s) in the last hour and the free allowance was granted. "
            "Search the Render log for ADMISSION_FAULT_FREE_GRANT."
        )
    if not found and deep.get("status") != "ok":
        found.append("The engine's deep health check reports a failure.")
    return found


def public_problems(public_health: dict | None, health: dict | None, public_url: str) -> list[str]:
    """The public domain must answer /health and reach the same build as the Render address."""
    if public_health is None:
        return [f"The public domain {public_url} did not answer /health on {HEALTH_ATTEMPTS} tries."]
    running = public_health.get("commit") or "unknown"
    if health is not None and running != (health.get("commit") or "unknown"):
        return [
            f"The public domain {public_url} serves {running[:12]}, but the Render address serves "
            f"{(health.get('commit') or 'unknown')[:12]}. The domain is not reaching the current service."
        ]
    return []


def fetch_live_head(repo: str, token: str | None) -> tuple[str, datetime]:
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    commit = fetch_json(f"https://api.github.com/repos/{repo}/commits/live", headers)
    committed = commit["commit"]["committer"]["date"]
    return commit["sha"], datetime.fromisoformat(committed.replace("Z", "+00:00"))


def problems(health: dict | None, head_sha: str, head_at: datetime, now: datetime) -> list[str]:
    if health is None:
        return [f"The engine did not answer /health on {HEALTH_ATTEMPTS} tries."]
    found: list[str] = []
    running = health.get("commit") or "unknown"
    if running == "unknown":
        found.append("The engine does not report which commit it runs (RENDER_GIT_COMMIT is not set).")
    elif running != head_sha and now - head_at > DEPLOY_GRACE:
        found.append(
            f"The engine runs {running[:12]}, but live has been at {head_sha[:12]} since "
            f"{head_at:%Y-%m-%d %H:%M} UTC. The newer deploy has not gone live; check Render's deploy log."
        )
    disk = health.get("disk_used_percent")
    if not isinstance(disk, int):
        found.append("The engine does not report how full its disk is.")
    elif disk >= DISK_ALERT_PERCENT:
        found.append(f"The engine's disk is {disk}% full. Clear space or enlarge the disk before it fills.")
    backup = health.get("backup")
    if not isinstance(backup, dict):
        found.append("The engine does not report a backup result.")
        return found
    last_run = backup.get("last_run_at")
    if not last_run:
        found.append("No database backup has run yet.")
    else:
        ran_at = datetime.fromisoformat(last_run.replace("Z", "+00:00"))
        if now - ran_at > BACKUP_MAX_AGE:
            found.append(f"The last database backup ran at {ran_at:%Y-%m-%d %H:%M} UTC, more than a day ago.")
    if last_run and not backup.get("uploaded"):
        found.append("The last database backup did not reach the backup bucket. Is CIC_API_BACKUP_BUCKET set in Render?")
    return found


def main() -> int:
    engine_url = os.environ["ENGINE_URL"]
    public_url = os.environ.get("PUBLIC_URL")
    repo = os.environ["REPO"]
    health = fetch_health(engine_url)
    head_sha, head_at = fetch_live_head(repo, os.environ.get("GITHUB_TOKEN"))
    found = problems(health, head_sha, head_at, datetime.now(timezone.utc))
    if health is not None:
        found += deep_problems(fetch_deep_health(engine_url))
    if public_url:
        found += public_problems(fetch_health(public_url), health, public_url)
    lines = [f"- {p}" for p in found] or ["- All clear: the engine answers on both addresses, both databases answer, every world package loads, it runs the head of live, last night's backup uploaded, and the disk has room."]
    targets = engine_url if not public_url else f"{engine_url} and {public_url}"
    report = "\n".join([f"## Live watch: {targets}", *lines])
    print(report)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(report + "\n")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
