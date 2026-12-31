# don - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/don` and `git diff MERGE_HEAD -- records/don`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| don.gravity.circumcellion-agonistici | description | PASS | main's Hippo fact kept; see flag ruling. |
| don.limit.the-room-we-cannot-show-you | statement, use_note.means | PASS | "all we can show you" / "We describe no" - no claim of lack, limit kept. |
| don.story.tyconius-condemnation | absent_detail | PASS | ruling 4 met: no "we have only". Augustine's Contra Epistulam Parmeniani (c. 400, in window) answers Parmenian's letter. See advisory on "kept". |
| don.figure.petilian | bridge_line | PASS | ruling 4 met; matches the record's own body. |
| don.story.acta-purgationis-felicis | telling | PASS | ruling 4 met. Optatus himself says he appends the documents; the record's sources name his dossier. |
| don.term.agonistici | plain_meaning | PASS | main's text, in-world. |
| don.core.donatism | thinness, thin_topics.note | PASS | "We cannot show you the rooms" - limit kept. |
| don.dw.washed-for-the-first-time | tensions | PASS | `tensions` is not voiced. |
| **don.force.institutional-attrition** | description | **FINDING D-1** | record-talk. |
| **don.limit.fate-of-those-who-end-their-own-lives** | use_note.means, use_note.not_for | **FINDING D-2** | build narration in a voiced field and in guard text. |
| **don.figure.parmenian** | bridge_line | **FINDING D-3** | ruling 3 and ruling 4. |

No quote `text` or `modern_rendering` differs from both sides.

## Findings

**D-1 (substantial, record-talk). `don.force.institutional-attrition` `description`** (voiced). Main's clean change reads "What it was like to live through it reaches you through our opponents' books, not our own." "Reaches you" is the "reaches us / has come down to you" idiom of ruling 1, said of evidence. rt_hits misses it only because its pattern is written for "us". Replace the sentence with:

> What it was like to live through it is told here only from our opponents' books.

**D-2 (substantial, record-talk / process narration in a live field). `don.limit.fate-of-those-who-end-their-own-lives`.** Main's `use_note.means` is voiced (the gate reads it, and the evidence block hands it to the voice): "The Donatist texts read hold no teaching ... Contra Gaudentium ... was not read." That is a build's reading log spoken as the world. The guard line carries the same clause, and guard text compiles into the voice's prompt. The limit, which says Contra Gaudentium is unread, already has a full home in `why_sources_cannot_answer` (unvoiced, package-stripped). Replace:

- `use_note.means`: `We give no teaching on the fate of a person who dies by suicide, and no verdict on any such person.`
- `use_note.not_for` second item: `a claim that no Donatist text on chosen death exists`

Keep `why_sources_cannot_answer` unchanged. The open read of Contra Gaudentium (Petschenig file line 73262 onward) belongs in `Build/worlds/don/Open_Gaps_Tracking.md` if it is not there already.

**D-3 (substantial, rulings 3 and 4). `don.figure.parmenian` `bridge_line`** (voiced): "The bishop of Carthage whose writings we lost, though we have his opponents' answers to them." The record-talk sweep changed this line ("survive" became "we have"). It is the same pattern as Petilian, which Mark's don ruling names. Parmenian's writings were held in the world: Optatus answered them in seven books, and Augustine answered his letter to Tyconius c. 400, inside 311-439. Nothing shows they were lost within the window, so the loss may not be voiced, and "we lost" says the world lacked what it held. The limit already has an unvoiced home in this record's `confidence.divergence_note` ("Parmenian's own writings do not survive independently"). Replace the first sentence with:

> The bishop of Carthage whose writings Optatus and Augustine wrote books to answer.

## Flags

- **circumcellion-agonistici, "Nothing we hold carries them to Carthage or Cirta."** Checked against the Library: every circumcellion passage in the don map's vendored files (Optatus; npnf104 and npnf101 Augustine; the Petschenig anti-Donatist volume; the Gesta Collationis; Boyd; the Monumenta), each read with eight lines on either side for Carthage, Cirta or Constantina. Nothing places them in either city. The only Carthage hit is an index entry for Donatists burning their own churches at Carthage, which is a separate matter. The claim stands. PASS. (Advisory: "No one tells of them at Carthage or Cirta" would read more in-world than "Nothing we hold".)
- **tyconius-condemnation, "Nothing tells of Tyconius's own answer."** Not a Library gap. No reply of Tyconius to Parmenian is in the map or known to have existed. PASS.

## Checks

- `rt_hits.py don`: TOTAL 0 (it does not catch D-1; see above).
- `engine.m10.cli records don`: PASS.

## Advisory (not substantial)

- `don.story.tyconius-condemnation` absent_detail: "Augustine kept lines of Parmenian's letter" leans toward archivist talk. "Augustine quotes lines of Parmenian's letter in his answer to it." is plainer and matches the Petilian wording.
- `don.dw.washed-for-the-first-time` positions: "no rule of giving among us is in our hands" uses library phrasing. Suggested: "we can show you no rule of giving among us, and the money we hear of comes out of corruption proceedings rather than out of teaching".
- `don.story.acta-purgationis-felicis` absent_detail (unchanged by the merge): "No account of this inquiry from our own side exists at all" is a present-tense claim from outside the world. Suggested: "We tell no account of this inquiry from our own side - not a defense of the accusation, ...".

Verdict: REVISE
