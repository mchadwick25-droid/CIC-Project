import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import continuity

HEAD = "---\nworkstream: Library\nstatus: {status}\nbranch: {branch}\napproved: [one]\nunfinished: [two]\nwaiting: []\nallowance: 5 left\n---\n# page\n"


class Fake:
    """main holds the first version; two branches moved it on, and only the dates say which is newer."""
    versions = {"b0": HEAD.format(status="current", branch="old"), "b1": HEAD.format(status="current", branch="old"),
                "b2": "# Handoff\nno header\n", "done": HEAD.format(status="closed", branch="x")}
    held = {"main": {"run.md": "b0", "same.md": "s"}, "old": {"run.md": "b1", "same.md": "s"},
            "night": {"run.md": "b2", "same.md": "s"}, "finished": {"run.md": "b0", "same.md": "s", "z.md": "done"}}
    dates = {"main": "2026-12-01", "old": "2026-12-25T19:41Z", "night": "2026-12-26T04:55Z", "finished": "2026-12-26T06:00Z"}

    def branches(self):
        return sorted(self.held)

    def handoffs(self, branch):
        return self.held[branch]

    def changed(self, name, branch):
        return self.dates[branch], f"{branch}-commit"

    def grew_from(self, older, newer):
        return older.startswith("old") and newer.startswith("night")

    def text(self, blob):
        return self.versions[blob]


class Plain(Fake):
    versions = {**Fake.versions, "b1": "# Handoff\n"}


class Stale(Plain):
    """A session on an old branch edits its old copy after the night's work, as happened on 2026-12-26."""
    versions = {**Plain.versions, "b3": "# Handoff, wrong\n"}
    held = {**Fake.held, "stale": {"run.md": "b3", "same.md": "s"}}
    dates = {**Fake.dates, "stale": "2026-12-26T05:29Z"}


class Consolidated(Stale):
    versions = {**Stale.versions, "b4": HEAD.format(status="current", branch="joined").replace("waiting", "replaces: [stale-commit]\nwaiting")}
    held = {**Stale.held, "joined": {"run.md": "b4", "same.md": "s"}}
    dates = {**Stale.dates, "joined": "2026-12-26T05:00Z"}

    def grew_from(self, older, newer):
        return not older.startswith("stale")


def test_without_headers_the_last_committed_version_stands_first():
    found = continuity.versions(Plain())
    assert found["run.md"][0]["branch"] == "night" and "same.md" not in found


def test_a_session_on_the_older_branch_is_told_so():
    text = "\n".join(continuity.report(Plain(), blob_here=lambda name: "b1", branch_here="old"))
    assert "branch night" in text and "NOT IN THIS CHECKOUT (old has another version)" in text
    assert "COMPETING" not in text


def test_a_session_on_the_current_version_gets_no_warning():
    text = "\n".join(continuity.report(Plain(), blob_here=lambda name: "b2"))
    assert "NOT IN THIS CHECKOUT" not in text


def test_a_stale_copy_edited_later_cannot_hide_the_real_one():
    text = "\n".join(continuity.report(Stale(), blob_here=lambda name: "b3"))
    assert "COMPETING VERSION: branch night" in text


def test_a_header_stands_before_a_later_page_without_one_and_silences_what_it_replaces():
    text = "\n".join(continuity.report(Consolidated(), blob_here=lambda name: "b3"))
    assert "current version: branch joined" in text and "COMPETING" not in text and "NOT IN THIS CHECKOUT" in text


def test_a_closed_handoff_is_silent():
    assert "z.md" not in "\n".join(continuity.report(Fake(), blob_here=lambda name: "b2"))


def test_the_header_is_shown_and_an_incomplete_one_is_named():
    data = continuity.header(HEAD.format(status="current", branch="b"))
    assert not continuity.problems(data)
    shown = "\n".join(continuity.show(data))
    assert "- one" in shown and "- two" in shown and "5 left" in shown and "waiting: nothing recorded" in shown
    assert continuity.problems({**data, "allowance": ""}) == ["no allowance"]
    assert continuity.problems({**data, "status": "open"})
    assert continuity.header("# no header\n") == {}


def test_a_failed_lookup_never_says_all_is_well(monkeypatch, capsys):
    def broken():
        raise continuity.Unreachable("no network")
    monkeypatch.setattr(continuity, "GitHub", broken)
    assert continuity.main([]) == 0
    assert "could NOT run" in capsys.readouterr().out


def test_every_handoff_header_in_this_checkout_is_complete():
    assert continuity.main(["--check"]) == 0
