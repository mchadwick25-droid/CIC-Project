import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_every_page_is_inside_its_limit():
    assert load("check_pages").main() == 0


def test_count_words_ignores_table_marks():
    assert load("check_pages").count_words("| one | two |\n|---|---|") == 2


def test_a_sentence_past_thirty_words_fails():
    brief = load("check_brief")
    long_sentence = " ".join(["word"] * 31) + "."
    failures, _ = brief.check(long_sentence + " " + "The church met at dawn and sang. " * 6)
    assert any("31 words" in line for line in failures)


def test_a_plain_brief_passes_and_tells_are_listed():
    brief = load("check_brief")
    text = "The church met at dawn and sang a hymn in turns before the day began. " * 5
    failures, notes = brief.check(text + "It left a legacy.")
    assert not failures
    assert any(line.startswith("stock word") for line in notes)


def test_names_are_left_out_of_the_reading_level():
    brief = load("check_brief")
    assert "Nisibis" not in brief.names_out("He came from Nisibis in the east.")
