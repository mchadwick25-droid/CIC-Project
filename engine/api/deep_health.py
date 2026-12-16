"""The deep health probe behind GET /health/deep.

/health stays the cheap liveness answer Render uses. This one checks what
/health cannot: that both databases answer, and that every world package the
registry pins loads and passes its manifest-hash check. It makes no model
call and writes nothing. It also reports the last hour's degraded gate turns,
whether two in a row in one session call for the operator, and how many times
admission faulted and granted the free allowance. It reports counts and the keys of failing worlds
(registry keys are public), never an exception message.
"""
from __future__ import annotations

import logging
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

from engine.api import wiring
from engine.m4 import admission_faults
from engine.m4.world_loader import LazyWorldLoader
from engine.m5.failure import should_page_operator

WINDOW = timedelta(hours=1)

log = logging.getLogger("cic.api")


def _database_ok(name: str, ping) -> bool:
    try:
        ping()
    except (sqlite3.Error, OSError):
        log.exception("deep health: the %s database did not answer", name)
        return False
    return True


def _degraded_sessions(store, now: datetime) -> tuple[int, bool]:
    """Degraded gate turns in the last hour, and whether any session's last two gate
    turns were both degraded (engine.m5.failure.should_page_operator). Read only."""
    try:
        by_session = store.gate_degraded_flags_since((now - WINDOW).isoformat())
    except (sqlite3.Error, OSError):
        log.exception("deep health: degraded turns could not be read")
        return 0, False
    degraded = sum(flag for flags in by_session.values() for flag in flags)
    return degraded, any(should_page_operator(flags) for flags in by_session.values())


def check(*, store, usage_store, world_loader: LazyWorldLoader, registry: dict, package_cache_dir: Path | None) -> dict:
    databases = {"events": _database_ok("events", store.ping), "usage": _database_ok("usage", usage_store.ping)}
    failed: list[str] = []
    pinned = [key for key, entry in registry.items() if (entry.get("package") or {}).get("location")]
    for world_key in pinned:
        try:
            wiring._load_world(world_loader, registry, world_key, package_cache_dir=package_cache_dir)
        except Exception:
            log.exception("deep health: world %s did not load", world_key)
            failed.append(world_key)
    now = datetime.now(timezone.utc)
    degraded_turns, operator_page = _degraded_sessions(store, now)
    return {
        "status": "ok" if all(databases.values()) and not failed else "failing",
        "databases": databases,
        "worlds_checked": len(pinned),
        "worlds_failed": failed,
        "degraded_turns_last_hour": degraded_turns,
        "operator_page": operator_page,
        "admission_faults_last_hour": admission_faults.count_since(WINDOW.total_seconds()),
    }
