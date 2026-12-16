"""live_watch.problems: what the scheduled check calls a failure."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import live_watch

NOW = datetime(2026, 10, 15, 12, 0, tzinfo=timezone.utc)
HEAD = "a" * 40
OLD_HEAD_AT = NOW - timedelta(hours=2)
GOOD_BACKUP = {"uploaded": True, "last_run_at": "2026-10-15T04:41:00+00:00"}


def _health(commit=HEAD, backup=GOOD_BACKUP, disk=41):
    return {"status": "ok", "commit": commit, "backup": backup, "disk_used_percent": disk}


def test_all_clear():
    assert live_watch.problems(_health(), HEAD, OLD_HEAD_AT, NOW) == []


def test_no_answer_is_one_problem():
    assert len(live_watch.problems(None, HEAD, OLD_HEAD_AT, NOW)) == 1


def test_an_old_build_still_serving_is_caught():
    found = live_watch.problems(_health(commit="b" * 40), HEAD, OLD_HEAD_AT, NOW)
    assert len(found) == 1 and "has not gone live" in found[0]


def test_a_deploy_still_in_progress_is_not_an_alarm():
    assert live_watch.problems(_health(commit="b" * 40), HEAD, NOW - timedelta(minutes=10), NOW) == []


def test_an_unreported_commit_is_caught():
    assert "RENDER_GIT_COMMIT" in live_watch.problems(_health(commit="unknown"), HEAD, OLD_HEAD_AT, NOW)[0]


def test_a_backup_that_did_not_upload_is_caught():
    found = live_watch.problems(_health(backup={**GOOD_BACKUP, "uploaded": False}), HEAD, OLD_HEAD_AT, NOW)
    assert len(found) == 1 and "CIC_API_BACKUP_BUCKET" in found[0]


def test_a_stale_backup_is_caught():
    stale = {"uploaded": True, "last_run_at": "2026-10-13T04:41:00+00:00"}
    found = live_watch.problems(_health(backup=stale), HEAD, OLD_HEAD_AT, NOW)
    assert len(found) == 1 and "more than a day ago" in found[0]


def test_no_backup_yet_is_caught():
    found = live_watch.problems(_health(backup={"uploaded": False, "last_run_at": None}), HEAD, OLD_HEAD_AT, NOW)
    assert found == ["No database backup has run yet."]


def test_an_engine_without_a_backup_line_is_caught():
    assert live_watch.problems(_health(backup=None), HEAD, OLD_HEAD_AT, NOW) == ["The engine does not report a backup result."]


def test_a_disk_at_the_alert_line_is_caught():
    found = live_watch.problems(_health(disk=70), HEAD, OLD_HEAD_AT, NOW)
    assert len(found) == 1 and "70% full" in found[0]


def test_a_disk_below_the_line_is_clear():
    assert live_watch.problems(_health(disk=69), HEAD, OLD_HEAD_AT, NOW) == []


def test_an_engine_without_a_disk_line_is_caught():
    assert live_watch.problems(_health(disk=None), HEAD, OLD_HEAD_AT, NOW) == ["The engine does not report how full its disk is."]


def test_deep_health_all_clear():
    deep = {"status": "ok", "databases": {"events": True, "usage": True}, "worlds_checked": 7, "worlds_failed": []}
    assert live_watch.deep_problems(deep) == []


def test_deep_health_without_an_answer_is_one_problem():
    assert len(live_watch.deep_problems(None)) == 1


def test_a_build_without_the_deep_route_is_not_an_alarm():
    assert live_watch.deep_problems({}) == []


def test_a_failing_world_package_is_named():
    deep = {"status": "failing", "databases": {"events": True, "usage": True}, "worlds_checked": 7, "worlds_failed": ["don"]}
    found = live_watch.deep_problems(deep)
    assert len(found) == 1 and "1 of 7" in found[0] and "don" in found[0]


def test_a_database_that_does_not_answer_is_caught():
    deep = {"status": "failing", "databases": {"events": True, "usage": False}, "worlds_checked": 7, "worlds_failed": []}
    assert live_watch.deep_problems(deep) == ["The usage database did not answer."]


def test_a_failing_status_with_no_detail_is_still_caught():
    assert live_watch.deep_problems({"status": "failing"}) != []


def test_fetch_reads_the_body_of_a_503(monkeypatch):
    import io
    import urllib.error

    def refuse(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 503, "down", {}, io.BytesIO(b'{"status": "failing", "worlds_failed": ["don"]}'))

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", refuse)
    assert live_watch.fetch_deep_health("https://x.test", attempts=1)["worlds_failed"] == ["don"]


def test_fetch_treats_a_404_as_a_build_without_the_route(monkeypatch):
    import io
    import urllib.error

    def missing(request, timeout):
        raise urllib.error.HTTPError(request.full_url, 404, "no", {}, io.BytesIO(b"{}"))

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", missing)
    assert live_watch.fetch_deep_health("https://x.test", attempts=1) == {}


def test_fetch_gives_none_when_nothing_answers(monkeypatch):
    import urllib.error

    def down(request, timeout):
        raise urllib.error.URLError("no route")

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", down)
    assert live_watch.fetch_deep_health("https://x.test", attempts=2, wait=0) is None
