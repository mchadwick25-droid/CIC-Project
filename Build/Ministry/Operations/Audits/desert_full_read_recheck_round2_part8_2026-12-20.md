# Desert full-read fix pass: independent review, round 2, part 8

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 state `e9c840b9`. Base `d958f510`.

VERDICT: PASS (0 blocking, 0 non-blocking; 5 round 1 findings all fixed; 0 dates to restore; 5 changed records checked)

## Table of round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| R1-1 (blocking) | desert.gravity.scriptural-engagement | `description` para 2, "our applied, non-systematic way of reading scripture" | yes | Conference XIV.1, npnf211 lines 38663-38664 ("depend on a fixed order and scheme"); XIV.8, lines 38883-38889 |
| R1-2 | desert.gravity.scriptural-engagement | `description` para 1, "practical knowledge must come first" | yes | Conference XIV.1, lines 38665-38667; XIV.2, lines 38678-38680 |
| R1-3 | desert.gravity.withdrawal | `description` s2 and `use_note.means`, "the whole work of formation" | yes, in both fields | Budge II saying 265, line 1914; Vita SS47, npnf204 lines 32398-32401 |
| R1-4 | desert.gravity.koinonia | `sources`, add Cassian Institutes IV.1 | yes | npnf211 lines 18524-18544 |
| R1-5 | desert.gravity.withdrawal | `manifestations[1]`, "the Apophthegmata's entire structure" | yes, in other words | source record desert.source.apophthegmata-patrum `edition` ("fourteen thematic chapters") |
| Ruling | desert.gravity.withdrawal | "whole work of formation" a universal | yes (same as R1-3) | as R1-3 |
| Ruling | desert.gravity.koinonia | Institutes IV.1 not in `sources` | yes (same as R1-4) | as R1-4 |
| Dates | all five | none listed to restore | n/a | `git diff d958f510 2cec904c`: koinonia keeps "by his death in 346"; no year or span removed in any of the five |

## Findings

None.

## Checked and found sound

1. scriptural-engagement, `description` para 2. New: "It explains a great deal, especially the applied way the sayings read scripture." This now agrees with sentence 3, `use_note.means` and `not_for[0]`, which all speak of the sayings. It no longer sets a non-systematic way against Nesteros's scheme. The next sentence, "It holds across every part of this world...", was not faulted in round 1 and is not touched; it speaks of the gravity, not of a non-systematic way.
2. scriptural-engagement, `description` para 1. New: "But he teaches that a monk must first be cleansed of his faults. He calls this practical knowledge." Conference XIV.1, lines 38665-38667: "first, πρακτική, i.e., practical, which is brought about by an improvement of morals and purification from faults". XIV.2, lines 38678-38680: "must first pursue practical knowledge with all his might and main". True to both. The link round 1 worried about (practical knowledge read as applied reading of scripture) is gone. No quoted span of 3 or more words is in the sentence.
3. scriptural-engagement, changed `sources` locus for cassian-conferences. It now names XIV.1 and lines 38664-38668. Those lines hold the twofold division and the definition of practical knowledge. The paraphrase "brought about by improvement of morals and purification from faults" matches the passage. License public-domain is right (kind vendored, Gibson 1894).
4. withdrawal, `description` s2 "It was a work of formation, not only a change of address." and `use_note.means` "...a work of formation...". The universal is gone in both fields. "Not only a change of address" stands on saying 265, line 1914: "Hold thy tongue here, and behold thou art a stranger." Vita SS47, lines 32398-32401, ties the return to the cell to severer discipline.
5. withdrawal, `manifestations[1]` "the sayings as a whole, a record of elders who had withdrawn, in the later compilers' own selection and arrangement". It no longer claims an elder-by-elder structure. It fits the Syriac collection, arranged by subject. It does not say "most" sayings bear an elder's name. No dash as punctuation.
6. withdrawal, new locus on saying 265, "Lucius to Longinus". Line 1914: "Abbâ Longinus asked Abbâ Lucius three things"; Lucius gives the answer. The locus paraphrase drops "behold" but is not set as a quotation. Sound.
7. koinonia, new `desert.source.cassian-institutes` entry. Lines 18530-18531: "adding some things from the rule of the Egyptians, some from that of the monks of Tabenna". Lines 18541-18542: "more than five thousand brethren under the rule of one Abbot". The locus matches. Kind vendored, license public-domain, right. The spoken `manifestations[0]` gives seven thousand tied to "Palladius's and Sozomen's day", not as a bare settled number, so the shared matter on Pachomian numbers is kept.
8. License lines. Added public-domain to apophthegmata-patrum (manual-labor, scriptural-engagement, spiritual-combat, withdrawal), cassian-conferences (scriptural-engagement), pachomian-corpus (koinonia, withdrawal) and cassian-institutes (koinonia). All four source records are kind vendored with public-domain editions. Added cc-by-4.0 to the evagrius-praktikos entry in spiritual-combat, as its source record's `rights_status` requires ("no record here may call this text public domain"). Unvendored-kind entries (rousseau-pachomius, nepheros-archive, kellia-excavations, burton-christie-word) carry no license line, as at the base. No duplicate entry; every entry has `source_id` and `locus`.
9. Whole-record read after the fixes. All five are `register: etic`. No "modern", modern scholar's name or late year in a spoken field. No archivist wording in a changed spoken sentence. The martyrdom line in spiritual-combat and withdrawal still reads "Athanasius ties it to martyrdom once, for Antony alone" (OG-51). Spiritual-combat's "Evagrius's systematization, which rests on one author" is unchanged since round 1, which ruled it sound.

## Left for the project lead (not findings)

- The `name` of scriptural-engagement still says "non-systematized" (name fields are the lead's).
- The spiritual-combat evagrius-praktikos locus still says "consult-only" though the Praktikos is vendored.
- Koinonia's pachomian-corpus locus, "the organizing principle of the entire corpus", now carries public-domain, though that corpus also covers the unvendored, copyrighted Lives. The source record is kind vendored, so this follows the rule given to the fixers.
- Dates: koinonia "346" and every `use_note.years` span.

## What was searched

- Round 1 review, part 8, in full; `grep` of all round 1 parts for the five record ids (parts 1, 4, 10, 11, 12 name them; each was weighed by the fixers' notes and checked here).
- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for the five records; each record read whole at HEAD.
- The five notes files, section "Round 1 review fixes".
- Cassian, npnf211: Conference XIV.1-2 (lines 38660-38682); Institutes IV.1 (lines 18520-18546).
- Budge, Paradise II, saying 265 (line 1914).
- Source records: pachomian-corpus, cassian-institutes, cassian-conferences, apophthegmata-patrum, evagrius-praktikos, palladius-lausiac-history, sozomen-historia-ecclesiastica, athanasius-vita-antonii (kind, edition, rights).
- A search of the five records for "modern", "survive", "evidence", "came down" and "our record" outside loci.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
