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


def test_fetch_treats_the_front_end_page_as_a_build_without_the_route(monkeypatch):
    """Production's SPA catch-all answers an unrouted /health/deep with
    index.html and status 200, not a 404."""
    import email.message
    import io

    class Page(io.BytesIO):
        def __init__(self):
            super().__init__(b"<!doctype html><html><body>Church in Conversation</body></html>")
            self.headers = email.message.Message()
            self.headers["Content-Type"] = "text/html; charset=utf-8"

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", lambda request, timeout: Page())
    assert live_watch.fetch_deep_health("https://x.test", attempts=1) == {}


def test_fetch_reads_a_json_200(monkeypatch):
    import email.message
    import io

    class Body(io.BytesIO):
        def __init__(self):
            super().__init__(b'{"status": "ok", "worlds_failed": []}')
            self.headers = email.message.Message()
            self.headers["Content-Type"] = "application/json"

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", lambda request, timeout: Body())
    assert live_watch.fetch_deep_health("https://x.test", attempts=1)["status"] == "ok"


def test_fetch_gives_none_when_nothing_answers(monkeypatch):
    import urllib.error

    def down(request, timeout):
        raise urllib.error.URLError("no route")

    monkeypatch.setattr(live_watch.urllib.request, "urlopen", down)
    assert live_watch.fetch_deep_health("https://x.test", attempts=2, wait=0) is None


def test_two_degraded_gate_turns_in_a_row_page():
    deep = {"status": "ok", "databases": {"events": True}, "worlds_failed": [], "operator_page": True, "degraded_turns_last_hour": 2}
    found = live_watch.deep_problems(deep)
    assert len(found) == 1 and "two gate turns in a row" in found[0]


def test_scattered_degraded_turns_do_not_page():
    deep = {"status": "ok", "databases": {"events": True}, "worlds_failed": [], "operator_page": False, "degraded_turns_last_hour": 3}
    assert live_watch.deep_problems(deep) == []


def test_an_admission_fault_pages():
    deep = {"status": "ok", "databases": {"events": True}, "worlds_failed": [], "admission_faults_last_hour": 2}
    found = live_watch.deep_problems(deep)
    assert len(found) == 1 and "ADMISSION_FAULT_FREE_GRANT" in found[0] and "2 time" in found[0]


def test_no_admission_faults_is_clear():
    deep = {"status": "ok", "databases": {"events": True}, "worlds_failed": [], "admission_faults_last_hour": 0}
    assert live_watch.deep_problems(deep) == []


def test_the_public_domain_matching_the_engine_is_clear():
    assert live_watch.public_problems(_health(), _health(), "https://app.test") == []


def test_a_public_domain_that_does_not_answer_is_named():
    found = live_watch.public_problems(None, _health(), "https://app.test")
    assert len(found) == 1 and "https://app.test" in found[0] and "did not answer" in found[0]


def test_a_public_domain_on_another_commit_is_named():
    found = live_watch.public_problems(_health(commit="b" * 40), _health(), "https://app.test")
    assert len(found) == 1 and "https://app.test" in found[0] and "not reaching" in found[0]


def _run_main(monkeypatch, capsys, answers):
    """answers maps a base URL to its /health body, or None for no answer."""
    monkeypatch.setenv("ENGINE_URL", "https://engine.test")
    monkeypatch.setenv("PUBLIC_URL", "https://app.test")
    monkeypatch.setenv("REPO", "o/r")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(live_watch, "fetch_health", lambda url, **kw: answers[url])
    monkeypatch.setattr(live_watch, "fetch_deep_health", lambda url, **kw: {})
    monkeypatch.setattr(live_watch, "fetch_live_head", lambda repo, token: (HEAD, datetime.now(timezone.utc) - timedelta(hours=2)))
    code = live_watch.main()
    return code, capsys.readouterr().out


def test_main_passes_when_both_addresses_answer(monkeypatch, capsys):
    good = _health(backup={"uploaded": True, "last_run_at": datetime.now(timezone.utc).isoformat()})
    code, out = _run_main(monkeypatch, capsys, {"https://engine.test": good, "https://app.test": good})
    assert code == 0 and "All clear" in out


def test_main_fails_naming_the_public_domain_when_only_it_is_down(monkeypatch, capsys):
    good = _health(backup={"uploaded": True, "last_run_at": datetime.now(timezone.utc).isoformat()})
    code, out = _run_main(monkeypatch, capsys, {"https://engine.test": good, "https://app.test": None})
    assert code == 1 and "https://app.test did not answer" in out and "engine.test did not" not in out


def test_main_fails_naming_the_render_address_when_it_is_down(monkeypatch, capsys):
    good = _health()
    code, out = _run_main(monkeypatch, capsys, {"https://engine.test": None, "https://app.test": good})
    assert code == 1 and "The engine did not answer /health" in out
