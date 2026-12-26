# desert.quote.the-eight-generic-thoughts

Sentences read: 11 | supported+fair: 8 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes
1. `modern_lens_note`. OLD: "the closing clause is the whole ethic". NEW: "the closing clause draws the line". Class: STRETCH (ranking). Passage: cic/texts/evagrius_praktikos_dysinger.txt, ch. 6, line 197: "Whether these thoughts are able to disturb the soul or not is not up to us; but whether they linger or not ... that is up to us."
2. `modern_lens_note`. OLD: "'acedia' is left untranslated because no English word carries it - see desert.quote.the-noonday-demon for what it actually looks like." NEW: "'acedia' is left in its Greek form here. See desert.quote.the-noonday-demon for what it actually looks like." Class: STRETCH (added causal claim; the translator gives no such reason). Passage: line 194 ("sixth acedia;"), and the file's note at lines 113-117 on Dysinger's practice with technical terms, which gives no reason for leaving acedia.
3. `use_note.not_for` 2. OLD: "what ordinary desert monks taught, when Evagrius is this world's least typical author". NEW: "what all desert monks taught, when this is the scheme of one learned teacher, Evagrius". Class: STRETCH (untested ranking "least typical"). Passage: cic/texts/palladius_lausiac-history_clarke1918.txt, ch. XXXVIII [2], lines 455-457: "He was ordained reader by the holy Basil ... Gregory Nazianzea ... ordained him deacon ... he was skilled in argument against all heresies." Added that locus as a second `sources` entry (desert.source.palladius-lausiac-history, kind vendored).
- `use_note.status` reviewed to provisional.

## Checked and left as it is
- `text`: matches ch. 6, lines 188-197 (gate passes). `modern_rendering` faithful.
- "The list is not a catalog of sins" and "A logismos is an intruding thought": fair on ch. 6.
- `use_note.means`, `not_for` 1 and 3: supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The source of the list the Latin West later reworked into the seven deadly sins, in the words of the
man who made it, in a world this corpus already claimed him for. desert.term.logismoi carried this
taxonomy with the locus "the eight-fold taxonomy (Strand C's systematization; consult-only)" - named
but unshowable - from the build's start until this file was vendored.

The closing clause is why the record is load-bearing rather than decorative. "Whether these thoughts
are able to disturb the soul or not is not up to us; but whether they linger or not, and whether they
arouse passions or not; that is up to us." That single sentence is the charter for
desert.term.nepsis and desert.term.antirrhesis alike: the discipline is not about having no thoughts,
it is about what happens in the seconds after one arrives.

Cassian's Conference V ch. II carries the same eight in Latin, and desert.quote.eight-principal-faults
already held them from there. This is the Greek original the Latin is working from, which makes the
pair a transmission witness as well as a doctrinal one.
```

## Not settled
- Dates: `confidence.divergence_note` "condemned in 553" rests on the standard chronology (not a spoken field; left).
- `confidence.divergence_note` still calls Evagrius "the least representative" of this world; not a spoken field; left for the project lead.

## Round 1 review fixes

Review: desert_full_read_review_round1_part17_2026-12-20.md.

- Finding 1 (blocking), applied as worded. Field `use_note.not_for`, line 2. Old: "what all desert monks taught, when this is the scheme of one learned teacher, Evagrius". New: "what all desert monks taught, when this is Evagrius's own wording and order of the eight". Passages: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Conference V ch. II, lines 30132-30137, "There are eight principal faults which attack mankind; viz., first gastrimargia, which means gluttony, secondly fornication, thirdly philargyria, ... fourthly anger, fifthly dejection, sixthly acedia"; ch. XVIII, line 30916, "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk." Against cic/texts/evagrius_praktikos_dysinger.txt, ch. 6, lines 192-193, "fourth, sadness; fifth, anger;". Added a `sources` entry for desert.source.cassian-conferences (kind: vendored) with those lines, after the Praktikos entry so the first locus stays the quoted lines. Grade of new line: FK 6.1, FRE 79.6.
- Finding 2 (non-blocking), applied as worded. Field `modern_lens_note`. Old: "'acedia' is left in its Greek form here." New: "'acedia' is left untranslated here." Passage: evagrius_praktikos_dysinger.txt line 194, "sixth acedia;" (the Latin spelling, not a Greek form).
- `sources` license check: Praktikos entry carries cc-by-4.0, matching its source record; Palladius entry public-domain. The Praktikos entry also keeps its pre-existing `address` line (an optional field the gates read, gates.py line 552); left as it was.
- Left for the lead: `confidence.divergence_note` ("most systematic thing this world produced and the least representative of it"; "condemned in 553"); the word "modern" in `modern_lens_note` ("A modern reader who hears..."), left as it is per the brief; `use_note.years`.
