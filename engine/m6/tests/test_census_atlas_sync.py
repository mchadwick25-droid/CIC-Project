from engine.m6.census_atlas_sync import LIVE_STATUS, eras_out_of_sync, river_cards_out_of_sync, stories_out_of_sync, sync_atlas, sync_roster


def _census():
    return {
        "movements": [
            {
                "id": "non-built-a",
                "status": "Pre-Survey Candidate",
                "chip": "psc",
                "living": False,
                "why": "Census's own why text.",
                "sources": [{"work": "A Book", "type": "primary"}],
                "documentedStories": [{"title": "A Story"}],
            },
            {
                "id": "built-a",
                "status": LIVE_STATUS,
                "chip": "live",
                "living": True,
                "entry": {"representativeName": "Census's Representative"},
                "why": "Census's built-world why text.",
                "sources": [{"work": "Built World Source", "type": "primary"}],
                "floorNote": "Census's built-world floorNote - should NOT reach atlas.",
            },
            {
                "id": "no-atlas-counterpart",
                "status": "Pre-Survey Candidate",
                "why": "Nobody reads this in the fixture below.",
            },
        ]
    }


def _atlas_movements():
    return [
        {
            "id": "non-built-a",
            "status": "Floor Question (register)",
            "chip": "fq",
            "living": True,
            "why": "Stale atlas why text.",
            "sources": [{"work": "Old Book", "type": "primary"}],
            "documentedStories": None,
        },
        {
            "id": "built-a",
            "status": "Pre-Survey Candidate",
            "chip": "psc",
            "living": False,
            "why": "Stale built-world why text.",
            "sources": [{"work": "Stale Built World Source", "type": "primary"}],
        },
        {
            "id": "atlas-only-movement",
            "why": "Not in the census fixture - must be left alone.",
        },
    ]


def test_non_built_world_mirrors_every_field():
    new_movements, changes = sync_atlas(_census(), _atlas_movements())
    m = next(m for m in new_movements if m["id"] == "non-built-a")
    assert m["why"] == "Census's own why text."
    assert m["sources"] == [{"work": "A Book", "type": "primary"}]
    assert m["documentedStories"] == [{"title": "A Story"}]


def test_built_world_mirrors_sources_and_why_but_not_floornote():
    new_movements, changes = sync_atlas(_census(), _atlas_movements())
    m = next(m for m in new_movements if m["id"] == "built-a")
    assert m["sources"] == [{"work": "Built World Source", "type": "primary"}]
    # the card prints why for a built world too, so it mirrors the census
    assert m["why"] == "Census's built-world why text."
    # floorNote isn't even present on this atlas movement - must not be inserted
    assert "floorNote" not in m


def test_movement_missing_from_census_is_left_alone():
    new_movements, changes = sync_atlas(_census(), _atlas_movements())
    m = next(m for m in new_movements if m["id"] == "atlas-only-movement")
    assert m == {"id": "atlas-only-movement", "why": "Not in the census fixture - must be left alone."}


def test_movement_missing_from_atlas_produces_no_change_and_no_crash():
    # "no-atlas-counterpart" exists only in census - sync_atlas must not
    # invent a new Atlas movement for it.
    new_movements, changes = sync_atlas(_census(), _atlas_movements())
    ids = {m["id"] for m in new_movements}
    assert "no-atlas-counterpart" not in ids
    assert all(c["id"] != "no-atlas-counterpart" for c in changes)


def test_no_op_when_already_in_sync():
    census = _census()
    first_pass, _ = sync_atlas(census, _atlas_movements())
    _, changes = sync_atlas(census, first_pass)
    assert changes == []


def test_changes_record_old_and_new_values():
    _, changes = sync_atlas(_census(), _atlas_movements())
    why_change = next(c for c in changes if c["id"] == "non-built-a" and c["field"] == "why")
    assert why_change["old"] == "Stale atlas why text."
    assert why_change["new"] == "Census's own why text."


def test_original_inputs_are_not_mutated():
    census = _census()
    atlas_movements = _atlas_movements()
    sync_atlas(census, atlas_movements)
    assert atlas_movements[0]["why"] == "Stale atlas why text."


def test_structural_fields_sync_for_a_non_built_world():
    new_movements, _ = sync_atlas(_census(), _atlas_movements())
    m = next(m for m in new_movements if m["id"] == "non-built-a")
    assert m["status"] == "Pre-Survey Candidate"
    assert m["chip"] == "psc"
    assert m["living"] is False


def test_structural_fields_sync_for_a_built_world_too():
    """status/chip/living/entry are identity fields, not the prose content
    BUILT_WORLD_FIELDS excludes for a built world - they sync regardless of
    build status, the same as for a non-built world."""
    new_movements, _ = sync_atlas(_census(), _atlas_movements())
    m = next(m for m in new_movements if m["id"] == "built-a")
    assert m["status"] == LIVE_STATUS
    assert m["chip"] == "live"
    assert m["living"] is True
    assert m["entry"] == {"representativeName": "Census's Representative"}
    # sources (an actual BUILT_WORLD_FIELDS field) still syncs as before
    assert m["sources"] == [{"work": "Built World Source", "type": "primary"}]
    assert m["why"] == "Census's built-world why text."


def test_kind_is_a_structural_field():
    census = {"movements": [{"id": "a", "status": LIVE_STATUS, "kind": "cross-church movement"}]}
    new_movements, changes = sync_atlas(census, [{"id": "a", "status": LIVE_STATUS}])
    assert new_movements[0]["kind"] == "cross-church movement"
    assert changes == [{"id": "a", "field": "kind", "old": None, "new": "cross-church movement"}]


def test_roster_adds_census_rows_in_census_order_and_drops_the_rest():
    new_movements, added, removed = sync_roster(_census(), _atlas_movements())
    assert [m["id"] for m in new_movements] == ["non-built-a", "built-a", "no-atlas-counterpart"]
    assert added == ["no-atlas-counterpart"]
    assert removed == ["atlas-only-movement"]
    assert new_movements[0] == _atlas_movements()[0]


def test_an_added_row_leaves_out_census_only_fields():
    census = {"movements": [{"id": "a", "status": "Pre-Survey Candidate", "why": "Why.", "livingEvidence": {"x": 1}}]}
    new_movements, added, _ = sync_roster(census, [])
    assert new_movements == [{"id": "a", "status": "Pre-Survey Candidate", "why": "Why."}]
    assert added == ["a"]


def test_an_added_built_world_leaves_out_the_prose_it_fetches():
    census = {"movements": [{"id": "b", "status": LIVE_STATUS, "legacy": "Legacy.", "sources": ["S"], "entry": {"x": 1}}]}
    new_movements, _, _ = sync_roster(census, [])
    assert new_movements == [{"id": "b", "status": LIVE_STATUS, "sources": ["S"], "entry": {"x": 1}}]


def test_roster_in_sync_is_a_no_op():
    census = _census()
    first, _, _ = sync_roster(census, _atlas_movements())
    again, added, removed = sync_roster(census, first)
    assert again == first and added == [] and removed == []


def test_eras_out_of_sync():
    census = {"eras": [{"num": 10, "dates": "1906-c. 2010"}]}
    assert eras_out_of_sync(census, [{"num": 10, "dates": "1906-present"}]) is True
    assert eras_out_of_sync(census, [{"num": 10, "dates": "1906-c. 2010"}]) is False


def test_river_cards_out_of_sync():
    census = {"riverCards": [{"id": "river-africa", "title": "Africa"}]}
    assert river_cards_out_of_sync(census, [{"id": "river-africa", "title": "Egypt"}]) is True
    assert river_cards_out_of_sync(census, []) is True
    assert river_cards_out_of_sync(census, [{"id": "river-africa", "title": "Africa"}]) is False
    assert river_cards_out_of_sync({}, []) is False


def test_people_fields_mirror_for_built_and_non_built_worlds():
    census = {
        "movements": [
            {"id": "built-b", "status": LIVE_STATUS, "people": [{"person": "p"}], "peopleNote": None},
            {"id": "plain-b", "status": "Pre-Survey Candidate", "people": [], "peopleNote": "No one is named."},
            {"id": "p", "status": "Within Another World (A5)", "kind": "person", "toldWithin": "built-b", "card": {"role": "Bishop"}},
        ]
    }
    atlas = [{"id": "built-b", "status": LIVE_STATUS}, {"id": "plain-b"}, {"id": "p"}]
    new, _ = sync_atlas(census, atlas)
    by_id = {m["id"]: m for m in new}
    assert by_id["built-b"]["people"] == [{"person": "p"}]
    assert by_id["plain-b"]["peopleNote"] == "No one is named."
    assert by_id["p"]["toldWithin"] == "built-b"
    assert by_id["p"]["card"] == {"role": "Bishop"}


def test_a_people_field_the_census_dropped_is_taken_out_of_the_atlas():
    census = {"movements": [{"id": "a", "status": LIVE_STATUS, "people": [{"person": "p"}]}]}
    atlas = [{"id": "a", "status": LIVE_STATUS, "people": [{"person": "p"}], "peopleNote": "No one is shown."}]
    new_movements, changes = sync_atlas(census, atlas)
    assert "peopleNote" not in new_movements[0]
    assert changes == [{"id": "a", "field": "peopleNote", "old": "No one is shown.", "new": None, "removed": True}]


def test_council_is_a_people_field():
    census = {"movements": [{"id": "c", "status": "Major council", "council": {"knownFor": "A meeting."}}]}
    new_movements, changes = sync_atlas(census, [{"id": "c", "status": "Major council"}])
    assert new_movements[0]["council"] == {"knownFor": "A meeting."}


def test_a_built_world_carries_its_brief():
    census = {"movements": [{"id": "b", "status": LIVE_STATUS, "longDescription": "The brief.", "legacy": "Not carried."}]}
    new_movements, _ = sync_atlas(census, [{"id": "b", "status": LIVE_STATUS}])
    assert new_movements[0]["longDescription"] == "The brief."
    assert "legacy" not in new_movements[0]


def test_card_layout_fields_sync_for_every_movement_and_leave_when_gone():
    layout = {"shortDescription": "Short.", "timeline": [{"when": "251", "headline": "H", "lines": [{"when": "251", "text": "T", "reference": "R"}]}],
              "uncertain": ["Q"], "briefSources": [{"title": "S"}], "quotationOriginals": [{"modern": "m"}], "modernWorks": [{"title": "W", "author": "A"}]}
    census = {"movements": [{"id": "t", "status": "Pre-Survey Candidate", **layout}, {"id": "b", "status": LIVE_STATUS, **layout}]}
    new_movements, _ = sync_atlas(census, [{"id": "t"}, {"id": "b", "status": LIVE_STATUS}])
    for m in new_movements:
        for k, v in layout.items():
            assert m[k] == v, (m["id"], k)
    emptied, changes = sync_atlas({"movements": [{"id": "t", "status": "Pre-Survey Candidate"}]}, new_movements[:1])
    assert not any(k in emptied[0] for k in layout)
    assert all(c.get("removed") for c in changes)


def test_stories_out_of_sync():
    census = {"stories": [{"id": "story-a", "text": "One."}]}
    assert stories_out_of_sync(census, [{"id": "story-a", "text": "Two."}]) is True
    assert stories_out_of_sync(census, []) is True
    assert stories_out_of_sync(census, [{"id": "story-a", "text": "One."}]) is False
    assert stories_out_of_sync({}, []) is False


def test_brief_title_syncs_and_leaves_when_gone():
    census = {"movements": [{"id": "b", "status": LIVE_STATUS, "briefTitle": "Told"}]}
    new_movements, _ = sync_atlas(census, [{"id": "b", "status": LIVE_STATUS}])
    assert new_movements[0]["briefTitle"] == "Told"
    emptied, _ = sync_atlas({"movements": [{"id": "b", "status": LIVE_STATUS}]}, new_movements)
    assert "briefTitle" not in emptied[0]


def test_brief_parts_sync_for_every_kind_and_leave_when_gone():
    parts = [{"title": "How it began", "paragraphs": 2}, {"title": "What it became", "paragraphs": 3}]
    census = {"movements": [{"id": "t", "status": "Pre-Survey Candidate", "briefParts": parts},
                            {"id": "b", "status": LIVE_STATUS, "briefParts": parts},
                            {"id": "p", "status": "Within Another World (A5)", "kind": "person", "briefParts": parts}]}
    new_movements, _ = sync_atlas(census, [{"id": "t"}, {"id": "b", "status": LIVE_STATUS}, {"id": "p"}])
    assert all(m["briefParts"] == parts for m in new_movements)
    emptied, changes = sync_atlas({"movements": [{"id": "t", "status": "Pre-Survey Candidate"}]}, new_movements[:1])
    assert "briefParts" not in emptied[0]
    assert changes == [{"id": "t", "field": "briefParts", "old": parts, "new": None, "removed": True}]
