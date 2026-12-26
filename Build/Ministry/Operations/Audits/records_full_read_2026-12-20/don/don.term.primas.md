# don.term.primas

Sentences read: 22 | supported+fair: 19 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 2 | held: 0

## Changes

1. Field `plain_meaning`. OLD: "So there were two primates in one city, as there were two bishops in every town." NEW: "So there were two primates in one city, as there were two bishops in many towns." Class: stretch (universal). Passage: cic/texts/npnf101_augustine-confessions-letters.xml, lines 28022-28024 (Letter 43, section 16, inside lines 28005-28037): "so that wherever there were two bishops, through this dissension doubling their number". The letter speaks of towns where two bishops stood, not of every town. New sources entry `don.source.augustine-donatist-correspondence` (license copied from that source's existing entries, public-domain).

2. Field `senses.evidential`. OLD: "Documented as a line of names and as the focus of a documented crisis. Undeveloped as an office: nothing in the vendored corpus describes its election procedure, its formal powers, or how its holders understood the role, and this build did not develop the term beyond Doc_03's one-line entry and Doc_05's passing treatment." NEW: "We name the line at Carthage: Donatus, then Parmenian, then Primian. A primate could judge a fellow bishop. Primian of Carthage heard the case of a bishop of Thubursicubur and condemned him. We do not set out for you the rules of the office or the full reach of its powers." Class: false limit plus record talk ("Documented", "vendored corpus", "this build", Doc numbers). Passages: (a) cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 18777-18778 (Answer to Petilian, Book III, ch. 34, section 40): "A certain Cyprian, a colleague of his from Thubursicubur, ... was brought before Primianus of Carthage, and condemned." This shows a primate's ruling, so "nothing describes its formal powers" was too strong. (b) cic/texts/optatus_against-the-donatists.txt, line 1938 (Book III, ch. 3): Donatus "wished to have even all his own colleagues beneath him". (c) Succession: optatus file line 153 (Book I, ch. 10): Majorinus "on whose Chair you sit" said to Parmenian; line 1938 "Donatus, Bishop of Carthage"; npnf101 line 28361-28364 (Letter 43.26) Maximianus against Primianus. The last sentence is a statement of the voice's own horizon (see Not settled). New sources entry `don.source.augustine-answer-to-petilian` (license public-domain, copied).

## Checked and left as it is

- "Our senior bishop sat at Carthage. Donatus held it, then Parmenian, then Primian." Optatus Book I ch. 10 (line 153, "Majorinus ... on whose Chair you sit" to Parmenian; Majorinus "your father's father"), Book III ch. 3 (line 1938, "Donatus, Bishop of Carthage", "the first of the Bishops" at line 1942), Answer to Petilian III.34.40 (line 18778, "Primianus of Carthage"). Order is fair: Optatus writes to Parmenian at Carthage; Letter 43 (397) has Primianus there.
- "Our rival claimed the same see for its own man at the same time." Optatus I.19 (line 187): Majorinus consecrated "although Caecilian was already the Bishop".
- `senses.informational`: Maximian made rival against Primian; Letter 43.26 (npnf101 lines 28361-28370): "had himself ordained as a rival bishop in his place"; "Primianus was delivered by the other bishops of his communion in Africa". Place names and years: see Not settled.
- `senses.personal`, `senses.translational`, `false_friend`, `use_note`: fair. The "rulings had real disciplinary force" line stands on Answer to Petilian III.34.40.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Built from Doc_06 SS1 entry 016 (Tier 2, no promotion forwarded). No deployment chunk built this cycle. Development is genuinely modest: Doc_03's one-line entry plus Doc_05 SS4's succession list is the whole of the source material, and the record says so rather than filling the office out.
```

## Not settled

- Horizon statement, new: "We do not set out for you the rules of the office or the full reach of its powers." It replaces a false limit. It is the voice's own horizon. Optatus I.18-19 (lines 205-230) tells how Caecilian and Majorinus were consecrated at Carthage; the new line does not deny that.
- Place names in `senses.informational`: "at Cebarsussi" and "the Bagai council". In the vendored texts with source records these names stand in Augustine's Contra epistulam Parmeniani III (cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt, lines 7592-7600, 7644-7650: "Bagaiensi concilio", "trecenti et decem Donatistae") and Contra Cresconium III (same file, lines 46913-46920: "in oppido Bagaiensi"), both outside their source records' scope (presence or dating only), and in NPNF editor's notes (npnf104 lines 10836, 10909, 11510). Within scope, On Baptism I.5.7 (npnf104 lines 10906-10910) says only "their own Council". I left the names as they stand because many don records tell the Bagai council by name; the project lead may decide whether the scope covers them.
- Dates: `senses.informational` "in 393", "of 394"; `use_note.years` 311-439. Rest on the NPNF editor's notes and the standard chronology. Left as they are.
- `confidence.divergence_note` still says Monceaux's remark is a modern characterization; unvoiced, not touched.

## Round 1 review fixes

Review: don_full_read_review_round1_part6_2026-12-20.md. Result: Pass; no finding names this record. No change.
- Ruling on "We do not set out for you the rules of the office ...": fair; left.
- "Cebarsussi" and "Bagai" in `senses.informational`: left for the project lead (Matter 8).
- divergence_note (Monceaux remark): left for the project lead.
