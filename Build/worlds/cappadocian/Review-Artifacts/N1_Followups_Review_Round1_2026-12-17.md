# N1 follow-up 11 (Basil, Against Eunomius held in PG 29; gate B): independent review, round 1

Independent Opus 5.5 adversarial review, round 1. Date: 2026-12-17. Reviewer did not write the work.

Commit reviewed: f229ad127e on `claude/project-thread-fgwhws`, cappadocian and engine scope only.

Code files: `engine/m1/absence.py` (`_MODERN_RIGHTS`, `_person_words`, `_same_author`, `_person_names`, `_modern_edition`, `unvendored_matches`), `engine/m1/tests/test_absence.py`, `engine/m9/enforce.py` (`m9:emic-vendored-only/cappadocian`).

Records: `cappadocian.source.basil-against-eunomius`, `cappadocian.contested.agennetos-transmission`, `cappadocian.force.eunomian-movement`, `cappadocian.term.akatalepsia`, `cappadocian.term.epinoia-energeia`, `cappadocian.quote.basil-against-eunomius-ant`, `cappadocian.quote.basil-against-delaying-baptism`; `Build/worlds/cappadocian/Open_Gaps_Tracking.md` OG-76. Also checked, as the brief asked: `cappadocian.story.forty-sebaste`.

**Overall verdict: FAIL** (3 BLOCKING).

## What was checked and holds

- PG 29 (`cic/texts/basil_opera-omnia-pg29-grc-lat_migne1857.txt`; headings below normalized from the OCR): 98129 opens Book I ("ΤΟΥ ΕΝ ΑΓΙΟΙΣ ΠΑΤΡΟΣ ΗΜΩΝ ΒΑΣΙΛΕΙΟΥ ... ἈΝΑΤΡΕΠΤΙΚΟΣ ΤΟΥ ἈΠΟΛΟΓΗΤΙΚΟΥ ... ΕΥΝΟΜΙΟΥ", 98129-98139), "ΛΟΓΟΣ Α΄" at 98142 (OCR 98130, offset 12 matches the map row's own note); Book II "ΠΡΟΣ ΕΥΝΟΜΙΟΝ ΛΟΓΟΣ Β΄. ΠΕΡΙ ΥΙΟΥ" at 105664; Book III "ΚΑΤ᾽ ΕΥΝΟΜΙΟΥ ΛΟΓΟΣ Γ΄. ΠΕΡΙ ΤΟΥ ΑΓΙΟΥ ΠΝΕΥΜΑΤΟΣ" at 112086-112087; "Ἀμήν" at 113501; Migne's Monitum on the doubted last two books at 113520; Book IV ("ΤΟΥ ΑΥΤΟΥ ΑΝΤΙΡΡΗΤΙΚΟΣ ... ΛΟΓΟΣ Δ΄") at 113534-113541; Book V at 116658. Every line number in the records and OG-76 is right.
- Shelf row `basil_opera-omnia-pg29-grc-lat_migne1857--hexaemeron-psalm-homilies-against-eunomius-pg-29-greek` exists (`cic/corpus-map/cappadocian-nicene-pastoral-monastic-tradition.yaml:56`), author basil, role tradition.
- Changed record lines say "held in Greek, not read/checked here". No voiced field changed (`voiced_fields`: term = plain_meaning/quick_meaning/world_word; force = name/description; contested_claim = claim; source = work/citation; none edited). No Library gap is voiced. Formation confidence stays Widely Accepted with `verification_state: unverified`; honest.
- Tests: `test_absence.py` 42 pass. Against `origin/main`'s `absence.py` the two new positive tests fail (the negatives pass on both), so they test the change. m1 suite: 560 pass; 1 fail, `test_rendering_review.py::...[rzg]` ("rzg.quote.marriage-a-good-and-holy-ordinance: no rendering review log row names this record"). That record is new in this same commit (rzg scope, outside this review), so the branch's m1 suite does not pass.
- m9 for cappadocian, measured: emic-vendored-only 28 = waiver 28; shelf-row 39 = 39; voicing-pair 18 = 18; unvendored-mapped 0; `hygiene_problems` empty. The three records named in the waiver text are the ones that left the list.
- Gate B fleet-wide with the new code: 0 findings on the current records, as the builder said. On `origin/main`'s version of the source record the new code finds the PG 29 row; the old code does not.
- `tools/check_live_commentary.py --base origin/main --enforce`: no REWRITE or ROUTE lines.

## Findings

### 1. BLOCKING: gate B now accuses a record for a person's name it shares with a row.

File: `engine/m1/absence.py`, `unvendored_matches`. Current code drops `_author_words(census_id)` from `skip` and sets aside only the row's own author:

```
shared = sorted(words & (_row_words(row) - skip - _person_words(str(row.get("author") or ""))))
...
if (len(shared) >= 2 and (len(shared) >= 0.5 * len(words) or len(rare) >= 2)) or own_name:
```

The module charter says "The test is built to miss before it accuses" (`absence.py:21-22`), and `origin/main` set map-author names aside because "a title that shares only a person's name with a row names that person's subject, not the work". The general two-word rule now counts those names. Evidence, on the real cappadocian map: an unvendored record `work: "Gregory of Nazianzus: a study (1851)"`, `author: "Carl Ullmann"` is flagged as the work of `npnf203_theodoret-jerome-gennadius-rufinus.xml` (Jerome, De viris illustribus, "entries on Basil, Gregory Nazianzen, Gregory of Nyssa") on shared `gregor, nazian`; `"Gregory of Nyssa and Basil"` the same on `basil, gregor, nyssa`. The old code flags neither. The same denominator change also loses matches the old code made (on the current vendored records: `lpc.source.anonymous-against-novatian-and-on-rebaptism`, `witt.source.johann-testimony-concerning-luthers-divine-discourses`). The Eunomius case needed the name only in the new same-author rule, not in the general rule; widening the general rule is beyond the root cause.

Fix (keep the names out of the general rule, use them only in `own_name`):

```
    words_g = words - _person_names(census_id)
    for row in rows:
        shared = sorted(words & (_row_words(row) - skip - _person_words(str(row.get("author") or ""))))
        shared_g = [w for w in shared if w in words_g]
        rare = [w for w in shared_g if w in named and df.get(w, 0) <= _RARE_DF]
        own_name = (...unchanged...)
        if (len(shared_g) >= 2 and (len(shared_g) >= 0.5 * len(words_g) or len(rare) >= 2)) or own_name:
```

and correct the docstring ("any other name stays" holds for `own_name` only). Checked in a scratch copy: 42 tests pass; the original record still matches the PG 29 row; Gregory of Nyssa's Against Eunomius still matches PG 45; the two probes above no longer match; fleet findings stay 0. Add a test: a map row `{"work": "Jerome, Lives of Illustrious Men: Basil, Gregory of Nyssa", "author": "jerome"}` and an unvendored `work="Basil and Gregory of Nyssa", author="A. Historian", rights_status="public-domain"` must give `[]`.

### 2. BLOCKING: the rights exemption still reads prose about other editions; only the field moved.

File: `engine/m1/absence.py`, `_MODERN_RIGHTS` and `_modern_edition`. Current text: `_MODERN_RIGHTS = re.compile(r"in[- ]copyright|copyrighted|modern scholarship", re.IGNORECASE)` searched over the whole `rights_status`. The comment claims rights_status "is the record's claim about what it cites". It is not always: rights_status text also discusses other editions, and the wider regex now also matches negations. Evidence:
- `rzg.source.ecclesiastical-ordinances-1541`, rights_status "public-domain; 1871 imprint ... A 1977 modern translation of Calvin's Ordinances exists in the Library of Christian Classics (in-copyright); it is not vendored": `_modern_edition` is now True (False on `origin/main`). The citation has no parenthesised year, so the 1930 backstop does not save it. Were this record unvendored, it would be silently exempt: the Basil failure again.
- `cappadocian.source.evagrius-ponticus-cappadocian-formation-fact`, rights_status "... not a copyrighted or public-domain ...": now True.
This is the same root cause (keyword-trusting free text that can describe another edition), moved from `edition` to `rights_status`, not removed.

Fix: read only the head clause, and only a positive claim:

```
    head = re.split(r"[;.(]", str(source.get("rights_status") or ""), maxsplit=1)[0]
    if not _MODERN_RIGHTS.search(head) or re.search(r"\bnot\b|public[- ]domain", head, re.IGNORECASE):
        return False
```

and say so in the comment. Checked in a scratch copy with finding 1's fix: 42 tests pass; fleet findings stay 0; every modern record that was exempt and would otherwise match a row ("in-copyright modern scholarship ...", "In-copyright modern publication ...", "in-copyright; never vendored ...") stays exempt. Add tests: the rzg-style rights_status above with `kind: unvendored` and a matching row must be flagged; `rights_status="not applicable; not a copyrighted text"` must not exempt.

### 3. BLOCKING: `cappadocian.quote.basil-against-delaying-baptism` still says the homily is not in the Library.

The commit rewrote this record's `confidence.divergence_note` and the body paragraph on the homily, and left two false statements next to its edits:
- `confidence.divergence_note`: "not the homily's own complete, independently-checkable text (which is not vendored at all, per world_core's own caution and this world's established verification_state mapping: ..."
- body: "No other Basil-on-delayed-baptism material exists in the vendored corpus."

Evidence: `cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt:31840-31843`, OCR "ΟΜΙΛΔΙΑ ΙΓ". / μροτρεπτειχὴ εἰς τὸ ἅγιον βάπτισμα." then "τ. Ὁ μὲν σοφὸς Σολομὼν ..." (Homily XIII, the exhortation to baptism, opening with Solomon's "a time to be born"); the file's content note (line 9) names "the homilies ... on baptism". The builder's pointer, about line 121089, is the wrong work: "ΠΕΡΙ ΒΑΠΤΙΣΜΑΤΟΣ ΛΟΓΟΣ ΠΡΩΤΟΣ" is De baptismo, book I, not Homily XIII. Neither field is voiced; both are false.

Fix:
- divergence_note: replace "(which is not vendored at all, per world_core's own caution and this world's established verification_state mapping: A-grade direct primary-text access is verified-direct; content resting on a citing authority's own selection/quotation is verified-via-authority)" with "(its Greek is vendored in Migne, PG 31, cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt, from file line 31840, and is not checked here; under this world's verification_state mapping, content resting on a citing authority's own selection is verified-via-authority)".
- body: replace "No other Basil-on-delayed-baptism material exists in the vendored corpus." with "The whole homily is in Greek in PG 31 (cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt, Homily XIII from file line 31840); it is not read here, and the English quoted above is the NPNF editors' excerpt."
- The PG 31 map row's work and locus do not name Homily XIII; flag it to the Library thread (corpus-map is not this thread's to edit) and log it in OG-76 or a new OG entry.

### 4. NON-BLOCKING (outside the commit, real): `cappadocian.story.forty-sebaste` says two vendored homilies are not held.

- `sources[0].locus`: "the homily on the Forty of Sebaste; the homily has no vendored file". False: the cited source `cappadocian.source.basil-martyr-homilies-forty-gordius-julitta-mamas` is `kind: vendored` and the homily is at PG 31 file lines 38426-38427 (OCR "ΟΜΙΛΙΑ 16’. / Εἰς τοὺς ἁγίους τεσσαράκοντα μαρτυρας.").
- `sources[3].locus`: "the homily the editors cite for the Annisa chapel; the homily itself is not held". False: `cappadocian.source.gregory-nyssa-in-xl-martyres-ii` is `kind: vendored` (PG 46, `gregory-nyssa_opera-omnia-pg46-grc-lat_migne1863.txt`, file line 56689 as that record gives it; a Forty Martyrs heading stands at 56701).
Not voiced (story voiced fields exclude `sources`). Fix: `"the homily on the Forty of Sebaste; its Greek is vendored in PG 31 (file line 38427) and is not read here"` and `"the homily the editors cite for the Annisa chapel; its Greek is vendored in PG 46 (see cappadocian.source.gregory-nyssa-in-xl-martyres-ii) and is not checked for this story"`. If not fixed in this PR, log both in Open_Gaps (CLAUDE.md, "Track gaps and exceptions explicitly"); the builder's flag is not yet logged.

### 5. NON-BLOCKING: `own_name` code is wider than its docstring and test.

`absence.py`, `unvendored_matches`: the docstring says "the record's whole title ... is the name of a person"; the code accepts any title all of whose words are shared, if any one is a name (`any(w in named and w in people ...)`). The third negative test ("Basil, Against Eunomius and the Sabellians, with the Anomoean creed", comment "more title than the name") passes only because "Sabellians"/"Anomoean" are absent from the row, not for the reason the comment gives. Fix: add `len(title) == 1 and` to `own_name`, or reword the docstring and test comment to the rule the code applies.

### 6. NON-BLOCKING: "person" and "same author" are approximate.

`_person_names` takes every author slug word of five letters or more, so it includes non-names (cappadocian: `counci`, `liturg`, `consta` from constantinople, `theodo` from theodosian, `ethiop`, `synaxa`, `nicaea`, `gangra`, `laodic`); `consta`/`theodo` also meet Constantius/Theodore. `_same_author` uses prefix matching, so slug `basil` matches "Basil of Ancyra" and "Basilides". No live effect now; document the limits or exclude council/collection slugs.

### 7. NON-BLOCKING: source record wording.

`cappadocian.source.basil-against-eunomius`:
- `rights_status`: "public-domain; 1857 imprint (pd-us-by-date), as the vendored file's own rights line records". The rights line (file line 5) records "pd-us-by-date: a mid-nineteenth-century Migne printing"; 1857 is the Publication Date line (line 4), "archive.org catalogue date; the title-page year is not legible in this OCR". Fix: "public-domain (pd-us-by-date, a mid-nineteenth-century Migne printing), as the vendored file's own rights line records; 1857 is archive.org's catalogue date".
- `discovery_channel`: "row basil_opera-omnia-pg29-grc-lat_migne1857" is the file stem, not the row id. Fix: name `basil_opera-omnia-pg29-grc-lat_migne1857--hexaemeron-psalm-homilies-against-eunomius-pg-29-greek`.

### 8. NON-BLOCKING: change history in a live file; package not rebuilt.

- `engine/m9/enforce.py`, `m9:emic-vendored-only/cappadocian` owner: "31 became 28 because ..." is change history in a live surface (CLAUDE.md, "Keep the live/canonical surfaces clean"). The voicing-pair waiver has the same precedent and the checker marks it KEEP; the history belongs in OG-76, where it already is.
- Seven `records/cappadocian/` files changed; the newest package is `packages/cappadocian/2026-12-15T03-23-36Z`. Rebuild and repin before merge (CLAUDE.md default action).
