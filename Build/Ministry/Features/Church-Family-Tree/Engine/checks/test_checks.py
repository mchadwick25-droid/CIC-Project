import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

PLAIN = "The church met at dawn and sang a hymn in turns before the working day began for them. "
SEATS = ("scholar", "pastor", "teacher", "reassessing", "seeker", "skeptic")
CLEAN_SEAT = "seat: {seat}\nstory_or_list: story\nwhose: people\ntalks_down: no\nwitness: kept\nmatch: yes\n\n1. They met at dawn.\n"
CLEAN_EDIT = "structural: 0\nfindings: 0\nstops: 0\nbars:\n"
CLEAN_SOURCE = "sentences: 20\nnot_held: 0\nfindings: 0\nbars:\n\n| # | Sentence | Held |\n|---|---|---|\n| 1 | The church met | held |\n"


NO_CAME = "## Sources held\n\n| Id | Work | File |\n|---|---|---|\n\n## Rows\n\n| Row | Lines | Rendering | Place | Source id, file and lines |\n|---|---|---|---|---|\n"
CAME = "\n## What came of them\n\n| What | Witness | Rows |\n|---|---|---|\n| Their letters were read aloud | Eusebius, about 325 | R7 |\n"
RESEARCH = CAME + NO_CAME
PLAN = "**The weights**\n\n| Theme | Record | Brief |\n|---|---|---|\n| What came of them | - | 10% |\n\n## Part 1: Dawn\n\n**Rows:** R1, R7.\n\n## Part 2: Dusk\n\n**Rows:** R2.\n"
EVIDENCE = "| Part | Paragraph | Sentence | Sentence opens | Rows | File and lines |\n|---|---|---|---|---|---|\n| 1 | 1 | 1 | The church met at dawn | R1 | x 1-2 |\n"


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
    (folder / "Claims-Check.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    (folder / "Story-Edit.md").write_text(CLEAN_EDIT, encoding="utf-8")
    (folder / "Research.md").write_text(RESEARCH, encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE, encoding="utf-8")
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


def test_the_tells_of_bar_17_are_listed_and_never_fail():
    brief = load("check_brief")
    text = PLAIN * 5 + (
        "Ordinary believers appear mostly as people taught, nursed or martyred. "
        "So Polycarp was betrayed by his own household. "
        "They simply taught more fasting than marrying. "
        "Not every leader kept faith with this."
    )
    failures, _, looks = brief.check(text)
    assert not failures
    for label in ("pattern of three", "summing-up opener", "filler word", "short line with no one in it"):
        assert any(line.startswith(label) for line in looks), label


def test_a_list_the_source_sets_inside_a_quote_is_not_listed():
    brief = load("check_brief")
    _, _, looks = brief.check(PLAIN * 5 + 'The manual told them, "Bless, pray and fast for those who curse you."')
    assert not any(line.startswith("pattern of three") for line in looks)


def test_a_later_parts_opening_and_a_phrase_used_again_are_listed(tmp_path):
    brief = load("check_brief")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "a-church.part1.txt").write_text("In the cities of the second century, the church met at dawn. " + PLAIN * 5, encoding="utf-8")
    (folder / "a-church.part2.txt").write_text("Across the cities of the second century, they sang a hymn. " + PLAIN, encoding="utf-8")
    failed, lines = brief.run(folder)
    assert not failed
    assert any(line.startswith("look  part 2 opens") and "citie" in line for line in lines)
    assert any(line.startswith("look  part 2 closes") for line in lines)
    assert any("phrase used again in part 2 (the cities of the second century)" in line for line in lines)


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


PART_ONE = (
    "Eusebius, writing a century later, claims they met at dawn. Their opponents called them the pure. "
    "No one knows who led them first.\n\n"
    "Eusebius says they sang. Eusebius says they prayed. Eusebius says they fasted. Eusebius says they gave. "
    "The confessors, believers who had held firm in prison, came back. They held one rule: the fallen stayed outside. "
    "In his day they still met at Rome."
)
PART_TWO = "The confessors, those who had suffered for the faith, kept the feast. Eusebius says they kept it at dawn and at dusk."


def test_the_joining_moves_are_looks_and_never_fail(tmp_path):
    brief = load("check_brief")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "a-church.part1.txt").write_text(PART_ONE, encoding="utf-8")
    (folder / "a-church.part2.txt").write_text(PART_TWO, encoding="utf-8")
    failed, lines = brief.run(folder)
    assert not any(line.startswith("FAIL") and "Eusebius" in line for line in lines)
    looks = [line for line in lines if line.startswith("look  ")]
    assert any(line.startswith("look  part 1 opens: Eusebius") for line in looks)
    assert any(line.startswith("look  witnesses called opponents or outsiders in part 1: Their opponents") for line in looks)
    assert any(line.startswith("look  a witness tagged by time in part 1: Eusebius, writing") for line in looks)
    assert any(line.startswith('look  credit verb "claims" in part 1') for line in looks)
    assert any(line.startswith("look  a witness credited more than 5 times in the brief: Eusebius, 6 times") for line in looks)
    assert any(line.startswith("look  a paragraph that opens on a witness in part 1: paragraph 2") for line in looks)
    assert any(line.startswith('look  "still" near the end in part 1: In his day') for line in looks)
    assert any(line.startswith("look  a colon before the narrator's own words in part 1: They held one rule") for line in looks)
    assert any(line.startswith("look  a sentence that says what is missing in part 1: No one knows") for line in looks)
    assert any(line.startswith('look  "confessors" glossed in more than one place: part 1 (believers who') and "part 2 (those who" in line for line in looks)


def test_the_batch_sets_each_list_brief_beside_brief(tmp_path):
    batch = load("check_batch")
    one = [("part 1", PART_ONE), ("part 2", PART_TWO + " They met at dawn and at dusk in the hills.")]
    two = [("part 1", "At Caesarea the confessors, believers who had stood firm, met at dawn and at dusk in the hills.")]
    lines = batch.report({"one": one, "two": two}, centers={"one": "They kept the church pure.", "two": "They kept the books."})
    assert "part 2 of one opens: " + PART_TWO.split(". ")[0] + "." in lines
    assert "center of one: They kept the church pure." in lines and "center of two: They kept the books." in lines
    assert lines.index("center of one: They kept the church pure.") < lines.index("center of two: They kept the books.")
    assert any(line.startswith("a witness tagged by time in one, part 1: Eusebius") for line in lines)
    assert any(line.startswith('"confessors" glossed in more than one place:') and "one part 2" in line and "two part 1" in line for line in lines)
    assert 'repeat between parts of one: "they met at dawn" (part 1, part 2)' in lines
    assert any(line.startswith('repeat in two: "at dawn and at" (first in one)') for line in lines)


def test_a_clean_brief_passes_and_uses_one_round(tmp_path):
    tally, folder = brief_folder(tmp_path)
    assert tally.main(["tally", str(folder), "brief"]) == 0
    record = json.loads((folder / "Record.json").read_text())
    assert record["rounds"] == [{"stage": "brief", "result": "PASS"}] and record["parts"] == 1


def test_one_seat_that_only_partly_matches_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": CLEAN_SEAT.replace("match: yes", "match: partly")})
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_one_seat_that_hears_something_twice_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path, {"seeker": CLEAN_SEAT.replace("match: yes", "match: yes\nonce_in_order: no")})
    verdict = tally.judge(folder, "brief")
    assert verdict[0] == "MEND"


LIST_SEAT = CLEAN_SEAT.replace("story_or_list: story", "story_or_list: list")


def test_a_list_heard_by_one_seat_is_mended(tmp_path):
    tally, folder = brief_folder(tmp_path, {"seeker": LIST_SEAT})
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_list_heard_by_three_seats_guides_the_mend_and_never_stops_the_brief(tmp_path):
    """Mark, M41: a seat's answer is editorial; it guides the one mend."""
    tally, folder = brief_folder(tmp_path, {"seeker": LIST_SEAT, "pastor": LIST_SEAT, "skeptic": LIST_SEAT})
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and "guides the mend: seeker hears a list (bar 14)" in lines


ROW = "\n| Bar | Sentence | What you heard |\n|---|---|---|\n| 21 | He kept the Pascha. | No word on what it was. |\n"


def test_the_rows_a_seat_lists_do_not_block(tmp_path):
    seats = {seat: CLEAN_SEAT + ROW for seat in ("teacher", "seeker", "pastor", "scholar")}
    tally, folder = brief_folder(tmp_path, seats)
    assert tally.judge(folder, "brief")[0] == "PASS"


def test_three_seats_that_hear_the_writers_story_guide_the_mend(tmp_path):
    writers = CLEAN_SEAT.replace("whose: people", "whose: writers")
    tally, folder = brief_folder(tmp_path, {"teacher": writers, "seeker": writers})
    assert tally.judge(folder, "brief")[0] == "PASS"
    (folder / "seats" / "brief-pastor.md").write_text(writers.format(seat="pastor"), encoding="utf-8")
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and lines[0].startswith("guides the mend: bar 26 is heard by 3 seats")


def test_a_part_one_that_three_seats_hear_as_an_episode_guides_the_mend(tmp_path):
    episode = CLEAN_SEAT.replace("whose: people", "whose: people\npart_one: episode")
    tally, folder = brief_folder(tmp_path, {"teacher": episode, "seeker": episode, "pastor": episode})
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and lines[0].startswith("guides the mend: bar 11 is heard by 3 seats")


def test_the_lessons_list_holds_a_bar_line_cited_in_two_briefs(tmp_path, capsys):
    tally = load("tally")
    for slug in ("one", "one/people/two"):
        (tmp_path / slug).mkdir(parents=True)
        (tmp_path / slug / "Record.json").write_text("{}", encoding="utf-8")
        (tmp_path / slug / "Source-Check.md").write_text("sentences: 9\nnot_held: 1\nfindings: 2\nbars: 1, 25\n", encoding="utf-8")
    (tmp_path / "one" / "people" / "two" / "Source-Check.md").write_text("sentences: 9\nnot_held: 0\nfindings: 1\nbars: 25\n", encoding="utf-8")
    assert tally.main(["tally", "--lessons", str(tmp_path)]) == 0
    assert capsys.readouterr().out.splitlines()[2:] == ["| 25 | one, two | |"]


FOUND_SOURCE = CLEAN_SOURCE.replace("not_held: 0\nfindings: 0\nbars:", "not_held: 1\nfindings: 1\nbars: 1")


def test_a_source_finding_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_claims_finding_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Claims-Check.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.judge(folder, "brief")[0] == "MEND"


STOPPED_SOURCE = CLEAN_SOURCE.replace("findings: 0\nbars:", "findings: 0\nstops: 1\nbars:")


def test_a_check_that_would_restore_a_scene_the_plan_sent_to_the_card_stops_for_mark(tmp_path):
    tally, folder = brief_folder(tmp_path, source=STOPPED_SOURCE)
    word, lines = tally.judge(folder, "brief")
    assert word == "MARK" and lines[0] == "Source-Check.md: stops 1, for Mark"


def test_a_stop_at_the_recheck_goes_to_mark(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Recheck.md").write_text(STOPPED_SOURCE, encoding="utf-8")
    assert tally.judge(folder, "recheck")[0] == "MARK"


def test_a_brief_with_no_claims_check_is_not_counted(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Claims-Check.md").unlink()
    try:
        tally.judge(folder, "brief")
    except SystemExit as stop:
        assert "Claims-Check.md" in str(stop)
    else:
        raise AssertionError("a brief with one checker was counted")


def test_a_missing_seat_stops_the_count(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "seats" / "brief-skeptic.md").unlink()
    try:
        tally.judge(folder, "brief")
    except SystemExit as stop:
        assert "skeptic" in str(stop)
    else:
        raise AssertionError("a brief with five seats was counted")


TALKS_DOWN = CLEAN_SEAT.replace("talks_down: no", "talks_down: yes")


def test_a_brief_has_one_full_check(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": TALKS_DOWN})
    assert tally.main(["tally", str(folder), "brief"]) == 1
    assert tally.main(["tally", str(folder), "brief"]) == 1
    assert json.loads((folder / "Record.json").read_text())["rounds"] == [{"stage": "brief", "result": "MEND"}]


def test_the_recheck_runs_once_and_no_seat_hears_it_again(tmp_path):
    tally, folder = brief_folder(tmp_path, {"pastor": TALKS_DOWN})
    tally.main(["tally", str(folder), "brief"])
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck"]) == 0
    assert json.loads((folder / "Record.json").read_text())["rounds"][-1] == {"stage": "recheck", "result": "PASS"}
    assert tally.main(["tally", str(folder), "recheck"]) == 1
    assert tally.main(["tally", str(folder), "ruling", "recheck"]) == 0
    assert tally.main(["tally", str(folder), "recheck"]) == 0


GUIDE_SOURCE = CLEAN_SOURCE.replace("findings: 0\nbars:", "findings: 2\nbars: 17, 20")


def test_only_rigor_or_a_false_belief_stops_a_brief(tmp_path):
    """Mark, M41: rigor (1 to 9) and a false belief (22) stop a brief; every other finding guides the mend."""
    tally, folder = brief_folder(tmp_path, source=GUIDE_SOURCE)
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and lines[0] == "guides the mend: Source-Check.md: findings 2"
    (folder / "Recheck.md").write_text(GUIDE_SOURCE, encoding="utf-8")
    word, lines = tally.judge(folder, "recheck")
    assert word == "PASS" and lines[0] == "guides the mend: Recheck.md: findings 2"
    (folder / "Recheck.md").write_text(GUIDE_SOURCE.replace("bars: 17, 20", "bars: 17, 22"), encoding="utf-8")
    word, lines = tally.judge(folder, "recheck")
    assert word == "OPEN" and lines[0] == "Recheck.md: findings 2"
    (folder / "Recheck.md").write_text(GUIDE_SOURCE.replace("bars: 17, 20", "bars:"), encoding="utf-8")
    assert tally.judge(folder, "recheck")[0] == "OPEN"


OUTSIDE = "\n## The outside review\n\n| Point | Changed or disputed | Before | After | Rows |\n|---|---|---|---|---|\n| Half a century later (bar 20) | changed | Half a century later | By 250 | R1 |\n"


def test_a_finding_still_open_at_the_recheck_goes_to_the_outside_review(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    tally.main(["tally", str(folder), "brief"])
    (folder / "Recheck.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck"]) == 1
    assert json.loads((folder / "Record.json").read_text())["rounds"][-1] == {"stage": "recheck", "result": "OPEN"}
    try:
        tally.judge(folder, "outside")
    except SystemExit as stop:
        assert "Outside-Review.md" in str(stop)
    else:
        raise AssertionError("an outside review was counted with no review pasted")
    (folder / "Outside-Review.md").write_text("1. The second paragraph loses me.\n", encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE + OUTSIDE, encoding="utf-8")
    try:
        tally.judge(folder, "outside")
    except SystemExit as stop:
        assert "Outside-Check.md" in str(stop)
    else:
        raise AssertionError("an outside mend was counted with no check of it")
    (folder / "Outside-Check.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "outside"]) == 0
    assert tally.main(["tally", str(folder), "outside"]) == 1


def test_an_outside_review_with_nothing_to_mend_passes_with_no_check(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    tally.main(["tally", str(folder), "brief"])
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck"]) == 0
    (folder / "Outside-Review.md").write_text("Nothing would mislead a listener.\n", encoding="utf-8")
    assert tally.main(["tally", str(folder), "outside"]) == 0
    assert [r["stage"] for r in json.loads((folder / "Record.json").read_text())["rounds"]] == ["brief", "recheck", "outside"]


def test_a_finding_that_stands_after_the_outside_review_goes_to_mark_to_choose(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    tally.main(["tally", str(folder), "brief"])
    assert tally.main(["tally", str(folder), "settled"]) == 2
    (folder / "Recheck.md").write_text(FOUND_SOURCE, encoding="utf-8")
    tally.main(["tally", str(folder), "recheck"])
    (folder / "Outside-Review.md").write_text("1. The date is wrong.\n", encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE + OUTSIDE, encoding="utf-8")
    (folder / "Outside-Check.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "outside"]) == 1
    assert tally.main(["tally", str(folder), "settled"]) == 0
    record = json.loads((folder / "Record.json").read_text())
    assert record["rounds"][-1] == {"stage": "outside", "result": "MARK"} and record["settled"] == ["outside"]


def test_an_editorial_point_that_stands_after_the_outside_review_does_not_stop_the_brief(tmp_path):
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    tally.main(["tally", str(folder), "brief"])
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    tally.main(["tally", str(folder), "recheck"])
    (folder / "Outside-Review.md").write_text("1. The middle drags.\n", encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE + OUTSIDE, encoding="utf-8")
    (folder / "Outside-Check.md").write_text(GUIDE_SOURCE.replace("sentences: 20", "sentences: 20\nstructural: 1"), encoding="utf-8")
    word, lines = tally.judge(folder, "outside")
    assert word == "PASS" and lines[0].startswith("guides the mend: Outside-Check.md: structural 1")
    assert tally.main(["tally", str(folder), "outside"]) == 0


def test_a_row_the_mend_takes_out_is_weighed_at_the_recheck(tmp_path):
    record = load("check_record")
    tally, folder = brief_folder(tmp_path, source=FOUND_SOURCE)
    (folder / "a-church.brief.txt").write_text(PLAIN * 20 + "They fasted on Fridays.", encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE + "| 1 | 1 | 2 | They fasted on Fridays | R2 | x 3-4 |\n", encoding="utf-8")
    tally.main(["tally", str(folder), "brief"])
    assert (folder / "checked" / "a-church.brief.txt").read_text().endswith("They fasted on Fridays.")
    (folder / "a-church.brief.txt").write_text(PLAIN * 20, encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE, encoding="utf-8")
    lines = record.run(folder)
    assert any(line.startswith("look  row R2 was told in the checked brief") for line in lines)
    assert not any("row R1" in line for line in lines)
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_spend_is_counted_and_never_stops_the_run(tmp_path, capsys):
    tally, folder = brief_folder(tmp_path)
    assert tally.main(["tally", str(folder), "usage", "research", "9000000"]) == 0
    assert "spent 9,000,000 tokens" in capsys.readouterr().out
    tally.main(["tally", str(folder), "brief"])
    assert "spent 9,000,000 tokens" in capsys.readouterr().out
    assert len(json.loads((folder / "Record.json").read_text())["rounds"]) == 1


def test_the_judged_set_counts_the_verdicts_each_sitting_reaches(tmp_path, capsys):
    tally = load("tally")
    for slug, verdict, talks_down in (("good-one", "good", "no"), ("failed-one", "failed", "yes")):
        folder = tmp_path / slug
        (folder / "seats-sonnet").mkdir(parents=True)
        (folder / f"{slug}.brief.txt").write_text(PLAIN * 20, encoding="utf-8")
        (folder / "Verdict.md").write_text(f"verdict: {verdict}\ntalks_down: {talks_down}\n\nMark: words.\n", encoding="utf-8")
        source = CLEAN_SOURCE.replace("findings: 0\nbars:", "findings: 1\nbars: 15") if verdict == "failed" else CLEAN_SOURCE
        (folder / "Source-Check.md").write_text(source, encoding="utf-8")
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
    for slug, parts in (("one", 1), ("two", 2), ("two/stories/three", 2)):
        (tmp_path / slug).mkdir(parents=True)
        record = {"kind": "tradition", "parts": parts, "rounds": [{"stage": "brief", "result": "PASS"}], "outcome": "released", "usage": {"author": 10}}
        (tmp_path / slug / "Record.json").write_text(json.dumps(record), encoding="utf-8")
    assert "<td>tradition</td><td>3</td><td>1</td><td>2</td><td>0</td><td>3</td><td>3</td><td>0</td><td>0</td><td>30</td>" in page.trend(tmp_path)


def plan_folder(tmp_path):
    tally, folder = brief_folder(tmp_path)
    for seat in ("seeker", "skeptic"):
        (folder / "seats" / f"plan-{seat}.md").write_text(CLEAN_SEAT.format(seat=seat), encoding="utf-8")
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 100 + "\n\nPart 2: Dusk\n\n" + "word " * 100, encoding="utf-8")
    (folder / "Plan.md").write_text(PLAN, encoding="utf-8")
    (folder / "Discovery.md").write_text("1. The church at dawn (R1).\n", encoding="utf-8")
    return tally, folder


def test_a_plan_is_heard_by_two_seats_and_a_third_test_is_one_of_the_three_rounds(tmp_path):
    tally, folder = plan_folder(tmp_path)
    assert tally.judge(folder, "plan")[0] == "PASS"
    for seat in ("seeker", "skeptic"):
        (folder / "seats" / f"plan-{seat}.md").write_text(LIST_SEAT.format(seat=seat), encoding="utf-8")
    assert tally.main(["tally", str(folder), "plan"]) == 1
    assert tally.main(["tally", str(folder), "plan"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert [r["result"] for r in record["rounds"]] == ["PLAN", "PLAN"] and tally.rounds_left(record) == 3
    assert tally.main(["tally", str(folder), "plan"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert [r["result"] for r in record["rounds"]] == ["PLAN", "PLAN", "MARK"] and tally.rounds_left(record) == 2
    assert tally.main(["tally", str(folder), "plan"]) == 1


def test_a_third_plan_that_passes_leaves_two_rounds(tmp_path):
    tally, folder = plan_folder(tmp_path)
    for seat in ("seeker", "skeptic"):
        (folder / "seats" / f"plan-{seat}.md").write_text(LIST_SEAT.format(seat=seat), encoding="utf-8")
    tally.main(["tally", str(folder), "plan"])
    tally.main(["tally", str(folder), "plan"])
    (folder / "seats" / "plan-skeptic.md").write_text(CLEAN_SEAT.format(seat="skeptic"), encoding="utf-8")
    assert tally.main(["tally", str(folder), "plan"]) == 0
    assert tally.rounds_left(json.loads((folder / "Record.json").read_text())) == 2


def test_a_replan_gets_a_whole_planning_and_its_third_test_is_one_of_the_three_rounds(tmp_path):
    """Mark's ordered re-plan adds three rounds; the re-plan's third plan test spends one of them."""
    tally, folder = plan_folder(tmp_path)
    assert tally.main(["tally", str(folder), "plan"]) == 0
    assert tally.main(["tally", str(folder), "ruling", "replan"]) == 0
    for seat in ("seeker", "skeptic"):
        (folder / "seats" / f"plan-{seat}.md").write_text(LIST_SEAT.format(seat=seat), encoding="utf-8")
    assert tally.main(["tally", str(folder), "plan"]) == 1
    assert tally.main(["tally", str(folder), "plan"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert [r["result"] for r in record["rounds"]] == ["PASS", "PLAN", "PLAN"] and tally.rounds_left(record) == 6
    assert tally.main(["tally", str(folder), "plan"]) == 1
    record = json.loads((folder / "Record.json").read_text())
    assert [r["result"] for r in record["rounds"]] == ["PASS", "PLAN", "PLAN", "MARK"] and tally.rounds_left(record) == 5


def test_a_tradition_part_told_past_its_flag_passes_with_a_note(tmp_path):
    tally, folder = plan_folder(tmp_path)
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 100 + "\n\nPart 2: Dusk\n\n" + "word " * 111, encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PASS" and any(line.startswith("note: part 2 of the short telling has 111 words") for line in lines)


def test_a_story_tells_longer_in_one_part_and_past_its_flag_is_a_note(tmp_path):
    tally, folder = plan_folder(tmp_path)
    record = json.loads((folder / "Record.json").read_text())
    (folder / "Record.json").write_text(json.dumps({**record, "kind": "story"}), encoding="utf-8")
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 145, encoding="utf-8")
    assert not tally.telling_notes(folder)
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 146, encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PASS" and any(line.startswith("note: part 1 of the short telling has 146 words, past the flag of about 145") for line in lines)


def test_a_person_council_era_or_river_told_past_its_flag_passes_with_a_note(tmp_path):
    tally, folder = plan_folder(tmp_path)
    record = json.loads((folder / "Record.json").read_text())
    (folder / "Short-Telling.txt").write_text("Part 1: Dawn\n\n" + "word " * 100 + "\n\nPart 2: Dusk\n\n" + "word " * 160, encoding="utf-8")
    for kind in ("person", "council", "era", "river"):
        (folder / "Record.json").write_text(json.dumps({**record, "kind": kind}), encoding="utf-8")
        word, lines = tally.judge(folder, "plan")
        assert word == "PASS" and lines == [line for line in lines if line.startswith("note: ")]
        assert any("part 2 of the short telling has 160 words, past the flag of about 110" in line for line in lines)
    (folder / "Plan.md").write_text(PLAN + "word " * 1200, encoding="utf-8")
    assert tally.judge(folder, "plan")[0] == "PASS"


def test_a_long_part_is_a_flag_for_a_person_and_a_tradition_is_told_whole(tmp_path):
    check = load("check_brief")
    folder = tmp_path / "a-life"
    folder.mkdir()
    (folder / "a-life.part1.txt").write_text(PLAIN * 60, encoding="utf-8")
    (folder / "Record.json").write_text(json.dumps({"kind": "person"}), encoding="utf-8")
    failed, lines = check.run(folder)
    assert not failed and any("past the flag of about 525: each part shows it earns its place, and nothing is cut to fit" in line for line in lines)
    (folder / "Record.json").write_text(json.dumps({"kind": "tradition"}), encoding="utf-8")
    lines = check.run(folder)[1]
    assert any("a tradition told whole, its length a flag that follows the record" in line for line in lines)
    assert not any("525" in line for line in lines)
    (folder / "a-life.part2.txt").write_text(PLAIN * 60, encoding="utf-8")
    assert any("(a part runs up to about 525)" in line for line in check.run(folder)[1])


def test_a_plan_past_its_flag_passes_with_a_note(tmp_path):
    tally, folder = plan_folder(tmp_path)
    padding = 1200 - tally.words_in(PLAN)
    (folder / "Plan.md").write_text(PLAN + "word " * padding, encoding="utf-8")
    assert tally.judge(folder, "plan") == ("PASS", [])
    (folder / "Plan.md").write_text(PLAN + "word " * (padding + 1), encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PASS" and any(line.startswith("note: Plan.md has 1201 words, past the flag of about 1,200") for line in lines)


def test_a_tradition_told_whole_flags_its_short_telling_by_its_length(tmp_path):
    tally, folder = plan_folder(tmp_path)
    (folder / "Plan.md").write_text("Kind: tradition · Parts: 1 of a top of 1 · Length: about 2,100 words\n\n" + PLAN, encoding="utf-8")
    (folder / "Short-Telling.txt").write_text("Part 1: The whole\n\n" + "word " * 440, encoding="utf-8")
    assert tally.judge(folder, "plan") == ("PASS", [])
    (folder / "Short-Telling.txt").write_text("Part 1: The whole\n\n" + "word " * 441, encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PASS" and any(line.startswith("note: part 1 of the short telling has 441 words, past the flag of about 440") for line in lines)


def test_what_came_of_them_is_gathered_weighed_and_told_in_part_one(tmp_path):
    tally, folder = plan_folder(tmp_path)
    assert tally.judge(folder, "plan")[0] == "PASS"
    (folder / "Plan.md").write_text(PLAN.replace("R1, R7", "R1").replace("R2.", "R2, R7."), encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PLAN" and any("part one tells none of the heaviest thing that came of them (R7)" in line for line in lines)
    (folder / "Plan.md").write_text(PLAN.replace("| What came of them | - | 10% |\n", ""), encoding="utf-8")
    assert any("give What came of them no row" in line for line in tally.judge(folder, "plan")[1])
    (folder / "Research.md").write_text(NO_CAME, encoding="utf-8")
    assert any("lists nothing under What came of them" in line for line in tally.judge(folder, "plan")[1])


def test_a_sentence_with_no_evidence_row_sends_the_brief_to_a_mend(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "a-church.brief.txt").write_text(PLAIN * 20 + "They kept a second feast in spring.", encoding="utf-8")
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and any("no row for the sentence: They kept a second feast" in line for line in lines)


def test_a_stale_evidence_row_is_found(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Evidence.md").write_text(EVIDENCE + "| 1 | 1 | 2 | They fasted on Fridays | R2 | x 3-4 |\n", encoding="utf-8")
    assert any("a row with no sentence: They fasted on Fridays" in line for line in load("check_record").run(folder))


def test_talk_of_the_site_is_found(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "a-church.brief.txt").write_text(PLAIN * 20 + "The church met at dawn with Tertullian, who has his own page.", encoding="utf-8")
    assert any(line.startswith("site") and "his own page" in line for line in load("check_record").run(folder))


def test_a_rows_words_are_set_beside_its_source_lines(tmp_path, monkeypatch):
    record = load("check_record")
    monkeypatch.setattr(record, "TEXTS", tmp_path)
    (tmp_path / "old-book.txt").write_text("filler\n" * 10 + "first line\nStand firm, as does an <i>anvil</i> which is\nbeaten.\nlast line\n", encoding="utf-8")
    tally, folder = brief_folder(tmp_path)
    rows = '| R1 | "Stand firm, as does an anvil which is beaten." | | | S1, `old-book.txt` 12-13 |\n| R2 | "Stand loose and do not hold." | | | S1, `old-book.txt` 12-13 |\n'
    (folder / "Research.md").write_text(RESEARCH + rows, encoding="utf-8")
    lines = record.run(folder)
    assert not any("R1" in line for line in lines) and any(line.startswith("look  R2") for line in lines)


def test_the_notes_page_copies_the_record_and_leaves_off_the_engines_columns(tmp_path, monkeypatch):
    tally, folder = brief_folder(tmp_path)
    notes = load("build_notes")
    census = tmp_path / "census.json"
    census.write_text(json.dumps({"movements": [{"id": "ephrem-the-syrian", "name": "Ephrem the Syrian"}]}), encoding="utf-8")
    monkeypatch.setattr(notes, "CENSUS", census)
    (folder / "Card-Handover.md").write_text(
        "# Card handover: A church\n\n## Told elsewhere\n\n| A piece of the record | Rows | Its one home | Home exists? |\n|---|---|---|---|\n"
        "| The feast | R9 | A story | no |\n| The hymns | R10 | ephrem-the-syrian | yes |\n| The fast | R11 | card | yes |\n\n"
        "## Sources this brief stands on\n\n| Work and author, with its source id | Whose voice | File and lines |\n|---|---|---|\n| A letter (S1) | Their own | x 1-2 |\n\n"
        "## Qualifications and disputes the brief left out\n\n- No year is given.\n",
        encoding="utf-8",
    )
    built = notes.build(folder, "a-church")
    assert "A church: sources and notes" in built and "<td>Their own</td>" in built and "No year is given." in built
    assert "x 1-2" not in built and "R9" not in built and built.index("The old sources") < built.index("Told elsewhere")
    assert '<a href="../ephrem-the-syrian.html">Ephrem the Syrian</a>' in built and "ephrem-the-syrian</td>" not in built
    assert "The feast" not in built and "The fast" not in built and "| The hymns | Ephrem the Syrian |" in notes.paste(folder)
    assert "<th>Where it is told</th>" in built and "Its one home" not in built


def test_the_notes_page_wears_the_trees_look_with_a_way_back(tmp_path):
    tally, folder = brief_folder(tmp_path)
    notes = load("build_notes")
    (folder / "Card-Handover.md").write_text("# Card handover: A church\n\n## Qualifications and disputes the brief left out\n\n- No year is given.\n", encoding="utf-8")
    built = notes.build(folder, "a-church")
    chrome = notes.CHROME
    assert (chrome / "page.css").read_text(encoding="utf-8").strip() in built
    assert '<nav class="top-links" aria-label="Site">' in built and 'href="../../support.html"' in built
    assert '<footer class="site-footer">' in built and 'href="../../assets/feedback.css"' in built
    assert '<p class="notes-back"><a href="../a-church.html">\u2190 A church</a></p>' in built
    assert '<p class="ident">Sources and notes</p>\n<h1>A church</h1>' in built and "{up}" not in built


def test_a_hand_that_runs_on_is_counted_by_its_rise(tmp_path):
    tally, folder = brief_folder(tmp_path)
    assert tally.main(["tally", str(folder), "usage", "author", "292241"]) == 0
    assert tally.main(["tally", str(folder), "usage", "author", "294865", "--continued"]) == 0
    assert tally.main(["tally", str(folder), "usage", "author", "290000", "--continued"]) == 0
    assert json.loads((folder / "Record.json").read_text())["usage"]["author"] == 294865


def test_two_fresh_hands_of_one_name_are_both_counted(tmp_path):
    tally, folder = brief_folder(tmp_path)
    tally.main(["tally", str(folder), "usage", "seat", "20000"])
    tally.main(["tally", str(folder), "usage", "seat", "20000"])
    assert json.loads((folder / "Record.json").read_text())["usage"]["seat"] == 40000
    assert tally.main(["tally", str(folder), "usage", "seat", "1", "--later"]) == 2


def test_a_reading_grade_alarm_is_shown_beside_the_seats(tmp_path):
    tally, folder = brief_folder(tmp_path, seats={"pastor": CLEAN_SEAT.replace("talks_down: no", "talks_down: yes")})
    word, lines = tally.judge(folder, "brief")
    alarm = [line for line in lines if line.startswith("ALARM reading grade")]
    assert word == "MEND" and alarm and alarm[0].endswith("(talks down: 1 of 6 seats)")
    tally, folder = brief_folder(tmp_path / "clean")
    assert tally.judge(folder, "brief")[1][0].endswith("(talks down: 0 of 6 seats)")


def test_the_waiting_list_gathers_each_piece_with_no_home(tmp_path, capsys):
    tally = load("tally")
    told = "## Told elsewhere\n\n| A piece of the record | Rows | Its one home | Home exists? |\n|---|---|---|---|\n"
    for slug, rows in (("one", "| The feast | R2 | A story on the Feast | no |\n| The bishop | R1 | Ignatius | yes |\n"), ("two", "| The feast day | R1, R3 | A story on the feast | no |\n")):
        folder = tmp_path / slug
        folder.mkdir()
        (folder / "Card-Handover.md").write_text(told + rows + "\n## Sources this brief stands on\n", encoding="utf-8")
        research = RESEARCH + "| R1 | a | | | S1, `a.txt` 1-2 |\n| R2 | b | | | S2, `b.txt` 5-6 |\n"
        (folder / "Research.md").write_text(research, encoding="utf-8")
    assert tally.main(["tally", "--waiting", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    rows = [line for line in out.splitlines() if line.startswith("| A story")]
    assert len(rows) == 1 and "Ignatius" not in out
    assert "R2 S2, `b.txt` 5-6" in rows[0] and "R3 not in Research.md" in rows[0] and rows[0].endswith("| one, two |")


CORE = "\n## Core of their own sources\n\n| Source id | Chiefly about | Parts | Core rows |\n|---|---|---|---|\n| S1 | How to live | 1-40: the two ways, R1, R2; 41-60: the meal, R3 | R1, R2, R3 |\n"
HANDOVER = "## Told elsewhere\n\n| A piece of the record | Rows | Its one home | Home exists? |\n|---|---|---|---|\n| The meal | R3 | A story on the meal | no |\n\n## Sources this brief stands on\n"


def test_a_core_row_left_out_is_weighed_or_blocks(tmp_path):
    record = load("check_record")
    tally, folder = brief_folder(tmp_path)
    (folder / "Research.md").write_text(RESEARCH + CORE, encoding="utf-8")
    (folder / "Card-Handover.md").write_text(HANDOVER, encoding="utf-8")
    lines = record.run(folder)
    assert not any("core row R1" in line for line in lines)
    assert any(line.startswith("look  core row R3") for line in lines)
    assert any(line.startswith("core  core row R2") and "bar 29" in line for line in lines)
    assert tally.judge(folder, "brief")[0] == "MEND"


OWN_RESEARCH = (
    "## Sources held\n\n| Id | Work | Whose: own, friend, outsider | File |\n|---|---|---|---|\n"
    "| S1 | On First Principles | own | x |\n| S2 | A letter | own | x |\n| S3 | Against him | opponent | x |\n\n"
    "## Rows\n\n| Row | Lines | Rendering | Place | Source id, file and lines |\n|---|---|---|---|---|\n"
    "\n## Core of their own sources\n\n| Source id | Chiefly about | Parts | Core rows |\n|---|---|---|---|\n"
    "| S1 | God and the soul | 1-40: R1 | R1 |\n| S2 | A visit | open | open |\n"
) + CAME


def test_the_research_is_checked_before_any_brief_and_each_own_source_has_core_rows(tmp_path):
    record = load("check_record")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "Research.md").write_text(OWN_RESEARCH, encoding="utf-8")
    lines = record.run(folder, research_only=True)
    assert lines == ["core  source S2 is their own and has no core rows (Focus.md, Their own weight)"]
    (folder / "Research.md").write_text(OWN_RESEARCH.replace(CAME, ""), encoding="utf-8")
    assert record.run(folder, research_only=True)[-1].startswith("came  Research.md lists nothing under What came of them")
    (folder / "Research.md").write_text(OWN_RESEARCH, encoding="utf-8")
    assert record.main(["check_record", "--research", str(folder)]) == 1
    assert any("Evidence.md is not written" in line for line in record.run(folder))


QUOTES = "\n## Quotes\n\n| Quote | Whose words | Rendered from | Rows | File and lines of the printed wording | The original, with its file and lines, or \"not held\" |\n|---|---|---|---|---|---|\n"


def test_a_quote_is_rendered_from_its_original_where_one_is_given(tmp_path):
    record = load("check_record")
    tally, folder = brief_folder(tmp_path)
    rows = (
        '| "Hold fast" | Ignatius, To Polycarp | the printed English | R1 | x 1-2 | "στῆθι ἑδραῖος" `y.xml` 4 |\n'
        '| "Stand firm" | Ignatius, To Polycarp | Greek | R1 | x 1-2 | "στῆθι ἑδραῖος" `y.xml` 4 |\n'
        '| "Be sober" | A letter | Latin | R1 | x 3 | not held |\n'
        '| "Pray" | A letter | the printed English | R1 | x 5 | not held |\n'
    )
    (folder / "Evidence.md").write_text(EVIDENCE + QUOTES + rows, encoding="utf-8")
    quotes = [line for line in record.run(folder) if line.startswith("quote")]
    assert len(quotes) == 2 and "Hold fast" in quotes[0] and "Be sober" in quotes[1]
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_quotes_original_is_set_beside_the_library(tmp_path, monkeypatch):
    record = load("check_record")
    monkeypatch.setattr(record, "TEXTS", tmp_path)
    (tmp_path / "greek.txt").write_text("filler\n" * 105 + "sta hedraios hos akmon typtomenos\n", encoding="utf-8")
    folder = tmp_path / "a-church"
    folder.mkdir()
    offered = (
        "\n## Quotes offered\n\n| Quote, as printed | File and lines | The original, with its file and lines, or \"not held\" | Rendering | Home |\n|---|---|---|---|---|\n"
        '| "Stand firm" | x 1 | "sta hedraios hos akmon typtomenos" `greek.txt` 106 | Stand firm | here |\n'
        '| "Be sober" | x 2 | "nephe hos theou athletes" `greek.txt` 106 | Be sober | here |\n'
        "| \"Pray\" | x 3 | not held | Pray | here |\n"
    )
    (folder / "Research.md").write_text(RESEARCH + offered, encoding="utf-8")
    lines = record.run(folder, research_only=True)
    assert lines and all(line.startswith("look  quote 2's original") for line in lines)


DATES = "\n## Dates, worded for the brief\n\n| Event | Wording the brief may use | Fixed, worked out, or rough | Their own reckoning, for the notes page | Rows |\n|---|---|---|---|---|\n| The edict | about 202 | worked out | the tenth year of Severus | R1 |\n| The council | 325 | fixed | | R2 |\n"


def test_a_worked_out_year_keeps_its_about(tmp_path):
    record = load("check_record")
    tally, folder = brief_folder(tmp_path)
    (folder / "Research.md").write_text(RESEARCH + DATES, encoding="utf-8")
    (folder / "a-church.brief.txt").write_text(PLAIN * 20 + "The edict came about 202. The council met in 325.", encoding="utf-8")
    assert not any(line.startswith("date") for line in record.run(folder))
    (folder / "a-church.brief.txt").write_text(PLAIN * 20 + "The edict came in 202. The council met in 325.", encoding="utf-8")
    assert [line for line in record.run(folder) if line.startswith("date")] == [
        'date  202 is told without "about": the old sources only let it be worked out (standard/rigor.md, Dates)'
    ]


def test_the_outside_review_gets_one_file_with_the_brief_as_heard_and_its_notes(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "a-church.brief.txt").unlink()
    (folder / "a-church.part1.txt").write_text("They met at dawn.", encoding="utf-8")
    (folder / "a-church.part2.txt").write_text("They sang in turns.", encoding="utf-8")
    (folder / "a-church.titles.txt").write_text("The meeting\nThe hymn\n", encoding="utf-8")
    (folder / "Card-Handover.md").write_text(
        "# Card handover: A church\n\n## Sources this brief stands on\n\n| Work and author, with its source id | Whose voice | File and lines |\n|---|---|---|\n| A letter (S1) | Their own | x 1-2 |\n\n"
        "## Dates the brief told roughly, with how each is reached\n\n| The brief says | Their own reckoning | How it is reached | Rows |\n|---|---|---|---|\n| about 202 | the tenth year of Severus | Severus reigned from 193 | R1 |\n",
        encoding="utf-8",
    )
    (folder / "Evidence.md").write_text(EVIDENCE + QUOTES + '| "Stand firm" | Ignatius | Greek | R1 | x 1-2 | "sta" `y.xml` 4 |\n', encoding="utf-8")
    notes = load("build_notes")
    text = notes.paste(folder)
    assert text.startswith(notes.REQUEST) and "## Part 2: The hymn\n\nThey sang in turns." in text
    assert "| about 202 | the tenth year of Severus | Severus reigned from 193 |" in text and "| \"Stand firm\" | Ignatius | Greek |" in text
    assert "R1" not in text and "x 1-2" not in text and "y.xml" not in text
    built = notes.build(folder, "a-church")
    assert "<th>Rendered from</th>" in built and "y.xml" not in built


def test_every_ruling_holds_its_line():
    assert load("check_rulings").main() == 0


def test_a_ruling_whose_line_is_gone_fails(tmp_path, capsys):
    rulings = load("check_rulings")
    for _, home, _ in rulings.rows(rulings.ROOT / "Rulings.md"):
        (tmp_path / home).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / home).write_text((rulings.ROOT / home).read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "Rulings.md").write_text((rulings.ROOT / "Rulings.md").read_text(encoding="utf-8"), encoding="utf-8")
    assert rulings.main(tmp_path) == 0
    bar = tmp_path / "Bar.md"
    bar.write_text(bar.read_text(encoding="utf-8").replace("A why the old sources never give is not a finding.", ""), encoding="utf-8")
    assert rulings.main(tmp_path) == 1
    assert "MISSING N13 Bar.md" in capsys.readouterr().out


def test_a_word_to_explain_is_listed_where_a_part_uses_it_with_no_plain_word(tmp_path):
    brief = load("check_brief")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "Research.md").write_text(
        "## Words to explain\n\n| Word | The plain word to say first |\n|---|---|\n"
        "| presbyter (presbuteros) | elder |\n| bishop | overseer |\n\n## Do not say\n", encoding="utf-8")
    (folder / "a-church.part1.txt").write_text(PLAIN + "Each presbyter, an elder of the church, kept the money. " + PLAIN, encoding="utf-8")
    (folder / "a-church.part2.txt").write_text(PLAIN + "The presbyters kept the money. " + PLAIN + "The bishop came.", encoding="utf-8")
    looks = [line for line in brief.run(folder)[1] if "gloss" in line]
    assert len(looks) == 1 and "gloss part 2: \"presbyter\"" in looks[0]


def test_the_lock_names_what_a_tradition_run_uses():
    lock = load("check_lock")
    assert lock.locked("Bar.md") and lock.locked("steps/plan.md") and lock.locked("checks/replay/syriac-edessa-nisibis.txt")
    assert lock.locked("kinds/tradition.md")
    assert not lock.locked("Lock.md") and not lock.locked("work/x/Plan.md") and not lock.locked("kinds/story.md")
    assert not lock.locked("checks/__pycache__/tally.cpython-311.pyc")


def test_a_locked_file_changes_only_under_a_change_order(tmp_path, monkeypatch):
    lock = load("check_lock")
    (tmp_path / "steps").mkdir()
    (tmp_path / "steps" / "plan.md").write_text("plan\n", encoding="utf-8")
    (tmp_path / "Rulings.md").write_text("| M1 | x |\n", encoding="utf-8")
    monkeypatch.setattr(lock, "ENGINE", tmp_path)
    monkeypatch.setattr(lock, "LOCK", tmp_path / "Lock.md")
    monkeypatch.setattr(lock, "RULINGS", tmp_path / "Rulings.md")
    lock.write("V1")
    assert lock.check(None) == []
    (tmp_path / "steps" / "plan.md").write_text("plan, changed\n", encoding="utf-8")
    assert lock.check(None) == ["steps/plan.md: changed without a change order (Lock.md)"]
    (tmp_path / "Rulings.md").write_text("| M1 | x |\n| M2 | y |\n", encoding="utf-8")
    lock.write("M2")
    assert lock.check(None) == []
    rows = lock.read_lock((tmp_path / "Lock.md").read_text(encoding="utf-8"))
    assert rows["steps/plan.md"][1] == "M2" and rows["Rulings.md"][1] == "M2"
    (tmp_path / "steps" / "new.md").write_text("new\n", encoding="utf-8")
    assert lock.check(None) == ["steps/new.md: not in Lock.md"]


def test_brief_folders_are_found_in_each_library_and_nowhere_else(tmp_path):
    brief = load("check_brief")
    for rel in ("Tradition-Briefs/syriac", "Tradition-Briefs/syriac/stories/flood", "Council-Briefs/rome-251", "Gap-Stories/abercius", "Engine/checks/replay/standards/syriac"):
        (tmp_path / rel).mkdir(parents=True)
        (tmp_path / rel / "Record.json").write_text("{}", encoding="utf-8")
    found = [p.relative_to(tmp_path).as_posix() for p in brief.briefs_under(tmp_path, "Record.json")]
    assert found == ["Council-Briefs/rome-251", "Gap-Stories/abercius", "Tradition-Briefs/syriac", "Tradition-Briefs/syriac/stories/flood"]


STRUCTURAL = CLEAN_EDIT.replace("structural: 0", "structural: 1")


def rounds(folder):
    return [(r["stage"], r["result"]) for r in json.loads((folder / "Record.json").read_text())["rounds"]]


def test_the_plan_and_the_full_check_wait_for_discovery_and_the_story_editor(tmp_path, capsys):
    tally, folder = plan_folder(tmp_path)
    (folder / "Discovery.md").unlink()
    (folder / "Story-Edit.md").unlink()
    assert tally.main(["tally", str(folder), "plan"]) == 1
    assert tally.main(["tally", str(folder), "brief"]) == 1
    assert "Discovery.md is not written" in capsys.readouterr().out
    assert rounds(folder) == []


def test_plan_seats_that_disagree_send_the_plan_to_a_draft_with_the_objection_kept(tmp_path):
    """Mark, M40: where the two seats disagree, the plan goes on to a draft; where both fault it, it is written again."""
    tally, folder = plan_folder(tmp_path)
    away = CLEAN_SEAT.replace("match: yes", "stay: no\nmatch: yes")
    (folder / "seats" / "plan-seeker.md").write_text(away.format(seat="seeker"), encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PASS" and "kept for the writer: seeker would not stay (bar 20)" in lines
    (folder / "seats" / "plan-skeptic.md").write_text(LIST_SEAT.format(seat="skeptic"), encoding="utf-8")
    word, lines = tally.judge(folder, "plan")
    assert word == "PLAN" and "seeker would not stay (bar 20)" in lines and "skeptic hears a list (bar 14)" in lines


def test_the_story_editors_own_sentence_finding_is_mended(tmp_path):
    tally, folder = brief_folder(tmp_path)
    (folder / "Story-Edit.md").write_text(CLEAN_EDIT.replace("findings: 0\nstops: 0\nbars:", "findings: 1\nstops: 0\nbars: 20"), encoding="utf-8")
    assert tally.judge(folder, "brief")[0] == "MEND"


def test_a_structural_finding_guides_the_one_mend(tmp_path):
    """Mark, M41: a structural finding guides the mend, the plan changed first where it touches; Mark may still order a re-plan."""
    tally, folder = plan_folder(tmp_path)
    assert tally.main(["tally", str(folder), "plan"]) == 0
    (folder / "Story-Edit.md").write_text(STRUCTURAL, encoding="utf-8")
    word, lines = tally.judge(folder, "brief")
    assert word == "MEND" and lines[0].startswith("guides the mend: Story-Edit.md: structural 1: the plan is changed where it touches")
    assert tally.main(["tally", str(folder), "brief"]) == 1
    assert rounds(folder)[-1] == ("brief", "MEND")


def test_a_replan_mark_orders_is_beyond_the_three_rounds(tmp_path, capsys):
    tally, folder = plan_folder(tmp_path)
    tally.main(["tally", str(folder), "plan"])
    (folder / "Source-Check.md").write_text(FOUND_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "brief"]) == 1
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "recheck"]) == 0
    assert tally.main(["tally", str(folder), "ruling", "replan"]) == 0
    (folder / "Source-Check.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    assert tally.main(["tally", str(folder), "plan"]) == 0
    assert tally.main(["tally", str(folder), "brief"]) == 0
    assert rounds(folder) == [("plan", "PASS"), ("brief", "MEND"), ("recheck", "PASS"), ("plan", "PASS"), ("brief", "PASS")]


def test_a_rigor_point_that_stands_after_the_outside_review_goes_to_mark(tmp_path):
    tally, folder = plan_folder(tmp_path)
    tally.main(["tally", str(folder), "plan"])
    (folder / "Source-Check.md").write_text(FOUND_SOURCE, encoding="utf-8")
    tally.main(["tally", str(folder), "brief"])
    (folder / "Recheck.md").write_text(CLEAN_SOURCE, encoding="utf-8")
    tally.main(["tally", str(folder), "recheck"])
    (folder / "Outside-Review.md").write_text("1. The date is not in the source.\n", encoding="utf-8")
    (folder / "Evidence.md").write_text(EVIDENCE + OUTSIDE, encoding="utf-8")
    (folder / "Outside-Check.md").write_text(FOUND_SOURCE.replace("sentences: 20", "sentences: 20\nstructural: 1"), encoding="utf-8")
    word, lines = tally.judge(folder, "outside")
    assert word == "MARK" and lines[0] == "Outside-Check.md: not_held 1"
    assert tally.main(["tally", str(folder), "outside"]) == 1
    assert rounds(folder)[-1] == ("outside", "MARK")