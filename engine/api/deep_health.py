"""The deep health probe behind GET /health/deep.

/health stays the cheap liveness answer Render uses. This one checks what
/health cannot: that both databases answer, and that every world package the
registry pins loads and passes its manifest-hash check. It makes no model
call and writes nothing. It reports counts and the keys of failing worlds
(registry keys are public), never an exception message.
"""
from __future__ import annotations

import logging
import sqlite3
from pathlib import Path

from engine.api import wiring
from engine.m4.world_loader import LazyWorldLoader

log = logging.getLogger("cic.api")


def _database_ok(name: str, ping) -> bool:
    try:
        ping()
    except (sqlite3.Error, OSError):
        log.exception("deep health: the %s database did not answer", name)
        return False
    return True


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
    return {
        "status": "ok" if all(databases.values()) and not failed else "failing",
        "databases": databases,
        "worlds_checked": len(pinned),
        "worlds_failed": failed,
    }
