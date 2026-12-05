import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

PLAIN = "The church met at dawn and sang a hymn in turns before the working day began for them. "
SEATS = ("scholar", "pastor", "teacher", "reassessing", "seeker", "skeptic")
CLEAN_SEAT = "seat: {seat}\nstory_or_list: story\nwhose: people\ntalks_down: no\nwitness: kept\nmatch: yes\n\n1. They met at dawn.\n"
CLEAN_SOURCE = "sentences: 20\nnot_held: 0\nfindings: 0\nbars:\n\n| # | Sentence | Held |\n|---|---|---|\n| 1 | The church met | held |\n"


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def brief_folder(tmp_path, seats=None, source=CLEAN_SOURCE):
    tally = load("tally")
    folder = tmp_path / "a-church"
    assert tally.main(["tally", str(folder), "start", "tradition"]) == 0
    (folder / "a-church.brief.txt").write_text(PLAIN * 20, encoding="utf-8")
    (folder / "Source-Check.md").write_text(source, encoding="utf-8")
    (folder / "seats").mkdir()
    for seat in SEATS:
        text = (seats or {}).get(seat, CLEAN_SEAT).format(seat=seat)
        (folder / "seats" / f"brief-{seat}.md").write_text(text, encoding="utf-8")
    return tally, folder


def test_every_page_is_inside_its_limit():
    assert load("check_pages").main() == 0


def test_count_words_ignores_table_marks():
    assert load("check_pages").count_words("| one | two |\n|---|---|") == 2


def test_a_long_sentence_is_listed_and_does_not_fail():
    brief = load("check_brief")
    long_sentence = " ".join(["word"] * 31) + "."
    failures, _, looks = brief.check(long_sentence + " " + PLAIN * 6)
    assert not failures
    assert any("31 words" in line for line in looks)


def test_a_plain_brief_passes_and_tells_are_listed():
    brief = load("check_brief")
    failures, _, looks = brief.check(PLAIN * 5 + "It left a legacy.")
    assert not failures
    assert any(line.startswith("stock word") for line in looks)


def test_short_simple_sentences_raise_the_alarm():
    brief = load("check_brief")
    failures, alarms, _ = brief.check("They met at dawn. They sang a hymn. They ate bread. " * 6)
    assert not failures
    assert any("talks down" in line for line in alarms)


def test_hard_reading_fails():
    brief = load("check_brief")
    hard = "Ecclesiastical administrators systematically institutionalized hierarchical jurisdictional prerogatives. "
    failures, _, _ = brief.check(hard * 6)
    assert failures


def test_the_reading_level_is_the_one_ci_measures():
    brief = load("check_brief")
    from engine.m1.profile_readability import profile_readability_failures
    hard = "Ecclesiastical administrators systematically institutionalized hierarchical jurisdictional prerogatives. " * 6
    assert brief.check(hard)[0] == profile_readability_failures(hard)


def test_parts_are_joined_in_order(tmp_path):
    brief = load("check_brief")
    folder = tmp_path / "a-church"
    folder.mkdir()
    for n in (2, 1, 10):
        (folder / f"a-church.part{n}.txt").write_text(f"Part {n} begins here. " + PLAIN * 3, encoding="utf-8")
    whole, parts = brief.parts_of(folder)
    assert [label for label, _ in parts] == ["part 1", "part 2", "part 3"]
    joined = whole.read_text(encoding="utf-8")
    assert joined.index("Part 1 ") < joined.index("Part 2 ") < joined.index("Part 10 ")


def test_a_repeat_is_listed_under_the_later_brief():
    batch = load("check_batch")
    shared = "They gave what they had to the poor. "
    lines = batch.report({"two": PLAIN + shared, "three": PLAIN * 2}, {"one": shared + "Then they went home again."})
    assert 'repeat in two: "they gave what they" (first in one)' in lines
    assert any(line.startswith("repeat in three:") and "(first in two)" in line for line in lines)
    assert "first sentence of two: " + PLAIN.strip() in lines


def test_a_clean_brief_passes_and_uses_one_round(tmp_path):
    tally, folder = brief_folder(tmp_path)
    assert tally.main(["tally", str(folder), "brief"]) == 0
    record = json.loads((folder / "Record.json").read_text())
    assert record["rounds"] == [{"stage": "brief", "result": "PASS"}] and record["parts"] == 1


def test_one_seat_that_only_partly_matches_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": CLEAN_SEAT.replace("match: yes", "match: partly")})
    assert tally.judge(folder, "brief")[0] == "MEND"


LIST_SEAT = CLEAN_SEAT.replace("story_or_list: story", "story_or_list: list")


def test_a_list_heard_by_one_seat_is_mended(tmp_path):
    tally, folder = brief_folder(tmp_path, {"seeker": LIST_SEAT})
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_list_heard_by_three_seats_goes_back_to_the_plan(tmp_path):
    tally, folder = brief_folder(tmp_path, {"seeker": LIST_SEAT, "pastor": LIST_SEAT, "skeptic": LIST_SEAT})
    assert tally.judge(folder, "brief")[0] == "PLAN"


ROW = "\n| Bar | Sentence | What you heard |\n|---|---|---|\n| 21 | He kept the Pascha. | No word on what it was. |\n"


def test_the_rows_a_seat_lists_do_not_block(tmp_path):
    seats = {seat: CLEAN_SEAT + ROW for seat in ("teacher", "seeker", "pastor", "scholar")}
    tally, folder = brief_folder(tmp_path, seats)
    assert tally.judge(folder, "brief")[0] == "PASS"


def test_three_seats_that_hear_the_writers_story_send_it_to_the_plan(tmp_path):
    writers = CLEAN_SEAT.replace("whose: people", "whose: writers")
    tally, folder = brief_folder(tmp_path, {"teacher": writers, "seeker": writers})
    assert tally.judge(folder, "brief")[0] == "PASS"
    (folder / "seats" / "brief-pastor.md").write_text(writers.format(seat="pastor"), encoding="utf-8")
    assert tally.judge(folder, "brief")[0] == "PLAN"


def test_a_part_one_that_three_seats_hear_as_an_episode_blocks(tmp_path):
    episode = CLEAN_SEAT.replace("whose: people", "whose: people\npart_one: episode")
    tally, folder = brief_folder(tmp_path, {"teacher": episode, "seeker": episode, "pastor": episode})
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and lines[0].startswith("bar 10 is heard by 3 seats")


def test_the_lessons_list_holds_a_bar_line_cited_in_two_briefs(tmp_path, capsys):
    tally = load("tally")
    for slug in ("one", "two"):
        (tmp_path / slug).mkdir()
        (tmp_path / slug / "Record.json").write_text("{}", encoding="utf-8")
        (tmp_path / slug / "Source-Check.md").write_text("sentences: 9\nnot_held: 1\nfindings: 2\nbars: 1, 25\n", encoding="utf-8")
    (tmp_path / "two" / "Source-Check.md").write_text("sentences: 9\nnot_held: 0\nfindings: 1\nbars: 25\n", encoding="utf-8")
    assert tally.main(["tally", "--lessons", str(tmp_path)]) == 0
    assert capsys.readouterr().out.splitlines()[2:] == ["| 25 | one, two | |"]


FOUND_SOURCE = CLEAN_SOURCE.replace("not_held: 0\nfindings: 0\nbars:", "not_held: 1\nfindings: 1\nbars: 1")


def test_a_source_finding_waits_for_the_second_reading(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    try:
        tally.judge(folder, "brief")
    except SystemExit as stop:
        assert "Second-Reading.md" in str(stop)
    else:
        raise AssertionError("a source finding was counted with no second reading")


def test_a_source_finding_that_stands_blocks(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    (folder / "Second-Reading.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_source_finding_that_falls_does_not_block(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    (folder / "Second-Reading.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.judge(folder, "brief")[0] == "PASS"


def test_a_missing_seat_stops_the_count(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "seats" / "brief-skeptic.md").unlink()
    try:
        tally.judge(folder, "brief")
    except SystemExit as stop:
        assert "skeptic" in str(stop)
    else:
        raise AssertionError("a brief with five seats was counted")


def test_the_third_round_asks_for_fixes_and_a_fourth_is_refused(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": CLEAN_SEAT.replace("talks_down: no", "talks_down: yes")})
    for _ in range(3):
        assert tally.main(["tally", str(folder), "brief"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert [r["result"] for r in record["rounds"]] == ["MEND", "MEND", "FIXES"]
    assert tally.main(["tally", str(folder), "brief"]) == 1
    assert len(json.loads((folder / "Record.json").read_text())["rounds"]) == 3


def test_the_check_of_the_fixes_passes_or_goes_to_mark_and_runs_once(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Recheck.md").write_text(FOUND_SOURCE, encoding="utf-8")
    (folder / "Recheck-Second-Reading.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck", "brief"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert record["rounds"] == [{"stage": "brief recheck", "result": "MARK"}]
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck", "brief"]) == 1
    assert tally.main(["tally", str(folder), "ruling", "brief"]) == 0
    assert tally.main(["tally", str(folder), "recheck", "brief"]) == 0


def test_the_plans_rounds_do_not_use_the_briefs(tmp_path):
    tally, folder = brief_folder(tmp_path)
    record = json.loads((folder / "Record.json").read_text())
    record["rounds"] = [{"stage": "plan", "result": "PLAN"}, {"stage": "plan", "result": "PASS"}]
    (folder / "Record.json").write_text(json.dumps(record), encoding="utf-8")
    assert tally.main(["tally", str(folder), "brief"]) == 0


def test_the_judged_set_counts_the_verdicts_each_sitting_reaches(tmp_path, capsys):
    tally = load("tally")
    for slug, verdict, talks_down in (("good-one", "good", "no"), ("failed-one", "failed", "yes")):
        folder = tmp_path / slug
        (folder / "seats-sonnet").mkdir(parents=True)
        (folder / f"{slug}.brief.txt").write_text(PLAIN * 20, encoding="utf-8")
        (folder / "Verdict.md").write_text(f"verdict: {verdict}\ntalks_down: {talks_down}\n\nMark: words.\n", encoding="utf-8")
        source = CLEAN_SOURCE.replace("findings: 0\nbars:", "findings: 1\nbars: 15") if verdict == "failed" else CLEAN_SOURCE
        for name in ("Source-Check.md", "Second-Reading.md"):
            (folder / name).write_text(source, encoding="utf-8")
        for seat in SEATS:
            text = CLEAN_SEAT.replace("match: yes", "match:").format(seat=seat)
            (folder / "seats-sonnet" / f"brief-{seat}.md").write_text(text, encoding="utf-8")
    assert tally.main(["tally", "--judged", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "failed-one [seats-sonnet] Mark: failed; checks: blocked; MISSED" in out
    assert "seats-sonnet: reached 1 of 2 good and failed verdicts" in out


def test_the_page_copies_the_files_and_escapes_them(tmp_path):
    page = load("build_page")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "a-church.brief.txt").write_text(PLAIN * 4 + "\n\nHe said <stop>.", encoding="utf-8")
    (folder / "Plan.md").write_text("# Plan\n\n**The center**: they sang.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
    (folder / "Open-Questions.md").write_text("Does part two open too slowly?\n", encoding="utf-8")
    built = page.build([folder])
    assert "&lt;stop&gt;" in built and "<stop>" not in built
    assert "<b>The center</b>" in built and "<td>1</td>" in built
    assert built.index("Does part two open too slowly?") < built.index("The church met at dawn")


def test_the_trend_page_counts_parts_by_kind(tmp_path):
    page = load("build_page")
    for slug, parts in (("one", 1), ("two", 2), ("three", 2)):
        (tmp_path / slug).mkdir()
        record = {"kind": "tradition", "parts": parts, "rounds": [{"stage": "brief", "result": "PASS"}], "outcome": "released", "usage": {"author": 10}}
        (tmp_path / slug / "Record.json").write_text(json.dumps(record), encoding="utf-8")
    assert "<td>tradition</td><td>3</td><td>1</td><td>2</td><td>0</td><td>3</td><td>3</td><td>0</td><td>0</td><td>30</td>" in page.trend(tmp_path)


def test_a_round_mark_orders_is_one_more(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": CLEAN_SEAT.replace("talks_down: no", "talks_down: yes")})
    for _ in range(3):
        tally.main(["tally", str(folder), "brief"])
    assert tally.main(["tally", str(folder), "ruling", "brief"]) == 0
    (folder / "seats" / "brief-pastor.md").write_text(CLEAN_SEAT, encoding="utf-8")
    assert tally.main(["tally", str(folder), "brief"]) == 0


def test_a_part_told_too_long_fails_the_plan(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Plan-Check.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    for seat in SEATS:
        (folder / "seats" / f"plan-{seat}.md").write_text(CLEAN_SEAT.format(seat=seat), encoding="utf-8")
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 100 + "\n\nPart 2: Dusk\n\n" + "word " * 100, encoding="utf-8")
    assert tally.judge(folder, "plan")[0] == "PASS"
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 100 + "\n\nPart 2: Dusk\n\n" + "word " * 111, encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PLAN" and any("part 2 of the short telling has 111 words" in line for line in lines)


def test_a_plan_that_retells_its_rows_fails(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Plan-Check.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    for seat in SEATS:
        (folder / "seats" / f"plan-{seat}.md").write_text(CLEAN_SEAT.format(seat=seat), encoding="utf-8")
    (folder / "Short-Telling.txt").write_text("word " * 100, encoding="utf-8")
    (folder / "Plan.md").write_text("word " * 1200, encoding="utf-8")
    assert tally.judge(folder, "plan")[0] == "PASS"
    (folder / "Plan.md").write_text("word " * 1201, encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PLAN" and any("Plan.md has 1201 words" in line for line in lines)

