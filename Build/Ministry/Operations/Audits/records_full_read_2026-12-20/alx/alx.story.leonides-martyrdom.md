# alx.story.leonides-martyrdom

Sentences read: 38 | supported+fair: 32 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 2 | changed: 7 | held: 0

## Changes
1. `text`. OLD: "So she hid all his clothes, and shame kept him home." NEW: "So she hid all his clothes, and so kept him home." Class: stretch (added cause; Eusebius gives no shame). Passage: Eusebius HE VI.2.5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32549-32554: "she hid all his clothing, and thus compelled him to remain at home."
2. `telling`. OLD: "So she hid all his clothes, and shame kept him at home." NEW: "So she hid all his clothes, and that kept him at home." Same class and passage.
3. `telling`. OLD: "He wrote a century later, from our church's memory, from Origen's own letters and from reports about him." NEW: "He wrote a century later, from letters and from people still living who had known Origen." Class: unsupported specific (Eusebius says "certain letters", not Origen's own; "our church's memory" is not his word; the claim that they were Origen's letters is the NPNF editor's note). Passage: HE VI.2.1, lines 32514-32518: "we shall state a few facts concerning him as briefly as possible, gathering them from certain letters, and from the statement of persons still living who were acquainted with him."
4. `absent_detail`. OLD: "We have no word from Leonides himself, only the fact of his death and his son's letter as Eusebius reports it; the mother is unnamed - present, decisive, and anonymous, the whole problem of our knowledge in one figure. The prison letter's text beyond the one quoted line is lost." NEW: "We have nothing written by Leonides himself. Eusebius tells how he taught his son the Scriptures and how he died. The mother is present and decisive, yet she goes unnamed. Of the prison letter, Eusebius gives only one line." Class: FALSE LIMIT ("only the fact of his death and his son's letter": Eusebius tells much more of Leonides) plus a claim resting on the editor ("is lost" comes from the NPNF endnote). Passages: HE VI.2.7-10, lines 32566-32599: "his father, besides giving him the usual liberal education ... drilled him in sacred studies, requiring him to learn and recite every day ... his father rebuked him seemingly to his face ... But by himself he rejoiced greatly and thanked God"; VI.2.6, lines 32555-32563: one sentence of the letter. "nothing written by Leonides": searched all alx source-record files for Leonides/Leonidas (npnf201, npnf203 De viris 54, anf04, anf02, anf06, npnf202, palladius): no writing of his. Mother unnamed: Eusebius VI.2 and De viris 54 (npnf203 lines 40519-40531) name her nowhere.
5. `reading_card.historians_conclude`. OLD: "...which the NPNF editor McGiffert reads as 201-202; Eusebius's Chronicle agrees." NEW: "...which the NPNF editor McGiffert reads as 201-202, and he says Eusebius's Chronicle agrees." Class: rests on editor (the Chronicle is not vendored; only McGiffert's note says so, lines 32456-32459).
6. `sources[0].locus` given exact lines for the changed sentences. `use_note.status` reviewed to provisional.
7. Body emptied (below).

## Checked and left as it is
- Tenth year of Severus, persecution in Alexandria, Leonides beheaded while his son was young: HE VI.1 and VI.2.2, lines 32428-32437 and 32521-32524.
- Seized and imprisoned; the mother's pleading; the hidden clothes; the letter "Take heed not to change your mind on our account": VI.2.3-6, lines 32536-32563 (quotation matches, line 32562).
- "not yet seventeen", "eldest of seven children" (mother and six younger brothers), property confiscated: VI.2.12-13, lines 32607-32613; also De viris 54, npnf203 lines 40523-40527.
- "sixteen-year-old" is fair for "not quite seventeen".
- `modern_contrast`: Eusebius admires zeal and love of piety (VI.2.6), credits Providence through the mother (VI.2.4); Clement's censure of rushing on death matches the companion quote at anf02 lines 37819-37827 (Stromata IV.4).
- `reading_card` lines on Providence, the "first evidence" of wisdom, and that only Eusebius tells the household details: VI.2.4-6. De viris 54 gives the family's poverty but not the clothes.

## Held claims
None.

## Confidence
None.

## Not settled: dates
- `text` and `telling`: "about the year 202"; `use_note.means`: "in about 202"; `telling` and `reading_card.setting`: "a century later". The year rests on McGiffert's note (lines 32456-32459); Eusebius gives only "the tenth year of the reign of Severus". `use_note.years` 202-203 left.

## Removed body (verbatim)
```
Serves F5-P (did belonging cost you - family, standing: it cost this
family a father and its property) and F3-I (was it actually dangerous:
episodic, real, and lethal). The restrained-zeal element also grounds
the F6-E rash-martyrdom answer alongside Clement's censure. The unnamed
mother is called out in absent_detail, not silently narrated.
```

## Not settled
- `narrative_tier_justification` (unvoiced) still says Eusebius wrote "from Alexandrian community memory and, he says, from Origen's own letters"; Eusebius says only "certain letters" and living witnesses. Left, since the field is not spoken.
- `reading_card.setting` says Eusebius wrote "at Caesarea"; Socrates calls him "Eusebius of Caesarea" (npnf202 line 3346), which supports his see, not where he wrote. Left.

## Round 1 review fixes

Review file: alx_full_read_review_round1_part10_2026-12-20.md.

- Finding 4 and ruling 7 (applied as worded). Field `narrative_tier_justification` (cited by `reading_card.sources.setting`). Old: "written a century later from Alexandrian community memory and, he says, from Origen's own letters and reports about him." New: "written a century later from certain letters and from people still living who knew Origen, as he says." Passage: Eusebius HE VI.2.1, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32516-32518: "gathering them from certain letters, and from the statement of persons still living who were acquainted with him." "Origen's own letters" is McGiffert's endnote (line 32473), and Eusebius names no "community memory" here, so both went, as the reviewer's wording does.
- Ruling 8: sound. No change.
