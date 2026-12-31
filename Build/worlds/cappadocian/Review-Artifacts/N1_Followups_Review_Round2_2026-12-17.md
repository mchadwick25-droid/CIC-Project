# N1 follow-up 11 (Basil, Against Eunomius; gate B): independent review, round 2

Independent Opus 5.5 targeted recheck, round 2, 2026-12-17. The reviewer did not write or fix the work. No model or API calls were made.

Scope: only what changed since round 1, checked against `N1_Followups_Review_Round1_2026-12-17.md` and OG-77. The diff is `git diff f229ad127e -- records/cappadocian engine/m1 engine/m9 Build/worlds/cappadocian/Open_Gaps_Tracking.md`, on the uncommitted working tree of `claude/project-thread-fgwhws`.

**Code files:**
- `engine/m1/absence.py` (`_MODERN_RIGHTS`, `_NOT_MODERN`, `_modern_edition`, `_person_names`, `unvendored_matches`)
- `engine/m1/tests/test_absence.py`
- `engine/m9/enforce.py` (the two cappadocian waivers)

**Records:**
- `cappadocian.quote.basil-against-delaying-baptism`
- `cappadocian.story.forty-sebaste`
- `cappadocian.source.basil-against-eunomius`
- OG-77

**Overall verdict: PASS** (0 BLOCKING, 1 NON-BLOCKING).

## Method

**Tests.** No model keys were set for any of these runs.
- `python -m pytest engine/m1/tests/test_absence.py -q -p no:cacheprovider`: 46 passed.
- The full `engine/m1` suite (without `test_rendering_fidelity.py`, which imports the API client): 565 passed.

**Fleet comparison.** Every source record in every world was put through three versions of `unvendored_matches`, each record forced to `kind: unvendored`. The three versions were `origin/main`, f229ad127e and the working tree.
- The working tree drops no match that `origin/main` made.
- It drops each match that f229ad127e added through person names (Jerome's De viris illustribus, Possidius, Augustine's anti-Donatist works and others).
- It keeps the intended new matches: Basil's Against Eunomius to the PG 29 row, and Gregory of Nyssa's Against Eunomius to PG 45. It also gains two true positives, Optatus and Suetonius, each to its own row.
- Live gate B findings across the fleet: 0.

**Modern exemption.** `_modern_edition` was compared with `origin/main` across the fleet.
- 4 records go from True to False. All four are public-domain or "not" claims: `desert.source.antony-letters`, `desert.source.historia-monachorum`, `desert.source.nepheros-archive` and `ijc.source.auxentius-letter-ulfila`.
- 38 records go from False to True. All 38 are positive in-copyright claims (lpc, syr, witt journal articles, `rzg.source.geneva-consistory-registers`).

**Checks.** `python -m engine.m10.cli records cappadocian`: PASS. `python -m engine.m9.enforce`: clean, so the waiver counts match. `tools/check_live_commentary.py --base origin/main --enforce`: no REWRITE or ROUTE lines.

**Sources read.**
- `basil_opera-omnia-pg31-grc-lat_migne1857.txt`, lines 31840-31843 and 38426-38427
- `gregory-nyssa_opera-omnia-pg46-grc-lat_migne1863.txt`, lines 56685-56712 (heading at 56701)
- `basil_opera-omnia-pg29-grc-lat_migne1857.txt`, lines 1-9

## Round 1 findings

1. **BLOCKING: RESOLVED.** The general rule now uses `words_general = words - _person_names(census_id)`, both for the shared words and for the half-of-the-title denominator. `own_name` still uses the full shared set.
   - Probes on the real cappadocian map: "Gregory of Nazianzus: a study (1851)" by Carl Ullmann gives `[]`, and "Gregory of Nyssa and Basil" by A. Historian gives `[]`. "Against Eunomius" by Basil of Caesarea still matches PG 29. The same title by Gregory of Nyssa matches PG 45. By Philostorgius it gives `[]`.
   - The new test (row r14, Jerome) covers this. The docstrings of `_person_names` and `unvendored_matches` now say that names count only in the same-author rule. OG-77 records it.
2. **BLOCKING: RESOLVED.** `_modern_edition` now reads only the head clause, up to the first `;`, `.` or `(`. It refuses a head that matches `_NOT_MODERN`.
   - `rzg.source.ecclesiastical-ordinances-1541` is no longer exempt (`_modern_edition` gives False).
   - The Evagrius record is not exempt either.
   - New tests cover both, and a third "not a copyrighted" case. See N1 for a remaining edge of this rule.
3. **BLOCKING: RESOLVED.** In `cappadocian.quote.basil-against-delaying-baptism`, the divergence note and the body both say the homily's Greek is in PG 31 from file line 31840, not read. The OCR there gives "ΟΜΙΛΔΙΑ ΙΓ" and "μροτρεπτειχὴ εἰς τὸ ἅγιον βάπτισμα", followed by the Solomon opening. No field still says the homily is not vendored. The PG 31 map row is flagged for the Library thread in OG-77.
4. **NON-BLOCKING: RESOLVED.** `cappadocian.story.forty-sebaste` now gives the following loci. Both headings were checked, and neither locus is voiced.
   - `sources[0].locus`: PG 31 file line 38427 ("Εἰς τοὺς ἁγίους τεσσαράκοντα μαρτυρας").
   - `sources[3].locus`: PG 46, heading at file line 56701.
   The body no longer says the homily is not held. The source record's "56689" (an OCR line number) is logged open in OG-77.
5. **NON-BLOCKING: RESOLVED.** `own_name` now requires `len(title) == 1` and `all(...)`. The docstring says "one name of a person". The comment on the third negative test now gives the true reason.
6. **NON-BLOCKING: NOT RESOLVED, by decision, logged.** `_person_names` still includes non-names such as council, liturgy, Constantinople and Theodosian stems, and `_same_author` still matches by prefix. OG-77 records the decision and its reason. Since finding 1's fix, these stems are also set aside by the general rule, so they can only make the gate miss, never accuse. The fleet comparison shows no match lost against `origin/main`.
7. **NON-BLOCKING: RESOLVED.** `rights_status` now follows the file's own rights line, "pd-us-by-date: a mid-nineteenth-century Migne printing" (line 5), and gives 1857 as archive.org's catalogue date (line 4). `discovery_channel` names the full row id.
8. **NON-BLOCKING: RESOLVED for the waiver text. Package still open, logged.** Both cappadocian waiver owners in `engine/m9/enforce.py` no longer carry change history, and the counts are unchanged at 18 and 28. The history removed from the voicing-pair waiver is kept in OG-76 and in the N1 ledger, item 12. The package `packages/cappadocian/2026-12-15T03-23-36Z` is still not rebuilt; OG-77 logs it as open.

## New findings

**N1. NON-BLOCKING.** File: `engine/m1/absence.py`, `_NOT_MODERN` and the comment above `_MODERN_RIGHTS`.

- **Current.** `_NOT_MODERN = re.compile(r"\bnot\b|public[- ]domain", re.IGNORECASE)`. The comment says "a clause that says "not" or "public domain" makes no such claim".
- **Evidence.** A head clause can claim copyright and also say "not" about something else. Run against the working tree:
  - `_modern_edition({"rights_status": "in-copyright, not vendored", "citation": "A. Scholar, Study (Oxford 2005)"})` returns False.
  - The same happens for "In-copyright modern study, not held in the Library".
  - Such a record loses its exemption and can be accused of being a vendored work. That runs against the module's charter, "The test is built to miss before it accuses" (absence.py:21-22).
  - No current record has such a head. In the fleet comparison above, no record flips this way, so nothing is affected today.
- **Exact fix.** Refuse only a negated copyright claim, or a public-domain claim:
  ```
  _NOT_MODERN = re.compile(r"\bnot\s+(?:an?\s+)?(?:in[- ]copyright|copyrighted|modern)|public[- ]domain", re.IGNORECASE)
  ```
  Change the comment to: "a clause that denies copyright ("not a copyrighted ...") or claims the public domain makes no such claim."
  - Checked standalone: the three rights statuses in the existing test still give False. "in-copyright, not vendored", "In-copyright modern study, not held in the Library" and "in-copyright; never vendored" give True.
  - Add a test: `rights_status="in-copyright, not vendored"` with a citation of "(Oxford 2005)" exempts the record, so `gate_unvendored_but_mapped` returns `[]` against a matching row.

## Not findings

- **Process narration.** The body paragraph "Checked per the build brief's step 4 ..." in `cappadocian.quote.basil-against-delaying-baptism` is process narration that was there before this work. The new text corrects its false claim. `check_live_commentary.py` does not flag it.
- **Basil's liturgy file.** The paragraph's list of Basil files leaves out `liturgies-eastern_...basil...` (the Liturgy of St Basil). That file has no bearing on baptismal delay. The list is incomplete, not false.
