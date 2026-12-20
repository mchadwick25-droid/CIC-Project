# desert.term.diakrisis

Sentences read: 16 | supported+fair: 10 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 1 | changed: 5 | held: 1

## Changes
- `use_note.not_for`, line removed. OLD: "Attributing the phrase mother of all virtues to Cassian, a claim we do not make". Class: FALSE LIMIT. Cassian, Conference II.4 (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 27338-27346), Abbot Moses speaking: "no virtue can possibly be perfectly acquired or continue without the grace of discretion. And so by the judgment of the blessed Antony as well as of all others it has been laid down that it is discretion which leads a fearless monk by fixed stages to God ... For discretion is the mother of all virtues, as well as their guardian and regulator." The removed body called the attribution "fabricated"; the vendored text carries it.
- `senses.informational`. OLD: "It recurs across named elders in the sayings tradition regardless of settlement, and it is the mechanism by which every other practice was calibrated: this world's formation had no fixed syllabus, so discernment did the work a curriculum does elsewhere." NEW: "It recurs across the sayings of the elders. It is the means by which every other practice was measured. In Cassian's Conference, Abbot Moses calls it the mother of all the virtues and their guardian. He says it leads a monk by fixed stages to God." Classes: "named elders ... regardless of settlement" STRETCH (the vendored Syriac sayings on discretion are mostly given as "an old man said" and do not show settlement spread; e.g. cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 1436); "this world's formation had no fixed syllabus" CONTRADICTED for the common houses (Cassian, Institutes II.4, npnf211 line 17105: "the number of Psalms is fixed at twelve"; the Ethiopic Pachomian rules), and the "curriculum" link an added causal claim. The measuring role now rests on Conference II.4 as quoted above; no new quotation marks added.
- `use_note.means`. OLD: "..., and it did the work of a curriculum in this world." NEW: "Diakrisis meant the trained skill of judging rightly between thoughts, deeds, and counsels, and it guided and weighed all our other ways." Same class and passage ("practices" became "deeds" for reading level).
- `senses.evidential`, first sentence. OLD: "Attested across the sayings tradition - itself filtered through later, anonymous compilers who arranged and selected what survives, so how far the pattern crossing settlement lines reflects the settlements themselves and how far it reflects the compilers' own hand is not settled." NEW: "The sayings of our elders teach it: fasting, work and watching help a person only when they are mingled with discernment. Later hands gathered those sayings and set them in order." Classes: record-talk barred in this field ("Attested", "survives"); the settlement-line point falls with the informational change. Passage: Budge, Questions and Answers no. 31 (line 1436): "How can a man find God? By fasting? By works? By watching? By mercy?" And he said, "By means of these certainly when they are mingled with discretion".
- `sources`: apophthegmata locus given nos. 88, 102, 447 and Questions and Answers no. 31 with lines; cassian-conferences locus given II.2, II.4, II.10 and the Institutes preface with lines.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `plain_meaning` ("It set the measure for all our other practices"): supported by Conference II.4 as quoted.
- `senses.evidential`, Cassian sentence: "writing in Latin for a Gallic audience" supported by Cassian's own preface to the Institutes (npnf211, lines 16521-16523): "a new establishment in the West, in the parts of Gaul". "as the teaching he received in Egypt": Conference II.2 (lines 27200-27252).
- `senses.evidential`, pattern sentence: supported by several sayings: Agathon (Budge line 232), Poemen on fasting (line 260), Ammon (line 966: "Thou art not able to do any one of these things, but go, sit in thy cell").
- `senses.personal`: supported by Conference II.2 (lines 27244-27245: "as they were not sufficiently instructed by their elders they could not obtain judgment and discretion") and II.10 (lines 27530-27537: "so as not to trust at all in your own judgment").
- `senses.translational`, `quick_meaning`, `use_note.not_for` lines 1 and 3.

## Held claims
- "regardless of settlement" (no vendored passage shows the spread by settlement).

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from Doc_06 SS1.5 (Tier 1; anchors gravity 5) and Doc_05
SS11's ecological-hub finding (diakrisis is the most cross-referenced
term in the lexicon - reflected in this record's six relations, the
graph's hub). The fabricated "mother of all virtues"/Cassian
attribution is deliberately not reintroduced; Conference II is cited
as Cassian's record of the teaching, no epithet claimed.

The Cassian export screen - retrospective Latin curation, decades
later, for a new audience - is stated in the evidential sense itself,
where the Conference is actually cited, not only as a locus label. The
informational sense's claim that this recurs "regardless of settlement"
rests on the sayings collection, whose own source record states every
citation carries the compiler screen (selection, arrangement, and
possible cross-strand harmonization are the editors' work); that
caveat is carried in the evidential sense, matching xeniteia's phrasing
for the same source.
```

## Not settled
- Dates: `senses.evidential` "writing decades later" rests on the standard chronology; left. `use_note.years` 320-430 left.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/desert_full_read_review_round1_part3_2026-12-20.md. No dates to restore in this record. Other review parts were searched for this id.

- F11, `senses.evidential`. OLD: "an eager newcomer asks an elder for an extreme practice and is redirected toward something more moderate" NEW: "a monk asks an elder about a hard practice and is turned toward a more modest one". Applied as worded. Passages, cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt: line 260 ("Abba Joseph asked Abba Poemen what was the proper way in which to fast"), line 966 ("an old man in a cell, who performed many ascetic labours ... went to Abba Ammon"), line 232 (Agathon questions his own disciples). None has a newcomer.
- Part 7 ("mother of all virtues" and the Poemen guard): already correct in this record; nothing to apply.
- Sources (license check of every entry): the `desert.source.apophthegmata-patrum` entry had no `license` line. Added `license: public-domain` (Budge 1907, cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt; the same entry carries public-domain in other desert records). Unvendored-kind entries without a license line were left as they are under the waiver.
