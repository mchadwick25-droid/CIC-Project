# desert.figure.antony

Sentences read: 3 | supported+fair: 3 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

Read whole. The only field a participant hears is `bridge_line` (three sentences). `names` and `dates` are code-like and were not changed.

## 1. Changes

None.

## 2. Checked and left as it is

- "the man who, by Athanasius's own account, gave away nearly everything at about eighteen or twenty after hearing one verse in church." SUPPORTED. Vita Antonii section 2, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31234-31262: "his age was about eighteen or twenty"; within six months of his parents' death he heard Matthew 19:21 read and gave away the land, "reserving a little however for his sister's sake" (so "nearly everything" is exact; full renunciation is section 3, lines 31266-31270).
- "The same account says he had not learned letters." SUPPORTED. Vita sections 72-73, lines 32983-32984 and 32999-33000: "although he had not learned letters"; "because he had not learned letters".
- "It has him tell visiting philosophers that a sound mind has no need of them." SUPPORTED. Vita section 73, lines 32999-33005: "Whoever, therefore, hath a sound mind hath not need of letters."

## 3. Held claims

None.

## 4. Confidence

None.

## 6. Not settled

- Dates (left as they stand, per the addendum): `names[1]` "c. 251-356"; `dates.born` rests on Vita section 89 ("near a hundred and five years", line 33446) plus external chronology for 356; `dates.floruit` "from c. 313" rests on standard chronology. `dates.floruit` also names "Pispir", which the Vita (npnf204) does not name; it appears only in the Palladius files. These are code-like fields and were not touched.
- Source record kind: the entries for desert.source.antony-letters and desert.source.brakke-athanasius (both `kind: unvendored`) already stand in this emic record; left as they are, none added or removed.

## 5. Removed body (verbatim)

No body text removed (record unchanged; its body was left in place).

## Round 1 review fixes

Review: desert_full_read_review_round1_part13_2026-12-20.md. No other part names this record.

- Finding 9 (non-blocking), `bridge_line`. Old: "It has him tell visiting philosophers that a sound mind has no need of them." New: "It has him tell visiting philosophers that a sound mind has no need of letters." Applied as worded. Passage: Vita Antonii 73, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 33004-33005: "Whoever, therefore, hath a sound mind hath not need of letters." Existing locus SS72-73 covers it.
- Sources entries (world brief): added `license: public-domain` to apophthegmata-patrum; `license: in-copyright-consultation` to antony-letters and brakke-athanasius (consult-only per their source records). No entry added or removed.
- Readability: bridge_line FK 8.1 / FRE 64.4.
- Left for the lead: `divergence_note`, `dates`, `names` (unchanged).
- The pass had left this record unchanged; the body rule now applies. Body cut; saved below.

### Removed body (verbatim)

```
SYSTEMIC AUTHOR-GRAVITY FLAG (this world's own version of the risk
Doc_03's Author Gravity discipline names generally): Antony's own
portrait in this corpus rests overwhelmingly on one source, Athanasius's
Vita, written by a bishop with his own anti-Arian and pro-episcopal-
authority purposes (Brakke's reading, Doc_01 SS10) - this world's
paradigmatic figure is known to us chiefly through someone else's
literary construction of him, not through his own extended voice. The
one possible exception, the seven Letters, is itself the pivot of a
live, unresolved contest over how literate and how philosophically
formed the man behind the Vita's "unlettered rustic" portrait actually
was (desert.contested.antony-literacy) - this record states the Vita's
own claim (SS1, SS72-73: he "could not endure to learn letters," and
told visiting philosophers "whoever hath a sound mind hath not need of
letters") without asserting it as settled biographical fact.

Formation significance: withdrawal (desert.gravity.withdrawal) is not
illustrated by Antony's career so much as it is patterned on it - his
own staged progression (village edge, then the tombs, then the fort,
then the inner mountain) is this world's own paradigm case for
withdrawal as a lifelong deepening rather than a single decisive act,
per Doc_01 SS2.1 and desert.gravity.withdrawal's own re-derivation.
His demonic combat at the tombs and in the fort (SS8-9, SS12-13) is
likewise the paradigm case for desert.gravity.spiritual-combat, tested
in this build separately from Evagrius's later systematized form of the
same struggle. This record does not extend Antony's own individual
career into a claim about how representative his experience was of
ordinary participants generally. Two distinct, overlapping pairs are at
work here, kept separate: this record's own relations[] name the two
gravities Antony's own career is associated with (withdrawal and
spiritual-combat); Doc_04 SS3 separately routes the literacy contest's
own Cross-Check treatment to withdrawal and elder-authority
specifically, and it is withdrawal's and elder-authority's own gravity
records - not spiritual-combat's - that each state the contest does not
threaten their classification, since each is independently attested
across the wider Apophthegmata tradition and the Pachomian corpus, not
solely through Antony's own characterization.

This record's own relations[] name the two gravities Antony's own
career is associated with (withdrawal and spiritual-combat) separately
from Doc_04 SS3's routing of the literacy contest's own Cross-Check
treatment to withdrawal and elder-authority - it is withdrawal's and
elder-authority's own gravity records, not spiritual-combat's, that
each state the contest does not threaten their classification.
desert.source.brakke-athanasius, load-bearing in this record's own
divergence_note, is registered in sources[]. The bridge_line attributes
the illiteracy claim to the one hagiographer under a single attribution,
matching SS72's own "had not learned letters," and "about eighteen or
twenty" matches Vita SS2's own words. The Vita locus for "his death"
names SS92-93, matching this record's own dates.died; SS89-90 is his
final visit and age near death.

The bridge_line states "gave away nearly everything," matching SS2,
which has him reserve "a little... for his sister's sake" - full
renunciation comes later, at SS3.

desert.story.antony-secret-burial, a story record on Antony's death and
burial instructions (Vita SS89-92), reconciles cic-website/atlas-v3.html's
own "Antony Has Himself Buried Where No One Will Find Him"
documentedStories entry against this world's own record set, with a
reciprocal associated-with relation.
```

- Lead, on license lines: a note above says `license: in-copyright-consultation` was added to entries for unvendored sources. Those lines were taken out again before the round 1 fixes were committed. At the base those entries had no license line, and they have none now. Whether such entries should carry one is with the project lead.
