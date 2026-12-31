"""Counts the times the grant check faulted and the free allowance was granted.

A fault in admission never closes the free path (engine.m4.grants), so the
conversation goes on. Each fault is logged with the stable marker below and
counted here, so the deep health check can report how many happened in a
window and Live watch can page. The count lives in this process: a restart
starts it again at zero, and the log lines stay in Render's log.
"""
import logging
import threading
import time
from collections import deque

MARKER = "ADMISSION_FAULT_FREE_GRANT"
KEEP_SECONDS = 24 * 60 * 60

_lock = threading.Lock()
_times: deque[float] = deque()


def record(where: str, *, now: float | None = None) -> None:
    """Logs the fault (call inside the except block, so the traceback is attached) and counts it."""
    moment = time.time() if now is None else now
    logging.getLogger("cic.deeper").exception("%s where=%s", MARKER, where)
    with _lock:
        _times.append(moment)
        while _times and _times[0] < moment - KEEP_SECONDS:
            _times.popleft()


def count_since(seconds: float, *, now: float | None = None) -> int:
    moment = time.time() if now is None else now
    with _lock:
        return sum(1 for t in _times if t >= moment - seconds)


def reset() -> None:
    with _lock:
        _times.clear()
