import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

PLAIN = "The church met at dawn and sang a hymn in turns before the working day began for them. "


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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


def test_names_are_left_out_of_the_reading_level():
    brief = load("check_brief")
    assert "Nisibis" not in brief.names_out("He came from Nisibis in the east.")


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


def test_a_phrase_shared_across_briefs_is_listed():
    batch = load("check_batch")
    shared = "They gave what they had to the poor. "
    lines = batch.report({"one": shared + PLAIN, "two": PLAIN + shared, "three": PLAIN})
    assert any('"they gave what they"' in line for line in lines)


def test_the_page_copies_the_files_and_escapes_them(tmp_path):
    page = load("build_page")
    folder = tmp_path / "a-church"
    folder.mkdir()
    (folder / "a-church.brief.txt").write_text(PLAIN * 4 + "\n\nHe said <stop>.", encoding="utf-8")
    (folder / "Plan.md").write_text("# Plan\n\n**The center**: they sang.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n", encoding="utf-8")
    built = page.build([folder])
    assert "&lt;stop&gt;" in built and "<stop>" not in built
    assert "<b>The center</b>" in built and "<td>1</td>" in built
