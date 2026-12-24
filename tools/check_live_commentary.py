#!/usr/bin/env python3
"""Report-only scan for review/decision commentary that has leaked into a
live or canonical surface (CLAUDE.md, "Keep the live/canonical surfaces
clean"). Never fails the build (see `main`'s fixed `return 0`) - Step 1 of
the Live-Surface-Cleanup program builds the classifier and measures it
before anything downstream (PR B's gap filing, PR C/D's actual edits)
touches a single line.

THE RULE

A live/canonical file states what the program or the record IS, now, in
plain present tense. It does not narrate who decided that, when, under
which ruling, or what a reviewer said about it along the way - that
belongs to Ministry/ (decision logs, audit trails, review rounds), to
worlds/<code>/Open_Gaps_Tracking.md (open questions), or to a waiver
(fleet-level defects not being fixed right now). A comment, docstring, or
record note is corruption exactly when it wraps a real, still-true reason
in throwaway provenance - the ruling number, the date it was decided, the
reviewer's name, the round it survived - rather than just stating the
reason.

Every line this script flags (one of the PATTERNS below matched) gets
exactly one of four verdicts:

  KEEP      - the pattern matched, but the line is already just a plain,
              present-tense statement of what the code or record does.
              A false positive of the pattern, not of the rule. Working
              docstrings and comments that happen to contain a token like
              "round" (round-trip, round number) or an incidental digit
              pair land here. Nothing to do.

  REWRITE   - a real, still-true design reason, wrapped in provenance
              (a ruling number, a Decision-Log pointer, "Mark's ruling",
              "per Mark", a reviewer's name, a review round, an ISO date
              attached to a change). The reason stays, rewritten in plain
              present tense; the who/when/entry/round moves to
              Build/Ministry/Operations/Audits/Tech-Readiness-2026-09/
              Live-Surface-Cleanup/Decision-Log.md (or the Decision-Log
              the material already belongs to).

  ROUTE     - the line records an open defect or an open question, not a
              decided, still-true fact. It moves to the owning world's
              Open_Gaps_Tracking.md, or an ACCEPTED_OPEN waiver
              (engine/m9) for a fleet-level defect not being fixed now.

  PROTECTED - never touched, regardless of what matched. See
              `is_protected` below for the exact, narrow, explained rules -
              deliberately not a baseline of accepted hits (CLAUDE.md: "how
              drift goes quiet"). A PROTECTED verdict is still reported,
              at its own file:line, so a new file drifting into one of
              these zones is visible rather than silently absorbed.

Classification order, once a line matches a pattern: PROTECTED is decided
first (path- and field-level, independent of the line's own wording).
Within an unprotected line: ROUTE if it carries an open-item cue (still
an item left for later, not yet fixed); else REWRITE if it carries a provenance cue
(the primary patterns below, besides ROUTE's own); else KEEP.

A second, narrower rule (SPOKEN_VOCAB_PATTERNS below) catches a different
failure inside records/: the project's own grading and provenance
vocabulary (a Confidence letter, a Doc_0N/SS-section citation, a
Source_Registry reference, the five-level formation_confidence vocabulary
used as a spoken predicate - "is Documented") leaking into a field
engine/m1/spoken_fields.py's own SPOKEN_FIELDS registry declares SPOKEN -
compiled into what the model actually says back to a participant, not
just into a comment. Always classifies REWRITE (never a KEEP false
positive worth carving out yet). contested_claim and honest_limit are
excluded record types: their own designed subject matter is this
project's uncertainty vocabulary, and telling that apart from a genuinely
leaked term needs a human read, not a regex.

SCOPE

engine/, cic/engine/, cic/corpus-map/, records/, worlds/ (construction
documents only - see is_protected for what "only" excludes), cic-poc/
frontend/ (source only: no node_modules, no build output, no binary
assets), cic-website/, reference/, fixtures/, packages/, canon/.

Usage:
  check_live_commentary.py                 report every hit, grouped by
                                            surface then file:line
  check_live_commentary.py --surface NAME  scan one top-level surface only
  check_live_commentary.py --json PATH     also write the full hit list as
                                            JSON (used by the test suite and
                                            by PR C/D to enumerate work)

Exit code: 0 by default, a report. With `--base REF --enforce` the scan is
limited to files a change adds or edits relative to the merge-base with REF,
and the exit code is 1 when any of those files still carries a REWRITE or
ROUTE line: a change that edits a live file also removes the commentary
already in it. KEEP and PROTECTED lines never fail the run.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import re
import io
import subprocess
import sys
import tokenize
from dataclasses import dataclass, field
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent if HERE.name == "tools" else Path.cwd()

# engine/m1/spoken_fields.py is the engine's own single declared registry of
# which record fields ever reach a participant or the model speaking to
# them - reused here rather than hand-listing spoken fields a second time
# (a second list is exactly how `story.tellable_as` and `voice_craft.*`
# fell out of sync with gate_readability's own coverage before this
# registry existed; see that module's own docstring).
sys.path.insert(0, str(REPO))
from engine.m1.spoken_fields import SPOKEN_FIELDS  # noqa: E402

# ---------------------------------------------------------------------------
# Scope: the live/canonical surfaces named in CLAUDE.md's "Keep the
# live/canonical surfaces clean", minus the ones that section itself
# excludes from this pass (records/, packages/, canon/, fixtures/ ARE in
# CLAUDE.md's list and are text-scanned here at the .md/.yaml level - the
# binary/compiled parts of packages/ and canon/ are skipped by SKIP_SUFFIXES
# below, not by excluding the whole surface).
# ---------------------------------------------------------------------------
SURFACES: dict[str, tuple[str, ...]] = {
    "engine": ("engine",),
    "cic-engine": ("cic/engine",),
    "cic-corpus-map": ("cic/corpus-map",),
    "records": ("records",),
    "worlds": ("Build/worlds",),
    "cic-poc-frontend": ("cic-poc/frontend",),
    "cic-website": ("cic-website",),
    "cft-website": ("cft-website",),
    "reference": ("Build/reference",),
    "fixtures": ("fixtures",),
    "packages": ("packages",),
    "canon": ("canon",),
    "cic-texts": ("cic/texts",),
    "cic-renderings": ("cic/renderings",),
    "sandbox": ("Sandbox",),
}

SKIP_DIR_NAMES = {"node_modules", ".git", "dist", "build", "__pycache__", ".pytest_cache"}
SKIP_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".ico", ".woff", ".woff2", ".ttf",
    ".pyc", ".lock", ".map", ".zip", ".tar", ".gz", ".pdf", ".db",
}
TEXT_SUFFIXES = {".py", ".md", ".yaml", ".yml", ".json", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".html", ".css"}

# ---------------------------------------------------------------------------
# Primary patterns - what makes a line a candidate at all.
# ---------------------------------------------------------------------------
PATTERNS: dict[str, re.Pattern[str]] = {
    "ruling-number": re.compile(r"\bR\d{2}(-[A-Z0-9]+)?\b"),
    "ruling-identifier": re.compile(r"[_a-z]_[rR]\d{2}\b|\b[rR]\d{2}_[a-z_]"),
    "entry-number": re.compile(r"\bEntry\s+\d+\b"),
    "decision-log": re.compile(r"Decision-Log"),
    "rulings-pending": re.compile(r"Rulings-Pending"),
    # "Mark's own" is also the Evangelist's ("Mark's own disputed shorter
    # ending"), so a gospel noun after it is not the project lead.
    "marks-word": re.compile(
        r"Mark'?s\s+(ruling|call|word|own\b(?!\s+(?:disputed|shorter|longer|ending|gospel|account)\b))\b",
        re.IGNORECASE,
    ),
    "per-mark": re.compile(r"\bper Mark\b"),
    "reviewer": re.compile(r"\breviewer\b", re.IGNORECASE),
    "review-round": re.compile(r"\bround\s+\d+\b", re.IGNORECASE),
    "ruled": re.compile(r"\bRULED\b"),
    "iso-date": re.compile(r"\b20\d\d-\d\d-\d\d\b"),
    "era-gate": re.compile(
        r"\bat (?:the|that) (?:Era\s+\d+\s+(?:same\s+)?|same\s+)gate\b|\bat (?:the|that) (?:Era\s+\d+\s+)?(?:same\s+)?Freeze\b|"
        r"\b(?:corrected|checked|cleared|caught|found|fixed|run|verified|held|resolved|flagged|reconciled|settled|dated|decided)\b[^.]{0,40}\bat (?:the|that) gate\b",
        re.IGNORECASE,
    ),
    # A review finding cited as the reason a line reads the way it does
    # ("Critic Finding 5 implemented here", "Review Finding 2").
    "review-finding": re.compile(r"\b(?:Critic|Review)\s+Finding\s+\d+\b"),
    # A change order named as provenance ("under the accounts change order",
    # "added by change order CO-P2-10(c)"). The governing method files use
    # "change order" as process vocabulary (see _METHOD_VOCAB). "Change Orders
    # Register" is the name of a document, cited as a pointer, not provenance.
    "change-order": re.compile(r"\b[Cc]hange[- ][Oo]rders?\b(?! [Rr]egister)|\bCO-P\d+-\d+"),
    # A pull-request or issue number as provenance ("#440's own fix",
    # "(#419, #420)", "PR #13", "by #413"). A bare "#333" is a CSS colour and
    # "#6400" a Project Gutenberg book number, so a number alone never
    # matches: it needs "PR", a possessive, a preposition or a parenthesised
    # list of such numbers.
    "pr-ref": re.compile(
        r"\bPR\s*#\d+\b|#\d{2,5}'s own\b|\b(?:by|in|via|see) #\d{3,4}\b|\(#\d{3,4}(?:,\s*#\d{3,4})+\)"
        r"|\b(?:a|the) #\d{3,4} (?:triage|fix|review|round)\b"
    ),
    # A working-branch name or a private plan-file path: session plumbing,
    # and a dead pointer anywhere but the machine that wrote it.
    "session-branch": re.compile(r"\bclaude/[a-z0-9]+(?:-[a-z0-9]+)+\b|/root/\.claude/"),
    # Who approved or directed a line, in forms "per Mark" and "Mark's
    # ruling" do not cover. "supplied by Mark" is not here: an intake
    # header's Source field names who supplied a file, by design.
    "mark-provenance": re.compile(
        r"\bMark-approved\b|\b(?:at|on) Mark's (?:direction|request|instruction)\b"
        r"|\bMark's (?:approved|standing|sign-off|OCR|direction|instruction)\b"
        r"|\b(?:confirmed|re-confirmed|accepted|approved|ruled|decided) by (?:Mark|the project lead)\b"
        r"|\bthe project lead's own call\b"
    ),
    # The build thread narrating itself.
    "builder-thread": re.compile(r"\bthis build thread\b|\bthis session's own prior turn\b|\(Mark, in session\)|\bthis step's own final report\b"),
    # A dated repair narrated in place ("(Fixed 2026-09-03: the original
    # header ...)").
    "dated-fix": re.compile(
        r"\b(?:Fixed|Corrected|Changed|Updated|Amended) (?:on )?20\d\d-\d\d-\d\d\b"
        r"|\((?:Fixed|Corrected|Changed|Updated|Amended)\s*$"
    ),
    # A line explaining itself against an earlier draft of itself.
    "earlier-version": re.compile(
        r"\b(?:an|the) earlier (?:version|draft) of this (?:docstring|comment|note|check|pattern|file|header|record|module)\b"
        r"|\bfrom an earlier draft\b|\bthe earlier version of this check\b",
        re.IGNORECASE,
    ),
}

# Builder phrasing that reached reader text on the two public sites: a
# record's own build notes copied into a story card or a tree page. Applied
# to cft-website/ and cic-website/ only (see _site_reader_text and
# _SITE_SURFACES); elsewhere these phrases are ordinary build prose.
SITE_PATTERNS: dict[str, re.Pattern[str]] = {
    "builder-phrase": re.compile(
        r"\bwhose record sits at\b|\bthat record never names\b|\bthe same province's church\b"
        r"|\bconsulted via\b|\bknown to me, not consulted\b"
        r"|\bcensus (?:row|edge|relations line)\b|\bper census\b|\btension-sibling\b|\bWho scan\b"
    ),
}

# Grading and provenance vocabulary inside a record's own SPOKEN fields
# (see SPOKEN_FIELDS below) - the project's internal evidentiary bookkeeping
# leaking into text the model actually says back to a participant, a
# different failure from PATTERNS above (which catch build/review
# narration wherever it appears). Real example found live: records/rzg/
# world_core/rzg.core.*.md's `thinness` (a declared voice-diet field,
# compiled into every rzg turn's prompt by engine/m2/builders.py) reads
# "...rests on Confidence D/E, unacquired evidence (Source_Registry.md row
# 13) - the general doctrine is Documented, but the vivid, formation-
# defining..." - three of these four patterns firing on one sentence.
# Scope note: these only apply within a spoken field, computed per-file
# below (_spoken_field_lines) - not everywhere PATTERNS above already
# scans, since e.g. "Doc_04" is an entirely normal thing for a construction
# document or a Decision-Log to cite about itself.
SPOKEN_VOCAB_PATTERNS: dict[str, re.Pattern[str]] = {
    "confidence-grade": re.compile(r"\bConfidence\s+[A-E](/[A-E])?\b"),
    "doc-ref": re.compile(r"\bDoc_0\d\b"),
    "section-ref": re.compile(r"\bSS\d+[A-Za-z]?(\.\d+)?\b|§\s?\d+"),
    "source-registry-ref": re.compile(r"\bSource_Registry\b"),
    "confidence-predicate": re.compile(
        r"\bis\s+(Documented|Widely Accepted|Dominant Modern Reconstruction|Contested|Inferential-Thin)\b"
    ),
    # Doc_04's own six-test vocabulary (Repetition/Dependency/Formation/
    # Explanatory Power/Persistence/Interaction), PASS/FAIL grading, and
    # "Cross-Check" - used as a label, a grade, or a named member of the
    # test battery, never as ordinary English. Confirmed live in
    # un-re-voiced gravity/force descriptions: records/don/gravity/
    # don.gravity.rebaptism-boundary-marking.md ("Repetition: Doc_02
    # SS1..."; "Repetition PASS...Persistence PASS...Interaction PASS"),
    # records/desert/gravity/desert.gravity.koinonia.md ("on every test -
    # repetition, dependency, formation, explanatory power - but fails the
    # Persistence test outright"), records/cappadocian/gravity/
    # cappadocian.gravity.athens-fishermen.md ("SIX-TEST SUMMARY (Doc_04
    # SS3.1): strong on Repetition...").
    #
    # Case-sensitive on the test name itself (Title-case or ALL-CAPS -
    # the two forms every real example above actually uses; plain
    # lowercase "formation"/"persistence" as ordinary English never
    # matches) and anchored to a label-position shape (an immediate
    # colon, a singular "test" noun right after the name, PASS/FAIL, a
    # grading adverb immediately before the name, a relational "is
    # with", or the literal SIX-TEST/6-of-6/all-six marker) rather than
    # a bare word match - a case-insensitive "name + tests?" rule was
    # tried first and dropped after it fired on ordinary sentences using
    # these words as plain English: "Formation tests the soul" (tests as
    # an ordinary verb, not a label - the singular/plural split below
    # excludes it: "Formation tests" (plural verb) never matches, but
    # "the Persistence test" (singular noun following the name) does),
    # and pahc's own formation_logic field, "Formation here never
    # resolves into..." (capitalised only because it is sentence-
    # initial, and matches none of the anchors below on its own).
    "six-test-vocabulary": re.compile(
        r"\b(Repetition|REPETITION|Dependency|DEPENDENCY|Formation|FORMATION|"
        r"Explanatory(?:\s+[Pp]ower)?|EXPLANATORY(?:\s+POWER)?|Persistence|PERSISTENCE|"
        r"Interaction|INTERACTION)\s*:|"
        r"\b(Repetition|REPETITION|Dependency|DEPENDENCY|Formation|FORMATION|"
        r"Explanatory(?:\s+[Pp]ower)?|EXPLANATORY(?:\s+POWER)?|Persistence|PERSISTENCE|"
        r"Interaction|INTERACTION)\s+test\b|"
        r"\b(Repetition|REPETITION|Dependency|DEPENDENCY|Formation|FORMATION|"
        r"Explanatory(?:\s+[Pp]ower)?|EXPLANATORY(?:\s+POWER)?|Persistence|PERSISTENCE|"
        r"Interaction|INTERACTION)\s*[-–]?\s*(PASS|FAIL)\b|"
        r"\b(Repetition|REPETITION|Dependency|DEPENDENCY|Formation|FORMATION|"
        r"Explanatory(?:\s+[Pp]ower)?|EXPLANATORY(?:\s+POWER)?|Persistence|PERSISTENCE|"
        r"Interaction|INTERACTION)\s+is\s+with\b|"
        r"(?i:\b(strong|moderate|weak|indirect|strong-moderate|moderate-strong)(\s+(on|for))?\s+)"
        r"(Repetition|REPETITION|Dependency|DEPENDENCY|Formation|FORMATION|"
        r"Explanatory(?:\s+[Pp]ower)?|EXPLANATORY(?:\s+POWER)?|Persistence|PERSISTENCE|"
        r"Interaction|INTERACTION)\b|"
        r"(?i:\ball six tests\b|\bsix of six\b)|\b[0-6]/6\s+tests?\b|"
        r"\bSIX-TEST\b|\bsix-test\b|\bAUTHOR-GRAVITY[\s-]RISK\b|"
        r"\bAuthor-Gravity[\s-](encumbered|risk)\b"
    ),
    "cross-check-label": re.compile(r"\bCross-Check\b"),
    # Doc_04's own three-way gravity class (Primary/Supporting/Tensional)
    # and a general "Tier N" ranking, used as a classification label
    # rather than ordinary English - anchored to a verb of classifying, a
    # "rather than" contrast between two of the three class names, or a
    # noun ("gravity"/"gravities"/"status"/"classification") the label
    # itself governs, so an ordinary sentence using "primary" or
    # "supporting" (e.g. "the primary reason," "in support of that claim")
    # never trips it. Confirmed live: don.gravity.rebaptism-boundary-
    # marking.md ("Doc_04 SS3.2: PRIMARY, 6/6 tests PASS"),
    # don.gravity.church-of-the-martyrs.md ("Confirmed PRIMARY (Doc_04
    # SS3.3, SS4)"), desert.gravity.koinonia.md ("Classified Supporting...
    # within the context Primary gravities establish"),
    # don.contested_claim.parallel-hierarchy.md ("Dependency revealing
    # Supporting rather than Primary status").
    # "(gravity 3)" - a bare parenthetical cross-reference to another
    # gravity by its own generation-order number, Doc_04's own indexing
    # convention (distinct from the Primary/Supporting/Tensional class
    # itself). Confirmed live: desert.gravity.koinonia.md ("against the
    # elder-mediated model (gravity 3)").
    "gravity-classification-label": re.compile(
        r"\b(Confirmed|[Rr]eclassified|[Cc]lassified(?:\s+as)?)\s+"
        r"(PRIMARY|Primary|SUPPORTING|Supporting|TENSIONAL|Tensional)\b|"
        r"\b(PRIMARY|SUPPORTING|TENSIONAL)\b|"
        r"\b(Primary|Supporting|Tensional)\s+(rather than|status|gravit(y|ies)|classification)\b|"
        r"\brather than\s+(Primary|Supporting|Tensional)\b|"
        r"\bTier\s+\d\b|"
        r"\(gravity\s+\d+\)"
    ),
    # All-caps section headers copied straight out of a construction
    # document's own layout - Doc_08's LAYER 1/2/3 dimensions and its own
    # named cross-references, Doc_04's SIX-TEST summary header and its own
    # classification question. Named literally, one phrase per real header
    # found live, rather than a generic "2+ capitalised words" rule: a
    # generic rule also matched a genuinely clean field on first pass -
    # pahc.core.house-church.md's own `cautions` field numbers its points
    # with short invented labels ("1) THE IGNATIUS CONCENTRATION governs
    # ...", "3) DATING HUMILITY: ...") that are this world's own editorial
    # organization, not a copied build-template header; a literal-phrase
    # list does not fire on it. Confirmed live: don.force.sustained-
    # purity-rebaptism-practice.md ("LAYER 1 -- HISTORICAL EVENT", "LAYER
    # 2 -- WORLD'S OWN EXPERIENCE", "CROSS-CELL CONNECTION (Doc_08 Section
    # 4, Connection 2)"), don.gravity.church-of-the-martyrs.md ("SIX-TEST
    # REASONING CARRIED IN FULL").
    "all-caps-section-header": re.compile(
        r"\bLAYER\s+[123]\b|"
        r"\bSIX-TEST\s+(SUMMARY|REASONING)\b|"
        r"\bCROSS-CELL\s+CONNECTION\b|"
        r"\bCONFIDENCE/GRAVITY\s+CROSS-CHECK\b|"
        r"\bWHY\s+(PRIMARY|SUPPORTING|TENSIONAL)\s+RATHER\s+THAN\s+(PRIMARY|SUPPORTING|TENSIONAL)\b|"
        r"\bINSTITUTIONAL\s+SEPARATION\s+IS\s+REAL\b"
    ),
    # Doc_08's own six-cell matrix notation - a bracketed cell code, or
    # "Cell"/"Force" immediately followed by the matrix's own <row-digit>
    # <column-letter> shape - plus a world's own source-strand/candidate-
    # pool letter ("Strand A", "Strand A-B"), the same kind of internal
    # indexing label. Confirmed live: don.force.sustained-purity-
    # rebaptism-practice.md ("Doc_08 Cell 2B, Force 2B-1"),
    # don.force.caecilianist-victory-selects-survivors.md ("Doc_08 Cell
    # 3B, Force 3B-2"), desert.gravity.koinonia.md ("no equivalent exists
    # in Strand A or C").
    "matrix-cell-code": re.compile(
        r"\bCell\s+\d[A-Z]\b|\bForce\s+\d[A-Z]-\d\b|\[\d[A-Z]\s*-\s*[a-z][a-z/]*\]|"
        r"\bStrand\s+[A-Z](-[A-Z])?\b"
    ),
    # Review/build-history narration inside a spoken field specifically -
    # a leak this project's fleet-voice bar (CLAUDE.md: no AI tells, no
    # "generic academic phrasing") already forbids on independent grounds,
    # named here because none of the patterns above catch it. "Round N" is
    # already caught project-wide by PATTERNS["review-round"] above (any
    # surface, not just spoken fields) and is not re-declared here.
    # "an earlier version"/"draft"/"assessment" is anchored to a
    # self-referential noun ("of this/the record/field/description/
    # assessment/text") specifically so it does not fire on ordinary
    # textual-tradition prose about a HISTORICAL text's own earlier
    # version - "an earlier version of the story says the well was dry"
    # is real source-critical content, not build narration, and stays
    # unmatched (no "of this"/"of the" + record-ish noun follows it).
    "build-history-language": re.compile(
        r"\bFinding\s+S\d+\b|"
        r"\ban earlier (version|draft|assessment) of (this|the) "
        r"(record|field|description|text|assessment)\b|"
        r"\bthis (build|record)'?s? own (earlier|prior|original)\b|"
        r"\boriginal assessment\b|"
        r"\bDoc_0\d\s+later\b",
        re.IGNORECASE,
    ),
}

# A line whose ENTIRE value is a bare date - `sealed_at: '2026-08-20'`,
# `- 2026-08-20` - is a structured data field (a timestamp is exactly what
# it looks like), not "a date in a comment or free-text note" (the launch
# brief's own phrasing). Found firing on canon/sealed_probes/seals.yaml's
# `sealed_at` before this exclusion; a date embedded in a longer sentence
# (a `note:` field's prose, a Python/YAML `#` comment, a Markdown
# paragraph) still matches - only the bare scalar case is excluded.
_BARE_DATE_LINE = re.compile(
    r"^\s*[-]?\s*['\"]?[\w./\[\]]*['\"]?:?\s*['\"]?20\d\d-\d\d-\d\d['\"]?,?\s*(#.*)?$"
)
# The same bare-scalar exclusion, two more structured shapes found in the
# hand-labelled sample: a Markdown metadata header ("**Date drafted:**
# 2026-07-20", one field, one value, nothing else on the line - a
# construction document's own header field, not narration), and a Python
# keyword argument carrying a machine-read date (`deadline="2026-12-14"` -
# engine/m9/enforce.py's own Waiver.deadline, "carries a deadline and an
# owner" by design, not a comment).
_BARE_DATE_HEADER_LINE = re.compile(
    r"^\s*\*\*[^*]+:?\*\*:?\s*['\"]?20\d\d-\d\d-\d\d['\"]?\s*$"
)
# Widened from the single name `deadline` to any identifier: a Python
# kwarg/attribute assignment whose value is nothing but a quoted ISO date
# (`date="2026-08-27"`, `verified_date="2026-09-01"`, `added="2026-07-14"`)
# is structured data by construction, the same reasoning `deadline=...`
# already had - the specific name was never the load-bearing part of the
# original rule, the shape was (an assignment target holding exactly a
# date, nothing else). Confirmed live in engine/'s own test fixtures and
# seed literals (`today="2026-09-15"`, `SEALED_AT = "2026-08-20"`) - no
# `Build/worlds/*/scripts/*.py` file happens to use exactly this bare
# kwarg=date shape today (their own per-row provenance dict fields carry
# a longer descriptive string alongside the date, which this rule
# correctly leaves alone; see `divergence_note` below). A kwarg whose
# value is a longer string that merely CONTAINS a date
# ("divergence_note='Reworded 2026-09-15 to fix wording'") still does not
# match - only a bare, quote-wrapped date and nothing else as the value.
_STRUCTURED_DATE_KWARG = re.compile(r"\b[a-zA-Z_][a-zA-Z0-9_]*\s*=\s*[\"']20\d\d-\d\d-\d\d[\"']")

# A Source Registry keeps a per-row date. Its Template's entry schema has an
# `Added` field ("Date and who/what added it"), and Framework V7.4 Step 2 has
# every source row carry `discovery_channel`, `discovery_instrument` and
# `discovery_date`; a world's Registry may lay those out as an `Added` column
# and a `Discovery (channel / instrument / date)` column. Neither document
# requires an ISO date, so the exemption follows the table's own header row.
# In a `Source_Registry.md` or `<code>_Source_Registry.md` table, an ISO date
# is not narration only inside a cell whose column header is `Added` or names a
# discovery or date column. Every other cell, and every other cue anywhere
# (review history in a Discovery cell included), keeps its classification.
_DATE_COLUMN_HEADER = re.compile(r"^(?:added|discover(?:y|ed)\b.*|date\b.*)$", re.IGNORECASE)
_ISO_DATE = re.compile(r"20\d\d-\d\d-\d\d")
_TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")


def _table_cells(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [c.strip() for c in body.split("|")]


def _source_registry_date_lines(raw_lines: list[str]) -> tuple[set[int], set[int]]:
    """(rows whose every ISO date sits in a column headed `Added` or a
    discovery/date column of that table's own header row, rows of a table that
    has a recognisable header row at all). A table with a header is judged by
    its columns alone; only a table with none falls back to the cell-shape rule
    below."""
    out: set[int] = set()
    with_header: set[int] = set()
    header: list[bool] | None = None
    last_header: list[bool] = []  # a table continued after a prose paragraph has no header row of its own
    for i, line in enumerate(raw_lines, start=1):
        if not line.lstrip().startswith("|"):
            header = None
            continue
        nxt = raw_lines[i] if i < len(raw_lines) else ""
        if header is None:
            if _TABLE_SEPARATOR.match(nxt):
                header = last_header = [bool(_DATE_COLUMN_HEADER.match(re.sub(r"[*`_]", "", c).strip())) for c in _table_cells(line)]
                continue
            if len(_table_cells(line)) != len(last_header):
                header = []
                continue
            header = last_header
        if _TABLE_SEPARATOR.match(line):
            continue
        if header:
            with_header.add(i)
        cells = _table_cells(line)
        dated = [n for n, cell in enumerate(cells) if _ISO_DATE.search(cell) and not _iso_date_only_in_filenames(cell)]
        if dated and all(n < len(header) and header[n] for n in dated):
            out.add(i)
    return out, with_header


# The Source Registry Template defines the `Added` column as "Date and
# who/what added it", so a builder named there ("2026-09-25, this build
# thread") is the cell's own data, as in a Library intake header's Source
# field. Rows whose every builder-thread phrase sits in an `Added` cell of a
# headed table; the phrase anywhere else in the row still counts.
_ADDED_COLUMN_HEADER = re.compile(r"^added$", re.IGNORECASE)


def _source_registry_added_by_lines(raw_lines: list[str]) -> set[int]:
    out: set[int] = set()
    header: list[bool] | None = None
    for i, line in enumerate(raw_lines, start=1):
        if not line.lstrip().startswith("|"):
            header = None
            continue
        nxt = raw_lines[i] if i < len(raw_lines) else ""
        if header is None:
            header = []
            if _TABLE_SEPARATOR.match(nxt):
                header = [bool(_ADDED_COLUMN_HEADER.match(re.sub(r"[*`_]", "", c).strip())) for c in _table_cells(line)]
            continue
        if _TABLE_SEPARATOR.match(line) or not header:
            continue
        cells = _table_cells(line)
        named = [n for n, cell in enumerate(cells) if PATTERNS["builder-thread"].search(cell)]
        if named and all(n < len(header) and header[n] for n in named):
            out.add(i)
    return out


# A markdown table row (2+ `|` cells) whose every ISO-date occurrence sits
# inside its own cell that is otherwise just a short provenance fragment -
# a bare date, or a short channel/label phrase plus a date ("web search,
# 2026-07-14", "Added 2026-07-14") - never a longer narrative sentence.
# Same reasoning as `_BARE_DATE_LINE`/`_BARE_DATE_HEADER_LINE` (a
# structured-data date, not a date embedded in prose), extended from "the
# whole line is bare" to "this one table column is bare," since a
# Source_Registry.md row packs many such columns (row #, title, confidence,
# Added, Discovery channel/date, ...) onto one physical line together with
# citations and prose that legitimately still get scanned.
#
# Deliberately scoped to a `*Source_Registry.md`-named file only, not any
# markdown table anywhere - confirmed live that a structurally identical
# short "channel, date" table cell is NOT always fine to leave alone:
# `Build/worlds/_cross-world/DOWNLOAD-QUEUE.md`'s own last column ("direct
# WebSearch verification, 2026-09-02") is hand-labelled REWRITE, since
# that file tracks a proactive, still-changing verification pass rather
# than Source_Registry.md's own permanent, never-revised "when this source
# was first vendored" record - the same distinction between a source
# record's own permanent `discovery_channel` field and a status field that
# can go stale. Confirmed live: witt/lpc/don/cappadocian's own "Added"/
# "Discovery channel/date" columns account for the large majority of each
# file's remaining iso-date hits before this exemption; a genuinely
# narrative table cell (e.g. Doc_03's own multi-hundred-word evidentiary
# cells) is never this short, so it is never wrongly swept in by this
# check even within a Source_Registry.md file itself.
# Handles both cell orderings found live: "label, then date" (witt's own
# "web search, 2026-07-14") and "date, then label" (lpc/don's own "Added"
# column: "2026-09-01, `lpc` build thread"; cappadocian's "2026-08-31,
# build thread") - the earlier version only allowed a trailing bare comma
# after the date, so it could never match the date-first convention at
# all, leaving lpc/don/cappadocian's own "Added" columns flagged even
# though they're the identical structured-provenance shape witt's own
# column already gets exempted for.
_BARE_DATE_TABLE_CELL = re.compile(
    r"^(?:[\w][\w .,'()`/-]{0,39})?,?\s*20\d\d-\d\d-\d\d\s*(?:,\s*[\w .,'()`/-]{0,59})?$"
)
_REGISTRY_DATE_CELL = re.compile(
    r"^20\d\d-\d\d-\d\d(?:\s*\([^)]{1,60}\))?(?:\s*;\s*20\d\d-\d\d-\d\d(?:\s*\([^)]{1,60}\))?)*$"
)
_SOURCE_REGISTRY_FILENAME = re.compile(r"(?i)(^|_)source_registry\.md$")
_REGISTRY_STATUS_CUE = re.compile(r"(?i)\bnot yet acquired\b")
_FILENAME_WITH_DATE = re.compile(r"[\w./-]*20\d\d-\d\d-\d\d[\w./-]*\.(?:json|md|txt|yaml|yml|html|csv)\b")
_PUBLIC_STATUS_LABEL = re.compile(r'^\s*"statusWord"\s*:')
_VERIFIED_BY_FIELD = re.compile(r"^\s*(?:-\s+)?verified_by\s*:")


# A code span holding one unbroken name (`baseline/pilot-2026-08-24`, a
# branch or tag): the date is part of the name.
_CODE_SPAN_WITH_DATE = re.compile(r"`(?=[^`\s]*[^`\s\d-])[^`\s]*20\d\d-\d\d-\d\d[^`\s]*`")


def _iso_date_only_in_filenames(line: str) -> bool:
    """True when every ISO date on the line sits inside a file name
    (`live-table-report-witt-rzg-2026-09-19.json`) or a one-name code span:
    the date is part of the name being cited, not a date written into
    prose."""
    line = _CODE_SPAN_WITH_DATE.sub("", line)
    return not re.search(r"20\d\d-\d\d-\d\d", _FILENAME_WITH_DATE.sub("", line))


# On a line of Python code (not a comment or docstring), a string literal
# that is one unbroken token holding a date ("2026-10-29",
# "cue-draw-2026-10-29") is a working value: a random-draw salt, a label, or
# a date passed to the code under test. Changing it changes behavior. A date
# inside a literal with spaces is prose and still counts.
_DATE_VALUE_LITERAL = re.compile(r"""(?P<q>["'])[\w.:/-]*20\d\d-\d\d-\d\d[\w.:/-]*(?P=q)""")


def _iso_date_only_in_value_literals(line: str) -> bool:
    return not re.search(r"20\d\d-\d\d-\d\d", _DATE_VALUE_LITERAL.sub("", line))


def _iso_date_is_bare_table_provenance(line: str, in_source_registry_file: bool) -> bool:
    if not in_source_registry_file or line.count("|") < 2:
        return False
    cells = line.strip().strip("|").split("|")
    found_any_date = False
    for index, cell in enumerate(cells):
        if re.search(r"20\d\d-\d\d-\d\d", cell):
            found_any_date = True
            in_provenance_columns = index >= len(cells) - 2
            if not (in_provenance_columns or _iso_date_only_in_filenames(cell) or _BARE_DATE_TABLE_CELL.match(cell.strip()) or _REGISTRY_DATE_CELL.match(cell.strip())):
                return False
    return found_any_date

# Cues that mark a line as an open defect or open question rather than a
# decided, still-true fact - ROUTE, whether or not the line also carries one
# of the PATTERNS above. Checked directly in scan_file's own `matched`
# computation (not only inside classify_line) so a line naming an open item
# in plain prose - no ruling number, no date, nothing else PATTERNS would
# catch - still gets flagged. Found live in cic/corpus-map/: entries that
# say a cross-check "has not yet been done" or a claim is "flagged for
# Mark" carry no other pattern at all and were being silently skipped.
# The words "unresolved", "open question" and "still open" alone are not cues. Each
# states a real uncertainty in a source or a tension a world holds, and "unresolved" and
# "still open" are also code terms in engine/. Each is a cue only with a qualifier that
# marks the author's own scope or timing ("unresolved here", "open question for now").
ROUTE_CUES = re.compile(
    # A to-do marker is written in capitals. Lower-case "todo" is ordinary
    # text in held sources (Spanish "todo", scanned Greek read as Latin letters).
    r"\b((?-i:TODO|FIXME)\b|open question (here|for now|pending|on purpose|until|for (Mark|the project lead))|"
    r"open gap|open item|not yet (resolved|fixed|answered|acquired|vendored)|flagged for a future round|"
    r"unresolved (here|for now|pending|on purpose|until)|"
    r"still pending|still open (here|for now|pending|until|for (Mark|the project lead))|"
    r"follow-?up (item|work|needed)|known (gap|issue|defect)|"
    r"needs? (a )?follow-?up|needing (a )?ruling|flagged for (Mark|the project lead)|"
    r"worth reconsidering|has not yet been (?:\w+ly )?(?:re-)?(?:assessed|opened|tested|checked|verified|run|reviewed|built|done|confirmed|"
    r"conducted|acquired|resolved|fixed|written|drafted|added|decided|located|found|read|asked|performed|"
    r"sought|sent|tried|extended|vendored|collated|answered|settled|ruled|filed|wired|registered|updated|"
    r"recorded|identified|traced|compared|measured|audited|completed|started|scored|approved|supplied)\b|"
    r"has not yet done\b)",
    re.IGNORECASE,
)

# A "round" hit that is not a review round (round-trip, round number, round
# up/down, a round object) - keeps review-round from over-firing on ordinary
# engineering prose.
NON_REVIEW_ROUND = re.compile(r"\bround[\s-]?(trip|number|up|down|robin|off)\b|\bopens? round \d+\b", re.IGNORECASE)

# A "reviewer" hit that names a generic or hypothetical third party, not this
# project's own review process - "an external reviewer" (a donor-facing ask
# to introduce one), "a reviewer checking only for X" (an illustrative
# worked example of what a reader might miss). Confirmed live in
# cic-website/support.html:127 and Build/reference/Project-Reference/
# CiC_Cleaning_Pattern_Log.md (lines 35, 69, 151, 203, 305): every one of
# these begins with an indefinite article or "external"/"academic" right
# before "reviewer", where a genuine provenance citation instead names the
# reviewer as a definite, specific party ("the reviewer's own note", "per
# reviewer").
GENERIC_REVIEWER = re.compile(r"\b(a|an|external|academic)\s+reviewer\b", re.IGNORECASE)

# A "ruling-number" hit that is actually a Source Registry row ID (this
# project's own vendored-source catalog, records/*/source/*.md's `external_
# ids.witt_source_registry_row` and its prose citations - "Source Registry
# R45", "Source Registry row 62", "the Iserloh row (R76)") rather than a
# project ruling. Confirmed live across records/witt/story/*.md and
# records/witt/source/*.md. Line-level, not per-occurrence: once a line
# names the Source Registry or a row, every R-number on that same line is
# read in that context.
#
# Also matches a bare "Registry" word - not just the literal "Source
# Registry" phrase above - but only when an R-number sits close by (within
# ~50 characters), not merely present anywhere on the line: Build/worlds/
# construction documents cite their own world's registry by shorter forms
# the literal phrase misses entirely - "**Registry cross-reference:** R2,
# Native, Primary" (witt), "**Registry:** R1, R2, R12" (a field label
# alone) - each confirmed live and never itself the project ruling-
# tracking vocabulary (Decision-Log/RULED/Mark's-ruling/per-Mark, every one
# of which stays its own separate pattern above). The proximity bound is
# for this bare-"Registry" case specifically, not the literal-phrase case
# above: a line can genuinely discuss "its own Registry list for that
# entry" and separately cite an unrelated R-number as a real project
# ruling many words later in the same sentence (Build/reference/method/
# CiC_Record_Native_World_Build_Process_V1.9.md:627's "guards and redirects
# (R11)" - R11 there is this project's own rule-citation convention, not a
# registry row - confirmed live, and the reason a bracket/parenthesis-
# wrapped bare R-number was tried and dropped as its own separate
# exemption: that shape alone does not reliably distinguish the two). The
# literal "Source Registry" phrase above stays unconditional (no proximity
# bound) as it always was - confirmed live that it and its cited R-number
# can sit far apart in the same long sentence (witt_Source_Registry.md:9's
# own apparatus prose, witt.source.marburg-articles.md:29's "the Reformed
# side's own account is R57 (Excluded)... (Source Registry row 56...)" -
# tightening that established, unconditional case to the same 50-character
# bound broke it).
# `Registry(?!\.yaml)`: excludes `cic/texts/REGISTRY.yaml` - this
# project's vendored-source rights/apparatus file, a different registry
# than the world's own Source Registry this exemption is about. Confirmed
# live: Build/reference/method/CiC_Record_Native_World_Build_Process_
# V1.9.md:619 cites `cic/texts/REGISTRY.yaml` and, separately in the same
# sentence, "(R33)" - a genuine project ruling in this same document's own
# established "(R##)" citation convention (R11, R13, R19 nearby), not a
# registry row; the bare coincidence of "REGISTRY.yaml" sitting within 50
# characters of it must not suppress a real ruling citation.
SOURCE_REGISTRY_REF = re.compile(
    r"Source\s+Registry|Registry(?!\.yaml)\b.{0,50}?R\d+|R\d+.{0,50}?\bRegistry(?!\.yaml)\b|"
    r"\brow\b.{0,10}R\d+|R\d+.{0,10}\brow\b",
    re.IGNORECASE,
)

# A change-history cue: the line isn't just naming a ruling or a date, it's
# narrating that something was found, corrected, or reconfirmed - the whole
# surrounding paragraph is that narration, even where the other sentences in
# it cite process artifacts in shapes PATTERNS above misses entirely (a
# "Doc_10" single-digit citation, a "Round1" with no space, an "OG-15" gap
# ID). Confirmed live: records/witt/voice_craft/witt.voice.craft.md's own
# "CORRECTION (go-live adversarial review, Round 1 re-confirmation pass,
# ...)" paragraphs. CORRECTION/BLOCKING stay case-sensitive, same reasoning
# as the "ruled" pattern above (all-caps is the heading convention; a bare
# lowercase "correction" or "blocking" is ordinary engineering prose, not a
# change-history marker) - the multi-word phrases are safe case-insensitive.
# "caught by" is a cue only when what does the catching is part of the
# build's own process: a gerund ("caught by re-running the gates"), a code
# span, or a process word within the next few ("caught by the cross-check",
# "caught by two prior rounds"). Ordinary English and the sources' own
# subjects ("caught by evil powers", "caught by the horns", "caught by the
# OCR") are not project history.
_CAUGHT_BY_PROCESS = (
    r"\bcaught by(?:\s+(?:`|(?:\w+ly\s+)?[\w-]+ing\b|hand\b|eye\b|accident\b|anything\b|any of\b)"
    r"|(?=(?:\s+[\w'`-]+){0,3}?[\s(]+(?:rounds?\b|review|re-?(?:run|check|test|verif|read)|gates?\b|gate_"
    r"|checker|checks?\b|checklist|cross-check|audit|pass\b|CI\b|tests?\b|validator|lint|build\b|build-"
    r"|grep|session|independent|adversarial|document|pipeline|runtime|measurement|drafting|consistency"
    r"|tier\b|verification|truncation|agent\b|clause\b|one,?\s+plus\b)))"
)
CHANGE_HISTORY_CUES = re.compile(
    rf"\bCORRECTION\b|\bBLOCKING\b|(?i:{_CAUGHT_BY_PROCESS}|\badversarial review\b|\bre-?confirmations?\b)"
)
# Registered as a primary pattern too, so the triggering line itself is
# tagged "change-history-cue" in the report; scan_file separately widens
# the flag to the rest of the trigger's own paragraph (tagged
# "change-history-block") for lines that carry no pattern of their own.
PATTERNS["change-history-cue"] = CHANGE_HISTORY_CUES

# ---------------------------------------------------------------------------
# PROTECTED - narrow, explained rules. No baseline file: see module
# docstring on why a baseline would let drift go quiet.
# ---------------------------------------------------------------------------

# Schema-defined source-provenance fields (Build/reference/Redesign-Spec/
# Artifact-1-Record-Schema.md §4, record type `source`: "author, work,
# edition, rights_status, attribution_status, discovery channel, external
# ids") plus `channel` (the equivalent field on `search_record` - verified
# against records/pahc/search_record/*.md, e.g. `channel: "vendored-corpus
# survey (cic/texts), 2026-08-21"`: a real ISO date that is the record's
# own provenance data, not commentary). Matched by YAML key name only -
# whatever value a record legitimately puts there (an ISO date, "per the
# corpus registry", a discovery description) is data this script was never
# asked to touch.
PROTECTED_RECORD_FIELDS = {
    "author", "work", "edition", "rights_status", "attribution_status",
    "discovery_channel", "external_ids", "channel",
}
# Quote text and modern_rendering (CLAUDE.md's own two named exceptions,
# repeated in the launch brief): the exact translated/rendered words a
# world speaks are not commentary, however they happen to scan.
PROTECTED_CONTENT_FIELDS = {"modern_rendering"}

_YAML_KEY = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")


def _front_matter_field_lines(text: str) -> tuple[dict[str, set[int]], str | None]:
    """Every top-level YAML front-matter key's own line-number set (the key
    line plus its indented/blank continuation lines - a multi-line scalar
    or block), and the record's `record_type` value. Shared groundwork for
    both PROTECTED field detection and spoken-field detection below, so the
    block-tracking logic (what counts as "still this field's value") is
    written and gets it right exactly once."""
    lines = text.splitlines()
    end = _yaml_frontmatter_end(lines)
    if end is None:
        return {}, None
    record_type = None
    for ln in lines[1:end]:
        m = re.match(r"^record_type:\s*(\S+)\s*$", ln.strip())
        if m:
            record_type = m.group(1)
            break
    fields: dict[str, set[int]] = {}
    active_field: str | None = None
    active_indent = -1
    for i in range(1, end + 1):
        line = lines[i - 1] if i <= len(lines) else ""
        m = _YAML_KEY.match(line)
        if m and len(m.group(1)) == 0:
            key = m.group(2)
            active_field, active_indent = key, 0
            fields.setdefault(key, set()).add(i)
            continue
        if active_field is not None:
            if line.strip() == "" or (len(line) - len(line.lstrip(" ")) > active_indent) or line.startswith("- "):
                fields[active_field].add(i)
            else:
                active_field, active_indent = None, -1
    return fields, record_type


def _protected_record_field_lines(field_lines: dict[str, set[int]], record_type: str | None) -> set[int]:
    """Line numbers under a protected field's key or value block (a
    multi-line scalar, or a `text:` field while inside a `record_type:
    quote` file)."""
    protected: set[int] = set()
    is_quote = record_type == "quote"
    for key, key_lines in field_lines.items():
        if key in PROTECTED_RECORD_FIELDS or key in PROTECTED_CONTENT_FIELDS or (is_quote and key == "text"):
            protected |= key_lines
    return protected


# contested_claim and honest_limit exist specifically to hold this
# project's own uncertainty/confidence vocabulary as their designed
# subject matter (CLAUDE.md's formation_confidence taxonomy; honest_limit
# models "our record does not answer this" as data) - the addendum that
# asked for SPOKEN_VOCAB_PATTERNS names both explicitly as staying
# untouched by the new patterns, the same way historical content whose
# subject IS a ruling stays out of PATTERNS' own ruling/RULED scan above.
# Telling a record's own designed epistemic-limit language apart from a
# genuinely leaked project vocabulary term needs a human read, not a
# regex - out of scope for this report-only classifier.
_SPOKEN_VOCAB_EXCLUDED_RECORD_TYPES = {"contested_claim", "honest_limit"}


def _spoken_field_lines(field_lines: dict[str, set[int]], record_type: str | None) -> set[int]:
    """Line numbers under a field SPOKEN_FIELDS declares spoken for this
    record type (any role - instruction, voice-diet, evidence-head,
    participant-label all reach a participant or the model one way or
    another) - where SPOKEN_VOCAB_PATTERNS is worth checking at all."""
    if record_type in _SPOKEN_VOCAB_EXCLUDED_RECORD_TYPES:
        return set()
    spoken_names = set(SPOKEN_FIELDS.get(record_type, {}))
    if not spoken_names:
        return set()
    lines: set[int] = set()
    for key, key_lines in field_lines.items():
        if key in spoken_names:
            lines |= key_lines
    return lines


# A source citation names a work and the section of it a record draws on
# ("Vita SS74", "Homily XXVI SS18", "Praktikos prologue SS8"). Inside a
# spoken field it is evidence, not build indexing; section-ref is for
# references into this project's own documents.
_SOURCE_CITATION = re.compile(
    r"\b[A-Z][A-Za-z]*(?:\s+[A-Z][A-Za-z]*)*(?:\s+(?:[IVXLC]+|prologue))?"
    r"\s+(?:SS\d+[A-Za-z]?(?:\.\d+)?|§\s?\d+)(?:,\s*(?:SS\d+[A-Za-z]?|§\s?\d+))*"
)


def _locus_lines(text: str) -> set[int]:
    """Front-matter lines holding a nested `locus:` value: the line that
    names where in its source a record's material sits, and its folded
    continuation lines. A locus is a section reference by design."""
    lines = text.splitlines()
    end = _yaml_frontmatter_end(lines)
    if end is None:
        return set()
    found: set[int] = set()
    locus_indent = None
    for i in range(1, end + 1):
        line = lines[i - 1] if i <= len(lines) else ""
        indent = len(line) - len(line.lstrip(" "))
        if locus_indent is not None:
            if line.strip() and indent > locus_indent:
                found.add(i)
                continue
            locus_indent = None
        m = _YAML_KEY.match(line)
        if m and m.group(2) == "locus" and len(m.group(1)) > 0:
            found.add(i)
            locus_indent = len(m.group(1))
    return found


def _paragraph_lines(lines: list[str], line_no: int) -> list[int]:
    """1-indexed line numbers of the blank-line-delimited paragraph
    containing `line_no` (a plain text/Markdown paragraph, or a
    Python/YAML comment block treated the same way - the line-numbering
    scheme this whole scanner already uses)."""
    n = len(lines)
    start = line_no
    while start > 1 and lines[start - 2].strip() != "":
        start -= 1
    end = line_no
    while end < n and lines[end].strip() != "":
        end += 1
    return list(range(start, end + 1))


def _yaml_frontmatter_end(lines: list[str]) -> int | None:
    """1-indexed line number of the closing `---` of a YAML front-matter
    block starting at line 1, or None if the file has no such block (no
    opening `---` at line 1, or no closing `---` found anywhere below it).
    Factored out of `_source_record_body_lines` (which used to derive this
    inline) so `_front_matter_field_lines` and the change-history widening
    in `scan_file` share the exact same detection rather than each
    re-deriving it."""
    if not lines or lines[0].strip() != "---":
        return None
    return next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)


def _source_record_body_lines(text: str, record_type: str | None) -> set[int]:
    """Every line after a `record_type: source` record's own closing
    front-matter delimiter - its own apparatus prose, where a Source
    Registry row ID (an R-number) is that record's own subject matter, the
    same reason PROTECTED_RECORD_FIELDS already excludes its `author`/
    `discovery_channel`/etc. front-matter fields, extended to the body a
    source record writes about itself (e.g. records/witt/source/
    witt.source.marburg-articles.md's own "is R57 (Excluded)")."""
    if record_type != "source":
        return set()
    lines = text.splitlines()
    end = _yaml_frontmatter_end(lines)
    if end is None:
        return set()
    return set(range(end + 2, len(lines) + 1))


def _yaml_scalar_block_lines(field_lines: dict[str, set[int]], line_no: int) -> list[int]:
    """Widen a change-history cue found inside a YAML front-matter block to
    just the lines of the single top-level key whose value contains it
    (`field_lines`, as `_front_matter_field_lines` already computes it),
    instead of `_paragraph_lines`' blank-line-delimited paragraph.

    Front matter typically has NO blank lines between sibling top-level
    keys at all (`id:`, `world_id:`, `confidence:`, ...), so a cue inside
    one field's value (e.g. a `divergence_note: >` block, or a `rights_
    status:` sentence mentioning "adversarial review") used to sweep every
    unrelated sibling key into the same flagged "paragraph" - the entire
    front-matter block, all the way to the next real blank line or EOF.
    Confirmed live: records/lpc/source/lpc.source.hartel-cyprian-opera-
    omnia-csel3-standing-reference.md's `rights_status` sentence naming
    "Doc_01's own nine adversarial review rounds" used to flood all 20
    sibling front-matter lines (id, world_id, schema_version, sources,
    relations, ...) as REWRITE.

    A genuine multi-line scalar value stays widened together as one unit:
    its continuation lines are indented (or blank, while still inside the
    block), so they never match `_YAML_KEY`'s own top-level (zero-indent)
    shape and so never act as a sibling-key boundary - only the next real
    top-level key, a blank line, or the closing `---`/EOF ends the block,
    exactly as `_front_matter_field_lines` already tracks it.

    Falls back to widening to just `line_no` itself when the cue line
    isn't inside any recognized top-level key's own block - the front-
    matter delimiter lines themselves, or a line before the first key -
    since there is no sibling field to protect against there anyway."""
    for key_lines in field_lines.values():
        if line_no in key_lines:
            return sorted(key_lines)
    return [line_no]


_REVIEW_DOC_FILENAME_KEYWORDS = (
    "review",
    "spotcheck",
    "checkpoint",
    "unused_source_verification",
    # Five more found once the survey widened past its original sample,
    # each individually confirmed real by reading the file: "audit"
    # (_cross-world's CiC_Cross_System_Consistency_Audit), "verification"
    # (pahc's Independent_Verification and ...B7_Verification, also covers
    # "unused_source_verification" above as a substring), "coverage_check"
    # (gallic's B1a_B1b_Coverage_Check), "transcripts" (pahc's own
    # LiveDeepInterview transcripts), "boundary_testing"/"boundarytesting"
    # (ijc's Boundary_Testing_Record, pahc's own BoundaryTesting - two
    # spellings, both found live), "livetest" (hal's Phase5_LiveTest_*_
    # RoundN transcripts), "validation_documentation" (desert's Doc09c
    # Validation Documentation - deliberately the full compound, not bare
    # "validation", so a real numbered construction document like a
    # world's own Doc_09c_Validation_Layer.md - genuinely cleanable, not a
    # review artifact - stays unmatched).
    #
    # A batch review's own suggestion to also add a bare "finding" keyword
    # and a blanket `Analysis/` directory rule was tried and dropped: the
    # files with such names were found to hold still-open
    # construction-thread narrative (an active DRAFT's own
    # round-by-round disposition tracking), not a frozen review record -
    # confirming that "Finding"/"Analysis" in a name does not reliably
    # distinguish the two the way the keywords above do.
    "audit",
    "verification",
    "coverage_check",
    "transcripts",
    "boundary_testing",
    "boundarytesting",
    "livetest",
    "validation_documentation",
)
# "zellcheck" alone, as a plain substring, does not match
# "ZellFinalCheck.md" (witt) - "final" sits between "zell" and "check".
# A separate regex catches both "ZellCheck" and "ZellFinalCheck".
_ZELL_CHECK_RE = re.compile(r"(?i)zell\w*check")


def _is_review_doc(rel: Path) -> bool:
    """worlds/<code>/... review documents (CLAUDE.md places reviews under
    worlds/ by design). A dedicated `Review-Artifacts/` directory (alx,
    cappadocian, don, grkap, ...), or a loose file in the world's own root
    whose name signals it's an independent verification pass on an
    already-drafted document - every real naming convention found on disk
    so far, each individually confirmed real by reading the file, not
    guessed from the name alone: "Review" (desert, gallic, hal, ...),
    "SpotCheck" (gallic, witt), "Critic_Checkpoint...Simulated"
    (cappadocian), "Unused_Source_Verification" (cappadocian), "ZellCheck"/
    "ZellFinalCheck" (witt, a per-person-named check pass, same function
    as a review round), plus the keywords named above. All of these are
    the review's own evidentiary record of what a document said or a
    search found at the time of that check, not expected to track the
    corrected live text afterward - the same reason a `Review-Artifacts/`
    file is protected."""
    parts = rel.parts
    if len(parts) < 4 or parts[0] != "Build" or parts[1] != "worlds":
        return False
    if "Review-Artifacts" in parts:
        return True
    name = parts[-1].lower()
    return any(keyword in name for keyword in _REVIEW_DOC_FILENAME_KEYWORDS) or bool(_ZELL_CHECK_RE.search(name))


_BUILD_LEDGER_FILENAME = re.compile(r"(?i)(^needs-ruling\.md$|_superseded_claims\.md$|_claims_register\.md$|(^|_)source_acquisition_manifest\.md$)")


def _is_build_ledger(rel: Path) -> bool:
    """A ledger-shaped file functioning the same way Open_Gaps_Tracking.md
    and a `*_Decision_Log.md` do (an append-only record cited by other
    documents rather than restated) under a different name - same
    reasoning as `_is_gaps_ledger`/`_is_decision_log`, for two sibling
    shapes each confirmed by reading the file's own stated content:
    `NEEDS-RULING.md` (`_cross-world`'s own open-items ledger, structurally
    identical to Open_Gaps_Tracking.md) and a Doc_0X `*_Superseded_
    Claims.md` companion ("Entries record what was claimed, what is wrong
    with it, and which review round established that" - a dedicated
    correction-history record for one document, the same role a Decision
    Log plays for a whole world). A `*_Claims_Register.md` is the third
    sibling: its `claim` column must hold each claim's normalised text
    exactly as `engine.m10.cli claims` derives it from the deliverables
    (Build/reference/L4-Templates/Claims_Register_Template.md), so a
    claim taken from a document's protected status section arrives with
    that section's dates and round numbers and cannot be reworded in the
    register. Scanning any of these for the same patterns a construction
    document is held to would flag their own required, designed shape as
    leaked commentary.

    Deliberately does NOT include a generic `*_LEDGER.md` suffix - tried
    for `CAPPADOCIAN_BUILD_LEDGER.md` (a batch review's own suggestion)
    and dropped: the existing hand-labelled sample already carries
    counter-evidence at `CAPPADOCIAN_BUILD_LEDGER.md:463`, a genuine
    still-open verification note, not designed ledger content - unlike
    NEEDS-RULING.md/Superseded-Claims, this file mixes real narrative in
    with its ledger entries and cannot be blanket-exempted."""
    parts = rel.parts
    if len(parts) < 3 or parts[0] != "Build" or parts[1] != "worlds":
        return False
    return bool(_BUILD_LEDGER_FILENAME.search(parts[-1]))


def _is_world_build_dir(rel: Path) -> bool:
    parts = rel.parts
    return len(parts) >= 4 and parts[0] == "Build" and parts[1] == "worlds" and parts[3] == "build"


def _is_gaps_ledger(rel: Path) -> bool:
    """worlds/<code>/Open_Gaps_Tracking.md is the destination CLAUDE.md's
    own gap-tracking rule names for ROUTE findings, not a construction
    document itself - append-only, numbered, and explicitly expected to
    "cite subject + date" on every entry (CLAUDE.md, "Track gaps and
    exceptions explicitly"). Scanning it would flag the ledger's own
    required shape as if it were leaked commentary."""
    parts = rel.parts
    return len(parts) >= 3 and parts[0] == "Build" and parts[1] == "worlds" and parts[-1] == "Open_Gaps_Tracking.md"


_DECISION_LOG_FILENAME = re.compile(r"(?i)decision[-_]log\.md$")


def _is_decision_log(rel: Path) -> bool:
    """A per-world (or fleet-level) decision log under Build/worlds/ - e.g.
    lpc_Decision_Log.md, CiC_W7_Decision_Log.md, LIBRARY-DECISION-LOG.md.
    Same reasoning as _is_gaps_ledger, just for a sibling kind of ledger:
    confirmed live against lpc_Decision_Log.md's own header ("This log
    holds project-lead decisions, escalation resolutions, and revision
    rationale for this world's build, so the construction documents
    themselves stay clean, substantive content") - the file exists
    specifically so dated, review-round, project-lead-attributed history
    doesn't have to live in the construction documents it explains. Not a
    construction document itself, so scanning it for the same patterns a
    construction document is held to would flag its own required shape as
    leaked commentary, the same mistake _is_gaps_ledger already guards
    against for the gaps ledger."""
    parts = rel.parts
    return len(parts) >= 3 and parts[0] == "Build" and parts[1] == "worlds" and bool(_DECISION_LOG_FILENAME.search(parts[-1]))


# Historical content whose own subject matter is a ruling/verdict, not this
# project's: named explicitly rather than pattern-matched, per the launch
# brief ("historical content where 'ruling', 'verdict' etc. are the subject
# matter"). Verified against the actual text (cic-website/tree/donatism.html,
# cic-website/traditions/donatism.html): a communion narrating "the verdict
# went against them" at the real Council of Carthage, 411 - not a project
# review round.
PROTECTED_HISTORICAL_FILES = {
    "cft-website/tree/donatism.html",
    "cic-website/traditions/donatism.html",
}

# records/WORLDS_REGISTRY_LOG.md is not leaked commentary - it is already
# the registry's own designated decision-log, deliberately pulled out of
# worlds.yaml for exactly this reason (its own header: "The provenance,
# rulings, and decision history that used to live as inline comments
# inside records/worlds.yaml. Moved out 2026-09-01... this file holds why
# it says what it says"). Treating its own contents as a fresh finding
# would ask this program to rewrite the very file CLAUDE.md's own rule
# describes decision logs as belonging in.
PROTECTED_REGISTRY_LOG = "records/WORLDS_REGISTRY_LOG.md"


def _is_doc_construction_file(rel: Path) -> bool:
    """Any .md file under Build/worlds/<code>/ - the canonical per-world
    construction documents and their siblings (Source_Registry.md,
    Representative Phase/Ecology/Validation/Construction-Notes/Identity-
    Decision files, Force/Story Index, Claims/Superseded-Claims Register,
    Coverage-Check, Scope-and-Source-Acquisition-Manifest, ...) CLAUDE.md
    names under "Keep the live/canonical surfaces clean".

    This was originally filename-gated to bare Doc_0[1-9]_*.md, on the
    documented grounds that alx/don/ijc/lpc/rzg/syr share that filename
    shape but hal/gallic/witt/cappadocian's own world-prefixed variants
    (hal_Doc_01_..., gallic_Doc07_..., witt_Doc_01_...,
    cappadocian_Doc_01_...) don't, and extending the filename match there
    would have been guessing rather than verifying. That guess is no
    longer needed: six independent verification passes (one per
    Build/worlds/ batch in the 2026-09-26 fleet-wide narrative cleanup),
    each re-implementing this function's own protected-lines algorithm
    and diffing it against every real hit by hand before touching
    anything, confirmed the identical load-bearing Status-header/tail
    pattern in every prefixed-naming world surveyed (hal, gallic, witt,
    cappadocian, pahc's own CiC_W1_Doc0N_..._FINAL.md, desert's own
    CiC_W3_Doc01_...md) AND in every one of the sibling document types
    named above, none of which share a single fixed filename shape either.
    Given that much independent confirmation that filename was never the
    right signal, this now protects by content alone (the header-field and
    tail-heading checks below, both already narrow and independently
    verified clean by that same survey) across every file the surface
    covers, rather than maintaining a filename allowlist that a seventh
    world would just as easily miss again."""
    parts = rel.parts
    return (
        len(parts) >= 4
        and parts[0] == "Build"
        and parts[1] == "worlds"
        and rel.suffix == ".md"
    )


# A bold field-label opening a line, e.g. "**Status:**", "**Produced
# at:**", "**World file-code (provisional):**" - deliberately narrow
# (letters/digits/space/parens/hyphen only between the asterisks and the
# colon) so it does NOT match a header's own free-prose disclosure
# paragraphs, which use full sentences and so carry an apostrophe, a
# comma, or other punctuation this class excludes - e.g. ijc Doc_04's
# "**Note on this document's own place in this project's methodology:**"
# or ijc Doc_05's "**Writing-From-Inside note, stated accurately:**".
# Those stay flagged like any other prose; only a genuine short
# field-name line is protected.
_DOC_HEADER_FIELD_RE = re.compile(r"^\*\*([A-Z][\w /()\-]*):\*\*")

# A label the punctuation filter above lets through (no comma or
# apostrophe) but that is still a changelog entry, not a metadata field -
# found once _is_doc_construction_file's scope widened past the bare
# Doc_0X sample it was tuned against: "**Revision 2 (2026-07-09):**"/
# "**Revision 3...**" (pahc, literal numbered changelog entries -
# "Revision history:" itself, naming no number, is a real field and stays
# protected), "**Schema note:**" (gallic, opens "This claim was made
# falsely twice before it was true..."), "**Filename note:**" (don),
# "**Terminology note carried forward from this drafting pass:**"
# (desert), "**Note on...:**" (ijc - the punctuation filter's own worked
# example in the comment above was itself a false negative for a label
# with no internal comma).
_DOC_HEADER_FIELD_NARRATIVE_LABEL_RE = re.compile(
    r"(?i)^(revision\s+\d|schema note|filename note|terminology note\b|note on\b|correction\b|addendum\b)"
)

# Any heading (## or deeper) that starts or continues this project's own
# tail administrative block - every wording actually found across the
# surveyed sample: "Open Items and Handoff" (alx), "Handoff and Open
# Items" (don), "Open items carried forward [to later steps]" (ijc/witt/
# rzg), "Open Issues Flagged for Downstream Documents" (hal-style),
# "Document Log" / "Document log" (gallic, witt, lpc - where the
# disagreement log and escalation check actually live, one heading after
# "Open Items"), "Disposition" / "Review and Disposition" / "Overall
# Disposition" (ijc, hal, rzg, lpc, don). A document with none of these
# headings (lpc's Doc_08, syr's Doc_09) matches nothing here - correctly:
# there is no tail block to protect.
#
# Anchored to where the heading's own title starts (after an optional
# leading number/"Section N"/"Part N" and an optional "Overall"/"Final"/
# "General") or ends - not a bare substring search anywhere in the
# heading. An unanchored version, tuned against the bare Doc_0X sample,
# over-matched once applied fleet-wide: a heading merely *mentioning* one
# of these words mid-title - "## 4. Deeper Dynamic Encounter Validation
# Exchange (addresses Open Item 8)" (syr), "## ADDENDUM (2026-07-19,
# System Hub) - the Facilitator-handoff mechanism now exists" (pahc),
# "## 5. Overall Disposition (REWRITTEN per independent review)" (don) -
# is not itself a tail section, and hid real body narrative underneath it
# ("Correction made during revision after Round 1 review..." in syr's
# case).
# Three more synonyms found once the survey above widened past its
# original alx/don/ijc/lpc/rzg/syr sample, each individually confirmed
# real by reading the file, not guessed from the name alone: "Revision
# Log" (witt/hal, cappadocian, syr, lpc's Representative Phase docs and
# lpc_World_Profile's own "World Profile Completion Status" heading -
# the same disagreement-log/escalation content "Document Log" already
# names, under this world-family's own preferred wording instead),
# "Document Status" (hal's own Facilitation Brief), "Completion
# Certification"/"Completion Status" (witt Doc_08's "Doc_08 Completion
# Certification", lpc's "World Profile Completion Status"), "Open
# Questions" (a third variant alongside "Open Items"/"Open Issues"), and
# "Revision Triggers" as a closing phrase (cappadocian/desert's "Open
# Questions, Revision Triggers, and Decisions Requiring the Project Lead").
#
# "Coverage limits" was tried (witt_Doc_03_Lexicon_Candidate_List.md's own
# "## 12. Coverage limits" heading) and dropped: unlike the headings above,
# that section is not administrative tail-tracking at all - it is real,
# load-bearing audit-finding content woven into the document's own
# argument ("The audit found the Papacy at Rome item and four more items
# making the same 'in full' overclaim..." at line 732), the same genre as
# a Doc_08 "Discipline N" section, which this checker never protects. A
# batch review's own framing ("witt Doc_03's own dated coverage-limits
# section... a checker gap") assumed this without reading the section;
# reading it shows the opposite.
_HEADING_NUMBERING_PREFIX_RE = re.compile(
    r"(?i)^(?:\d+(?:\.\d+)*\.?\s+|section\s+\d+\s*[-—:]\s*|part\s+\d+\s*[-—:]\s*)"
)
_DOC_TAIL_HEADING_START_RE = re.compile(
    r"(?i)^(?:overall\s+|final\s+|general\s+)?(?:open items?|open issues?|open questions?|"
    r"handoff|document log|document status|disposition|review and disposition|"
    r"revision log|completion status|completion certification)\b"
)
_DOC_TAIL_HEADING_END_RE = re.compile(
    r"(?i)(?:open items?|open issues?|open questions?|handoff|document log|document status|"
    r"disposition|revision log|completion status|completion certification|"
    r"revision triggers)$"
)


def _is_doc_tail_heading(heading_text: str) -> bool:
    stripped = _HEADING_NUMBERING_PREFIX_RE.sub("", heading_text).strip()
    return bool(_DOC_TAIL_HEADING_START_RE.match(stripped) or _DOC_TAIL_HEADING_END_RE.search(stripped))


# The labels a per-section identification block carries, read off every
# such block in the fleet (Doc_07's "Section 1 — Document Identity and
# Confirmed Inputs", Doc_08/Doc_09's "Section 1 — World Identification",
# the World Profile's "Section 1 — World Identity", a Phase 6 brief's own
# header block): the world's name and code, the Representative's name, the
# builder or branch, when it was produced, and any date or upstream-
# document version ("Doc_08 completion date", "Date of World Profile
# completion", "Doc_02 (Source Ecology) version this analysis draws
# from"). Nothing else. Templates across the fleet use the same bold-label
# shape for analytical content fields too - "Temporal scope", "Primary
# sources of authority", "Register derivation", "Strand attribution",
# "What external scholarly review should focus on", a lexicon entry's
# "Ecological Function", a story's "Tier justification" - often two or
# more in a row straight after a heading. Those are the document's
# substance, not its metadata, and stay scanned like any other prose.
_SECTION_METADATA_LABEL_RE = re.compile(
    r"(?i)^(?:world name\b|world code$|representative name$|builder$|branch$|produced$|"
    r"template version$|.*\b(?:date|version)\b)"
)


def _post_heading_header_field_lines(lines: list[str]) -> set[int]:
    """A per-section metadata block: a run of `_DOC_HEADER_FIELD_RE` lines
    (tolerating one blank line between siblings, matching this repo's own
    convention of one blank line between fields) starting right after a
    heading (## or deeper), carrying at least 2 fields whose label is
    identification/provenance metadata (`_SECTION_METADATA_LABEL_RE`) -
    the same header-field convention `_doc_construction_protected_lines`'s
    own top-of-file scan already protects, repeated after a LATER section
    heading rather than only at the document's very top. Example:
    witt_Doc_08_Forces_Document.md's "## 1. Section 1 — World
    Identification", followed by World name/World code/Representative
    name/Doc_08 completion date/Builder/Doc_02 version/Doc_04 version,
    well past the top header's first `---`.

    Only the metadata-labelled lines in the run are protected; a content
    field sitting in the same run (a World Profile's "Temporal scope" or
    "Community character" between its "World code" and "Builder") is not.
    A run is walked past such content fields, not stopped at them, since
    the World Profile template puts its Builder/Date fields after them.

    At least 2 metadata fields are required: a single field-shaped bold
    lead ("**What it is not:**", "**Registry cross-reference:**") is never
    a metadata block on its own."""
    heading_re = re.compile(r"^(#{2,})\s+(.*)$")
    protected: set[int] = set()
    n = len(lines)
    for i, line in enumerate(lines):
        if not heading_re.match(line):
            continue
        j = i + 1
        metadata_run: list[int] = []
        blanks_in_a_row = 0
        while j < n and blanks_in_a_row <= 1:
            stripped = lines[j].strip()
            if stripped == "":
                blanks_in_a_row += 1
                j += 1
                continue
            field_match = _DOC_HEADER_FIELD_RE.match(lines[j])
            if field_match and not _DOC_HEADER_FIELD_NARRATIVE_LABEL_RE.match(field_match.group(1)):
                if _SECTION_METADATA_LABEL_RE.match(field_match.group(1).strip()):
                    metadata_run.append(j)
                blanks_in_a_row = 0
                j += 1
                continue
            break
        if len(metadata_run) >= 2:
            protected.update(idx + 1 for idx in metadata_run)
    return protected


def _doc_construction_protected_lines(rel: Path, text: str) -> set[int]:
    """Line numbers of a Doc_0[1-9] construction document's own inline
    review-status tracking - decided directly with Mark: this is
    load-bearing build-cycle pipeline state (`cic-build-cycle`, CLAUDE.md's
    "Scaling the build"), not narrative drift to be cleaned, and a fuller
    companion-file migration of it is a separate, later project, not this
    one. Survey of 8+ files across alx/don/ijc/lpc/rzg/syr, multiple Doc
    numbers, found no single fixed heading and no fixed two-field header,
    so this protects at line/heading level rather than by a blanket file
    or whole-header-block skip - any other narrative in the same file (a
    header's own free-prose disclosure paragraph, a mid-document aside)
    stays flagged exactly as before:

    1. A header metadata line matching _DOC_HEADER_FIELD_RE, plus that
       field's own continuation lines. This repo's actual convention is
       one field per single, often very long, physical line; continuation
       handling is defensive, for a field that does wrap. A run stops at
       the next field-label line, a blank line, or a `---` divider.
       Bounded to before the file's first `---` divider (found within the
       first 40 lines - every surveyed file has one there) or, failing
       that, a defensive 15-line cap.
    2. The tail administrative block: any heading (## or deeper) matching
       _is_doc_tail_heading, protected to the next heading of the same or
       shallower level, or EOF. Two such headings in a row (an "Open
       Items" section immediately followed by a separate "Document Log"
       holding the disagreement log and escalation check - the actual
       gallic Doc_07 shape) each start their own run, so both are
       covered.
    3. A per-section metadata block later in the document (see
       _post_heading_header_field_lines) - the same header-field
       convention as (1), repeated right after a later heading rather than
       only at the document's own top, found live in witt Doc_08's own
       "## 1. Section 1 — World Identification" block (its own completion-
       date/version fields, well past the top header's first `---`).
    """
    if not _is_doc_construction_file(rel):
        return set()

    lines = text.splitlines()
    protected: set[int] = set()
    protected |= _post_heading_header_field_lines(lines)

    # 1. Header metadata fields (plus continuation lines).
    header_end = next(
        (i for i, line in enumerate(lines[:40]) if line.strip() == "---"),
        min(15, len(lines)),
    )
    i = 0
    while i < header_end:
        field_match = _DOC_HEADER_FIELD_RE.match(lines[i])
        if field_match and not _DOC_HEADER_FIELD_NARRATIVE_LABEL_RE.match(field_match.group(1)):
            protected.add(i + 1)
            # Continuation lines, for a field whose value wraps - this
            # repo's actual convention is one field per single (often very
            # long) physical line, so this rarely if ever fires; it stops
            # at a blank line, a `---` divider, OR any line starting with
            # "**" - not only one matching the narrow field-label shape.
            # That second check matters: a header's own free-prose
            # disclosure paragraph also opens with a bold lead (e.g. ijc
            # Doc_04's "**Note on this document's own place in this
            # project's methodology:**"), and must end this field's run
            # rather than being swept into it - it gets its own, separate
            # (and correctly negative) test against the field-label regex
            # on the next outer iteration.
            j = i + 1
            while (
                j < header_end
                and lines[j].strip() not in ("", "---")
                and not lines[j].lstrip().startswith("**")
            ):
                protected.add(j + 1)
                j += 1
            i = j
        else:
            i += 1

    # 2. Tail administrative block(s), heading-keyword driven.
    heading_re = re.compile(r"^(#{2,})\s+(.*)$")
    headings = []  # (0-indexed line, level, heading text)
    for idx, line in enumerate(lines):
        m = heading_re.match(line)
        if m:
            headings.append((idx, len(m.group(1)), m.group(2)))

    for pos, (idx, level, htext) in enumerate(headings):
        if not _is_doc_tail_heading(htext):
            continue
        end = len(lines)
        for idx2, level2, _ in headings[pos + 1:]:
            if level2 <= level:
                end = idx2
                break
        for k in range(idx, end):
            protected.add(k + 1)

    return protected


def _is_engine_report(rel: Path) -> bool:
    """engine/<module>/reports/ - committed battery-run output (JSON
    snapshots of records fed through a gate battery), not authored
    commentary. A "locus"/"rights_status" value inside one of these files
    is a copy of whatever the source record itself says, verbatim - the
    real finding, if any, lives in the record, not the report. The launch
    brief says so explicitly for the Step 2 edit pass ("leave them
    untouched, and list them in the PR body as a question for Mark");
    this scan applies the same treatment rather than double-counting the
    same text once as a record finding and once as a report artifact."""
    parts = rel.parts
    return len(parts) >= 3 and parts[0] == "engine" and "reports" in parts


# ---------------------------------------------------------------------------
# The Library (cic/texts/). A vendored edition is source text, never scanned:
# its wording is the source's own, whatever it says. Only its intake header
# (cic/texts/INTAKE.md section 4) is ours, so only the header is scanned. The
# header names who supplied a file and when by design, so a date there is
# data, not provenance. README.md, AUTHORS.md and STRUCTURE.md are generated
# from REGISTRY.yaml by cic/engine/texts_registry.py: a find there is a find
# in REGISTRY.yaml, reported once, at its source. REGISTRY.yaml's own `notes`
# values are append-only by that file's declared policy ("a historical record
# of what was known then"), so they are PROTECTED and reported, not blocking;
# its header comments and every other field are scanned.
# ---------------------------------------------------------------------------
LIBRARY_ROOT = "cic/texts/"
LIBRARY_GENERATED_FILES = {"cic/texts/README.md", "cic/texts/AUTHORS.md", "cic/texts/STRUCTURE.md"}
LIBRARY_REGISTRY = "cic/texts/REGISTRY.yaml"
LIBRARY_EDITION_SUFFIXES = {".txt"}
# An intake header is a few kilobytes; a vendored edition can be hundreds of
# megabytes, and only its header is read.
LIBRARY_HEADER_BYTES = 256 * 1024
_HEADER_RULE = re.compile(r"^\s*_{10,}\s*$")


def _is_library_edition(rel: Path) -> bool:
    return rel.as_posix().startswith(LIBRARY_ROOT) and rel.suffix in LIBRARY_EDITION_SUFFIXES


def _library_header_end(lines: list[str]) -> int:
    """Number of leading lines that make up a vendored edition's intake
    header. The older boxed form opens with a rule of underscores and ends at
    the next one, however long it runs. The current form ends at its `---`.
    With neither in the first 120 lines, the header is the leading block up
    to the first blank line."""
    first = next((i for i, line in enumerate(lines) if line.strip()), None)
    if first is not None and _HEADER_RULE.match(lines[first]):
        for i in range(first + 1, len(lines)):
            if _HEADER_RULE.match(lines[i]):
                return i
        return len(lines)
    for i, line in enumerate(lines[:120]):
        if line.strip() == "---":
            return i
    for i, line in enumerate(lines[:40]):
        if not line.strip():
            return i
    return min(len(lines), 40)


_REGISTRY_FREE_TEXT_KEY = re.compile(r"^(\s*)(?:- )?(?:notes|evidence|supplied_by|date_added):")


def _registry_notes_lines(lines: list[str]) -> set[int]:
    """1-based lines of REGISTRY.yaml's free-text values: each entry's
    `notes`, `supplied_by` and `date_added` (who supplied the file, and when)
    and each apparatus mapping's `evidence` (the schema's own record of what
    was checked against the file, and when), key line included, up
    to the next line indented no deeper than the key."""
    out: set[int] = set()
    key_indent = None
    for i, line in enumerate(lines, start=1):
        indent = len(line) - len(line.lstrip())
        if key_indent is not None:
            if not line.strip() or indent > key_indent:
                out.add(i)
                continue
            key_indent = None
        m = _REGISTRY_FREE_TEXT_KEY.match(line)
        if m:
            # `- date_added:` opens an entry: the key itself sits two columns in.
            key_indent = len(m.group(1)) + (2 if line.lstrip().startswith("- ") else 0)
            out.add(i)
    return out


def is_protected(rel: Path, line_no: int, protected_field_lines: set[int]) -> bool:
    rel_s = rel.as_posix()
    if rel_s in LIBRARY_GENERATED_FILES:
        return True
    if rel_s == "fixtures/seeded_defects.yaml":
        return True
    if rel_s == PROTECTED_REGISTRY_LOG:
        return True
    if rel_s in PROTECTED_HISTORICAL_FILES:
        return True
    if (
        _is_review_doc(rel)
        or _is_world_build_dir(rel)
        or _is_gaps_ledger(rel)
        or _is_decision_log(rel)
        or _is_build_ledger(rel)
        or _is_engine_report(rel)
    ):
        return True
    if line_no in protected_field_lines:
        return True
    return False


# ---------------------------------------------------------------------------
# Classification
# ---------------------------------------------------------------------------

@dataclass
class Hit:
    surface: str
    path: str
    line: int
    category: str
    patterns: list[str] = field(default_factory=list)
    text: str = ""

    def row(self) -> str:
        return f"{self.path}:{self.line}:{self.category} ({','.join(self.patterns)})"


def _route_cue(line: str, in_source_registry_file: bool = False) -> bool:
    """ROUTE_CUES, except where the wording is the line's own subject: a
    public status label (`"statusWord": "Creedal question - not yet
    resolved"`) and the acquisition-status value in a Source Registry table
    row (`NOT YET ACQUIRED`)."""
    if _PUBLIC_STATUS_LABEL.match(line):
        return False
    if not ROUTE_CUES.search(line):
        return False
    if in_source_registry_file and line.lstrip().startswith("|"):
        return bool(ROUTE_CUES.search(_REGISTRY_STATUS_CUE.sub("", line)))
    return True


def classify_line(
    line: str,
    matched: list[str],
    in_source_record_body: bool = False,
    in_source_registry_file: bool = False,
    date_in_provenance_cell: bool = False,
    table_has_header: bool = False,
    date_is_code_value: bool = False,
) -> str:
    if _route_cue(line, in_source_registry_file):
        return "ROUTE"
    real_matches = [
        name for name in matched
        if not (name == "review-round" and NON_REVIEW_ROUND.search(line))
        and not (name == "reviewer" and GENERIC_REVIEWER.search(line))
        and not (name == "change-history-cue" and _VERIFIED_BY_FIELD.match(line))
        and not (
            name == "ruling-number"
            and (in_source_record_body or SOURCE_REGISTRY_REF.search(line))
        )
        and not (
            name == "iso-date"
            and (
                _BARE_DATE_LINE.match(line)
                or _BARE_DATE_HEADER_LINE.match(line)
                or _STRUCTURED_DATE_KWARG.search(line)
                or date_is_code_value
                or date_in_provenance_cell
                or _iso_date_only_in_filenames(line)
                or _VERIFIED_BY_FIELD.match(line)
                or _iso_date_is_bare_table_provenance(line, in_source_registry_file and not table_has_header)
            )
        )
    ]
    if real_matches:
        return "REWRITE"
    return "KEEP"


# ---------------------------------------------------------------------------
# The build gates (engine/m10) name the process vocabulary they detect, and
# the review-file header fixes the field names "Reviewer model" and "Drafter
# model". Those code lines and header fields are the subject of the code, not
# narration. The rule is narrow: only these three cases, nothing broader.
# ---------------------------------------------------------------------------
_GATE_MODULE = re.compile(r"^engine/m10/[^/]+\.py$")
_GATE_TEST_MODULE = re.compile(r"^engine/m10/tests/[^/]+\.py$")
_GATE_KEEP_PATTERNS = {"reviewer", "route-cue"}
_REVIEW_HEADER_FIELD = re.compile(r"^\s*(?:Reviewer|Drafter) (?:model|agent)\s*:")


def _markdown_fenced_lines(lines: list[str]) -> set[int]:
    """Lines inside a fenced code block of a Markdown file: commands and
    literal output, where a date is part of a name (`git checkout
    baseline/pilot-2026-08-24`)."""
    out: set[int] = set()
    inside = False
    for i, line in enumerate(lines, start=1):
        if line.lstrip().startswith("```"):
            inside = not inside
            continue
        if inside:
            out.add(i)
    return out


def _python_code_lines(text: str) -> set[int]:
    """Line numbers that hold code: a token other than a comment or a bare
    string statement (a docstring), and no comment on the line."""
    code: set[int] = set()
    commented: set[int] = set()
    previous = tokenize.NEWLINE
    tokens = []
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return set()
    structural = {tokenize.NEWLINE, tokenize.NL, tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER}
    for index, tok in enumerate(tokens):
        if tok.type == tokenize.COMMENT:
            commented.add(tok.start[0])
        elif tok.type in structural:
            pass
        else:
            following = next((t for t in tokens[index + 1 :] if t.type not in (tokenize.COMMENT, tokenize.NL)), None)
            bare_string = (
                tok.type == tokenize.STRING
                and previous in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.NL)
                and following is not None
                and following.type in (tokenize.NEWLINE, tokenize.ENDMARKER)
            )
            if not bare_string:
                code.update(range(tok.start[0], tok.end[0] + 1))
        if tok.type not in (tokenize.COMMENT, tokenize.NL):
            previous = tok.type
    return code - commented


def _gate_vocabulary_category(rel: Path, line: str, matched: list[str], category: str, code_lines: set[int], line_no: int) -> str:
    rel_s = rel.as_posix()
    if category not in BLOCKING_CATEGORIES:
        return category
    if rel.suffix == ".md" and _REVIEW_HEADER_FIELD.match(line):
        return "KEEP"
    if line_no in code_lines:
        if _GATE_MODULE.match(rel_s) and set(matched) <= _GATE_KEEP_PATTERNS:
            return "KEEP"
        if _GATE_TEST_MODULE.match(rel_s):
            return "PROTECTED"
    return category


# ---------------------------------------------------------------------------
# The governing method files describe the review process, so words such as
# reviewer, round, route and era gate are their subject, not narration. In
# those files (and only there) a REWRITE or ROUTE hit is KEEP when every
# matched pattern is process vocabulary and the line has neither a history
# shape nor a status cue. Dates, ruling numbers, decision-log pointers and
# provenance attributions are untouched and still flagged.
# ---------------------------------------------------------------------------
_METHOD_DOC = re.compile(
    r"^Build/reference/(?:method/(?:CiC_Record_Native_World_Build_Process_V[\d.]+|CiC_World_Build_Completion_Standard_V[\d.]+|CiC_Adversarial_Review_Standard_Practice)\.md"
    r"|method/skills/[^/]+/SKILL\.md|L4-Templates/[^/]+\.md)$"
)
_METHOD_VOCAB = {
    "reviewer", "review-round", "era-gate", "route-cue", "change-history-cue", "change-history-block", "marks-word",
    "change-order",
}
_METHOD_HISTORY = re.compile(
    r"^\s*[-*]?\s*\**Round\s+\d+\**\s*[:(]"
    r"|\bround\s+\d+\s+(?:found|caught|flagged|named)\b"
    r"|\b(?:previously|formerly|no longer|used to|was changed|were changed|earlier (?:draft|version)s?)\b",
    re.I,
)
_METHOD_STATUS = re.compile(
    r"\b(?:TODO|FIXME|not yet (?:resolved|fixed|answered|acquired)|still (?:pending|open)"
    r"|known (?:gap|issue|defect)|has not yet (?:been|done))\b",
    re.I,
)
_MARKS_ROLE = re.compile(r"\bMark'?s\s+(?:word|call)\b", re.I)
# "Change order" is kept only in wording that states the policy ("a change to a
# frozen item is a named change order") or heads a section on it. Any other use
# is still flagged, and so is policy wording that also cites a change order by
# id or number, points at a particular one, or says what one did.
_CHANGE_ORDER_POLICY = re.compile(
    r"\bnamed\b[^.]{0,30}\bchange[- ]orders?\b"
    r"|\bchanges?\b[^.]{0,60}\b(?:is|are|needs?)\b[^.]{0,30}\bchange[- ]orders?\b"
    r"|\b(?:without|needs?|only by)\s+an?\s+change[- ]order\b"
    r"|^\s*#+\s.*\bchange[- ]orders\b"
    r"|^\s*(?:\d+\.\s+)?\*\*change[- ]orders\.\*\*"
    r"|\bchange-order decisions\b"
    r"|\blogged in\b[^.]*\bas \"change order: ",
    re.I,
)
_CHANGE_ORDER_PROVENANCE = re.compile(
    r"\bCO-[A-Z0-9]"
    r"|\bchange[- ]orders?\s+(?:no\.?\s*|#)?\d"
    r"|\b(?:by|following|in|per|since|under)\s+(?:the|this|that)\s+(?!named\b)(?:[\w'-]+\s+){0,3}change[- ]orders?\b"
    r"|\b(?:was|were|been)\s+(?:added|adopted|amended|changed|corrected|fixed|introduced|moved|removed|replaced|revised|reworded|updated)\b"
    r"(?:(?!\b(?:needs?|only|without)\b)[^.]){0,60}\bchange[- ]orders?\b",
    re.I,
)


def _method_vocabulary_category(rel: Path, line: str, matched: list[str], category: str) -> str:
    if category not in BLOCKING_CATEGORIES or not _METHOD_DOC.match(rel.as_posix()):
        return category
    if not set(matched) <= _METHOD_VOCAB:
        return category
    if "marks-word" in matched and not _MARKS_ROLE.search(line):
        return category
    if "change-order" in matched and (
        not _CHANGE_ORDER_POLICY.search(line) or _CHANGE_ORDER_PROVENANCE.search(line)
    ):
        return category
    if _METHOD_HISTORY.search(line) or _METHOD_STATUS.search(line):
        return category
    return "KEEP"


# A package's manifest.json is generated output: a list of file paths and hashes
# that `engine.m2.cli build` writes. Its text is record ids, never prose, so a
# process word inside a record id (a file named ...-unresolved.md) is not commentary,
# and rewording cannot remove it without renaming the record.
_PACKAGE_MANIFEST = re.compile(r"^packages/[^/]+/[^/]+/manifest\.json$")


def is_generated_manifest(rel: Path) -> bool:
    return bool(_PACKAGE_MANIFEST.match(rel.as_posix()))


_NAME_LINE = re.compile(r"^\s*(?:-\s+)?name:")
_TAXONOMY_TAG = r"\[(?:PRIMARY|SUPPORTING|TENSIONAL|[1-3][AB](?:-\d+)?)\b[^\]]*\]"
_LEADING_NAME_TAG = re.compile(r"(?<=[:\s\"'])" + _TAXONOMY_TAG + r"\s*")
_TRAILING_NAME_TAG = re.compile(r"\s*" + _TAXONOMY_TAG + r"(?=[\"']?\s*$)")


def _without_name_taxonomy_tag(line: str) -> str:
    """A gravity or force record's `name:` ends in (or, in two rzg records,
    starts with) a bracketed build tag such as [2A - ongoing/external] or
    [PRIMARY]. engine.prose.strip_name_taxonomy_tag removes it before the
    name reaches the compiled prompt or a citation card, so the tag itself
    is not participant-facing text."""
    if not _NAME_LINE.match(line):
        return line
    return _TRAILING_NAME_TAG.sub("", _LEADING_NAME_TAG.sub("", line, count=1), count=1)


# ---------------------------------------------------------------------------
# The two public sites. Reader text there must not carry a record id
# (ijc.force.leo-rejects-canon-28) or a census id (alexandria-catechetical):
# both are build plumbing, and a reader meets them only when a record's
# build note has leaked into a card or a page. Ids are legitimate inside
# markup and data plumbing, so the scan reads a line with its HTML tags,
# its id-like key/value pairs and its paths and URLs taken out first.
# ---------------------------------------------------------------------------
_SITE_ROOTS = ("cft-website/", "cic-website/")
_SITE_ID_KEY = re.compile(
    r"(?i)^(?:id|ids|slug|key|src|href|url|file|path|from|to|target|source|record|records|world|worlds|code|"
    r"census|parent|children|ref|refs|image|audio|node|nodes|edge|edges|link|links)$|^_"
    r"|(?:Id|_id|Ids|_ids|Url|_url|Path|_path|File|_file|Src|Key|_key)$"
)
_SITE_STRING = re.compile(r'"(?:[^"\\]|\\.)*"')
_SITE_KEY_GAP = re.compile(r"^\s*:\s*$")
_SITE_TAG = re.compile(r"<[^>]*>")
_SITE_PATH = re.compile(r"\S*(?:/|\.(?:html|json|mp3|ogg|wav|md|mjs|js|css|png|jpe?g|svg|webp|yaml))\S*")
_SLUG_CACHE: dict[str, re.Pattern[str] | None] = {}


def _is_site_file(rel: Path) -> bool:
    """A page or data file on one of the two public sites. A stylesheet has
    no reader text."""
    return rel.as_posix().startswith(_SITE_ROOTS) and rel.suffix != ".css"


def _site_reader_text(line: str) -> str:
    """The line as a reader would read it. HTML tags go (attributes are
    markup). The double-quoted string literals are walked left to right, so a
    `","` between two array items is never mistaken for a string: a key goes,
    the value of an id-like key (_SITE_ID_KEY, or any key starting `_`) goes,
    and a string with no space in it goes (a key or a bare identifier,
    "toldWithin": "roman-church-gregorian"). Then paths and URLs go."""
    text = _SITE_TAG.sub(" ", line)
    parts: list[str] = []
    pos = 0
    key = None
    key_end = -1
    for m in _SITE_STRING.finditer(text):
        parts.append(text[pos:m.start()])
        pos = m.end()
        content = m.group(0)[1:-1]
        if text[m.end():].lstrip().startswith(":"):
            key, key_end = content, m.end()
            continue
        value_of = key if key is not None and _SITE_KEY_GAP.match(text[key_end:m.start()]) else None
        if value_of is not None and _SITE_ID_KEY.search(value_of):
            continue
        if not re.search(r"\s", content):
            continue
        parts.append(" " + content + " ")
    parts.append(text[pos:])
    return _SITE_PATH.sub(" ", "".join(parts))


def _slug_pattern() -> re.Pattern[str] | None:
    """Record ids (<world code>.<type>.<name>, the world codes read from
    records/) and every hyphenated census id (cic-website/data/
    world-census.json's movements)."""
    key = str(REPO)
    if key not in _SLUG_CACHE:
        alternatives = []
        codes = _world_codes()
        if codes:
            alternatives.append(r"(?:%s)\.[a-z_]+\.[a-z0-9][a-z0-9-]*[a-z0-9]" % "|".join(map(re.escape, codes)))
        census = REPO / CENSUS_PATH
        try:
            movements = json.loads(census.read_text(encoding="utf-8")).get("movements", [])
        except (OSError, ValueError, AttributeError):
            movements = []
        ids = sorted({m.get("id") for m in movements if isinstance(m, dict) and "-" in str(m.get("id", ""))}, key=len, reverse=True)
        if ids:
            alternatives.append("|".join(map(re.escape, ids)))
        _SLUG_CACHE[key] = re.compile(r"(?<![\w.-])(?:%s)(?![\w-])" % "|".join(alternatives)) if alternatives else None
    return _SLUG_CACHE[key]


def _world_codes() -> list[str]:
    """The world codes: records/'s subdirectories, on disk and in git's tree.
    A sparse checkout (CI's) holds only the worlds a change edits, so the
    disk alone can miss some."""
    records = REPO / "records"
    names: set[str] = set()
    if records.is_dir():
        names.update(d.name for d in records.iterdir() if d.is_dir())
    try:
        out = subprocess.run(["git", "ls-tree", "-d", "--name-only", "HEAD", "records/"],
                             cwd=REPO, capture_output=True, text=True, check=True).stdout
        names.update(Path(line).name for line in out.splitlines() if line.strip())
    except (OSError, subprocess.CalledProcessError):
        pass
    return sorted(n for n in names if n != "worlds")


# Files the scan reads beyond the ones a change edits: the census ids the
# site rule looks for, and every file an ACCEPTED_OPEN waiver names (so a
# stale waiver is caught). CI's sparse checkout adds these (--sparse-paths).
CENSUS_PATH = "cic-website/data/world-census.json"


def sparse_paths() -> list[str]:
    paths = {CENSUS_PATH}
    for waiver in ACCEPTED_OPEN:
        paths.update(waiver.paths)
    return sorted("/" + p for p in paths)


def _site_slug(reader: str) -> bool:
    pattern = _slug_pattern()
    return bool(pattern and pattern.search(reader))


# ---------------------------------------------------------------------------
# Text the program or a template writes out, not a note about the file: an
# open-item cue on a Python code line (a string the program prints, such as
# a paste-ready stub with a TODO slot for its reader to fill), and, in a
# Build/reference template, a section heading or a bracketed placeholder
# ("### Open Items Carried Forward", "[... If testing has not yet been
# conducted, write PENDING ...]"). Only a bare open-item cue is excused; any
# provenance pattern on the same line still counts. A Python comment or
# docstring is never a code line (_python_code_lines).
# ---------------------------------------------------------------------------
_TEMPLATE_DOC = re.compile(r"^Build/reference/.*Template[^/]*\.md$")
_MD_HEADING = re.compile(r"^#{1,6}\s")


def _is_template(rel: Path) -> bool:
    return bool(_TEMPLATE_DOC.match(rel.as_posix()))


_MD_LINK_OR_BOX = re.compile(r"\[[^\]]*\]\([^)]*\)|\[[ xX]\]|`[^`]*`|\\\[")


def _template_placeholder_lines(lines: list[str]) -> set[int]:
    """Headings, and lines inside a bracketed placeholder ([...], possibly
    over several lines). Links, checkboxes, code spans and escaped brackets
    are not placeholders, and a placeholder never runs past a heading, a
    blank line or a `---` rule."""
    out: set[int] = set()
    depth = 0
    for i, line in enumerate(lines, start=1):
        if _MD_HEADING.match(line):
            out.add(i)
            depth = 0
            continue
        if not line.strip() or line.strip() == "---":
            depth = 0
            continue
        bare = _MD_LINK_OR_BOX.sub("", line)
        opened = depth > 0 or "[" in bare
        depth = max(0, depth + bare.count("[") - bare.count("]"))
        if opened:
            out.add(i)
    return out


def _placeholder_category(matched: list[str], category: str, written_out: bool) -> str:
    if category == "ROUTE" and written_out and set(matched) == {"route-cue"}:
        return "KEEP"
    return category


# ---------------------------------------------------------------------------
# ACCEPTED_OPEN waivers (CLAUDE.md, "Track gaps and exceptions explicitly"):
# known lines on a live surface that are not being fixed right now, each with
# the open item or the change that owns it. A waived line is reported as
# WAIVED and never fails a run. A waiver that no longer matches any line
# fails every --enforce run until it is removed, so a waiver cannot outlive
# the defect it names. Keep each match narrow: the field and the wording.
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Waiver:
    key: str
    paths: tuple[str, ...]  # repo-relative paths or fnmatch patterns
    match: re.Pattern[str]  # applied to the line's own text
    owner: str


ACCEPTED_OPEN: tuple[Waiver, ...] = (
    Waiver(
        "story-source-notes",
        ("cft-website/index.html", "cic-website/data/world-census.json"),
        re.compile(r'^\s*"note":.*\b(?:consulted via|known to me, not consulted)\b'),
        "Church Family Tree Open-Gaps 280: the story source notes record real sourcing limits; "
        "their wording waits on Mark.",
    ),
    Waiver(
        "census-builder-wording",
        ("cft-website/index.html", "cic-website/data/world-census.json", "cft-website/tree/*.html"),
        re.compile(
            r"\bcensus (?:row|edge|relations line)\b|\bper census\b|\btension-sibling\b|\bWho scan\b"
            r"|\bChange order under G\d"
        ),
        "Church Family Tree Open-Gaps 280: census wording outside the stories, for Mark and a slice after "
        "Release 45.",
    ),
    Waiver(
        "compiled-record-ids",
        (
            "cic-website/traditions/syriac-edessa-nisibis.html",
            "cic-website/data/worlds/syriac-edessa-nisibis.json",
            "cic-website/data/worlds/desert-monasticism.json",
        ),
        re.compile(r"syr\.source\.theodoret-historia-ecclesiastica \(Theodoret|desert\.source\.evagrius-praktikos and Doc_01"),
        "Church Family Tree Open-Gaps 280: a record id in syr.quote.theodoret-gnats's speaker_or_author and a "
        "build note in desert.figure.evagrius reach the compiled site; a record fix and a recompile.",
    ),
)


def _waiver_for(rel: Path, line: str) -> Waiver | None:
    rel_s = rel.as_posix()
    for waiver in ACCEPTED_OPEN:
        if any(fnmatch.fnmatchcase(rel_s, p) for p in waiver.paths) and waiver.match.search(line):
            return waiver
    return None


def stale_waivers(repo: Path, waivers: tuple[Waiver, ...] = ACCEPTED_OPEN) -> list[str]:
    """Each waiver that matches no line it would waive, across its files."""
    problems: list[str] = []
    for waiver in waivers:
        paths = sorted({p for pattern in waiver.paths for p in repo.glob(pattern) if p.is_file()})
        used = False
        for path in paths:
            rel = path.relative_to(repo)
            surface = surface_of(rel)
            if surface is None:
                continue
            if any(h.category in BLOCKING_CATEGORIES + ("WAIVED",) and waiver.match.search(h.text)
                   for h in scan_file(repo, path, surface)):
                used = True
                break
        if not used:
            problems.append(f"ACCEPTED_OPEN waiver {waiver.key!r} matches no line any more: remove it ({waiver.owner})")
    return problems


def scan_file(repo: Path, path: Path, surface: str) -> list[Hit]:
    rel = path.relative_to(repo)
    if is_generated_manifest(rel):
        return []
    if _is_library_edition(rel):
        try:
            with path.open("rb") as handle:
                head = handle.read(LIBRARY_HEADER_BYTES).decode("utf-8", errors="replace")
        except OSError:
            return []
        head_lines = head.splitlines()
        return _scan_library_header(rel, head_lines[:_library_header_end(head_lines)], surface)
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []

    raw_lines = text.splitlines()

    in_source_registry_file = bool(_SOURCE_REGISTRY_FILENAME.search(rel.name))
    provenance_date_lines, headed_table_lines = _source_registry_date_lines(raw_lines) if in_source_registry_file else (set(), set())
    added_by_lines = _source_registry_added_by_lines(raw_lines) if in_source_registry_file else set()
    protected_field_lines: set[int] = set()
    spoken_field_lines: set[int] = set()
    locus_lines: set[int] = set()
    source_record_body_lines: set[int] = set()
    # Computed for every file, not just records/: cheap (an immediate
    # return when the file has no leading `---`), and needed fleet-wide
    # below for change-history widening, not only for records/'s own
    # PROTECTED-field/spoken-field logic.
    frontmatter_field_lines, record_type = _front_matter_field_lines(text)
    if path.suffix == ".md" and record_type is not None:
        protected_field_lines = _protected_record_field_lines(frontmatter_field_lines, record_type)
        spoken_field_lines = _spoken_field_lines(frontmatter_field_lines, record_type)
        locus_lines = _locus_lines(text)
        source_record_body_lines = _source_record_body_lines(text, record_type)
    protected_field_lines |= _doc_construction_protected_lines(rel, text)
    if rel.as_posix() == LIBRARY_REGISTRY:
        protected_field_lines |= _registry_notes_lines(raw_lines)
    site_file = _is_site_file(rel)
    template_lines = _template_placeholder_lines(raw_lines) if _is_template(rel) else set()

    # A change-history cue inside a YAML front-matter block widens only to
    # its own top-level key's lines (_yaml_scalar_block_lines) - front
    # matter has no blank lines between sibling keys, so the ordinary
    # blank-line paragraph widening would otherwise flood every unrelated
    # sibling field. A cue outside front matter (the record's own body
    # prose after the closing `---`, a file with no front matter at all,
    # plain Markdown, a Python/JS comment, ...) still widens by
    # _paragraph_lines, unchanged.
    frontmatter_end = _yaml_frontmatter_end(raw_lines)
    change_history_block_lines: set[int] = set()
    registry_free_text = _registry_notes_lines(raw_lines) if rel.as_posix() == LIBRARY_REGISTRY else set()
    for i, line in enumerate(raw_lines, start=1):
        if CHANGE_HISTORY_CUES.search(line) and not _VERIFIED_BY_FIELD.match(line):
            if rel.as_posix() == LIBRARY_REGISTRY:
                # No blank lines separate this file's entries, so paragraph
                # widening would flood every neighbouring entry: a cue marks
                # its own line only, and none inside a protected free-text value.
                if i not in registry_free_text:
                    change_history_block_lines.add(i)
            elif frontmatter_end is not None and i <= frontmatter_end:
                change_history_block_lines.update(_yaml_scalar_block_lines(frontmatter_field_lines, i))
            else:
                change_history_block_lines.update(_paragraph_lines(raw_lines, i))

    code_lines = _python_code_lines(text) if path.suffix == ".py" else set()
    fenced_lines = _markdown_fenced_lines(raw_lines) if path.suffix == ".md" else set()
    hits: list[Hit] = []
    for i, line in enumerate(raw_lines, start=1):
        matched = [name for name, pat in PATTERNS.items() if pat.search(line)]
        if i in code_lines:
            matched = [name for name in matched if name != "ruling-identifier"]
        if i in added_by_lines:
            matched = [name for name in matched if name != "builder-thread"]
        if i in fenced_lines:
            matched = [name for name in matched if name != "iso-date"]
        if i in spoken_field_lines:
            spoken_text = _without_name_taxonomy_tag(line)
            cited_text = "" if i in locus_lines else _SOURCE_CITATION.sub("", spoken_text)
            matched += [name for name, pat in SPOKEN_VOCAB_PATTERNS.items()
                        if pat.search(cited_text if name == "section-ref" else spoken_text)]
        if site_file:
            reader = _site_reader_text(line)
            matched += [name for name, pat in SITE_PATTERNS.items() if pat.search(reader)]
            if _site_slug(reader):
                matched.append("record-slug")
        if not matched and i not in spoken_field_lines and _route_cue(line, in_source_registry_file):
            matched = ["route-cue"]
        if not matched and i in change_history_block_lines:
            matched = ["change-history-block"]
        if not matched:
            continue
        if is_protected(rel, i, protected_field_lines):
            category = "PROTECTED"
        else:
            category = classify_line(line, matched, i in source_record_body_lines, in_source_registry_file, i in provenance_date_lines, i in headed_table_lines,
                                     i in code_lines and _iso_date_only_in_value_literals(line))
            category = _gate_vocabulary_category(rel, line, matched, category, code_lines, i)
            category = _method_vocabulary_category(rel, line, matched, category)
            category = _placeholder_category(matched, category, i in code_lines or i in template_lines)
            waiver = _waiver_for(rel, line) if category in BLOCKING_CATEGORIES else None
            if waiver is not None:
                category = "WAIVED"
                matched = matched + [f"waiver:{waiver.key}"]
        hits.append(Hit(surface, rel.as_posix(), i, category, matched, line.strip()))
    return hits


# An intake header says when a file arrived, by design, so a date is data
# on any header line. Its Source field also says who fetched it and how
# ("fetched directly by this build thread"), so there a thread naming itself
# and an intake pull request are data too.
_HEADER_DATA_PATTERNS = {"iso-date"}
_SOURCE_LINE = re.compile(r"^\s*Source:")
_SOURCE_LINE_DATA_PATTERNS = {"pr-ref", "builder-thread"}


def _scan_library_header(rel: Path, header: list[str], surface: str) -> list[Hit]:
    hits: list[Hit] = []
    for i, line in enumerate(header, start=1):
        data = _HEADER_DATA_PATTERNS | (_SOURCE_LINE_DATA_PATTERNS if _SOURCE_LINE.match(line) else set())
        matched = [name for name, pat in PATTERNS.items() if name not in data and pat.search(line)]
        if not matched and _route_cue(line):
            matched = ["route-cue"]
        if not matched:
            continue
        hits.append(Hit(surface, rel.as_posix(), i, classify_line(line, matched), matched, line.strip()))
    return hits


def _is_scannable(rel: Path) -> bool:
    """A text file this scan reads: one of TEXT_SUFFIXES, or a vendored
    Library edition (header only). The Library's `_intake/` holds files not
    yet vendored, so it is not a live surface yet."""
    if rel.as_posix().startswith(LIBRARY_ROOT + "_intake/"):
        return False
    if _is_library_edition(rel):
        return True
    return rel.suffix not in SKIP_SUFFIXES and rel.suffix in TEXT_SUFFIXES


def iter_files(repo: Path, surface: str):
    for root in SURFACES[surface]:
        base = repo / root
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            if any(part in SKIP_DIR_NAMES for part in path.relative_to(repo).parts):
                continue
            if not _is_scannable(path.relative_to(repo)):
                continue
            if surface == "cic-poc-frontend" and "node_modules" in path.parts:
                continue
            yield path


def run(repo: Path, surfaces: list[str]) -> list[Hit]:
    hits: list[Hit] = []
    for surface in surfaces:
        for path in sorted(iter_files(repo, surface)):
            hits.extend(scan_file(repo, path, surface))
    return hits


def surface_of(rel: Path) -> str | None:
    """The scan surface a repo-relative path belongs to, if any."""
    rel_s = rel.as_posix()
    for surface, roots in SURFACES.items():
        if any(rel_s == root or rel_s.startswith(root + "/") for root in roots):
            return surface
    return None


def changed_files(repo: Path, base: str) -> list[Path]:
    """Files added or modified since the merge-base with `base`, working
    tree included, plus untracked files. Deleted files carry no commentary,
    and a file moved unchanged from one live surface to another is not an
    edit."""
    def git(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout

    merge_base = git("merge-base", base, "HEAD").strip()
    names = []
    for line in git("diff", "--name-status", "-M", "--diff-filter=ACMR", merge_base).splitlines():
        status, *paths = line.split("\t")
        if status == "R100" and surface_of(Path(paths[0])) is not None:
            continue
        names.append(paths[-1])
    names += git("ls-files", "--others", "--exclude-standard").splitlines()
    return sorted({repo / n for n in names if n})


def run_changed(repo: Path, files: list[Path]) -> list[Hit]:
    hits: list[Hit] = []
    for path in files:
        rel = path.relative_to(repo)
        surface = surface_of(rel)
        if surface is None or not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in rel.parts):
            continue
        if not _is_scannable(rel):
            continue
        hits.extend(scan_file(repo, path, surface))
    return hits


BLOCKING_CATEGORIES = ("REWRITE", "ROUTE")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--surface", choices=sorted(SURFACES), default=None)
    parser.add_argument("--json", type=Path, default=None)
    parser.add_argument("--base", default=None, help="scan only files changed since the merge-base with this git ref")
    parser.add_argument("--sparse-paths", action="store_true",
                        help="print, one per line, the sparse-checkout paths the scan reads beyond the edited files")
    parser.add_argument("--enforce", action="store_true", help="exit 1 when a scanned file carries REWRITE or ROUTE lines (needs --base)")
    args = parser.parse_args(argv)
    if args.sparse_paths:
        print("\n".join(sparse_paths()))
        return 0
    if args.enforce and not args.base:
        parser.error("--enforce needs --base: the rule is scoped to the files a change edits")

    if args.base:
        surfaces = [args.surface] if args.surface else sorted(SURFACES)
        hits = [h for h in run_changed(REPO, changed_files(REPO, args.base)) if h.surface in surfaces]
    else:
        surfaces = [args.surface] if args.surface else sorted(SURFACES)
        hits = run(REPO, surfaces)

    counts: dict[str, dict[str, int]] = {}
    for hit in hits:
        counts.setdefault(hit.surface, {"KEEP": 0, "REWRITE": 0, "ROUTE": 0, "PROTECTED": 0, "WAIVED": 0})
        counts[hit.surface][hit.category] += 1

    scope = f"files changed since the merge-base with {args.base}" if args.base else "whole tree"
    print(f"Live-surface commentary scan ({scope}; see tools/check_live_commentary.py)\n")
    for surface in surfaces:
        c = counts.get(surface, {"KEEP": 0, "REWRITE": 0, "ROUTE": 0, "PROTECTED": 0, "WAIVED": 0})
        total = sum(c.values())
        print(f"{surface}: {total} hits  (KEEP {c['KEEP']}, REWRITE {c['REWRITE']}, "
              f"ROUTE {c['ROUTE']}, PROTECTED {c['PROTECTED']}, WAIVED {c['WAIVED']})")
    print()
    for hit in hits:
        print(hit.row())

    if args.json:
        args.json.write_text(
            json.dumps([hit.__dict__ for hit in hits], indent=2) + "\n", encoding="utf-8"
        )

    blocking = [h for h in hits if h.category in BLOCKING_CATEGORIES]
    if args.enforce and blocking:
        print(f"\n{len(blocking)} REWRITE/ROUTE line(s) in files this change edits: remove the commentary "
              "(rewrite the reason in plain present tense; move provenance to Build/Ministry, open items to "
              "Open_Gaps_Tracking.md).", file=sys.stderr)
        for hit in blocking:
            print(f"  {hit.row()}", file=sys.stderr)
        return 1
    if args.enforce:
        stale = stale_waivers(REPO, ACCEPTED_OPEN)
        if stale:
            print("\n" + "\n".join(stale), file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
