"""The sidecar builder keeps every row a coverage map marks as rendered, and no other. Goes to tools/tests/ with the patch."""
import importlib.util
import json
from pathlib import Path

import pytest
import yaml

ROOT = next(p for p in [Path.cwd(), *Path(__file__).resolve().parents] if (p / "tools/build_answers_sidecar.py").exists())
spec = importlib.util.spec_from_file_location("build_answers_sidecar", ROOT / "tools/build_answers_sidecar.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)


def built(tmp_path, monkeypatch, layer):
    (tmp_path / "Repository").mkdir()
    (tmp_path / "Coverage-Maps").mkdir()
    (tmp_path / "Repository/07-subquestions.yaml").write_text(yaml.safe_dump({"subquestions": [{"id": "C5.S1", "c": "C5", "label": "x"}]}))
    (tmp_path / "Coverage-Maps/C5-coverage.json").write_text(json.dumps({"worlds": {"w": {"S1": {"layer": layer, "records": ["w.quote.a (note)", {"id": "w.term.b"}, "w.gone.c"]}}}}))
    monkeypatch.setattr(tool, "COVERAGE", tmp_path)
    sidecar, unknown, unheld = tool.build("w", {"w.quote.a": {}, "w.term.b": {}})
    return sidecar["subquestions"]["C5.S1"]["records"]


@pytest.mark.parametrize("layer", ["RENDERED", "RENDERED*", "R", "R*", "RENDERED-quote", "RENDERED-witness-thin", "RENDERED-limit", "RENDERED (partial or guard only)"])
def test_a_rendered_row_keeps_its_records(tmp_path, monkeypatch, layer):
    assert built(tmp_path, monkeypatch, layer) == ["w.quote.a", "w.term.b"]


@pytest.mark.parametrize("layer", ["LOADED", "LOADED-thin", "L", "N", "NOTHING", "NONE", "IDENTIFIED", "OUT-OF-WINDOW", "-", None])
def test_any_other_row_gives_none(tmp_path, monkeypatch, layer):
    assert built(tmp_path, monkeypatch, layer) == []


def test_every_layer_code_in_the_maps_is_one_this_test_knows():
    known = {"RENDERED", "R", "LOADED", "L", "N", "NOTHING", "NONE", "IDENTIFIED", "OTHER", "OUT", "", "NEAREST"}
    seen = {str(e.get("layer") or "").replace("(", " ").replace("*", " ").replace("-", " ").split(" ")[0]
            for p in tool.COVERAGE.glob("Coverage-Maps/C*-coverage.json") for w in (json.loads(p.read_text()).get("worlds") or {}).values()
            for k, e in w.items() if k.startswith("S") and isinstance(e, dict)}
    assert seen <= known
