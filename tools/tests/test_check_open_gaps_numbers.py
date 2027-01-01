import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_open_gaps_numbers as c


def test_clean_log_with_gaps_passes():
    assert c.repeated("1. **a**\n2. **b**\n4. **c**\n") == []


def test_union_merge_duplicate_is_caught():
    assert c.repeated("3. **B** y\n4. **B** z\n3. **A** x\n") == [3]


def test_real_log_has_no_repeats():
    assert c.main([c.LOGS[0]]) == 0


def test_an_entry_from_the_archived_log_is_found():
    assert c.archived("566. old\n568. new\n") == [566]
    assert c.archived("568. new\n569. newer\n") == []


def test_the_archived_logs_coming_back_fail(tmp_path):
    gaps = tmp_path / "gaps.md"
    decisions = tmp_path / "decisions.md"
    gaps.write_text("568. new\n", encoding="utf-8")
    decisions.write_text("# Church Family Tree: rulings in force\n", encoding="utf-8")
    assert c.main([str(gaps)], str(decisions)) == 0
    decisions.write_text(c.ARCHIVED_TITLE + "\n", encoding="utf-8")
    assert c.main([str(gaps)], str(decisions)) == 1
    gaps.write_text("12. old\n568. new\n", encoding="utf-8")
    assert c.main([str(gaps)], None) == 1
