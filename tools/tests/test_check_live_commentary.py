"""Unit tests for tools/check_live_commentary.py's classification rules,
plus the precision/recall measurement over a 60-hit hand-labelled sample
(Step 1 PR A's own requirement) drawn from the real repo.

The hand-labelled sample (TestHandLabelledSample) pins (path, line,
expected_category) against the actual files on disk. If one of those
lines moves or its surrounding text changes enough to flip a real
classification, this test is the thing that is supposed to notice -
failing it means re-checking the sample against the file at that path,
not loosening the assertion.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools import check_live_commentary as clc

REPO = Path(__file__).resolve().parents[2]


def _hits_for(text: str, tmp_path: Path, rel: str) -> list[clc.Hit]:
    path = tmp_path / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    # scan_file needs `path.relative_to(repo)`, so treat tmp_path as the repo root.
    return clc.scan_file(tmp_path, path, "engine")


# ---------------------------------------------------------------------------
# PROTECTED
# ---------------------------------------------------------------------------

def test_seeded_defects_file_fully_protected(tmp_path):
    text = 'note: "per Mark\'s standing quote ruling, RULED 2026-08-21, R26"\n'
    hits = _hits_for(text, tmp_path, "fixtures/seeded_defects.yaml")
    assert len(hits) == 1
    assert hits[0].category == "PROTECTED"


def test_review_doc_under_worlds_protected_both_conventions(tmp_path):
    text = "Round 1 review Finding S5: per Mark, R26\n"
    dedicated = _hits_for(text, tmp_path, "Build/worlds/alx/Review-Artifacts/Doc02_Round1_Review.md")
    loose = _hits_for(text, tmp_path, "Build/worlds/gallic/gallic_Doc02_Review_Round1.md")
    assert dedicated[0].category == "PROTECTED"
    assert loose[0].category == "PROTECTED"


def test_construction_doc_under_worlds_not_protected(tmp_path):
    text = "Per Mark's ruling, R26, this section covers gravity discovery.\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/alx/Doc_04_Gravity_Discovery.md")
    assert hits[0].category != "PROTECTED"


# ---------------------------------------------------------------------------
# Doc_0[1-9] construction-doc review-status exemption
# (_doc_construction_protected_lines / _is_doc_construction_file)
# ---------------------------------------------------------------------------

def test_doc_construction_header_field_protected(tmp_path):
    text = (
        "# Doc_07 -- Integrated Ecology Analysis\n"
        "## Some World\n"
        "\n"
        "**Status:** Round 1 review complete; Round 2 bounded spot-check complete\n"
        "**Produced at:** Construction Step 7, per Mark, 2026-07-27\n"
        "\n"
        "---\n"
        "\n"
        "## 1. Body\n"
        "Per Mark's ruling, R26, this is ordinary body text.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/alx/Doc_07_Integrated_Ecology_Analysis.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"  # **Status:**
    assert by_line[5] == "PROTECTED"  # **Produced at:**
    assert by_line[10] != "PROTECTED"  # ordinary body text, well past the header


def test_doc_construction_header_narrative_lead_not_protected(tmp_path):
    # A bold lead that reads as a full sentence (an apostrophe, in this
    # case) rather than a short field name is real header disclosure
    # prose, not metadata - it must stay flagged like any other narrative,
    # even though it sits in the same header block as genuine fields.
    text = (
        "# Doc_04 -- Gravity Discovery\n"
        "## Some World\n"
        "\n"
        "**Status:** Approved to proceed, per Mark, R26\n"
        "**Per Mark's own ruling, R26, this candidate is Supporting:** decided directly.\n"
        "\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/don/Doc_04_Gravity_Discovery.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"
    assert by_line[5] != "PROTECTED"


def test_doc_construction_open_items_and_handoff_variants_protected(tmp_path):
    # Two of the real, surveyed heading variants - "Handoff and Open
    # Items" (don) and a separate "Document Log" immediately after it
    # (the actual gallic Doc_07 shape) - each start their own run.
    text = (
        "# Doc_03 -- Lexicon Candidate List\n"
        "## Some World\n"
        "\n"
        "**Status:** Approved to proceed\n"
        "\n"
        "---\n"
        "\n"
        "## 1. Candidates\n"
        "Per Mark's ruling, R26, candidate X is included.\n"
        "\n"
        "## 6. Handoff and Open Items\n"
        "Per Mark's ruling, R26, this is carried to Doc_04.\n"
        "\n"
        "## 7. Document Log\n"
        "Round 1 review (Opus, 2026-07-20): per Mark, R26.\n"
        "\n"
        "## 8. Appendix\n"
        "Per Mark's ruling, R26, an appendix note outside the tail block.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/rzg/Doc_03_Lexicon_Candidate_List.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[9] != "PROTECTED"  # "## 1. Candidates" body - ordinary
    assert by_line[12] == "PROTECTED"  # inside "Handoff and Open Items"
    assert by_line[15] == "PROTECTED"  # inside "Document Log"
    assert by_line[18] != "PROTECTED"  # past both, back to ordinary body


def test_doc_construction_heading_mentioning_keyword_midtitle_not_protected(tmp_path):
    # Opus review-gate finding F1 (2026-09-26): _is_doc_tail_heading must
    # anchor to where the heading's own title starts or ends, not match
    # the keyword as a bare substring anywhere in it - a heading merely
    # *mentioning* "Open Item"/"handoff"/"Disposition" mid-title is not
    # itself a tail section. Real cases: syr's "## 4. Deeper Dynamic
    # Encounter Validation Exchange (addresses Open Item 8)" (body
    # narrative underneath it was hidden by the old unanchored match) and
    # pahc's "## ADDENDUM (...) - the Facilitator-handoff mechanism now
    # exists".
    text = (
        "# Doc_05 -- Ecological Reconstruction\n"
        "## Some World\n"
        "\n"
        "**Status:** Approved to proceed\n"
        "\n"
        "---\n"
        "\n"
        "## 4. Deeper Encounter Exchange (addresses Open Item 8)\n"
        "Correction made during revision after Round 1 review, per Mark, R26.\n"
        "\n"
        "## ADDENDUM (2026-07-19) - the Facilitator-handoff mechanism now exists\n"
        "Per Mark's ruling, R26, this addendum records a system change.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/syr/Doc_05_Ecological_Reconstruction.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[9] != "PROTECTED"  # body under the "(addresses Open Item 8)" heading
    assert by_line[12] != "PROTECTED"  # body under the "...handoff..." heading


def test_doc_construction_overall_disposition_heading_protected(tmp_path):
    # A real variant found fleet-wide: a leading modifier word ("Overall")
    # before the tail keyword still starts a genuine tail section.
    text = (
        "# Doc_05 -- Boundary Testing\n"
        "## Some World\n"
        "\n"
        "**Status:** Approved to proceed\n"
        "\n"
        "---\n"
        "\n"
        "## 5. Overall Disposition (REWRITTEN per independent review)\n"
        "Per Mark's ruling, R26, this is the disposition record.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/don/Doc_05_Boundary_Testing.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[9] == "PROTECTED"


def test_doc_construction_narrative_bold_labels_not_protected(tmp_path):
    # Opus review-gate finding F2 (2026-09-26): a bold label with no
    # internal comma/apostrophe (so the punctuation filter alone doesn't
    # exclude it) can still be a changelog entry, not a metadata field -
    # "Revision N (date):", "Schema note:", "Filename note:",
    # "Terminology note ...:", "Note on ...:". "Revision history:" (no
    # number attached) stays a real, protected field.
    text = (
        "# Doc_02 -- Source Ecology\n"
        "## Some World\n"
        "\n"
        "**Status:** Round 1 review complete, per Mark, R26\n"
        "**Revision history:** per Mark, R26, see below\n"
        "**Revision 2 (2026-07-09):** per Mark, R26, this claim was corrected\n"
        "**Schema note:** per Mark, R26, this claim was made falsely twice before\n"
        "**Note on this document's own scope:** per Mark, R26, a scope clarification\n"
        "\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/gallic/gallic_Doc02_Source_Ecology.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"  # Status
    assert by_line[5] == "PROTECTED"  # Revision history - a real field
    assert by_line[6] != "PROTECTED"  # Revision 2 (date) - a changelog entry
    assert by_line[7] != "PROTECTED"  # Schema note - narrative
    assert by_line[8] != "PROTECTED"  # Note on ... - narrative


def test_review_doc_zellfinalcheck_covered(tmp_path):
    # Opus review-gate finding F3 (2026-09-26): "zellcheck" as a plain
    # substring does not match "ZellFinalCheck.md" - "final" sits between
    # "zell" and "check". witt_Doc02_Round5_ZellFinalCheck.md is a real
    # review-artifact file (a per-person-named check pass) and must be
    # covered the same as witt_Doc02_Round4_ZellCheck.md.
    text = "Per Mark's ruling, R26, this Round 5 check reproduces the original defect verbatim.\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/witt/witt_Doc02_Round5_ZellFinalCheck.md")
    assert hits[0].category == "PROTECTED"


def test_doc_construction_no_tail_heading_leaves_nothing_protected(tmp_path):
    # lpc's Doc_08 and syr's Doc_09 shape: no "Open Items"/"Handoff"/
    # "Document Log"/"Disposition" heading anywhere - nothing to protect,
    # and nothing should be swept.
    text = (
        "# Doc_08 -- Forces Document\n"
        "## Some World\n"
        "\n"
        "**Status:** Approved to proceed, per Mark, R26\n"
        "\n"
        "---\n"
        "\n"
        "## 1. Forces\n"
        "Per Mark's ruling, R26, this is a force finding.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/lpc/Doc_08_Forces_Document.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"  # the header field is still protected
    assert by_line[9] != "PROTECTED"  # no tail heading exists to protect this


def test_doc_construction_world_prefixed_filename_now_covered(tmp_path):
    # Refreshed 2026-09-26: originally a deliberate, surveyed exception -
    # a world-prefixed filename (hal_Doc_01_..., gallic_Doc07_...,
    # witt_Doc_01_..., cappadocian_Doc_01_...) wasn't the bare
    # Doc_0[1-9]_*.md convention this exemption matched, so it was left
    # uncovered rather than guessed at. Six independent Build/worlds/
    # cleanup batches then each verified, by hand, the identical
    # load-bearing header/tail pattern in every prefixed-naming world
    # surveyed (plus several sibling document types sharing no fixed
    # filename shape at all) - _is_doc_construction_file now protects by
    # content alone (any .md under Build/worlds/), so this is covered.
    text = "**Status:** Approved to proceed, per Mark, R26\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/hal/hal_Doc_01_World_Identification_Boundaries_Orientation.md")
    assert hits[0].category == "PROTECTED"


def test_world_build_dir_protected(tmp_path):
    text = "RULED 2026-09-01 per Mark\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/rzg/build/bar-screen-2026-09-19.json")
    assert hits[0].category == "PROTECTED"


def test_gaps_ledger_protected(tmp_path):
    text = "Entry 42 (subject: X, 2026-09-01): per Mark's ruling R26\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/don/Open_Gaps_Tracking.md")
    assert hits[0].category == "PROTECTED"


def test_worlds_registry_log_protected(tmp_path):
    text = "Mark's ruling, R26, RULED 2026-09-01: take it back to when it was working\n"
    hits = _hits_for(text, tmp_path, "records/WORLDS_REGISTRY_LOG.md")
    assert hits[0].category == "PROTECTED"


def test_engine_reports_protected(tmp_path):
    text = '"rights_status": "public domain, per Mark, 2026-08-27, R26"\n'
    hits = _hits_for(text, tmp_path, "engine/m4/reports/live-table-battery-2026-09-22.json")
    assert hits[0].category == "PROTECTED"


def test_donatism_historical_pages_protected(tmp_path):
    text = "The verdict went against them at Carthage in 411.\n"
    for rel in ("cft-website/tree/donatism.html", "cic-website/traditions/donatism.html"):
        hits = _hits_for("RULED 2026-09-01 per Mark\n" + text, tmp_path, rel)
        assert hits[0].category == "PROTECTED"


def test_record_provenance_fields_protected(tmp_path):
    record = (
        "---\n"
        "id: alx.source.example\n"
        "record_type: source\n"
        "discovery_channel: \"requested 2026-08-20, per Mark's own ruling R26\"\n"
        "author: Origen\n"
        "status: draft\n"
        "---\n"
        "body text, not protected: per Mark's ruling R26\n"
    )
    hits = _hits_for(record, tmp_path, "records/alx/source/alx.source.example.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"  # discovery_channel
    assert 8 in by_line and by_line[8] != "PROTECTED"  # free body text


def test_quote_text_field_protected_but_modern_rendering_field_always_is(tmp_path):
    quote = (
        "---\n"
        "id: alx.quote.example\n"
        "record_type: quote\n"
        "text: \"archaic wording per Mark 2026-08-20\"\n"
        "modern_rendering: \"plain wording per Mark 2026-08-20\"\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(quote, tmp_path, "records/alx/quote/alx.quote.example.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[4] == "PROTECTED"
    assert by_line[5] == "PROTECTED"


def test_modern_rendering_protected_outside_quote_records_too(tmp_path):
    record = (
        "---\n"
        "id: alx.term.example\n"
        "record_type: term\n"
        "modern_rendering: \"per Mark 2026-08-20\"\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(record, tmp_path, "records/alx/term/alx.term.example.md")
    assert hits[0].category == "PROTECTED"


# ---------------------------------------------------------------------------
# ROUTE / REWRITE / KEEP
# ---------------------------------------------------------------------------

def test_open_gap_cue_routes(tmp_path):
    text = "TODO: this citation is not yet resolved, per Mark\n"
    hits = _hits_for(text, tmp_path, "engine/m1/gates.py")
    assert hits[0].category == "ROUTE"


def test_ruling_wrapped_reason_rewrites(tmp_path):
    text = "# Skip retry above 3 attempts (R26, per Mark's ruling, RULED 2026-08-21)\n"
    hits = _hits_for(text, tmp_path, "engine/m4/turn.py")
    assert hits[0].category == "REWRITE"


def test_bare_yaml_date_scalar_keeps(tmp_path):
    hits = _hits_for("sealed_at: '2026-08-20'\n", tmp_path, "canon/sealed_probes/seals.yaml")
    assert hits[0].category == "KEEP"


def test_bare_markdown_header_date_keeps(tmp_path):
    # Refreshed 2026-09-26: originally pinned to a Build/worlds/ path
    # specifically because it did NOT match the old bare Doc_0[1-9]_*.md
    # exemption. That exemption now protects by content (header-field
    # regex) across any .md under Build/worlds/, so a "**Date drafted:**"
    # header field there is now PROTECTED, not KEEP - moved outside
    # Build/worlds/ entirely to keep isolating the plain
    # _BARE_DATE_HEADER_LINE KEEP rule on its own.
    hits = _hits_for("**Date drafted:** 2026-07-20\n", tmp_path, "Build/reference/Project-Reference/Some_Note.md")
    assert hits[0].category == "KEEP"


def test_structured_waiver_deadline_kwarg_keeps(tmp_path):
    text = '    "m9:shelf-row/desert": Waiver(count=1, deadline="2026-12-14", owner="desert thread"),\n'
    hits = _hits_for(text, tmp_path, "engine/m9/enforce.py")
    assert hits[0].category == "KEEP"


def test_non_review_round_keeps(tmp_path):
    hits = _hits_for("Retries use a round-trip budget of three attempts.\n", tmp_path, "engine/m4/turn.py")
    assert hits == [] or hits[0].category == "KEEP"


def test_iso_date_inside_prose_rewrites(tmp_path):
    text = "This behavior changed in the 2026-08-21 handoff; the new script reads REPO_ROOT directly.\n"
    hits = _hits_for(text, tmp_path, "cic/engine/texts_registry.py")
    assert hits[0].category == "REWRITE"


# ---------------------------------------------------------------------------
# Checker refinements (2026-09-24, checker-refinements PR)
# ---------------------------------------------------------------------------

def test_plain_prose_open_item_routes_with_no_other_pattern(tmp_path):
    # Real failure mode: cic/corpus-map entries naming an open item in plain
    # prose, with no ruling number, date, or other PATTERNS hit on the line
    # at all - before the ROUTE_CUES root-cause fix, scan_file's own
    # `if not matched: continue` meant these were silently skipped rather
    # than routed.
    text = "Whether this source counts as native is worth reconsidering.\n"
    hits = _hits_for(text, tmp_path, "cic/corpus-map/witt.map.md")
    assert len(hits) == 1
    assert hits[0].category == "ROUTE"


def test_flagged_for_mark_and_needing_a_ruling_route(tmp_path):
    for text in (
        "This attribution is flagged for Mark.\n",
        "The tradition boundary here is needing a ruling.\n",
        "This cross-check has not yet been done for the second edition.\n",
    ):
        hits = _hits_for(text, tmp_path, "cic/corpus-map/witt.map.md")
        assert hits and hits[0].category == "ROUTE", text


def test_todo_cue_needs_a_word_boundary(tmp_path):
    # Spanish "Todos" in a verbatim source quote is not a TODO marker.
    text = '"quote": "Todos estos diez y siete fueron repartidos por las principales provincias"\n'
    assert not _hits_for(text, tmp_path, "cic/corpus-map/witt.map.md")
    hits = _hits_for("TODO: check the second edition.\n", tmp_path, "cic/corpus-map/witt.map.md")
    assert hits and hits[0].category == "ROUTE"


def test_era_gate_freeze_narration_rewrites(tmp_path):
    # cic-website/data/world-census.json's own "at the Freeze"/"at the gate"
    # construction - previously invisible (no ruling number, no date, no
    # other PATTERNS hit).
    text = '"statusDescription": "Its start was corrected at the gate from 330 to 451."\n'
    hits = _hits_for(text, tmp_path, "cic-website/data/world-census.json")
    assert hits[0].category == "REWRITE"
    assert "era-gate" in hits[0].patterns


def test_era_frozen_status_phrase_not_flagged_as_era_gate(tmp_path):
    # The legitimate current-status phrasing the era-gate pattern must not
    # catch: "era frozen" is not "at the ... Freeze/gate".
    text = '"stepStatus": "Step 0 run complete - era frozen"\n'
    hits = _hits_for(text, tmp_path, "cic-website/data/world-census.json")
    assert not any("era-gate" in h.patterns for h in hits)


def test_generic_reviewer_keeps(tmp_path):
    # cic-website/support.html:127 and Build/reference/Project-Reference/
    # CiC_Cleaning_Pattern_Log.md's own real KEEP examples: a generic or
    # hypothetical third-party reviewer, not this project's own review
    # process.
    for text in (
        "If you know a scholar who might serve as an external reviewer, introduce us.\n",
        "A reviewer checking only for names would still miss this.\n",
    ):
        hits = _hits_for(text, tmp_path, "cic-website/support.html")
        assert hits == [] or hits[0].category == "KEEP", text


def test_named_project_reviewer_still_rewrites(tmp_path):
    # The carve-out must not blanket-suppress a genuine provenance mention.
    text = "Per Mark's ruling, the reviewer's own note (R26, 2026-08-21) still applies.\n"
    hits = _hits_for(text, tmp_path, "engine/m4/turn.py")
    assert hits[0].category == "REWRITE"


def test_source_registry_row_id_keeps(tmp_path):
    for text in (
        "Doc_09 witt-S07; Source Registry R45.\n",
        "Named absence; vol. IV carries R48 and R61. (Source Registry row 62; Confidence B.)\n",
        "the Iserloh row (R76) is cited but not read.\n",
    ):
        hits = _hits_for(text, tmp_path, "records/witt/story/witt.story.example.md")
        assert hits == [] or hits[0].category == "KEEP", text


def test_source_registry_row_id_inside_source_record_body_keeps(tmp_path):
    record = (
        "---\n"
        "id: witt.source.example\n"
        "record_type: source\n"
        "status: ready\n"
        "---\n"
        "Named absence; vol. IV carries R48 and R61.\n"
    )
    hits = _hits_for(record, tmp_path, "records/witt/source/witt.source.example.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(6, "KEEP") == "KEEP"


def test_ruling_number_outside_source_registry_context_still_rewrites(tmp_path):
    # The carve-out is scoped to Source Registry/row context and source
    # record bodies - a bare ruling number elsewhere in a story record's
    # body still rewrites.
    text = "Per Mark's ruling R26, this scene stays as narrated.\n"
    hits = _hits_for(text, tmp_path, "records/witt/story/witt.story.example.md")
    assert hits[0].category == "REWRITE"


def test_change_history_cue_widens_to_whole_paragraph(tmp_path):
    # records/witt/voice_craft/witt.voice.craft.md's own real shape: a
    # CORRECTION paragraph whose other sentences cite process artifacts in
    # shapes no PATTERNS entry catches on its own (a bare "OG-15" gap ID,
    # a "Doc_10" single-digit citation).
    text = (
        "CORRECTION (go-live adversarial review, Round 1 re-confirmation pass):\n"
        "the first fix gave the guard field a real instruction, but that\n"
        "instruction was itself factually inaccurate (Doc_10; OG-15).\n"
        "The library is not silent on 1525; it holds real content.\n"
        "\n"
        "A fully unrelated paragraph after a blank line.\n"
    )
    hits = _hits_for(text, tmp_path, "records/witt/voice_craft/witt.voice.craft.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(1) == "REWRITE"
    assert by_line.get(2) == "REWRITE"  # no PATTERNS hit of its own
    assert by_line.get(3) == "REWRITE"  # "OG-15"/"Doc_10" match nothing on their own
    assert by_line.get(4) == "REWRITE"
    assert 6 not in by_line  # the next paragraph is untouched


def test_change_history_cue_in_yaml_frontmatter_does_not_flood_siblings(tmp_path):
    # Real bug (records/lpc/source/lpc.source.hartel-cyprian-opera-omnia-
    # csel3-standing-reference.md): front matter has no blank lines between
    # sibling top-level keys at all, so the ordinary paragraph-based
    # widening used to sweep every unrelated field (id, world_id,
    # schema_version, sources, ...) into the same flagged block. A cue
    # inside one field's own value must widen only to that field's own
    # lines, never past the next top-level key.
    text = (
        "---\n"
        "id: fix.source.example\n"
        "world_id: fixture-world\n"
        "record_type: source\n"
        "schema_version: 2\n"
        "status: draft\n"
        "note: >-\n"
        "  CORRECTION (cold adversarial review, 2026-08-31): this note\n"
        "  previously said the wrong edition was vendored.\n"
        "sources: []\n"
        "relations: []\n"
        "---\n"
        "Body text after front matter.\n"
    )
    hits = _hits_for(text, tmp_path, "records/fix/source/fix.source.example.md")
    by_line = {h.line: h for h in hits}
    # Only the `note:` field's own lines (its key line, 7, plus its two
    # continuation lines, 8-9) carry the flood tag - every sibling key
    # (id, world_id, record_type, schema_version, status, sources,
    # relations) stays untouched.
    assert set(by_line) == {7, 8, 9}
    assert by_line[7].category == "REWRITE"
    assert by_line[8].category == "REWRITE"
    assert by_line[9].category == "REWRITE"
    assert "change-history-cue" in by_line[8].patterns
    assert "change-history-block" in by_line[7].patterns
    assert "change-history-block" in by_line[9].patterns


def test_change_history_cue_yaml_multiline_scalar_stays_widened_together(tmp_path):
    # A genuine multi-line scalar value (its continuation lines are
    # indented, never matching the top-level-key shape, so they never act
    # as a sibling-key boundary) must still widen as one unit - the cue on
    # one line pulls in the rest of the same field's prose, not just its
    # own line.
    text = (
        "---\n"
        "id: fix.dw.example\n"
        "record_type: doctrinal_witness\n"
        "divergence_note: >-\n"
        "  The record originally misdated this event by a year.\n"
        "  CORRECTION (cold adversarial review, 2026-08-31): the correct\n"
        "  year, verified directly against the source, is given below.\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "records/fix/doctrinal_witness/fix.dw.example.md")
    by_line = {h.line: h for h in hits}
    # Lines 4-7 (the `divergence_note:` key line plus its three
    # continuation lines) all get swept together as one scalar block; the
    # sibling `id`/`record_type`/`status` lines (2, 3, 8) do not.
    assert set(by_line) == {4, 5, 6, 7}
    assert by_line[6].category == "REWRITE"
    assert "change-history-cue" in by_line[6].patterns
    assert "change-history-block" in by_line[4].patterns
    assert "change-history-block" in by_line[5].patterns
    assert "change-history-block" in by_line[7].patterns


def test_change_history_cue_case_sensitivity(tmp_path):
    # CORRECTION/BLOCKING stay case-sensitive (all-caps only), same
    # reasoning as the existing "ruled" pattern - ordinary lowercase
    # engineering prose must not be swept in.
    text = "A correction to one's wording is exactly the kind of change that can happen.\n"
    hits = _hits_for(text, tmp_path, "engine/m1/gates.py")
    assert hits == [] or hits[0].category == "KEEP"


# ---------------------------------------------------------------------------
# Spoken-field grading/provenance vocabulary (SPOKEN_VOCAB_PATTERNS)
# ---------------------------------------------------------------------------

def _world_core_record(thinness: str) -> str:
    return (
        "---\n"
        "id: rzg.core.example\n"
        "record_type: world_core\n"
        f"thinness: '{thinness}'\n"
        "status: draft\n"
        "---\n"
    )


def test_spoken_field_grading_vocab_rewrites(tmp_path):
    # The real rzg.core.the-reformed-cities-zurich-and-geneva.md sentence
    # this pattern set was written to catch.
    text = _world_core_record(
        "rests on Confidence D/E, unacquired evidence (Source_Registry.md row 13) "
        "- the general doctrine is Documented, but the vivid detail is not."
    )
    hits = _hits_for(text, tmp_path, "records/rzg/world_core/rzg.core.example.md")
    by_line = {h.line: h for h in hits}
    hit = by_line[4]
    assert hit.category == "REWRITE"
    assert {"confidence-grade", "source-registry-ref", "confidence-predicate"} <= set(hit.patterns)


def test_doc_and_section_ref_in_spoken_field_rewrites(tmp_path):
    text = _world_core_record("as Doc_04 SS3.4 and Doc_08 SS2C both note, evidence is thin here.")
    hits = _hits_for(text, tmp_path, "records/rzg/world_core/rzg.core.example.md")
    assert hits[0].category == "REWRITE"
    assert "doc-ref" in hits[0].patterns
    assert "section-ref" in hits[0].patterns


def test_grading_vocab_outside_a_spoken_field_not_flagged_by_new_patterns(tmp_path):
    # `sources` isn't a declared SPOKEN_FIELDS entry for world_core - a
    # Doc_04/Confidence mention there is untouched by SPOKEN_VOCAB_PATTERNS
    # (it may still be flagged by the ordinary global PATTERNS, which is a
    # separate, pre-existing concern this test doesn't assert on).
    text = (
        "---\n"
        "id: rzg.core.example\n"
        "record_type: world_core\n"
        "sources: []\n"
        "notes_field_not_declared_spoken: 'Confidence B per Doc_04 SS2'\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "records/rzg/world_core/rzg.core.example.md")
    # Not a declared spoken field, and none of these words trip the global
    # PATTERNS on their own - no hit at all, not just an unflagged one.
    assert hits == []


def test_honest_limit_and_contested_claim_excluded_from_spoken_vocab_patterns(tmp_path):
    text = (
        "---\n"
        "id: rzg.limit.example\n"
        "record_type: honest_limit\n"
        "statement: 'Doc_02 SS6 states this directly (Source_Registry.md row 17); "
        "the general claim is Documented at Confidence B.'\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "records/rzg/honest_limit/rzg.limit.example.md")
    # honest_limit is excluded from SPOKEN_VOCAB_PATTERNS entirely, and
    # none of these words trip the global PATTERNS on their own.
    assert hits == []


def test_formation_confidence_field_itself_stays_protected(tmp_path):
    record = (
        "---\n"
        "id: rzg.core.example\n"
        "record_type: world_core\n"
        "confidence:\n"
        "  citation_specificity: B\n"
        "  formation_confidence: Documented\n"
        "thinness: 'plain statement, no leaked vocabulary here'\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(record, tmp_path, "records/rzg/world_core/rzg.core.example.md")
    # formation_confidence's own value never matches "is Documented" (no
    # "is" word present) or any other SPOKEN_VOCAB_PATTERNS - confirms the
    # field needs no special-case matching, only stays out of the way.
    assert hits == []


# ---------------------------------------------------------------------------
# Widened SPOKEN_VOCAB_PATTERNS (2026-09-25, Mark's ruling: "yes, widen the
# fleet checks" - see the owning Decision-Log). True positives are drawn
# from real, still-unfixed fleet text (git-visible on main at the time this
# test was written); true negatives are drawn from real clean fields on
# main, chosen specifically because they use the same everyday words
# ("formation", "primary", "supporting") the new patterns must not trip on.
# ---------------------------------------------------------------------------

_NEW_SPOKEN_VOCAB_KEYS = {
    "six-test-vocabulary", "cross-check-label", "gravity-classification-label",
    "all-caps-section-header", "matrix-cell-code", "build-history-language",
}


def _new_pattern_hits(path: str):
    surface = next((s for s, roots in clc.SURFACES.items() if any(path.startswith(r + "/") for r in roots)), "records")
    hits = clc.scan_file(REPO, REPO / path, surface)
    return [h for h in hits if set(h.patterns) & _NEW_SPOKEN_VOCAB_KEYS]


def _gravity_record(name: str, description: str) -> str:
    return (
        "---\n"
        "id: fix.gravity.example\n"
        "record_type: gravity\n"
        f"name: {name}\n"
        f"description: '{description}'\n"
        "status: draft\n"
        "---\n"
    )


def test_six_test_name_with_colon_rewrites(tmp_path):
    # Real shape from don.gravity.rebaptism-boundary-marking.md: each of
    # the six tests named as its own labelled clause.
    text = _gravity_record(
        "Rebaptism as Boundary-Marking Practice",
        "Repetition: attested across multiple independent sources. Dependency: membership "
        "status depends on it directly.",
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    by_line = {h.line: h for h in hits}
    assert "six-test-vocabulary" in by_line[5].patterns
    assert by_line[5].category == "REWRITE"


def test_six_test_name_lowercase_with_test_word_rewrites(tmp_path):
    # Real shape from desert.gravity.koinonia.md: lowercase test names in a
    # list, but "the Persistence test" (capitalised, literal word "test"
    # right after) is what actually trips the pattern.
    text = _gravity_record(
        "Koinonia",
        "Strong within the corpus on every test - repetition, dependency, formation, "
        "explanatory power - but fails the Persistence test outright.",
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns
    assert hits[0].category == "REWRITE"


def test_pass_fail_grading_rewrites(tmp_path):
    text = _gravity_record(
        "Example Gravity",
        "Doc_04 SS3.2: PRIMARY, 6/6 tests PASS (strong). Repetition PASS; Interaction PASS.",
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_author_gravity_risk_rewrites(tmp_path):
    # Real phrase from don.gravity.church-of-the-martyrs.md.
    text = _gravity_record(
        "Church of the Martyrs",
        "the least Author-Gravity-encumbered Primary in this world. AUTHOR-GRAVITY RISK "
        "FLAGGED AT GENERATION: Low.",
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_cross_check_label_rewrites(tmp_path):
    text = _gravity_record("Example", "No Confidence/Gravity Cross-Check divergence - agrees throughout.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "cross-check-label" in hits[0].patterns


def test_bracketed_classification_tag_in_name_field_is_not_flagged(tmp_path):
    # Fleet-wide shape. engine.prose.strip_name_taxonomy_tag removes the tag
    # both in engine/m4/citation_cards.py and in engine/m2/builders.py's
    # Gravities list, so the name field's own tag never reaches a participant
    # or the model. The same tag in any other line is still flagged.
    text = _gravity_record("Divine Pedagogy [SUPPORTING - explanatory framework]", "plain description text here.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert not [h for h in hits if h.line == 4]


def test_confirmed_primary_classification_rewrites(tmp_path):
    text = _gravity_record("Example", "Confirmed PRIMARY (Doc_04 SS3.3, SS4), the strongest candidate.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "gravity-classification-label" in hits[0].patterns


def test_supporting_rather_than_primary_rewrites(tmp_path):
    text = _gravity_record("Example", "Dependency revealing Supporting rather than Primary status.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "gravity-classification-label" in hits[0].patterns


def test_tier_number_rewrites(tmp_path):
    text = _gravity_record("Example", "Built from Doc_06 entry 23 (Tier 2), a later hagiographic source.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "gravity-classification-label" in hits[0].patterns


def test_layer_headers_rewrite(tmp_path):
    # Real shape from don.force.sustained-purity-rebaptism-practice.md.
    text = (
        "---\n"
        "id: fix.force.example\n"
        "record_type: force\n"
        "name: Example Force\n"
        "description: >-\n"
        "  LAYER 1 -- HISTORICAL EVENT: the purity doctrine operated as follows.\n"
        "  LAYER 2 -- THE WORLD'S OWN EXPERIENCE: to belong here was to have been washed again.\n"
        "  LAYER 3 -- FORMATION IMPACT: this is central to the world's own life.\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "records/fix/force/fix.force.example.md")
    layer_lines = [h for h in hits if "all-caps-section-header" in h.patterns]
    assert len(layer_lines) == 3


def test_cross_cell_connection_rewrites(tmp_path):
    text = (
        "---\n"
        "id: fix.force.example\n"
        "record_type: force\n"
        "name: Example Force\n"
        "description: >-\n"
        "  CROSS-CELL CONNECTION (Doc_08 Section 4, Connection 2): reinforces the parallel force.\n"
        "status: draft\n"
        "---\n"
    )
    hits = _hits_for(text, tmp_path, "records/fix/force/fix.force.example.md")
    assert any("all-caps-section-header" in h.patterns for h in hits)


def test_matrix_cell_code_rewrites(tmp_path):
    # Real shape from don.force.sustained-purity-rebaptism-practice.md and
    # don.force.caecilianist-victory-selects-survivors.md.
    for text_body in ("Doc_08 Cell 2B, Force 2B-1.", "Doc_08 Cell 3B, Force 3B-2, the transmission dimension."):
        text = _gravity_record("Example Gravity", text_body).replace("record_type: gravity", "record_type: force")
        hits = _hits_for(text, tmp_path, "records/fix/force/fix.force.example.md")
        assert any("matrix-cell-code" in h.patterns for h in hits), text_body


def test_bracketed_matrix_cell_code_rewrites(tmp_path):
    text = _gravity_record("Example Force", "operates as [2B - ongoing/internal] throughout the window.").replace(
        "record_type: gravity", "record_type: force"
    )
    hits = _hits_for(text, tmp_path, "records/fix/force/fix.force.example.md")
    assert any("matrix-cell-code" in h.patterns for h in hits)


def test_build_history_language_rewrites(tmp_path):
    text = _gravity_record(
        "Example", "Finding S4 from this build's own review process revised the original assessment."
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "build-history-language" in hits[0].patterns


# --- Recall additions (2026-09-25, review round 2) ----------------------

def test_six_of_six_and_all_six_tests_rewrite(tmp_path):
    for body in ("Six of six PASS (strong to very strong), the clergy dying in office.",
                 "Strong on all six tests, this candidate clears the bar easily."):
        text = _gravity_record("Example", body)
        hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
        assert "six-test-vocabulary" in hits[0].patterns, body


def test_grading_adjective_before_name_without_on_rewrites(tmp_path):
    # Real shape reported in review: an adjective directly before the test
    # name, no "on"/"for" between them.
    text = _gravity_record("Example", "the link is moderate Dependency; indirect Formation is also present.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_is_with_relational_phrase_rewrites(tmp_path):
    text = _gravity_record("Example", "its Interaction is with the household-catechism gravity, reinforcing it.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_all_caps_test_name_with_dash_pass_rewrites(tmp_path):
    # Real shape from don.gravity.church-of-the-martyrs.md: "REPETITION -
    # PASS (very strong): ...".
    text = _gravity_record("Example", "REPETITION - PASS (very strong): the sources name it directly.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_explanatory_alone_without_power_rewrites(tmp_path):
    # Real shape from cappadocian.gravity.martyrs-land.md: "Explanatory"
    # used bare, the "Power" half dropped.
    text = _gravity_record("Example", "strong on Repetition; MODERATE on Dependency and Explanatory.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "six-test-vocabulary" in hits[0].patterns


def test_parenthetical_gravity_number_rewrites(tmp_path):
    # Real shape from desert.gravity.koinonia.md: "(gravity 3)".
    text = _gravity_record(
        "Example", "Stands as one pole of the authority-tension gravity (10) against the elder-mediated model (gravity 3)."
    )
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "gravity-classification-label" in hits[0].patterns


def test_strand_label_rewrites(tmp_path):
    # Real shape from desert.gravity.koinonia.md / pahc's own force
    # descriptions: "Strand A", "Strand A-B" as a source-pool label.
    text = _gravity_record("Example", "no equivalent exists in Strand A or C, though Strand A-B shows overlap.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "matrix-cell-code" in hits[0].patterns


# --- Precision fixes (2026-09-25, review round 2) ------------------------

def test_formation_tests_the_soul_ordinary_verb_not_flagged(tmp_path):
    # Real false positive named in review: "tests" as an ordinary plural
    # verb (Formation is the subject), not the singular noun "test"
    # following a label.
    text = _gravity_record("Example", "Formation tests the soul and shapes the will over a lifetime.")
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert hits == []


def test_lowercase_interaction_test_not_flagged(tmp_path):
    # Real false positive named in review: an unrelated, lowercase
    # "interaction test" (e.g. a statistics term), not a capitalised
    # Doc_04 label.
    text = _gravity_record("Example", "A statistician ran the interaction test on the dataset twice.")
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert hits == []


def test_earlier_version_of_a_historical_text_not_flagged(tmp_path):
    # Real false positive named in review: source-critical talk about a
    # historical text's own earlier version is legitimate emic content,
    # not build-history narration about this record.
    text = _gravity_record("Example", "An earlier version of the story says the well ran dry that summer.")
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert hits == []


def test_earlier_version_of_this_record_still_rewrites(tmp_path):
    # The narrowed pattern must still catch the genuine build-history
    # shape it was written for: self-reference to THIS record/field.
    text = _gravity_record("Example", "An earlier version of this record scored FK grade 14, since fixed.")
    hits = _hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert "build-history-language" in hits[0].patterns


# --- True negatives: ordinary English on the same vocabulary -----------

def test_ordinary_formation_usage_not_flagged(tmp_path):
    # Real sentence from pahc's own (clean) world_core.formation_logic:
    # "Formation" capitalised only because it is sentence-initial, not a
    # test-battery label.
    text = (
        "---\n"
        "id: fix.core.example\n"
        "record_type: world_core\n"
        "formation_logic: 'Household- and correspondence-based pastoral formation. Formation "
        "here never resolves into one settled office.'\n"
        "status: draft\n"
        "---\n"
    )
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/world_core/fix.core.example.md")
    assert hits == []


def test_ordinary_primary_and_supporting_prose_not_flagged(tmp_path):
    text = _gravity_record(
        "Example",
        "This was the primary reason households stayed connected, and letters were written in "
        "support of that claim.",
    )
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert hits == []


def test_numbered_editorial_caution_labels_not_flagged(tmp_path):
    # Real shape from pahc.core.house-church.md's own `cautions` field -
    # this world's own invented organizing labels, not a copied
    # build-template header. The generic "2+ capitalised words" rule this
    # test guards against was tried and dropped for exactly this false
    # positive.
    text = (
        "---\n"
        "id: fix.core.example\n"
        "record_type: world_core\n"
        "cautions: '1) THE IGNATIUS CONCENTRATION governs every use here. 2) STRAND DISCIPLINE: "
        "both patterns held, neither wrong.'\n"
        "status: draft\n"
        "---\n"
    )
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/world_core/fix.core.example.md")
    assert hits == []


def test_ordinary_cross_check_verb_not_flagged(tmp_path):
    text = _gravity_record("Example", "A reader should cross check this claim against the primary sources.")
    hits = _new_pattern_hits_for(text, tmp_path, "records/fix/gravity/fix.gravity.example.md")
    assert hits == []


def _new_pattern_hits_for(text: str, tmp_path: Path, rel: str):
    hits = _hits_for(text, tmp_path, rel)
    return [h for h in hits if set(h.patterns) & _NEW_SPOKEN_VOCAB_KEYS]


def test_real_fleet_true_positives_still_match_on_main():
    # Confirms the patterns fire against real, currently-unfixed files on
    # disk (not just synthetic examples): source records that still carry
    # internal matrix-cell codes.
    assert _new_pattern_hits("records/desert/source/desert.source.pachomian-corpus.md")
    assert _new_pattern_hits("records/ijc/source/ijc.source.ambrose-sermo-contra-auxentium.md")


def test_real_editorial_numbered_labels_not_flagged_as_headers():
    # pahc.core.house-church.md's own `cautions` field numbers its points
    # with invented editorial labels ("1) THE IGNATIUS CONCENTRATION
    # governs...", "3) DATING HUMILITY: ...") - never a copied
    # build-template header, so all-caps-section-header must stay clean
    # on it specifically (the same field is legitimately flagged by
    # matrix-cell-code, on this world's own real "Strand A" usage
    # elsewhere in the same field - a different, correct finding, not
    # this test's concern).
    hits = _new_pattern_hits("records/pahc/world_core/pahc.core.house-church.md")
    assert not any("all-caps-section-header" in h.patterns for h in hits)


# ---------------------------------------------------------------------------
# worlds/ Phase 3b checker-gap follow-up: SOURCE_REGISTRY_REF widened to a
# bare "Registry" word (proximity-bound), the REGISTRY.yaml exclusion, the
# iso-date table-cell exemption (Source_Registry.md-scoped), the
# generalized structured-date kwarg, three more tail-heading synonyms, the
# per-section header-field block, and the review-doc/build-ledger
# additions.
# ---------------------------------------------------------------------------

def test_bare_registry_word_near_r_number_keeps(tmp_path):
    # witt_Doc_09_Story_Inventory.md's own real citation convention: no
    # literal "Source Registry" phrase, just "Registry" close to the
    # R-number. Body text placed after a `---` divider so it isn't itself
    # swept up by the top-of-file header-field scan.
    text = (
        "# Doc_09 -- Story Inventory\n"
        "\n"
        "---\n"
        "\n"
        "## 1. Body\n"
        "**Registry cross-reference:** R31, Native, Primary.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/witt/witt_Doc_09_Story_Inventory.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(6, "KEEP") == "KEEP"


def test_registry_word_far_from_r_number_still_rewrites(tmp_path):
    # The literal "Source Registry" phrase stays unconditional (no
    # proximity bound, matching the original established behavior) - the
    # proximity bound applies only to the newly-added bare "Registry" word
    # case. Build/reference/method/CiC_Record_Native_World_Build_Process_
    # V1.9.md:627's actual shape: a bare "Registry" mention in an earlier,
    # unrelated sentence, and a genuine ruling number appearing well past
    # fifty characters later - the two must not be treated as connected.
    text = (
        "The Registry list for that other entry does not include this one, "
        "and this sentence pads well past fifty characters of separation "
        "from the ruling. "
        "Holdings dispositions (R11): before Doc_02's review, run the check.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/reference/method/Some_Method_Doc.md")
    assert hits[0].category == "REWRITE"


def test_registry_yaml_filename_does_not_suppress_nearby_ruling(tmp_path):
    # cic/texts/REGISTRY.yaml is a different registry (vendored-source
    # rights/apparatus) than a world's own Source Registry - a ruling
    # number coincidentally near a REGISTRY.yaml mention must still
    # rewrite.
    text = "Fixes go in cic/texts/REGISTRY.yaml, never per-record exceptions (R33).\n"
    hits = _hits_for(text, tmp_path, "Build/reference/method/Some_Method_Doc.md")
    assert hits[0].category == "REWRITE"


def test_source_registry_table_cell_bare_date_keeps(tmp_path):
    text = (
        "# Source Registry\n"
        "\n"
        "---\n"
        "\n"
        "| Row | Title | Boundary | Confidence | Added | Discovery |\n"
        "|---|---|---|---|---|---|\n"
        "| 14 | Some Work | Native | Confidence B | 2026-07-14 | web search, 2026-07-14 |\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/witt/witt_Source_Registry.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(7, "KEEP") == "KEEP"


def test_source_registry_table_cell_date_first_keeps(tmp_path):
    # lpc/don/cappadocian write the date FIRST in their own "Added" column
    # ("2026-09-01, `lpc` build thread") rather than last - the cell
    # exemption must handle both orderings, not just "label, then date".
    text = (
        "# Source Registry\n"
        "\n"
        "---\n"
        "\n"
        "| Row | Source | Confidence | Added |\n"
        "|---|---|---|---|\n"
        "| 1 | Some Work | A | 2026-09-01, `lpc` build thread |\n"
        "| 2 | Another Work | B | 2026-08-31, build thread |\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/lpc/Source_Registry.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(7, "KEEP") == "KEEP"
    assert by_line.get(8, "KEEP") == "KEEP"


def test_bare_date_table_cell_outside_source_registry_still_rewrites(tmp_path):
    # The same short "channel, date" cell shape in a DIFFERENT file
    # (DOWNLOAD-QUEUE.md tracks an ongoing, still-changing verification
    # pass, not Source_Registry.md's own permanent first-vendored record)
    # is real REWRITE-worthy content, not structural provenance - the
    # table-cell exemption must not apply outside a *Source_Registry.md
    # file.
    text = "| Some Work | An Author | `syr` | https://example.org | pd-us-by-date | direct WebSearch verification, 2026-09-02 |\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/_cross-world/DOWNLOAD-QUEUE.md")
    assert hits[0].category == "REWRITE"


def test_structured_date_kwarg_generalized_beyond_deadline(tmp_path):
    text = 'problems = enforce.hygiene_problems(by_world, today="2026-09-15")\n'
    hits = _hits_for(text, tmp_path, "engine/m9/tests/test_enforce.py")
    assert hits == [] or hits[0].category == "KEEP"


def test_structured_date_kwarg_does_not_swallow_narrative_string_value(tmp_path):
    # A kwarg whose value is a longer string that merely CONTAINS a date
    # still rewrites - only a bare, quote-wrapped date value is structured
    # data.
    text = 'divergence_note="Reworded 2026-09-15 to fix wording"\n'
    hits = _hits_for(text, tmp_path, "Build/worlds/lpc/scripts/wb_lpc_s21.py")
    assert hits[0].category == "REWRITE"


def test_date_in_one_token_string_literal_on_code_line_keeps(tmp_path):
    # A salt or a date passed to the code under test is a working value.
    text = (
        'DRAW_SALT = "cue-draw-2026-10-29"\n'
        'def test_sets(accepted, salt="seed-tests-2026-10-29"):\n'
        '    return accepted\n'
        'split.write_halves([], tmp_path, "2026-10-31", {held: "withdrawn"})\n'
    )
    hits = _hits_for(text, tmp_path, "Sandbox/x/goldset/cues.py")
    assert all(h.category == "KEEP" for h in hits)


def test_date_in_string_with_spaces_or_comment_still_rewrites(tmp_path):
    text = (
        'NOTE = "decided on 2026-10-29 by the lead"\n'
        'x = 1  # changed 2026-10-29\n'
        'y = "cue-draw-2026-10-29"  # changed 2026-10-29\n'
    )
    hits = _hits_for(text, tmp_path, "Sandbox/x/goldset/cues.py")
    assert [h.category for h in hits] == ["REWRITE", "REWRITE", "REWRITE"]


def test_builder_thread_in_registry_added_column_keeps(tmp_path):
    # The template's Added column is "Date and who/what added it".
    text = (
        "| # | Source | Verification Note | Added |\n"
        "|---|---|---|---|\n"
        "| 1 | Some Work | Checked | 2026-09-25, this build thread |\n"
        "| 2 | Other Work | Checked | 2026-09-25, this build thread; revised 2026-10-29 |\n"
        "| 3 | Third Work | Placed by this build thread | 2026-09-25 |\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/rcg/Source_Registry.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line.get(3, "KEEP") == "KEEP"
    assert by_line.get(4, "KEEP") == "KEEP"
    assert by_line[5] == "REWRITE"


def test_builder_thread_in_added_column_outside_registry_still_rewrites(tmp_path):
    text = (
        "| # | Source | Added |\n"
        "|---|---|---|\n"
        "| 1 | Some Work | 2026-09-25, this build thread |\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/rcg/Doc_02_Source_Ecology.md")
    assert {h.line: h.category for h in hits}[3] == "REWRITE"


def test_change_orders_register_named_as_a_document_keeps(tmp_path):
    text = "- No version history inside the document. Version history belongs in the Change Orders Register.\n"
    hits = _hits_for(text, tmp_path, "Build/reference/Project-Reference/Some_Reference.md")
    assert hits == [] or hits[0].category == "KEEP"


def test_change_order_as_provenance_still_rewrites(tmp_path):
    text = "The cap was added under the accounts change order.\n"
    hits = _hits_for(text, tmp_path, "Build/reference/Project-Reference/Some_Reference.md")
    assert hits[0].category == "REWRITE"


def test_doc_tail_heading_three_more_synonyms_protected(tmp_path):
    text = (
        "# Doc_08 -- Forces Document\n"
        "## Some World\n"
        "\n"
        "---\n"
        "\n"
        "## Revision Log\n"
        "Per Mark's ruling, R26, Round 3 fixed this.\n"
        "\n"
        "## Document Status\n"
        "Per Mark's ruling, R27, still pending.\n"
        "\n"
        "## 9. Doc_08 Completion Certification\n"
        "Per Mark's ruling, R28, this section is complete.\n"
        "\n"
        "## 12. Open Questions and Revision Triggers\n"
        "Per Mark's ruling, R29, this is the open-questions note.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/alx/Doc_08_Forces_Document.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[7] == "PROTECTED"    # under Revision Log
    assert by_line[10] == "PROTECTED"   # under Document Status
    assert by_line[13] == "PROTECTED"   # under Completion Certification
    assert by_line[16] == "PROTECTED"   # under Open Questions and Revision Triggers


def test_doc_tail_heading_coverage_limits_not_added(tmp_path):
    # "Coverage limits" was tried and dropped - witt_Doc_03_Lexicon_
    # Candidate_List.md's own "## 12. Coverage limits" section is real,
    # load-bearing audit-finding content woven into the document's own
    # argument, not administrative tail-tracking, and must stay scanned.
    text = (
        "# Doc_03 -- Lexicon Candidate List\n"
        "## Some World\n"
        "\n"
        "---\n"
        "\n"
        "## 12. Coverage limits (dated 2026-09-16)\n"
        "The audit found this item making an overclaim, per Mark's ruling R26.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/alx/Doc_03_Lexicon_Candidate_List.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[7] != "PROTECTED"


def test_post_heading_header_field_block_protected(tmp_path):
    # witt_Doc_08_Forces_Document.md's own real shape: a per-section
    # metadata block (2+ consecutive header fields) well past the
    # document's own top header, which the top-of-file-only scan misses.
    text = (
        "# Doc_08 -- Forces Document\n"
        "\n"
        "**Status: APPROVED TO PROCEED**\n"
        "\n"
        "---\n"
        "\n"
        "## 1. Section 1 -- World Identification\n"
        "\n"
        "**World name:** Example World.\n"
        "\n"
        "**World code:** `ex`.\n"
        "\n"
        "**Doc_08 completion date:** PENDING -- drafted 2026-09-16, now Revision 3.\n"
        "\n"
        "**Builder:** the build thread's drafting agent, project lead Mark Chadwick.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/witt/witt_Doc_08_Forces_Document.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[13] == "PROTECTED"  # Doc_08 completion date, well past the top header


def test_post_heading_content_fields_not_swept_into_metadata_block(tmp_path):
    # Templates use the same bold-label shape for analytical content
    # fields, often several in a row right after a heading (syr Doc_07's
    # "### 2C — Authority Structures", pahc Doc_07's "## Section 6 — Gaps
    # and Limits"). Those are the document's substance and stay scanned. In
    # a World Profile "Section 1 — World Identity" run, only the
    # identification/provenance fields are protected - a content field in
    # the same run ("Temporal scope") is not.
    text = (
        "# Doc_07 -- Integrated Ecology Analysis\n"
        "\n"
        "---\n"
        "\n"
        "### 2C — Authority Structures [REQUIRED]\n"
        "\n"
        "**What this lens reveals for this world:** Three channels of standing.\n"
        "\n"
        "**Sites of contestation:** the succession question is still unresolved here.\n"
        "\n"
        "**What external scholarly review should focus on:** per Mark's ruling, R26, the dating split.\n"
        "\n"
        "## Section 1 — World Identity\n"
        "\n"
        "**World name (as the world would name itself):** Example.\n"
        "\n"
        "**World code:** `ex`.\n"
        "\n"
        "**Temporal scope:** c. 312–451, a period whose dating is left unresolved here.\n"
        "\n"
        "**Builder:** the build thread.\n"
        "\n"
        "**Date of World Profile completion:** DRAFT, 2026-09-16\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/syr/Doc_07_Integrated_Ecology_Analysis.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[9] == "ROUTE"      # Sites of contestation - content field
    assert by_line[11] == "REWRITE"   # external-review content field
    assert by_line[19] == "ROUTE"     # Temporal scope - content field inside an identity run
    assert by_line[23] == "PROTECTED"  # Date of World Profile completion - metadata


def test_isolated_bold_lead_not_swept_into_post_heading_block(tmp_path):
    # A single inline bold lead sentence mid-prose ("**What it is not:**")
    # must not be treated as a per-section metadata block just because it
    # matches the narrow field-label shape - a real block is never just
    # one field, and this one isn't even right after a heading.
    text = (
        "# Doc_08 -- Forces Document\n"
        "\n"
        "**Status: APPROVED TO PROCEED**\n"
        "\n"
        "---\n"
        "\n"
        "## 0. What this document is\n"
        "\n"
        "**What it is.** Some description.\n"
        "**What it is not:** per Mark's ruling, R26, this is real narrative.\n"
    )
    hits = _hits_for(text, tmp_path, "Build/worlds/witt/witt_Doc_08_Forces_Document.md")
    by_line = {h.line: h.category for h in hits}
    assert by_line[10] != "PROTECTED"


def test_review_doc_new_keywords_covered(tmp_path):
    text = "Round 1 review Finding S5: per Mark, R26\n"
    for rel in (
        "Build/worlds/_cross-world/CiC_Cross_System_Consistency_Audit_2026-08-26.md",
        "Build/worlds/pahc/Phase6_FacilitationBrief_SectionA_B7_Verification_Round2.md",
        "Build/worlds/gallic/gallic_B1a_B1b_Coverage_Check.md",
        "Build/worlds/pahc/PhaseD_LiveDeepInterview_2026-09-13_Transcripts_Round1.md",
        "Build/worlds/ijc/Step10_Phase5_Boundary_Testing_Record.md",
        "Build/worlds/pahc/CiC_W1_Phase5_BoundaryTesting_Independent_Verification_Round1.md",
        "Build/worlds/hal/hal_Phase5_LiveTest_Scoring_Round1.md",
        "Build/worlds/desert/CiC_W3_Doc09c_Validation_Documentation.md",
    ):
        hits = _hits_for(text, tmp_path, rel)
        assert hits[0].category == "PROTECTED", rel


def test_review_doc_finding_keyword_not_added(tmp_path):
    # A bare "finding" keyword and a blanket Analysis/ directory rule were
    # tried and dropped - the hand-labelled sample carries real,
    # still-open construction-thread narrative under both, so neither is
    # a review-doc signal on its own.
    text = "Per Mark's ruling, R26, Round 3 is required before disposition.\n"
    for rel in (
        "Build/worlds/ijc/Post_Admission_Source_Finding_Example_2026-09-09.md",
        "Build/worlds/alx/Analysis/Some_Finding_2026-09-09.md",
    ):
        hits = _hits_for(text, tmp_path, rel)
        assert hits[0].category != "PROTECTED", rel


def test_build_ledger_files_protected(tmp_path):
    text = "Per Mark's ruling, R26, this entry records what was withdrawn.\n"
    for rel in (
        "Build/worlds/_cross-world/NEEDS-RULING.md",
        "Build/worlds/lpc/Doc_04_Superseded_Claims.md",
        "Build/worlds/lpc/lpc_Claims_Register.md",
    ):
        hits = _hits_for(text, tmp_path, rel)
        assert hits[0].category == "PROTECTED", rel


def test_generic_build_ledger_suffix_not_added(tmp_path):
    # A generic `*_LEDGER.md` suffix rule was tried for
    # CAPPADOCIAN_BUILD_LEDGER.md and dropped - the hand-labelled sample
    # carries a real, still-open verification note inside it
    # (CAPPADOCIAN_BUILD_LEDGER.md:463), so this file cannot be
    # blanket-exempted the way NEEDS-RULING.md/Superseded-Claims can.
    text = "Per Mark's ruling, R26, Round 3 caught this problem.\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/cappadocian/CAPPADOCIAN_BUILD_LEDGER.md")
    assert hits[0].category != "PROTECTED"


# ---------------------------------------------------------------------------
# Hand-labelled sample: precision/recall (PR A's own required measurement)
# ---------------------------------------------------------------------------

# (surface, path, line, expected_category) - 60 hits, stratified across
# every scanned surface, drawn from a fixed random sample (seed 20260924)
# of the real repo's flagged lines at the time this test was written, then
# hand-read and labelled against their actual context (see the PR body for
# the file this table backs and its measured precision/recall).
HAND_LABELS: list[tuple[str, int, str]] = [
    ("canon/sealed_probes/seals.yaml", 136, "KEEP"),
    ("canon/sealed_probes/seals.yaml", 41, "KEEP"),
    ("canon/sealed_probes/seals.yaml", 86, "KEEP"),
    ("canon/sealed_probes/seals.yaml", 106, "KEEP"),
    ("canon/sealed_probes/seals.yaml", 21, "KEEP"),
    ("canon/sealed_probes/seals.yaml", 146, "KEEP"),
    # Refreshed 2026-09-24 (Live-Surface-Cleanup Step 2, PR #506): the
    # cic/corpus-map samples below were cleaned by that PR's own full
    # surface pass and stopped matching. Moved to fresh worlds/ examples,
    # not yet touched by the cleanup program (item 4), to keep this table
    # at >=60 real, currently-matching lines.
    # Refreshed 2026-09-26 (_is_doc_construction_file generalized to
    # content-based matching across any Build/worlds/ .md file): line 562
    # sits inside this file's own "## Document Log" section - genuinely
    # load-bearing review-history content, now correctly PROTECTED.
    ("Build/worlds/pahc/CiC_W1_World_Profile.md", 562, "PROTECTED"),
    # Provenance lines in Build/worlds/ construction documents. A cleanup pass over the owning world
    # removes such a line; when one stops matching, replace its row with a current line of the same kind.
    # Refreshed 2026-09-26 (per-world decision-log exemption): this line
    # sits inside CiC_W7_Decision_Log.md, a per-world decision log
    # (matching lpc_Decision_Log.md's own header purpose), now correctly
    # PROTECTED rather than REWRITE under the new _is_decision_log rule.
    ("Build/worlds/syr/CiC_W7_Decision_Log.md", 16, "PROTECTED"),
    # Refreshed 2026-09-26 (Doc_0X construction-doc review-status
    # exemption): this line sits in Doc_04's own "## Disposition" section
    # ("Carried open, and not resolved by this approval") - exactly the
    # load-bearing pipeline-state content that section now protects, so
    # it moved from a hand-labelled ROUTE (a genuinely open placement
    # question the tool used to read as REWRITE) to PROTECTED, the
    # correct category under the new rule. Refreshed 2026-10-23: the lpc
    # change order removed the old line 259 as review history; line 268 is
    # the "Carried open" bullet of the same Disposition section, flagged
    # by the same route cue.
    ("Build/worlds/lpc/Doc_04_Gravity_Discovery.md", 268, "PROTECTED"),
    # Refreshed 2026-09-26 (_is_doc_construction_file generalized): line
    # 1754 sits inside this file's own "## 12. Document log" section, now
    # correctly PROTECTED.
    ("Build/worlds/witt/witt_Doc_06_Full_Lexicon_Development.md", 1754, "PROTECTED"),
    # Refreshed 2026-09-24 (Live-Surface-Cleanup Step 2, PR #501): the
    # original 6 cic-website samples here were cleaned by that PR and
    # stopped matching. cic-website is now clean apart from one known
    # false positive (below); the other 5 slots move to cic/corpus-map,
    # not yet touched by the cleanup program, to keep this table at >=60
    # real, currently-matching examples.
    # Hand label KEEP: "external reviewer" here is real body copy about
    # wanting an academic reviewer for the project's own scholarship, not
    # narration of this project's internal review process - the same
    # `reviewer`-pattern gap already hand-labelled for reference/ above.
    # Refreshed 2026-10-03: the public-page cleanup (commit 6a42ed96) moved
    # this same line from 127 to 108; refreshed 2026-10-04: Go Deeper S5d
    # (commit a5df3f70) added a line above it; refreshed 2026-11-06: the
    # page's comments moved out, so it is now 89. Same text, same label.
    ("cic-website/support.html", 89, "KEEP"),
    # Refreshed 2026-09-26 (_is_doc_construction_file generalized): line
    # 802 sits inside this file's own "## 11. Document log" section, now
    # correctly PROTECTED.
    ("Build/worlds/gallic/gallic_Doc03_Lexicon_Candidates.md", 802, "PROTECTED"),
    # Refreshed 2026-09-24 (Live-Surface-Cleanup Step 2, PR #506): all 10
    # cic/corpus-map samples in this block were cleaned by that PR's own
    # full surface pass and stopped matching. Moved to 10 more worlds/
    # examples, distinct from the 8 above, to keep this table at >=60
    # real, currently-matching lines.
    # Refreshed 2026-09-26 (per-world decision-log exemption): this line
    # sits inside hal_Decision_Log.md, a per-world decision log, now
    # correctly PROTECTED rather than REWRITE under the new
    # _is_decision_log rule.
    ("Build/worlds/hal/hal_Decision_Log.md", 88, "PROTECTED"),
    ("engine/m4/reports/live-table-battery-seat-identity-guard-2026-09-22.json", 5817, "PROTECTED"),
    # Refreshed 2026-09-25 (fleet-checks-widening PR round 2: review
    # findings applied): line 109 shifted to 120 once the eleven
    # m1:readability waivers were added above it in the file.
    ("engine/m9/enforce.py", 138, "KEEP"),
    ("engine/m4/reports/live-table-battery-monologue-fix-2026-09-05.json", 300, "PROTECTED"),
    # Refreshed 2026-09-25 (fleet-checks-widening PR round 2: review
    # findings applied): the comment block this entry pinned ("the five
    # m1:readability waivers... removed the same day") was itself pure
    # change-history narration with no independent design reason once its
    # provenance was stripped, so it was deleted outright rather than
    # reworded - enforce.py now carries zero REWRITE hits. Re-pinned to a
    # fresh REWRITE example elsewhere. Re-pinned again 2026-10-05: the alx
    # logos-unity description was rewritten in plain language on
    # 2026-10-04 and no longer carries a hit (the intended outcome), so
    # this entry moved to a cappadocian force record whose Doc_08 cell
    # tag is still unremediated. Re-pinned again 2026-12-20: the full read
    # of the alx records emptied the body of alx.term.agape (kept word for
    # word in the relocated-notes file), so its line 57 no longer carries
    # a hit; this entry moved to a source record, which the full reads do
    # not touch.
    ("records/ijc/source/ijc.source.optatus-imperial-dossier.md", 28, "REWRITE"),
    ("engine/m4/reports/live-table-battery-seat-identity-guard-2026-09-22.json", 4464, "PROTECTED"),
    ("fixtures/seeded_defects.yaml", 300, "PROTECTED"),
    ("fixtures/seeded_defects.yaml", 162, "PROTECTED"),
    ("fixtures/seeded_defects.yaml", 308, "PROTECTED"),
    ("fixtures/seeded_defects.yaml", 270, "PROTECTED"),
    ("fixtures/seeded_defects.yaml", 199, "PROTECTED"),
    ("records/don/source/don.source.npnf104-prolegomena-analysis.md", 27, "PROTECTED"),
    ("records/alx/source/alx.source.origen-comm-matthew.md", 23, "PROTECTED"),
    # Hand label KEEP: "reviewer" here is generic instructional/methodology
    # prose (what a hypothetical reviewer of OTHER content would miss),
    # not a leaked note about this document's own review history - the
    # tool cannot currently tell the two uses of "reviewer" apart. See the
    # PR body's precision limitation note (Build/reference/Project-Reference/
    # CiC_Cleaning_Pattern_Log.md and Build/reference/L4-Templates/*).
    ("Build/reference/L4-Templates/Representative_Construction_Notes_Template.md", 371, "KEEP"),
    ("records/witt/source/witt.source.saxon-visitation-protocols.md", 25, "PROTECTED"),
    ("records/witt/source/witt.source.scott-martin-luther-visionary-reformer.md", 24, "PROTECTED"),
    ("records/witt/source/witt.source.scribner-for-the-sake-of-simple-folk.md", 24, "PROTECTED"),
    ("records/witt/source/witt.source.susan-reformation-of-ritual-an-interpretation.md", 24, "PROTECTED"),
    ("records/witt/source/witt.source.thomas-luthers-jews-a-journey-into-anti.md", 24, "PROTECTED"),
    # The dates are part of a tag and a branch name (`pilot-baseline-2026-08-24`,
    # `baseline/pilot-2026-08-24`); the baseline cannot be named without them.
    ("engine/BASELINES.md", 10, "KEEP"),
    ("engine/BASELINES.md", 14, "KEEP"),
    # Refreshed 2026-09-26 (Doc_0X construction-doc review-status
    # exemption): this "Date drafted:" header line was hand-labelled KEEP
    # under the old bare-date rule alone; it is now PROTECTED, the more
    # specific and correct category, by the new
    # _doc_construction_protected_lines header-field-line rule.
    ("Build/worlds/ijc/Doc_07_Integrated_Ecology_Analysis.md", 5, "PROTECTED"),
    ("Build/worlds/cappadocian/Review-Artifacts/UnusedSourceFinding_Round3_Review.md", 20, "PROTECTED"),
    ("Build/worlds/don/Open_Gaps_Tracking.md", 357, "PROTECTED"),
    ("Build/worlds/witt/witt_Doc03_Review_Round11.md", 64, "PROTECTED"),
    # Refreshed 2026-09-26 (Phase 3b worlds/ cleanup, commit 28e35b19): the
    # original lpc/Source_Registry.md:142 example (illustrating that the
    # "Added" column of a per-world Source Registry is schema-defined
    # provenance, not narration - reference/L3B-World-Build-Methodology/
    # Source_Registry_Template.md's own "Added | Date and who/what added
    # it" field) was superseded when that row's own text changed under
    # this same cleanup effort. Re-pinned to a stable Build/reference/
    # KEEP example (generic "reviewer" instructional prose, not this
    # project's own process).
    ("Build/reference/L0-Reference/L0_Doc_00_Boundaries_and_Standards.md", 95, "KEEP"),
    ("Build/worlds/gallic/gallic_Doc02_Review_Round1.md", 562, "PROTECTED"),
    # Sample lines kept verbatim from live documents as they stood before the cleanup, held in a
    # fixture so the sample stays valid after the documents themselves are cleaned.
    ("tools/tests/fixtures/commentary_sample.md", 6, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 8, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 15, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 17, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 19, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 21, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 23, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 25, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 27, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 29, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 31, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 33, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 35, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 37, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 42, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 45, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 57, "ROUTE"),
    ("tools/tests/fixtures/commentary_sample.md", 78, "ROUTE"),
    ("tools/tests/fixtures/commentary_sample.md", 84, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 99, "REWRITE"),
    ("tools/tests/fixtures/commentary_sample.md", 132, "REWRITE"),
]

ACTIONABLE = {"REWRITE", "ROUTE"}


def _actual_category(path: str, line: int) -> str | None:
    full = REPO / path
    surface = next((s for s, roots in clc.SURFACES.items() if any(path.startswith(r + "/") for r in roots)), "engine")
    hits = clc.scan_file(REPO, full, surface)
    for hit in hits:
        if hit.line == line:
            return hit.category
    return None


@pytest.mark.parametrize("path,line,expected", HAND_LABELS)
def test_hand_label_present(path, line, expected):
    """Every hand-labelled line still exists and the tool still flags it
    (as SOME category) - a line moving or stopping matching means the
    sample table above needs updating, not that the rule broke."""
    assert (REPO / path).exists(), f"{path} no longer exists on disk"
    assert _actual_category(path, line) is not None, f"{path}:{line} no longer flagged by any pattern"


def test_precision_and_recall_on_hand_labelled_sample():
    assert len(HAND_LABELS) >= 60
    tp = fp = fn = tn = 0
    for path, line, expected in HAND_LABELS:
        actual = _actual_category(path, line)
        assert actual is not None, f"{path}:{line} not flagged"
        actual_positive = actual in ACTIONABLE
        expected_positive = expected in ACTIONABLE
        if actual_positive and expected_positive:
            tp += 1
        elif actual_positive and not expected_positive:
            fp += 1
        elif not actual_positive and expected_positive:
            fn += 1
        else:
            tn += 1

    precision = tp / (tp + fp) if (tp + fp) else 1.0
    recall = tp / (tp + fn) if (tp + fn) else 1.0
    exact_matches = sum(
        1 for path, line, expected in HAND_LABELS if _actual_category(path, line) == expected
    )
    print(
        f"\nHand-labelled sample (n={len(HAND_LABELS)}): "
        f"binary precision={precision:.3f} recall={recall:.3f} "
        f"(TP={tp} FP={fp} FN={fn} TN={tn}); "
        f"4-class exact-category accuracy={exact_matches}/{len(HAND_LABELS)}"
    )
    # Measured at write time: precision 0.895 (34 TP / 38 flagged-positive),
    # recall 1.000 (34/34 - no actionable line was missed). Thresholds set
    # a bit under that so a small, honest regression doesn't need a hair-
    # trigger fix, while still catching a real drop.
    assert recall >= 0.95
    assert precision >= 0.85


# ---------------------------------------------------------------------------
# Governing method files: process vocabulary is the subject, not narration
# ---------------------------------------------------------------------------

_METHOD_PATHS = [
    "Build/reference/method/CiC_Record_Native_World_Build_Process_V9.9.md",
    "Build/reference/method/CiC_Adversarial_Review_Standard_Practice.md",
    "Build/reference/method/skills/cic-x/SKILL.md",
    "Build/reference/L4-Templates/Some_Template.md",
]
_BLOCKING = {"REWRITE", "ROUTE"}


@pytest.mark.parametrize("rel", _METHOD_PATHS)
def test_method_files_keep_process_vocabulary(tmp_path, rel):
    text = (
        "The reviewer reads the record at the era gate.\n\n"
        "Send a failed check back to the drafter for a second round.\n"
    )
    cats = {h.line: h.category for h in _hits_for(text, tmp_path, rel)}
    assert cats and not (set(cats.values()) & _BLOCKING)


@pytest.mark.parametrize("rel", _METHOD_PATHS)
def test_method_files_still_flag_change_history(tmp_path, rel):
    for line in (
        "Round 2: the reviewer asked for a rewrite.",
        "Round 1 found this and the reviewer named it.",
        "The reviewer was changed previously.",
        "Formerly the reviewer signed off.",
        "The reviewer step is still open.",
    ):
        cats = [h.category for h in _hits_for(line + "\n", tmp_path, rel)]
        assert set(cats) & _BLOCKING, line


@pytest.mark.parametrize("rel", _METHOD_PATHS)
def test_method_files_still_flag_dates_and_provenance(tmp_path, rel):
    for line in (
        "The reviewer step was adopted on 2026-09-08.",
        "Mark's ruling of the reviewer step (R11) applies.",
    ):
        cats = [h.category for h in _hits_for(line + "\n", tmp_path, rel)]
        assert set(cats) & _BLOCKING, line


@pytest.mark.parametrize("rel", _METHOD_PATHS)
def test_method_files_keep_change_order_as_policy(tmp_path, rel):
    for line in (
        "A change to a frozen or settled item is a named, reasoned change order, never a quiet edit.",
        "## 12. Process version and change orders",
        "Changes to this standard are Change Orders, never silent edits.",
        "A settled text is changed only by a named change order.",
        "21. **Change orders.** Once something is frozen or otherwise settled, a real",
        "A document edited without a change order goes back to review.",
        "Any text that has been changed after freeze needs a change order.",
        "Work done under the named change order is logged.",
    ):
        cats = [h.category for h in _hits_for(line + "\n", tmp_path, rel)]
        assert cats and not set(cats) & _BLOCKING, line


@pytest.mark.parametrize("rel", _METHOD_PATHS)
def test_method_files_still_flag_a_change_order_as_provenance(tmp_path, rel):
    for line in (
        "This step was added by change order CO-P2-10(c).",
        "Governed by Change Order CO-013.",
        "The field is optional under the accounts change order.",
        "This paragraph was added by change order.",
        "Added by change order.",
        "Introduced by Change Order 7.",
        "## Change order 7",
        "The accounts change order made this field optional.",
        "The field is optional since the accounts change order.",
        "A change order removed the second reviewer.",
        "The cap was raised to three by a change order.",
        "Mark approved this change order.",
        "Reworded under a change order last autumn.",
        "Per change order, the field is optional.",
        "The field is optional (change order).",
        "See the change order for why the cap is three.",
        "This line was reworded by a named change order.",
        "A change order of 2026-09-08 set this limit.",
    ):
        cats = [h.category for h in _hits_for(line + "\n", tmp_path, rel)]
        assert set(cats) & _BLOCKING, line


def test_change_order_policy_wording_is_still_flagged_outside_method_files(tmp_path):
    for rel in ("Build/worlds/syr/Doc_01.md", "engine/x.md"):
        cats = [h.category for h in _hits_for("A change to a frozen item is a change order.\n", tmp_path, rel)]
        assert set(cats) & _BLOCKING, rel


def test_method_rule_does_not_reach_other_paths(tmp_path):
    for rel in ("Build/reference/other/Doc.md", "Build/reference/method/CiC_Voice_Style_Guide_and_Scaling_Plan.md", "Build/worlds/syr/Doc_01.md", "engine/x.md"):
        cats = [h.category for h in _hits_for("The reviewer reads it at the era gate.\n", tmp_path, rel)]
        assert set(cats) & _BLOCKING, rel


# The Source Registry Template's entry schema has an `Added` field ("Date and
# who/what added it") and Framework V7.4 Step 2 has each source row carry a
# discovery channel, instrument and date. Neither mandates an ISO date; the
# exemption is keyed to the column headers of the table itself.
_REGISTRY_HEADER = "| # | Source | Verification Note | Added | Discovery (channel / instrument / date) |\n|---|---|---|---|---|\n"


def _registry_hits(tmp_path, row, name="Source_Registry.md", header=_REGISTRY_HEADER):
    hits = _hits_for(f"# Source Registry\n\n{header}{row}\n", tmp_path, f"Build/worlds/jes/{name}")
    return {h.line: h.category for h in hits}


def test_source_registry_dates_in_added_and_discovery_cells_are_kept(tmp_path):
    row = "| 3 | Some Work | checked | 2026-09-29, `jes` build thread | WebSearch, 2026-09-28 |"
    for name in ("Source_Registry.md", "jes_Source_Registry.md"):
        assert _registry_hits(tmp_path, row, name).get(5, "KEEP") == "KEEP"


def test_source_registry_date_in_another_cell_is_still_flagged(tmp_path):
    row = "| 3 | Some Work | reworded on 2026-09-29 | 2026-09-29 | WebSearch |"
    assert _registry_hits(tmp_path, row).get(5) == "REWRITE"


def test_source_registry_narration_in_a_discovery_cell_is_still_flagged(tmp_path):
    row = "| 3 | Some Work | checked | 2026-09-29 | fixed after the Round 2 review, 2026-09-28 |"
    assert _registry_hits(tmp_path, row).get(5) == "REWRITE"


def test_source_registry_dates_are_kept_only_under_the_headers_of_their_own_table(tmp_path):
    header = "| # | Source | Notes | Status |\n|---|---|---|---|\n"
    assert _registry_hits(tmp_path, "| 3 | Some Work | 2026-09-29 | open |", header=header).get(5) == "REWRITE"


def test_a_registry_table_with_no_header_row_falls_back_to_the_short_cell_rule(tmp_path):
    row = "| 3 | Some Work | checked | web search, 2026-09-28 |\n"
    hits = _hits_for(row, tmp_path, "Build/worlds/jes/Source_Registry.md")
    assert {h.category for h in hits} <= {"KEEP"}
    header = "| # | Source | Notes | Status |\n|---|---|---|---|\n"
    assert _registry_hits(tmp_path, "| 3 | Some Work | web search, 2026-09-28 | open |", header=header).get(5) == "REWRITE"


def test_source_registry_exemption_needs_the_two_file_names(tmp_path):
    row = "| 3 | Some Work | checked | 2026-09-29 | WebSearch |"
    for name in ("Source_Registry_Notes.md", "Doc_02_Source_Ecology.md"):
        assert _registry_hits(tmp_path, row, name).get(5) == "REWRITE"


def test_source_registry_exemption_is_iso_date_only(tmp_path):
    prose = "The row was rewritten on 2026-09-29 after review.\n"
    assert _hits_for(prose, tmp_path, "Build/worlds/jes/Source_Registry.md")[0].category == "REWRITE"


# ---------------------------------------------------------------------------
# Generated package manifests
# ---------------------------------------------------------------------------

_MANIFEST_WITH_PROCESS_WORD = '{"files":{"records/demonstration/w.demo.dating.md":"sha256:ab"},"note":"open item on dating"}\n'


def test_generated_package_manifest_is_not_scanned(tmp_path):
    hits = _hits_for(_MANIFEST_WITH_PROCESS_WORD, tmp_path, "packages/w/2026-01-01T00-00-00Z/manifest.json")
    assert hits == []


def test_same_text_elsewhere_in_packages_is_still_scanned(tmp_path):
    hits = _hits_for(_MANIFEST_WITH_PROCESS_WORD, tmp_path, "packages/w/2026-01-01T00-00-00Z/notes.json")
    assert [h.category for h in hits] == ["ROUTE"]


def test_a_manifest_outside_packages_is_still_scanned(tmp_path):
    hits = _hits_for(_MANIFEST_WITH_PROCESS_WORD, tmp_path, "engine/manifest.json")
    assert [h.category for h in hits] == ["ROUTE"]


# ---------------------------------------------------------------------------
# The word "unresolved"
# ---------------------------------------------------------------------------

def test_unresolved_stating_a_real_uncertainty_is_not_commentary(tmp_path):
    text = (
        "Whether the death was murder remains genuinely unresolved in the historical record.\n"
        "The two strands hold that tension, unresolved, across the whole span.\n"
        "The dating of the letter is a live, unresolved scholarly dispute.\n"
    )
    assert _hits_for(text, tmp_path, "records/w/term/w.term.x.md") == []


def test_unresolved_as_a_code_identifier_is_not_commentary(tmp_path):
    text = (
        "unresolved = [c for c in citations if c not in known_source_ids]\n"
        "if unresolved:\n"
        "    return findings\n"
    )
    assert _hits_for(text, tmp_path, "engine/m3/grading.py") == []


def test_unresolved_with_an_authors_scope_or_timing_qualifier_is_still_flagged(tmp_path):
    for phrase in ("Contested, and left unresolved here on purpose.",
                   "The succession question is unresolved for now.",
                   "The reading stays unresolved pending a ruling."):
        hits = _hits_for(phrase + "\n", tmp_path, "records/w/term/w.term.x.md")
        assert [h.category for h in hits] == ["ROUTE"], phrase



# ---------------------------------------------------------------------------
# "open question" and "still open"
# ---------------------------------------------------------------------------

def test_open_question_and_still_open_stating_a_real_uncertainty_are_not_commentary(tmp_path):
    text = (
        "The authorship of the treatise is a genuinely open question among scholars.\n"
        "Whether the council met twice is still open in the sources.\n"
    )
    assert _hits_for(text, tmp_path, "records/w/term/w.term.x.md") == []


def test_open_question_and_still_open_with_an_authors_scope_or_timing_qualifier_are_still_flagged(tmp_path):
    for phrase in ("An open question for now, held until the source arrives.",
                   "This stays an open question pending a ruling.",
                   "The dating is still open for Mark.",
                   "The attribution is still open here."):
        hits = _hits_for(phrase + "\n", tmp_path, "records/w/term/w.term.x.md")
        assert [h.category for h in hits] == ["ROUTE"], phrase


def test_open_item_is_still_a_cue_on_its_own(tmp_path):
    hits = _hits_for("One open item remains on the dating.\n", tmp_path, "records/w/term/w.term.x.md")
    assert [h.category for h in hits] == ["ROUTE"]


def test_the_engine_string_round_still_open_is_not_commentary(tmp_path):
    text = 'raise HTTPException(status_code=409, detail="round still open - continue it before the next message")\n'
    assert _hits_for(text, tmp_path, "engine/api/app.py") == []


# ---------------------------------------------------------------------------
# "at the gate"
# ---------------------------------------------------------------------------

def test_a_physical_gate_is_not_an_era_gate(tmp_path):
    text = (
        "The patriarch was hanged at the gate of his own residence in 1821.\n"
        "He met a beggar at the gate of the city.\n"
    )
    assert _hits_for(text, tmp_path, "records/w/story/w.story.x.md") == []


def test_an_era_gate_and_the_freeze_are_still_flagged(tmp_path):
    for phrase in ("Checked at the Era 3 gate.", "Re-checked at the same gate.", "Held at that Freeze.", "Cleared at the Era 4 same gate.",
                   "Its start was corrected at the gate from 330 to 451.", "The check was run at that gate and cleared."):
        hits = _hits_for(phrase + "\n", tmp_path, "records/w/term/w.term.x.md")
        assert [h.category for h in hits] == ["REWRITE"], phrase


# ---------------------------------------------------------------------------
# "opens round N"
# ---------------------------------------------------------------------------

def test_a_table_round_opening_is_not_a_review_round(tmp_path):
    text = "# The round is committed - the next participant message opens round 2.\n"
    hits = _hits_for(text, tmp_path, "engine/api/table_wiring.py")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_a_review_round_is_still_flagged(tmp_path):
    hits = _hits_for("Fixed in round 2 of the review.\n", tmp_path, "records/w/term/w.term.x.md")
    assert [h.category for h in hits] == ["REWRITE"]


# ---------------------------------------------------------------------------
# Ruling-named identifiers in Python code
# ---------------------------------------------------------------------------

def test_a_ruling_named_identifier_in_python_code_is_not_commentary(tmp_path):
    text = (
        "result = run_turn(\n"
        "    r27_enforce=True, known_tradition_names=[],\n"
        ")\n"
        'assert voice_event["attempts_meta"]["r27_regenerated"] is True\n'
    )
    assert _hits_for(text, tmp_path, "engine/m4/tests/test_turn.py") == []


def test_a_ruling_named_identifier_in_a_python_comment_is_still_flagged(tmp_path):
    hits = _hits_for("x = 1  # pass r27_enforce here because of the ruling\n", tmp_path, "engine/m4/turn.py")
    assert [h.category for h in hits] == ["REWRITE"]
    hits = _hits_for("# r27_enforce is set by the ruling\n", tmp_path, "engine/m4/turn.py")
    assert [h.category for h in hits] == ["REWRITE"]


# ---------------------------------------------------------------------------
# Taxonomy tags on gravity and force names
# ---------------------------------------------------------------------------

_FORCE_RECORD = (
    "---\n"
    "record_type: force\n"
    "id: w.force.x\n"
    "name: {name}\n"
    "description: {description}\n"
    "---\n"
)


def test_a_name_line_taxonomy_tag_is_not_commentary(tmp_path):
    for name in ("Purity Movement [2A - ongoing/external]", "Divine Pedagogy [SUPPORTING - explanatory framework]",
                 '"[TENSIONAL] Council-Led Civic Authority vs. Consistorial Independence"'):
        text = _FORCE_RECORD.format(name=name, description="Plain words.")
        hits = _hits_for(text, tmp_path, "records/w/force/w.force.x.md")
        assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")], name


def test_the_same_tag_in_a_body_line_is_still_flagged(tmp_path):
    text = _FORCE_RECORD.format(name="Purity Movement [2A - ongoing/external]", description="Placed in [2A - ongoing/external] here.")
    hits = _hits_for(text, tmp_path, "records/w/force/w.force.x.md")
    assert [h.line for h in hits if h.category == "REWRITE"] == [5]


# ---------------------------------------------------------------------------
# Public status labels, file names with dates, Source Registry rows, acquisition manifests
# ---------------------------------------------------------------------------

def test_a_public_status_label_is_not_commentary(tmp_path):
    text = '   "statusWord": "Creedal question — not yet resolved",\n'
    assert _hits_for(text, tmp_path, "cic-website/atlas-v3.html") == []


def test_the_same_words_in_prose_are_still_flagged(tmp_path):
    hits = _hits_for("The dating is not yet resolved.\n", tmp_path, "records/w/term/w.term.x.md")
    assert [h.category for h in hits] == ["ROUTE"]


def test_a_date_inside_a_cited_file_name_is_not_a_dated_note(tmp_path):
    text = "The run is in `engine/m4/reports/live-table-report-witt-rzg-2026-09-19.json`.\n"
    assert not [h for h in _hits_for(text, tmp_path, "Build/worlds/w/w_Doc.md") if h.category in ("REWRITE", "ROUTE")]


def test_a_date_written_into_prose_is_still_flagged_next_to_a_file_name(tmp_path):
    text = "Changed on 2026-09-19 in `live-table-report-2026-09-19.json`.\n"
    hits = _hits_for(text, tmp_path, "records/w/term/w.term.x.md")
    assert [h.category for h in hits] == ["REWRITE"]


_REGISTRY_ROW = "| 18 | *Ordonnances* (1735 printing) | P | A | Native | — | Closes G1 | Verified against the file | Set is complete | {date} |\n"


def test_a_registry_row_date_cell_with_notes_is_provenance(tmp_path):
    row = _REGISTRY_ROW.format(date="2026-09-25 (vendored); 2026-09-29 (added to this Registry)")
    hits = _hits_for(row, tmp_path, "Build/worlds/w/Source_Registry.md")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_a_date_in_a_registry_notes_cell_is_still_flagged(tmp_path):
    row = _REGISTRY_ROW.replace("Verified against the file", "Rights re-verified 2026-09-25 against the item")
    hits = _hits_for(row.format(date="2026-09-25"), tmp_path, "Build/worlds/w/Source_Registry.md")
    assert [h.category for h in hits] == ["REWRITE"]


def test_not_yet_acquired_is_a_status_value_in_a_registry_row(tmp_path):
    row = "| 13 | Registers of the Consistory | P | D | Native | — | Not usable | NOT YET ACQUIRED, copyrighted | Open | 2026-09-15 |\n"
    hits = _hits_for(row, tmp_path, "Build/worlds/w/Source_Registry.md")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_not_yet_acquired_in_registry_prose_is_still_flagged(tmp_path):
    hits = _hits_for("Rows 13 and 15 remain Native but not yet acquired.\n", tmp_path, "Build/worlds/w/Source_Registry.md")
    assert [h.category for h in hits] == ["ROUTE"]


def test_another_cue_in_a_registry_row_is_still_flagged(tmp_path):
    row = "| 24 | Letters | P | A | Native | — | x | a PD edition has not yet been located | Open | 2026-09-15 |\n"
    hits = _hits_for(row, tmp_path, "Build/worlds/w/Source_Registry.md")
    assert [h.category for h in hits] == ["ROUTE"]


def test_a_source_acquisition_manifest_is_a_ledger(tmp_path):
    text = "**G4. Beza's own works. PARTIALLY CLOSED, 2026-09-29.** Still open: the letters.\n"
    hits = _hits_for(text, tmp_path, "Build/worlds/w/Source_Acquisition_Manifest.md")
    assert hits and all(h.category == "PROTECTED" for h in hits)
    hits = _hits_for(text, tmp_path, "Build/worlds/w/gallic_G1_Scope_and_Source_Acquisition_Manifest.md")
    assert hits and all(h.category == "PROTECTED" for h in hits)


# ---------------------------------------------------------------------------
# Registry provenance columns and verified_by fields
# ---------------------------------------------------------------------------

_LPC_ROW = "| 42 | *Acts of the Council* | P | A | Native | — | Uses | Verified against the file | {note} | {added} | {route} |\n"


def test_dates_in_the_last_two_registry_columns_are_provenance(tmp_path):
    row = _LPC_ROW.format(note="Set is complete", added="2026-09-01, `lpc` build thread", route="WebSearch / 2026-09-01")
    hits = _hits_for(row, tmp_path, "Build/worlds/lpc/Source_Registry.md")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_a_date_in_an_earlier_registry_column_is_still_flagged(tmp_path):
    row = _LPC_ROW.format(note="Rights re-verified against the archive.org item on 2026-09-05 after a second look at the title page", added="2026-09-01, `lpc` build thread", route="WebSearch / 2026-09-01")
    hits = _hits_for(row, tmp_path, "Build/worlds/lpc/Source_Registry.md")
    assert [h.category for h in hits] == ["REWRITE"]


def test_a_dated_file_name_in_an_earlier_registry_column_is_not_a_dated_note(tmp_path):
    row = _LPC_ROW.format(note="Read in `Review-Artifacts/Full_Read_2026-09-16.md`", added="2026-09-01, `lpc` build thread", route="WebSearch / 2026-09-01")
    hits = _hits_for(row, tmp_path, "Build/worlds/lpc/Source_Registry.md")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_a_verified_by_field_is_structured_provenance(tmp_path):
    text = 'sources:\n  - title: "Epistulae"\n    verified_by: "Opus adversarial review + Fable research pass, 2026-09-02"\n    rights: "pd"\n'
    hits = _hits_for(text, tmp_path, "Build/worlds/_cross-world/download-queue-seed.yaml")
    assert not [h for h in hits if h.category in ("REWRITE", "ROUTE")]


def test_the_same_words_in_a_note_field_are_still_flagged(tmp_path):
    text = 'sources:\n  - title: "Epistulae"\n    note: "Caught by adversarial review on 2026-09-02"\n'
    hits = _hits_for(text, tmp_path, "records/w/source/w.source.x.yaml")
    assert any(h.category == "REWRITE" for h in hits)


def test_a_spoken_field_describing_the_period_is_not_a_route_cue(tmp_path):
    """A voiced sentence can say a thing was 'not yet fixed' in the world's own
    time; that is history, not an open item."""
    text = ("---\nid: x.dw.a\nrecord_type: doctrinal_witness\n"
            "positions:\n- \"Apostolic writing was not yet fixed into one settled list.\"\n"
            "why: \"This build has an open item here.\"\n---\n")
    hits = {h.line for h in _hits_for(text, tmp_path, "records/x/doctrinal_witness/x.dw.a.md") if "route-cue" in h.patterns}
    lines = text.splitlines()
    assert lines.index("- \"Apostolic writing was not yet fixed into one settled list.\"") + 1 not in hits
    assert lines.index("why: \"This build has an open item here.\"") + 1 in hits


def test_a_source_locus_in_a_spoken_sources_list_is_not_a_section_ref(tmp_path):
    """A quote's sources list is a participant label; its locus names the
    section of the source, so a section sign there is the citation itself."""
    text = ("---\nid: x.quote.a\nrecord_type: quote\n"
            "sources:\n- source_id: x.source.vita\n  locus: \"SS19 - from the discourse to the brothers\"\n"
            "  license: public-domain\n"
            "- source_id: x.source.vita\n  locus: >-\n    Vita Antonii SS3 (npnf204.xml)\n---\n")
    hits = [h for h in _hits_for(text, tmp_path, "records/x/quote/x.quote.a.md") if "section-ref" in h.patterns]
    assert hits == []


def test_a_work_citation_in_a_spoken_field_is_not_a_section_ref_but_a_build_reference_is(tmp_path):
    text = ("---\nid: x.dw.a\nrecord_type: doctrinal_witness\n"
            "positions:\n- \"the war normal rather than a sign of failure (Homily XXVI SS18)\"\n"
            "- \"Christ as presently working (Vita SS80, SS84)\"\n"
            "- \"settled in SS3 of the build notes\"\n---\n")
    lines = text.splitlines()
    hits = {h.line for h in _hits_for(text, tmp_path, "records/x/doctrinal_witness/x.dw.a.md") if "section-ref" in h.patterns}
    assert lines.index("- \"the war normal rather than a sign of failure (Homily XXVI SS18)\"") + 1 not in hits
    assert lines.index("- \"Christ as presently working (Vita SS80, SS84)\"") + 1 not in hits
    assert lines.index("- \"settled in SS3 of the build notes\"") + 1 in hits


def test_json_bare_date_field_keeps(tmp_path):
    path = tmp_path / "release.json"
    path.write_text('{\n "release": {\n  "number": 1,\n  "date": "2026-11-06"\n }\n}\n', encoding="utf-8")
    hits = clc.scan_file(tmp_path, path, "cic-website")
    assert [h.category for h in hits if "2026-11-06" in h.text] in ([], ["KEEP"])


def test_a_to_do_marker_is_a_capitalised_word_only():
    # Scanned Greek read as Latin letters, or Spanish, can hold "todo" as text.
    assert not clc.ROUTE_CUES.search('"printed": "Ott dvabion cic todo ovpavodbs",')
    assert not clc.ROUTE_CUES.search("Todo el pueblo lo vio.")
    assert clc.ROUTE_CUES.search("TODO: check this line")
    assert clc.ROUTE_CUES.search("FIXME later")
