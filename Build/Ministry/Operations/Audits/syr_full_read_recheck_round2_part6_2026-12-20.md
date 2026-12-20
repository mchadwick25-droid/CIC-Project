# Recheck of the syr full-read fix pass, part 6 (round 2)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base `aeb86dcd`.

VERDICT: PASS (0 blocking, 0 non-blocking findings; 2 round 1 findings fixed; 2 dates judged: 1 restored, 1 declined on the condition round 1 set)

## What the fix round changed in this part

`git diff --name-only db7a083a e6f81dc3 -- records/syr` touches two of the seven records here:

- syr.gravity.heresiological-self-definition: one sentence added to `description`; one `sources` entry added.
- syr.term.mar: one sentence added to `senses.evidential`; `sources[0]` replaced.

The other five records have no diff between `db7a083a` and `e6f81dc3`: syr.gravity.diatessaron-normative, syr.term.ewangeliyon-da-mhallete, syr.term.memra, syr.gravity.authority-ambiguity, syr.term.ihidaya. Round 1 found no fault in any of them, and none of its rulings asked for a change there except the borderline memra date (judged below).

## Table of round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Colophon claim over-removed; point sources[0] at Parisot | syr.term.mar | yes | Parisot 1894, lines 3606-3607, 3627, 3744-3747, 3770-3771 |
| F2 | Add the unnamed two-roots argument of Dem. XXIII | syr.gravity.heresiological-self-definition | yes (in other words; locus corrected to XXIII.3) | Patrologia Syriaca I.2, lines 510, 721-736, 883 |
| D1 | Restore "a manuscript dated 512" | syr.term.mar | yes | `git diff aeb86dcd e6f81dc3`; Parisot lines 3607, 3627, 3770-3771 |
| D2 | Borderline: "fifth and sixth centuries" | syr.term.memra | declined, which round 1's own condition allows | `git diff aeb86dcd e6f81dc3`; npnf213 line 12557; REGISTRY.yaml line 17922 |
| R1 | mar: Aphrahat source entry with no kept sentence | syr.term.mar | yes (entry now carries the restored sentence) | same as F1 |
| R2 | Other rulings (ewangeliyon "Scriptures largely yes", "Mar means my lord", Marutha, 410, memra gloss and form claims, heresiological years and not_for[2]) | various | no change asked; none made | round 1 file; diffs |

## Checks in detail

### F1 and D1. syr.term.mar

New words in `senses.evidential`: "A manuscript dated 512 calls the author of the Demonstrations Mar Jacob, the Persian Sage."

- cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 3744-3746: "praestantissimum hunc thesaurum [librorum] Mar lacobi, Sapientis Persae" (OCR "lacobi"). The book is called Mar Jacob's, the Persian Sage. The sentence is true to it.
- Lines 3770-3771: "Scriptum anno octingentesimo vigesimo tertio Graecorum, mense Canun posteriori (ianuario anni 510 post Christum)."
- Line 3607: "(septembri 474)"; line 3627: "Posterior pars voluminis (B), triginta et octo post annos exarata". 474 plus 38 gives 512.
- At `aeb86dcd` the field read "a manuscript dated 512 calls the author of the Demonstrations 'Mar Jacob, the Persian sage'". The year stands again as it stood. The quotation marks were dropped; the fixer's reason (no vendored English span with that comma and case) holds, so the words are no longer a quote and need not match a span.
- Is the restored year contradicted by an ancient text? No. The colophon's own words give the Greek year 823, latter Canun. In the Seleucid reckoning used in Syriac colophons, the year begins in October, so year 823 runs from October 511 to September 512, and its January falls in 512. The same count turns the first colophon's "Elul of 785" into September 474, as Parisot himself prints at line 3607. So the ancient date agrees with 512; Parisot's "510" at line 3771 looks like the editor's own slip. (This conversion is my arithmetic, not a vendored line. Confidence: Probable.) Not a finding.
- New `sources[0]`: source_id syr.source.aphrahat-demonstrations-parisot, locus lines 3606-3607, 3627, 3744-3747, 3770-3771, license public-domain. All lines exist and say what the locus says. The entry has exactly the three keys.
- Whole-record read: plain_meaning, senses, quick_meaning and use_note.means agree. "revered teachers" now rests on both the colophon and the Chronicle's Mar Ephraim. not_for lines stay true. The locus reports "which the editor reckons January 510" beside a sentence that says 512. That is a faithful report of the editor, not a fault; see "For the project lead".

### F2. syr.gravity.heresiological-self-definition

New words in `description`: "In another of his books he argues, without naming anyone, against those who set up two roots, one good and one evil."

- cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt, lines 727-733: "ut in nihilum recideret artificium filiorum maligni, duas radices ponentium, alteram bonam, alteram malam. Si enim pluvia quae triticum alit, zizania, semen maligni, extenuaret, haud dubium esset duas naturas creationi operam dedisse." The sentence is true to it. "Without naming anyone" is true; no name stands in lines 700-790.
- The added sentence does not name Mani. Only the editor's index (line 44199) ties the passage to Mani. Leaving Mani out is the careful reading and adds no link.
- Section number: round 1 called this XXIII.11; the fixer wrote XXIII.3. Line 510 reads "3. Quia enim primus homo serpenti" and line 883 reads "4, Et sicuti prius ostendit". Lines 721-736 fall inside section 3. The "11" in round 1 was the printed column number ("11 APHRAATIS 12", line 717 area). The fixer's locus is right.
- New `sources` entry: source_id syr.source.aphrahat-demonstrations-parisot, locus "Demonstration XXIII.3 (...; lines 721-736)", license public-domain. The source record names this file for Dem. XXIII (records/syr/source/syr.source.aphrahat-demonstrations-parisot.md, lines 58-59: "Demonstration XXIII (De acino) is not in this file. It is in cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-..."). The locus gloss ("rain grow wheat and tares alike", lines 726-730: "pluvia, quae bono semini affert incrementum, zizania pariter ... germinare facit") is true. Three keys exactly; no duplicate entry (same source_id as the III.9 entry, different locus).
- Whole-record read: the description still says "Aphrahat names Marcion and Mani only once ... He never names Bardaisan", and the new sentence adds the unnamed argument. not_for[0] "a claim that Aphrahat argued against all three by name" stays true. No new ranking, universal, causal link or scheme. No "modern", scholar's name or late year in the emic description.

### D2. syr.term.memra (declined)

At `aeb86dcd` the field read "the developed verse-homily genre belongs to the fifth and sixth centuries, after this world's boundary" (diff line 35). It is still absent at `e6f81dc3`. Round 1 said to restore it "only if the lead rules that both the span and the scheme may be voiced from that work" (Brock, unvendored). No such ruling is in this round. The fixer searched the vendored texts and found only editors' notes on the later verse homily; I confirmed one (npnf213 line 12557: "his metrical homilies (to be described presently)", an editor's line) and that Narsai's homilies are in REGISTRY.yaml (line 17922) with no source record in this world. The decline matches round 1's condition and leaves no untrue sentence. Not a finding; the question stays with the lead.

## Findings

None.

## For the project lead

- The Aphrahat colophon year. The ancient colophon's Greek year 823, latter Canun, gives January 512 by the Seleucid count; Parisot's printed "510" appears to be his slip. syr.term.mar now voices 512 and its locus reports the editor's 510. syr.source.aphrahat-select-demonstrations still says 510 (round 1 listed it for the build thread). This bears on the open question of voicing editor-converted years.
- The memra "fifth and sixth centuries" span stays out pending your ruling on Brock and on whether a Narsai source should be linked.

## What was searched

- `git diff --name-only db7a083a e6f81dc3 -- records/syr`, and the diffs of all seven assigned records (five show no change).
- `git diff aeb86dcd e6f81dc3` for syr.term.mar and syr.term.memra (date items).
- Both changed records read whole at HEAD.
- Notes files, section "Round 1 review fixes", for heresiological-self-definition, term.mar, term.memra.
- Parisot 1894, lines 3600-3630 and 3740-3775.
- Patrologia Syriaca I.2, lines 505-515, 560-790, 878-888, 44190-44202; every numbered section opening ("^N. ") in the file.
- records/syr/source/syr.source.aphrahat-demonstrations-parisot.md for the file it names.
- npnf213 line 12557; REGISTRY.yaml for Narsai.


## Disposition

Written by the build thread after the recheck, 2026-12-20. No finding. Nothing to apply. The records in this part stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
