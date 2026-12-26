# ijc.quote.nothing-further-can-it-add

Sentences read: 18 | supported+fair: 12 | stretch: 2 | unsupported: 2 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 1 | changed: 6 | held: 1

## Changes
All in `modern_lens_note` unless named. Passages: Acts of Chalcedon, Session IV, cic/texts/npnf214_seven-ecumenical-councils.xml, lines 20099-20131.
- OLD: "imperial commissioners presided" NEW: "The judges and the great Senate presided". Class: unsupported specific ("imperial" stands only in the editor's bracket at line 20131). Lines 20099-20102: "The most magnificent and glorious judges and the great Senate said: Let the reverend council now declare what seems good concerning the faith".
- OLD: "the open Gospels lay on a table in the middle" NEW: "the Holy Gospels were placed beside the bishops". Class: unsupported specific ("open", "table", "in the middle"). Lines 20124-20125: "the Holy Gospels have been placed alongside of your holiness".
- OLD: "every bishop present was then polled one by one until 161 separate opinions had been recorded." NEW: "The judges then asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople." Class: contradicted and resting on an editor's summary. The editor's bracket (lines 20129-20132) says 161 answered one by one and "the rest of the bishops were asked ... to give their votes in a body", so "every bishop ... one by one" is false; the count stands only in that bracket. New sentence rests on the acts' own words, lines 20124-20128: "let each one of the bishops here assembled declare whether the epistle of most blessed archbishop Leo is in accordance with the exposition of the 318 fathers assembled at Nice and with the decrees of the 150 fathers".
- OLD: "What is being certified is TRANSMISSION - Nice to Constantinople to Ephesus to Leo - and the last clause is ..." NEW: "What is being certified is a faith handed on, from Nice to Constantinople to Ephesus to Leo. The last clause is ...". Claim unchanged; "transmission" is on the record-talk list. Lines 20106-20118.
- OLD: "A modern reader expects a council to decide doctrine; this one is claiming it cannot." NEW: removed. Class: stretch (unsupported claim about modern readers, and "cannot decide doctrine" overstates "nothing further can it add nor can it take aught away", lines 20117-20118; the sentence before it already states the limit).
- OLD: "... 'so we all believe, so we were baptized, so we baptize' - the inheritance located in their own baptisms, not in anything they saw." NEW: "... 'so we all believe, so we were baptized, so we baptize.' They placed the faith they held in their own baptisms." Class: stretch (added contrast; the acclamation says nothing of seeing). Lines 20119-20121. The quoted span is unchanged.
- First sentence split for readability ("in what was in effect a court").
- `sources[0].locus`: added "the judges open the session at lines 20099-20102, and the bishops' answer and the judges' question to each bishop follow at lines 20119-20128" after the existing lines, which stay first.
- `use_note.status` reviewed to provisional.
- Record body emptied (build notes; see below). No sentence citing a file path was in it.

## Checked and left as it is
- `text` matches lines 20106-20118 with the "(fidei regulam in the Latin Acts)" gloss marked by an ellipsis. Quote checker passes.
- `modern_rendering`: faithful.
- "A chain of custody read aloud in what was in effect a court": fair synthesis of judges directing the session (lines 20099-20102, 20123-20128).
- `use_note.means` and `not_for`: supported (lines 20102-20118 give the recitation to Paschasinus for the legates).

## Held claims
- "until 161 separate opinions had been recorded": taken out. It stands only in the NPNF editor's bracketed summary (lines 20129-20132), not in the acts' own words. Searched the Session IV extract in cic/texts/npnf214_seven-ecumenical-councils.xml (lines 20093-20140) and grep for "161" in the same file. A translation of the full acts (the session at Labbe col. 508) would be needed.

## Confidence
None.

## Removed body (verbatim)
```
Opened for C-E, served by ijc.dw.received-not-seen alone, which cites "Session IV (the
rule of faith recited)" for the claim that this world's access to Jesus is inheritance rather than
memory, and could not show it.

The legate's recitation was chosen over the bishops' acclamation that answers it, because the cell asks
what the world HAD: the acclamation is assent, the recitation is the actual list.

The Latin-gloss omission is marked with an ellipsis in the `text` field
itself. The closing dash matches the source's unspaced em dash
("follows—nothing", not "follows - nothing").
```

## Not settled
- Dates: `use_note.years` 451 left as it is.
- The 9-word quoted span ("so we all believe, so we were baptized, so we baptize") was already there and stays; the world's count of records with such spans is unchanged.

## Round 1 review fixes
Review: Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part15_2026-12-20.md. Cross-set check: `grep -n <id>` over all round 1 review parts; no other part names this record.

- Finding 2 (`modern_lens_note`): applied as worded. Old: the sentence "The judges then asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople." stood third, before the recitation and the bishops' answer. New: that sentence is taken from there and put last as "After that, the judges asked each bishop to declare whether Leo's letter agreed with the faith of Nice and Constantinople." Passage: cic/texts/npnf214_seven-ecumenical-councils.xml, Session IV: Paschasinus's recitation at lines 20106-20118; lines 20119-20122: "When this had been translated into Greek by Beronician ... the most reverend bishops cried out: So we all believe, so we were baptized, so we baptize"; then lines 20123-20128: "The most glorious judges and the great senate said: Since we see that the Holy Gospels have been placed alongside of your holiness, let each one of the bishops here assembled declare whether the epistle of most blessed archbishop Leo is in accordance with the exposition of the 318 fathers ...". The acts put the question after the answer. No other words changed. Field grades FK 8.4, FRE 65.9.
- Body: already empty; nothing removed. Locus unchanged (it already names lines 20099-20102 and 20119-20128).
