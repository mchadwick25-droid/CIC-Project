"""M8's usage-log store. SQLite dev/test stand-in - same DECIDABLE pattern
as engine.m4.store.Store (real deployment target is the same conversation
as M4's managed Postgres, Artifact-6 SS3). Append-only, one row per
UsageRecord - this is the thing per-session/per-participant attribution and
"zero unattributed calls" get checked AGAINST, not merely asserted about.

Deliberately a SEPARATE store from M4's session_events table, not a new
event type on it - M8 "owns: the truthful number" (CiC-Program-Spec.md
boundary rules), a distinct concern from M4's conversation state, and
mixing them would mean a cost query has to filter conversation events (or
vice versa) instead of just reading its own table.
"""
import json
import sqlite3
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

from engine import sqlite_scrub as scrub
from engine.provider.bedrock import NormalizedUsage

from .usage import UsageRecord

DDL = """
CREATE TABLE IF NOT EXISTS usage_log (
  trace_id    TEXT NOT NULL UNIQUE,
  session_id  TEXT NOT NULL,
  call_kind   TEXT NOT NULL,
  model_id    TEXT NOT NULL,
  provider    TEXT NOT NULL,
  usage_json  TEXT NOT NULL,
  created_at  TEXT NOT NULL,
  world_key   TEXT,
  live_test   TEXT
);
"""


def _row_to_record(row) -> UsageRecord:
    trace_id, session_id, call_kind, model_id, provider, usage_json, _created_at, world_key, live_test = row
    usage_dict = json.loads(usage_json)
    return UsageRecord(
        trace_id=trace_id, session_id=session_id, call_kind=call_kind, model_id=model_id, provider=provider, usage=NormalizedUsage(**usage_dict),
        world_key=world_key, live_test=live_test,
    )


class UsageLogStore:
    def __init__(self, db_path: str | Path):
        self.db_path = str(db_path)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, timeout=5.0)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA secure_delete=ON")
        return conn

    def ping(self) -> None:
        """Raises if the database cannot be opened and read. Used by the deep health probe."""
        with self._connect() as conn:
            conn.execute("SELECT 1 FROM usage_log LIMIT 1").fetchall()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(DDL)
            # world_key (Artifact-7 SS7) arrived after real dev/test DBs
            # existed; CREATE TABLE IF NOT EXISTS won't grow an existing
            # table, so add the column in place. Old rows read back with
            # world_key None - honest for every interview-era record, which
            # never belonged to a world differently than its session did.
            existing = {r[1] for r in conn.execute("PRAGMA table_info(usage_log)")}
            if "world_key" not in existing:
                conn.execute("ALTER TABLE usage_log ADD COLUMN world_key TEXT")
            # live_test (decision 56) names the approved test a call ran
            # under; NULL on every conversation row and on every earlier row.
            if "live_test" not in existing:
                conn.execute("ALTER TABLE usage_log ADD COLUMN live_test TEXT")

    def append(self, record: UsageRecord) -> None:
        """Idempotent on trace_id, same discipline as engine.m4.store.Store
        on event_uuid - a retried append is a silent success, never a
        duplicate row."""
        with self._connect() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO usage_log (trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    record.trace_id,
                    record.session_id,
                    record.call_kind,
                    record.model_id,
                    record.provider,
                    json.dumps(asdict(record.usage)),
                    datetime.now(timezone.utc).isoformat(),
                    record.world_key,
                    record.live_test,
                ),
            )
            conn.commit()

    def forget_session(self, session_id: str) -> int:
        """Takes a deleted conversation's id off its rows. The token counts stay, for the cost
        record; nothing on them leads back to the conversation."""
        with self._connect() as conn:
            changed = conn.execute(
                "UPDATE usage_log SET session_id = 'deleted' WHERE session_id = ?", (session_id,)
            ).rowcount
            conn.commit()
            scrub.truncate_wal(conn)
            return changed

    def read_all(self) -> list[UsageRecord]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test FROM usage_log ORDER BY created_at ASC"
            ).fetchall()
        return [_row_to_record(r) for r in rows]

    def read_since(self, since_iso: str) -> list[UsageRecord]:
        """Every record written at or after an ISO UTC time, oldest first. The
        one windowed read."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test FROM usage_log "
                "WHERE created_at >= ? ORDER BY created_at ASC",
                (since_iso,),
            ).fetchall()
        return [_row_to_record(r) for r in rows]

    def read_between(self, start_iso: str, end_iso: str) -> list[UsageRecord]:
        """Records written from start (inclusive) to end (exclusive), oldest first."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test FROM usage_log "
                "WHERE created_at >= ? AND created_at < ? ORDER BY created_at ASC",
                (start_iso, end_iso),
            ).fetchall()
        return [_row_to_record(r) for r in rows]

    def read_timed_since(self, since_iso: str) -> list[tuple[str, UsageRecord]]:
        """Every record written at or after an ISO UTC time, oldest first, each with the
        time it was written. The cost report's read; nothing else needs the time."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test FROM usage_log "
                "WHERE created_at >= ? ORDER BY created_at ASC",
                (since_iso,),
            ).fetchall()
        return [(r[6], _row_to_record(r)) for r in rows]

    def read_for_session(self, session_id: str) -> list[UsageRecord]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT trace_id, session_id, call_kind, model_id, provider, usage_json, created_at, world_key, live_test FROM usage_log "
                "WHERE session_id = ? ORDER BY created_at ASC",
                (session_id,),
            ).fetchall()
        return [_row_to_record(r) for r in rows]
