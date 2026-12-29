# ijc.core.imperial-juridical

Sentences read: 70 | supported+fair: 63 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 6 | held: 0

## Changes

1. `horizon`. OLD: It follows Rome's growing claim to primacy of jurisdiction, from Damasus through Leo I. NEW: It follows Rome's claim to primacy of jurisdiction, from Damasus through Leo I. Class: stretch (a development story: whether Rome's claim in these years was growing or already settled is exactly what ijc.contested.primacy-reception holds open; only the editors' notes, e.g. npnf214 line 14431, speak of Leo establishing the see's power, and an editor is never voiced).
2. `formation_logic`. OLD: Three strands contest the ground of authority through all our years. NEW: Three strands contest the ground of authority in our years. Class: stretch (universality: the Ambrosian strand begins with Ambrose; the Roman strand's first text is Julius's letter, Apol. c. Ar. 21-35).
3. `cautions` item 3. OLD: Some institutions had a strong interest in keeping their papers. These were Rome's chancery and the keepers of council acts. They kept far more than others did. NEW: Some institutions kept their papers. These were Rome's chancery and the keepers of council acts. Class: stretch (an added motive and an untested comparison). What stays stands on what we hold: Leo's letter collection (cic/texts/npnf212_leo-great-gregory-great.xml) and the council acts (cic/texts/npnf214_seven-ecumenical-councils.xml).
4. `cautions` item 6. OLD: One is what he saw in Ambrose's Milan, told in the Confessions. The others are short passages from the City of God and from his letter on the correction of the Donatists. NEW: Most come from the Confessions, among them what he saw in Ambrose's Milan. The others are short passages from the City of God and from his letter on the correction of the Donatists. Class: false limit as the world now stands. At the base commit every ijc locus for the Confessions was IX.7; records being edited in this same pass now also cite Confessions I.11, IX.6, IX.9 and IX.11 (and VIII.12). The new wording is true in either state. Passages: cic/texts/npnf101_augustine-confessions-letters.xml, lines 4471-4479, 13728-13808, 13962-14231. I cite nothing from Book VIII (world ruling, entry 61). New `sources` entry ijc.source.augustine-confessions (kind vendored; license public-domain, copied from the existing entries).
5. `thin_topics[1].note`. OLD: women appear as political principals (Justina, Pulcheria) or addressees, never in their own words. NEW: ...or addressees, and seldom in their own words. Class: false limit. Passage: npnf212 lines 7189-7249, Leo's letters LV-LVIII, Letter LVI given in full "From Galla Placidia Augusta to Theodosius" ("When on our very arrival in the ancient city, we were engaged in paying our devotion to the most blessed Apostle Peter ..."). `sources` (leo-letters) locus extended with Ep. LVI.
6. `thin_topics[3].note`. OLD: devotional interiority is not what we wrote down; we wrote of worship only where it met the authority contest. NEW: devotional interiority is seldom what we wrote down; we wrote of worship mostly where it met the authority contest. Class: false limit. Passage: Confessions IX.6, npnf101 lines 13728-13735 (his baptism; he wept at the church's hymns), cited in the new Confessions entry.

## Checked and left as it is

- `horizon`: Milvian Bridge and the alliance (Vita I.28-32; De Mortibus 44); the pact at Milan (De Mortibus 48, anf07 line 10684, "had an interview at Milan"); Ambrose's clashes; Chalcedon. "as though all could agree": fair irony (Egypt rejected the definition at once, per the world's ruling).
- `formation_logic`: Canon 3 quote matches npnf214 line 14400 ("because Constantinople is New Rome."); "the royal city" matches line 22225; "The emperor is within the Church, not over it" paraphrases Sermo contra Auxentium 36 (npnf210 lines 42663-42664, "the Emperor is within the Church, not above the Church"). The Roman strand from Peter: Leo Ep. CIV.3 (npnf212 lines 9081-9083, "that rock which the Lord has laid for a foundation"); Damasus in Theodoret V.10 ("the holy church in which the holy apostle sat"). The common root in the Constantinian alliance: the world's thesis, fair synthesis of the Vita.
- `thinness`: "thin to silent" on four things is true of the vendored files. Justina and Pulcheria known through others: Pulcheria's own letter (Leo Ep. LXXVII) appears in the vendored edition only as the editor's summary (npnf212 lines 7908-7918), so the sentence holds for what we can read.
- `cautions` 1, 2, 4, 6 (Athanasius only through Julius's letter: every ijc locus for that source is Apol. c. Ar. 21-35 or 35; no Cappadocian source record), 7: supported.
- `thin_topics[0]` and `[2]` notes: fair.

## Held claims

None.

## Confidence

None.

## Not settled

- Dates: `horizon` "c. 312-451 CE", "(312)", "(313)", "(451)"; `thinness` "For about two decades of these very years"; `cautions` "Our years close at 452"; `time_window` 312-452. They rest on the standard chronology and the project lead's ruling on the window; left as they are.
- `cautions` item 5 says the authenticity of much Damasine decretal material is "carried openly". The world's ruling says that doubt is a modern scholars' doubt and is not voiced; ijc.contested.damasine-decretals carries it. `cautions` is guard text compiled into the voice's prompt, so the wording may invite the voice to speak of it. I did not change it; for the project lead.
- `formation_logic` "Its typical products are canon, decretal, council act, and imperial edict": "decretal" stands on Leo's rulings in his letters; the Damasine decretals are contested. Left as fair.

## Removed body (verbatim)

```
Draft world_core for source-ecology and answer-canon purposes, step 2 of
the per-world build (spec 4.3). Identity and scope restate the approved
Doc_01 (World-Builds/Imperial-Juridical-Christianity/
Doc_01_World_Identification_Boundaries_Orientation.md) and the Step 0
confirmation - settled ground this build does not reopen. The
three-strand finding,
the 312/451 boundary reasoning, the Homoian-recentering obligation
(Step 0 SS4.1), and the elite/literate/male/urban skew disclosure
(Step 0 SS4.2) are all carried from those documents.

Living Tradition Status: CONFIRMED - "Multiple
traditions, partial claims" (Roman Catholic and Eastern Orthodoxy, each a
partial and contested heir). See ijc_World_Profile.md SS9 and
worlds/ijc/Open_Gaps_Tracking.md for the full ruling; living_tradition_flag
is true as a confirmed determination, not a pending default.

ABSENT STORIES (the required Doc_09 question, answered specifically and
carried forward from the reviewed legacy Doc_09_Story_Inventory SS5, with
this build's own step-4 additions):
(1) No story from an ordinary believer's own perspective on any event in
the record - the Constantinian alliance, Damasus's building program, the
386 siege, Chalcedon - because the sources are bishops, emperors, and
courts. Not filled by invention (no Tier 5, ever).
(2) No story from a Homoian Christian's own narrative perspective: the
one piece of near-primary Homoian self-testimony (Auxentius of
Durostorum's letter on Ulfila) is a theological fragment, not a
narrative; the losing side of this world's central conflict left a
theological argument but no story. Corrected note, added at review: this
letter's author is very likely (dominant scholarly identification, not
unanimous) the same man who confronts Ambrose at Milan in 386 under his
predecessor's own name (see ijc.figure.ambrose, ijc.source.auxentius-letter-ulfila) -
so the Homoian side of this world's central confrontation is not an
anonymous court bishop; it has a name and a surviving fragment of his
own theological voice. That voice remains a theological letter, not a
narrative - the absence named here is narrative form, not voice as
such, and is narrower than this document's first pass stated it.
(3) No woman's own told story: Justina and Pulcheria act, decisively, in
others' accounts; neither speaks for herself anywhere in the record.
(4) No individual martyr's own told story from Damasus's epigraphic
program - the program is well attested as a program; no single epigram's
narrative content is registered at story depth in this build's source
base (no public-domain English corpus of the epigrams exists - see
ijc.search.damasus-epigrams-english).
(5) No Tier 2 (collected community-tradition) story at all: every
narrative this world preserves arrives with a named, literate,
institutionally-placed author attached - itself evidence of how this
world transmitted itself.
(6) No deathbed or ordinary-death story: death appears as massacre
(Thessalonica), execution feared (the 386 siege), or succession event,
never as an ordinary member's ending.
Note on this build's two story additions beyond the legacy six: the
reviewed legacy Doc_09 stated no Strand C story exists "beyond the
single 386 crisis"; this build's step 4 adds (a) the emperor's-penance
story (390, Ambrose Ep. 51 with Theodoret's later dramatization
flagged) and (b) the Altar of Victory story (384, Symmachus's Memorial
and Ambrose's replies, closing the legacy build's own flagged Registry
gap, Open_Gaps item 6). Both are registry-grounded extensions the
Native sources themselves support - not contradictions of the legacy
absent-stories finding, which concerned invented narrative, never
attested episodes not yet built.
```

## Round 1 review fixes

Review part 11, findings B4, B5, B6, B7 (all blocking). All applied as worded. One further change under the world brief's rule on archivist wording.

- B4, `sources[4]` (`ijc.source.augustine-confessions`) locus. Old: "Confessions IX.6-7 (his baptism and tears at the hymns; the Milan standoff; npnf101 lines 13728-13808); IX.9, IX.11 (npnf101 lines 13962-14231)". New: "Confessions IX.7 (the Milan standoff; hymns and psalms sung lest the people pine away; npnf101 lines 13764-13775)". Why: `records/ijc/source/ijc.source.augustine-confessions.md` line 17, "Confessions, Book 9 ch. 7 and Book 8 ONLY". Removed locus clauses: IX.6 (lines 13728-13735), IX.9 and IX.11 (lines 13962-14231). The softened limit in `thin_topics[3].note` ("seldom what we wrote down") stays under rule (a); IX.7 itself, lines 13770-13772, tells the people's worship: "hymns and psalms should be sung, lest the people should pine away in the tediousness of sorrow".
- B5, `cautions` item 6. Old: "Most come from the Confessions, among them what he saw in Ambrose's Milan." New (the words before the pass, restored): "One is what he saw in Ambrose's Milan, told in the Confessions." Why: as licensed, the world draws on Confessions IX.7 only, against City of God V.24-26 and XIX.17 and the letter on the correction of the Donatists, so "Most" was false. The old words were true.
- B6, `cautions` item 5. Removed sentence: "They are the authenticity of much Damasine decretal material." Item 5 now reads: "CONTESTED DATING AND ATTRIBUTION are carried openly. They are never silently resolved. They are the two divergent conversion accounts (Eusebius vs. Lactantius). They are also what Constantine meant by calling himself a bishop of those outside." Why: the world file's ruling, "The doubt over the rulings that go under Damasus's name is a modern scholars' doubt: it is NOT voiced; `ijc.contested.damasine-decretals` carries it." `cautions` is a voice-diet field (`engine/m1/spoken_fields.py`, world_core). The rest of the caution's guidance is kept.
- B7, `thin_topics[0].note`. Old: "ordinary believers' lived experience is structurally absent from what our office-holders wrote". New: "ordinary believers' lived experience is seldom told in what our office-holders wrote, and then through the office-holders' eyes". Passages: `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13766-13772 (IX.7, "The pious people kept guard in the church, prepared to die with their bishop"); `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 41475-41500 (Ep. XX.3-5, the people "were going there"; "a certain Castulus ... had been seized by the people"). Now consistent with `ijc.contested.office-holder-scope` ("we wrote little of their own lives").
- World rule on archivist wording, `thinness`. Old: "We hold council acts and canons. We hold papal and episcopal letters. We hold imperial religious laws, as the church historians report them. We also hold the century's contest over authority, told by the people in it (Eusebius, Ambrose, Leo)." New: "We tell of council acts and canons. We tell of papal and episcopal letters. We tell of imperial religious laws, as the church historians report them. We also tell the century's contest over authority in the words of the people in it (Eusebius, Ambrose, Leo)." Why: the project lead's ruling of 2026-12-16 (limit lines say what we tell; the voice never speaks of its evidence as an archivist would); the brief names "among the letters we hold" as such wording. No claim added or dropped. Whole `thinness` scores FK 6.4, FRE 66.7.

### Possible widening for the project lead
- `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13728-13735 (Confessions IX.6: Augustine's baptism and his tears at the hymns and canticles of the church).
- Same file, lines 13962-14231 (Confessions IX.9 and IX.11: Monica's life as a wife; her last days and death).
  Both lie outside `ijc.source.augustine-confessions` ("Book 9 ch. 7 and Book 8 ONLY").

### Checked and left as it is
- `cautions` item 3 ("Some institutions kept their papers ... The shape of what was kept is itself a mark of the primacy contest"): speaks of what those institutions kept, not of the voice's own holdings; the review passed it. Left.
- `thinness` "Justina and Pulcheria act as real political principals. But we know them only through others.": the review found this holds (Pulcheria's Ep. LXXVII is given only in the editor's summary; no letter of Justina is vendored). Galla Placidia's own letter (Ep. LVI) is covered by "thin" and by `thin_topics[1].note` ("seldom in their own words"). Left.

### Not settled (left for the lead)
- `time_window`, and the dates in `horizon`, `thinness` and `cautions` 7: dates, left as they are.

## Round 2 recheck

- Round 2 recheck, part 11 finding 1 (non-blocking), applied in part by the build thread. Field `thinness`: "We kept mostly arguments and legal acts, not memoirs." became "We wrote mostly arguments and legal acts, not memoirs." The optional change to `cautions` 1 ("Nearly every voice we have") was not made; that field was not touched in this round and the wording is the base wording. For the project lead.
