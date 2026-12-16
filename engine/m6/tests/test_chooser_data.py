import json

from engine.m6.chooser_data import build_chooser, card_path, serialize, thumb_path

CENSUS = {
    "eras": [{"no": "I", "num": 1, "title": "The Early Church Era", "dates": "70-312 CE", "chooserTint": "#C9973A", "timeline": ["big"]}],
    "movements": [
        {
            "id": "a", "era": 1, "name": "A", "dates": "1-2", "region": "R", "start": 1, "end": 2, "status": "Built & Live",
            "voices": ["one", {"not": "a string"}], "timeline": ["big"],
            "entry": {"representativeName": "Rep", "portrait": "assets/portraits/a.png", "summary": "s", "stories": ["big"]},
        },
        {"id": "b", "era": 1, "status": "Planned", "entry": {"representativeName": "Nope"}},
        {"id": "c", "era": 1, "status": "Built & Live", "entry": {}},
    ],
}


def test_keeps_only_live_movements_with_a_representative_and_only_the_fields_cards_read():
    out = build_chooser(CENSUS, lambda p: True)
    assert [m["id"] for m in out["movements"]] == ["a"]
    assert "timeline" not in out["movements"][0]
    assert "stories" not in out["movements"][0]["entry"]
    assert out["movements"][0]["voices"] == ["one"]
    assert out["eras"] == [{"no": "I", "num": 1, "title": "The Early Church Era", "dates": "70-312 CE", "chooserTint": "#C9973A"}]


def test_thumbnail_is_named_only_when_the_file_exists():
    assert build_chooser(CENSUS, lambda p: True)["movements"][0]["entry"]["thumb"] == "assets/portraits/thumb/a.webp"
    assert "thumb" not in build_chooser(CENSUS, lambda p: False)["movements"][0]["entry"]


def test_thumb_path_follows_the_portrait_then_the_icon():
    assert thumb_path({"portrait": "assets/portraits/x.jpg"}) == "assets/portraits/thumb/x.webp"
    assert thumb_path({"icon": "assets/portraits/y.png"}) == "assets/portraits/thumb/y.webp"
    assert thumb_path({"icon": "assets/world-icons/z.svg"}) == ""
    assert thumb_path({}) == ""


def test_serialization_is_deterministic_compact_json():
    out = build_chooser(CENSUS, lambda p: True)
    assert serialize(out) == serialize(json.loads(serialize(out)))
    assert b"\n" not in serialize(out).rstrip(b"\n")


def test_card_file_is_named_only_when_it_exists_and_follows_the_portrait():
    assert build_chooser(CENSUS, lambda p: True)["movements"][0]["entry"]["card"] == "assets/portraits/card/a.webp"
    only_thumb = build_chooser(CENSUS, lambda p: "/thumb/" in p)["movements"][0]["entry"]
    assert "card" not in only_thumb and "thumb" in only_thumb
    assert card_path({"portrait": "assets/portraits/x.jpg"}) == "assets/portraits/card/x.webp"
    assert card_path({"icon": "assets/world-icons/z.svg"}) == ""
