# desert.term.antirrhesis

Sentences read: 17 | supported+fair: 11 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 2 | changed: 6 | held: 2

## Changes
- `senses.informational`, rewritten. OLD: "The technique of countering a specific tempting thought with a specific scriptural rebuttal, spoken at the moment of temptation - modeled on Jesus answering the tempter from scripture, and systematized by Evagrius in his Antirrhetikos, which pairs verses to thoughts under his eight headings. Single-author, single-text in origin; not the movement's general vocabulary." NEW: "A tempting thought is met with a fitting word of scripture, spoken at the moment of temptation. Evagrius set this in order in his Antirrhetikos. It pairs verses with thoughts under his eight headings. The handbook and its eight parts are his own. Antony too answers the demons with psalms in his Life, but that telling gives the practice no name and no system." Classes: "modeled on Jesus answering the tempter" is an added causal link that no vendored passage gives (held, below); "Single-author, single-text in origin" is CONTRADICTED for the practice: the Vita has Antony answer demons with scripture. Vita SS6 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31384-31389): "Henceforth I shall have no trouble from thee ... 'for the Lord is my helper, and I shall look down on mine enemies.'"; SS9 (lines 31479-31480): "And then he sang, 'though a camp be set against me, my heart shall not be afraid'"; SS13 (lines 31588-31593), singing "Let God arise". The eight-part handbook stands on Socrates IV.23 (npnf202, lines 13541-13544): "contains selections from the Holy Scriptures against tempting spirits, distributed into eight parts, according to the number of the arguments."
- `senses.evidential`, rewritten. OLD: "The historian Socrates, writing of Evagrius, describes the book by name and shape - 'selections from the Holy Scriptures against tempting spirits, distributed into eight parts', in Zenos's English rendering of his words. The work itself survives chiefly in Syriac and Armenian; only Socrates's own description of it can be quoted here directly." NEW: "Socrates the historian tells of Evagrius and names this book. He says it holds 'selections from the Holy Scriptures against tempting spirits, distributed into eight parts'. In his Praktikos, Evagrius tells the monk to speak out against a tempting thought before he prays." Classes: translator's name and "survives" are barred in this field; the Syriac and Armenian claim rests on no vendored text (held); "only Socrates's own description ... can be quoted here directly" is a FALSE LIMIT, since Evagrius's own Praktikos is vendored and teaches speaking back to the thought: Praktikos 42 (cic/texts/evagrius_praktikos_dysinger.txt, lines 350-351): "Do not immediately pray when you are tempted; first speak some words with anger to the one pressuring you"; 43 (lines 353-357): "we may speak out to them and indicate which one is present." The kept quotation is the existing one, unchanged in wording.
- `use_note.not_for` line 2. OLD: "Presenting it as the whole movement's shared practice, when it comes from one author, Evagrius". NEW: "Presenting Evagrius's eight-part system as the whole movement's shared method". Class: CONTRADICTED (the practice appears in the Vita, as above).
- `use_note.not_for` line 3. OLD: "Quoting Antirrhetikos wording, which no checked text here supports". NEW: "Quoting words from the Antirrhetikos itself, beyond Socrates's description of it". Build talk ("checked text here") taken out; the claim stays.
- `retrieval.prefer_instead`. OLD: "do not present as the whole movement's general method - single-author, single-text in origin". NEW: "do not present Evagrius's eight-part system as the whole movement's general method". Forced by the contradicted claim.
- `sources`: Socrates locus "file ~line 13540" made exact (lines 13541-13544); evagrius-praktikos locus extended with Praktikos 42-43 (lines 350-357); added desert.source.athanasius-vita-antonii (kind vendored) with SS6, SS9, SS13 and lines.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `plain_meaning`, `quick_meaning`, `use_note.means`: "the moment it comes" is fair on Praktikos 42-43; the handbook on Socrates IV.23.
- `senses.personal`: "memorized in the quiet" is fair on Vita SS3 (lines 31294-31297: "afterwards his memory served him for books"); speaking aloud on Vita SS6, SS9 and Praktikos 42.
- `senses.translational`: fair; Antony answers from outside the thought with the psalm's word (Vita SS6).

## Held claims
- "modeled on Jesus answering the tempter from scripture". The nearest passage, Cassian Conference V (npnf211, lines 30286-30295), says the Lord's temptation teaches "how we ought to vanquish the tempter" but says nothing of answering from scripture or of Evagrius's handbook. Would need the Antirrhetikos prologue (not vendored).
- "The work itself survives chiefly in Syriac and Armenian". No vendored text says so; would need an edition's introduction, and it would still be editor talk.
Files searched: Praktikos (Dysinger), Socrates (npnf202), the Vita (npnf204), Budge vols. 1 and 2, Palladius (Clarke), Cassian (npnf211), the Macarian homilies.

## Confidence
None. (`verified-direct` stands: the Socrates and Praktikos passages were read at their lines.)

## Removed body (verbatim)
```
Re-derived from Doc_06 SS3.1 (Tier 3; tags AS TC PV). The prior
build's corrected transmission fact stands: the Antirrhetikos survives
chiefly in Syriac and Armenian (the 'only via Sogdian' fabrication is
blocked on the Evagrius source record).
Serves F2-I (how did you read your scriptures) for the Strand C
technique register - the general answer to that cell is practical,
personally-addressed hearing, carried elsewhere.

The translational sense states only what the record can support: the
technique's own logic is to answer a thought, not debate it. The
evidential sense credits the English wording to Zenos's translation,
not to Socrates himself, matching the double caveat this world's
Evagrius source record requires; it quotes Socrates's own description
without implying the quoted sentence ends where the quotation mark
does ("...according to the number of the arguments" continues it).
```

## Not settled
- Dates: `use_note.years` 385-399 rests on the standard chronology; left.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/desert_full_read_review_round1_part3_2026-12-20.md. No dates to restore in this record. Other review parts were searched for this id.

- F6, `senses.informational`. OLD: "It pairs verses with thoughts under his eight headings." NEW: "It pairs verses with thoughts under eight headings." Applied as worded. Passage: cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Conference V.18, lines 30914-30916: "Everybody is perfectly agreed that there are eight principal faults which affect a monk."; Socrates IV.23, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 13541-13544: "distributed into eight parts, according to the number of the arguments". The next sentence ("The handbook and its eight parts are his own") is true of the book and stays.
- Same fault elsewhere in the record (world shape: the eight thoughts are not Evagrius's alone; his wording and order are). `retrieval.prefer_instead` OLD: "do not present Evagrius's eight-part system as the whole movement's general method" NEW: "do not present the order of Evagrius's eight-part handbook as the whole movement's general method". `use_note.not_for` line 2 OLD: "Presenting Evagrius's eight-part system as the whole movement's shared method" NEW: "Presenting the order of Evagrius's eight-part handbook as the whole movement's shared method". Same passages.
- F6 optional (Palladius XXXVIII.10 as a second witness to the Antirrhetica, line 459: "composed three holy books for monks, called Antirrhetica"): not added; no sentence needs it.
- Sources (license check): the `desert.source.evagrius-praktikos` entry had no `license` line. Added `license: cc-by-4.0`, as its source record gives.
