# alx full-read fix pass: independent review, round 1, part 15

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.

VERDICT: REVISE (2 blocking, 5 non-blocking; 0 dates to restore)

Both blocking findings are in `alx.contested.ecology-wide-primacy`. The other three changed records have only small non-blocking points, or none.

| Record | Sentences changed | Result |
|---|---|---|
| alx.contested.allegory-from-within | `concedes`: 1 sentence replaced by 3; source locus lines added; status to provisional; body cut | Pass, with 1 non-blocking point (finding 7) |
| alx.contested.desert-attribution | `held_against[0]` (3 sentences), `held_against[1]` (2), `concedes` (5); Palladius source added; status to provisional; body cut | Pass, with 2 non-blocking points (findings 5, 6) |
| alx.contested.ecology-wide-primacy | `held_against[0]` (6 sentences), `held_against[1]` (5), `concedes` (6); four source loci added; status to provisional; body cut | REVISE (findings 1, 2 blocking; 3, 4, 6 non-blocking) |
| alx.demo.who-was-jesus | `exchange[1].text`: a clause and the word "whole" removed; body cut | Pass |

Front matter for all four: no confidence mark changed. `use_note.status` is now provisional on the three contested records. The demonstration has no `use_note` block, before or after, as with every alx demonstration. All four bodies are now empty. All four front matters parse as YAML. No record-talk words were added to the one emic spoken field (who-was-jesus).

## Findings

### 1. BLOCKING. alx.contested.ecology-wide-primacy, `concedes`: false limit

Record words: "That the majority reached the same change of soul through it is not shown. Outside desert tellings such as Antony and Paul the Simple, no text here shows the unlettered being formed within."

Both limits are contradicted by vendored texts that have source records in this world:

- Origen, Contra Celsum I.9, `cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml`, lines 36365-36375 (source record `alx.source.origen-contra-celsum`): "let us inquire, with respect to the great multitude of believers, who have washed away the mire of wickedness in which they formerly wallowed ... to have become reformed and improved in their habits ... all men, with very few exceptions, would not obtain this (amelioration of conduct) which they have obtained through a simple faith". Contra Celsum I.27, lines 37155-37156: "among the multitude of converts to Christianity, the simple and ignorant necessarily outnumbered the more intelligent". A teacher of this world says outright that the simple majority of believers was changed through faith. That is a teacher's claim, made from outside and about believers everywhere. But "is not shown" says no text here gives it at all, and that is false.
- Palladius, Lausiac History IV.1, `cic/texts/palladius_lausiac-history_clarke1918.txt`, line 211: "VERY many indeed of the men and women who reached perfection in the Church of Alexandria ... Among these was Didymus the blind author ... he had never learned to read nor gone to school." This is not a desert telling. It is the formation of a man who could not read, in the Church of Alexandria. The fixer cites this same passage in `alx.contested.desert-attribution`.
- Clement, Paidagogos III.11, `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 26367-26373, speaks to the unlettered hearer: "It is said, I have not learned letters; but if thou hast not learned to read, thou canst not excuse thyself in the case of hearing ... faith ... is taught without letters; and its handbook, at once rude and divine, is called love ... It is in your power to listen to divine wisdom, ay, and to frame your life in accordance with it." Origen, Contra Celsum VII.4, lines 57867-57869: "for the most part it is unlettered persons who perform this work" (driving out demons by prayer).

Why it matters: this is the record that names the world's central honest limit. As now worded, it denies what Origen and Palladius say. The real gap is narrower. No text shows, from within, the rural, Coptic-speaking majority of Egypt being changed.

Minimal fix: "Origen says the great mass of simple believers were changed in their ways through simple faith. He says it as a teacher, about believers everywhere. Clement tells those who cannot read that faith is taught without letters. But outside desert tellings such as Antony and Paul the Simple, no text here shows from within how the rural, Coptic-speaking majority of Egypt was changed."

### 2. BLOCKING. alx.contested.ecology-wide-primacy, `concedes`: over-removal of the sacramental channel, and a clash with alx.demo.someone-like-me

Old words (diff): "The majority reached the same Scripture and the same transformation through the sacramental whole-community channel - THAT channel is well-attested". The notes hold "sacramental" with this reason: "no passage read here describes the majority's reception of the sacraments as such. ... Searched the Festal Letters, Clement's Paidagogos and Stromateis."

The searched files carry it:
- Clement, Stromateis I.1, anf02 lines 27352-27356 (source record `alx.source.clement-stromateis`): "as also some in the dispensation of the Eucharist, according to custom enjoin that each one of the people individually should take his part."
- Clement, Paidagogos I.6, anf02 lines 19414-19422 (source record `alx.source.clement-paidagogos`): "all who have abandoned the desires of the flesh are equal and spiritual before the Lord. And again he writes in another place: 'For by one spirit are we all baptized into one body, whether Jews or Greeks, whether bond or free, and we have all drunk of one cup.'"

The fixer was right to remove "the same transformation" (finding 1 deals with that). But the baptism-and-table channel is supported, and it matters. It is the one way past the reading layer that the old record named. The new `concedes` names only the fast, the Easter feast and the list of books. Also, `alx.demo.someone-like-me` (left unchanged, and read as fair by its fixer against these same Clement lines) still says: "What reached everyone was the water and the table ... That door, at least, we can show you was open." The two records now tell the same matter two ways. One holds the sacramental channel as unshown, and the other voices it as shown.

Minimal fix: add after "for the whole church.": "Clement says each one of the people took a part of the Eucharist. He says bond and free were baptized into one body."

### 3. NON-BLOCKING. alx.contested.ecology-wide-primacy, `held_against[1]` and `concedes`: Paul the Simple treated as unlettered

Record words: "The bridges that seem to reach past them are desert tellings. ... The other is the tale of Paul the Simple, a rustic peasant, in Palladius." Also `concedes`: "Outside desert tellings such as Antony and Paul the Simple, no text here shows the unlettered being formed within."

Palladius XXII, line 355: "A certain Paul, a rustic peasant, exceedingly guileless and simple". Palladius never says Paul could not read. "Simple" here means guileless, not unlettered. The record hedges with "seem", so this is not wrong. But the `concedes` sentence counts Paul among "the unlettered" with no text saying so.

Minimal fix (if finding 1's wording is not used): "Outside desert tellings such as Antony, who had not learned letters, and Paul the Simple, a rustic peasant, no text here shows from within how the rural majority was changed."

### 4. NON-BLOCKING. alx.contested.ecology-wide-primacy, `held_against[0]`: "only from outside" leaves out Basilides

Record words: "These texts show both, but only from outside. Dionysius tells of martyrs in cities and villages."

Eusebius HE VI.5.3-7, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines about 32975-33003: Basilides, "one of the officers of the army", led Potamiaena to death. Later "he is reported to have said that Potamiæna, for three days after her martyrdom, stood beside him by night"; "And many others in Alexandria are recorded to have accepted speedily the word of Christ in those times. For Potamiæna appeared to them in their dreams and exhorted them." This is a reported inside account of martyrdom changing an ordinary soldier and others. No text says whether they could read, so the "unlettered majority" limit still holds. But "only from outside" is thinner than the text.

Minimal fix: add "Eusebius tells that a soldier, Basilides, and many others in Alexandria came to faith after Potamiaena's death. He does not say whether they could read."

### 5. NON-BLOCKING. alx.contested.desert-attribution, `held_against[0]`: "nearby"

Record words: "Antony first learns the discipline from an old hermit in the next village and from good men nearby."

Vita 3, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 31280-31283: "there was then in the next village an old man who had lived the life of a hermit from his youth up ... then if he heard of a good man anywhere, like the prudent bee, he went forth and sought him". The text says "anywhere", not "nearby". This is a small narrowing, and the point of the sentence still holds (lines 31277-31279: "all who wished to give heed to themselves practised the discipline in solitude near their own village").

Minimal fix: "and from other good men he went out to find."

### 6. NON-BLOCKING. alx.contested.desert-attribution `held_against[1]` and alx.contested.ecology-wide-primacy `held_against[1]`: added contrast "uneven ... yet"

Record words (desert): "The Life itself is uneven on Antony's learning. It says he had not learned letters, yet it also says he wrote an answer to the emperors." The ecology record has the same words.

Both halves are exact: Vita 72, lines 32983-32984: "although he had not learned letters"; Vita 81, lines 33196-33201: "saying that he did not know how to write an answer to such things ... he consented that they should be read, and wrote an answer approving them". But the Life does not set these against each other, and "wrote" may mean he had it written. "Uneven" and "yet" are the fixer's own contrast link, a named Stretch class. In an etic `held_against` it is a mild reading, not a wrong claim.

Minimal fix (both records): "The Life says he had not learned letters. It also says he wrote an answer to the emperors. It does not say how he wrote it."

### 7. NON-BLOCKING. alx.contested.allegory-from-within, `concedes` (changed) and `held_against[0]` (unchanged)

(a) New words: "Then Coracion, who led the teaching, said he would no longer hold it." The fixer was right to drop "patiently won them over". But the passage goes on, HE VII.24.9, npnf201 lines 41377-41380: "And some of the other brethren expressed their gratification at the conference, and at the spirit of conciliation and harmony which all had manifested." Ending on Coracion alone is thinner than the text. Optional fix: add "Some of the others said they were glad of the meeting."

(b) `held_against[0]` (not changed in this pass): "Nepos of Arsinoe, an Egyptian bishop". HE VII.24.1, lines 41288-41289, says only "Nepos, a bishop in Egypt". The tie to Arsinoe comes from VII.24.6 (his teaching prevailed in that district), not from his see. Optional fix: "Nepos, a bishop in Egypt whose teaching held the Arsinoite district".

## Dates to restore

None. No AD year or span was removed or changed in the four changed records. Each `use_note.years` is the same as at base.

## Rulings on the fixers' unsettled items

- alx.contested.allegory-from-within, `use_note.years` 248-265: dates policy. Not a spoken sentence. Passed to the project lead.
- alx.contested.desert-attribution, `use_note.years` 270-362: dates policy. Passed to the project lead.
- alx.contested.ecology-wide-primacy, `use_note.years` 180-373: dates policy. Passed to the project lead.
- alx.demo.who-was-jesus: none listed.
- alx.contested.origen-positions (unchanged), `use_note.years` 203-254: dates policy. Passed to the project lead.
- alx.demo.someone-like-me and alx.demo.woman-authority (unchanged): the `sources` name other records, not vendored texts. That is a structure question, not about a spoken sentence. Passed to the project lead.

No unsettled item in this set is about a spoken sentence, so there is nothing to rule on sentence by sentence.

## Second read of unchanged records

The UNCHANGED list has three records, so I read all three, sentence by sentence.

- **alx.contested.origen-positions.** No finding. `held_against[0]`: Rufinus's own preface says Jerome "so smoothed and corrected them in his translation ... His example, therefore, we follow" (anf04 line 22318 and following). The ANF editor says Jerome "strongly accuses Rufinus of unfaithfulness as an interpreter, while he also inveighs bitterly against Origen himself" (lines 22127-22130). The field is etic and fair. `held_against[1]`: De Principiis praef. 3, lines 22441-22451 ("leaving, however, the grounds of their statements to be examined into ... keeping silence as to the manner or origin"). Supported. `concedes` and `means` are fair.
- **alx.demo.someone-like-me.** No faulty sentence. "baptism asked nothing of your letters" is fair on Paidagogos I.6 (lines 19414-19422) and is stronger still on Paidagogos III.11 ("taught without letters", lines 26367-26373). "the same bread, the same cup" is fair on Stromateis I.1 (lines 27352-27356) and Paidagogos I.6 ("we have all drunk of one cup"). "Christ was the door" is supported by Protrepticus, lines 15400-15407. "What reached everyone was the water and the table" is a broad statement, but these two Clement passages carry it. Its clash with ecology-wide-primacy is reported under finding 2.
- **alx.demo.woman-authority.** No finding. Potamiaena, the soldier and the night appearance match HE VI.5 (npnf201 lines about 32954-33003). The record voices this as "The tradition says", which is right for a later teller. Origen's mother hiding his clothes matches HE VI.2.5 (lines about 32551-32554). Consecrated virgins appear in Athanasius (for example npnf204 line 36237, "towards the consecrated Virgins"; line 33147, "the virgins of the Church"). The office limit and the unnamed-mother limit stand on the fixer's searches. I repeated the virgins search and found nothing against it.

## For the project lead

- Dates: the four `use_note.years` spans above rest on standard chronology and were left as they were. Your ruling is still pending.
- Demonstrations whose `sources` name other records rather than vendored texts (someone-like-me, woman-authority): should they also carry direct text loci?
- Policy on how strong the ecology limit is (findings 1 and 2): should the world's central limit be the rural, Coptic-speaking majority, or anyone who could not read? With the second wording, Didymus and Origen's "simple believers" break the limit.

## For the build thread: same fault elsewhere

- `records/alx/world_core/alx.core.alexandria.md`, line 71 (`cautions`): "Every text we have is literate, Greek and educated." The ecology fixer counted the all-Greek wording as a stretch, because Jerome's De viris is Latin, and rewrote it as "nearly all first in Greek". Line 54: "Those who could not read are never heard from directly." Check this against Palladius IV.1 on Didymus (line 211).
- `records/alx/figure/alx.figure.antony.md`, body lines 36-37: "Rubenson's literate-Antony thesis (copyrighted, consult-only) contests even the 'unlettered' premise." The desert-attribution fixer removed Rubenson from that record as resting on an unvendored modern work. The figure record's body still carries it. It is not a spoken field, but the two records now tell the matter differently.

## What was searched

- Diffs base to HEAD for the four changed records. Read all seven records whole, and the seven notes files.
- Passages opened and read: Eusebius HE VII.24 (npnf201 lines 41280-41385), VI.42.1 (38088-38102), VI.5 (32950-33005), VI.2.4-5 (32540-32556). Vita Antonii 3, 72-73, 81 (npnf204 31270-31290, 32975-33010, 33180-33210). Festal Letters II.8 (65100-65122) and XXXIX.4-7 (68775-68832). De Incarnatione 54 (18740-18746). Protrepticus I (anf02 15210-15216, 15398-15409). Paidagogos I.6 (19410-19424) and III.11 (26355-26378). Stromateis I.1 (27350-27358). Palladius IV, XI, XXII (lines 205-215, 247-253, 350-360). Contra Celsum I.9, I.27, I.29, VI.1, VI.5, VII.4 (anf04 36360-36375, 37150-37165, 37220-37234, 53828-53842, 54078-54092, 57860-57874). Rufinus preface and De Principiis praef. (anf04 22120-22131, 22318, 22436-22452).
- Greps: the anf04 Contra Celsum file for "illiterate|unlettered|unlearned|rustic|could not read" and for "the simple|simple believers|multitude of believers". The anf02 Clement file for "without letters|learned to read|illiterate|unlettered". Athanasius, Clement and Palladius for consecrated virgins and widows. All alx records (not sources) for Coracion and the Arsinoite telling, for Antony's letters and literacy, for Paul the Simple, for the Didymus visit, and for "unlettered|could not read". The vendored-file list came from `records/alx/source/*.md`.
- Not checked: the build thread's reading-card trims (none fall in this set). The Syriac Vita and the Paradise file were not reread for finding 1. My point there rests on Origen, Clement and Palladius IV, which are enough.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
