# ijc full-read fix pass: review round 1, part 12

Reviewer: independent Opus review, round 1

Range reviewed: `09aa8fc1..2b2fa4e6`, branch `claude/records-full-read-ijc`. Working tree at `2b2fa4e6`, clean.

VERDICT: REVISE. 1 blocking finding, 5 non-blocking findings, 0 dates to restore.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.voice.craft | 2 (flavor note office-holder-scope; characteristic_concerns[1]); body removed | Pass with non-blocking (finding 5) |
| ijc.quote.a-fine-talent-for-making-verses | 3 (modern_lens_note; use_note.means; not_for[1]); 2 retrieve_when lines removed; status set to provisional; body removed | Pass with non-blocking (finding 3) |
| ijc.quote.ammianus-roman-luxury | 4 (modern_lens_note, 4 sentences; use_note.means; not_for[0]); sources locus widened; status set to provisional; body removed | REVISE (finding 1); non-blocking (findings 2, 4) |
| ijc.quote.ammianus-sicininus-massacre | 1 (use_note.means); status set to provisional; body removed | Pass |

Front matter for all four: no confidence mark was raised. `text`, `speaker_or_author` and `license` of the three quote records are untouched. `modern_rendering` is untouched in all three. Each `use_note.means` is one sentence. No `not_for` list is longer than three lines. Each changed quote record's `use_note.status` is now provisional. `ijc.voice.craft` has no `use_note`. Every body is now empty. For the quote records, the quote checker falls back to the source record's `edition` when the body has no path (`engine/m1/quote_verbatim.py`, lines 605-617). Both `ijc.source.jerome-de-viris` and `ijc.source.ammianus-marcellinus` carry the `cic/texts/` path in `edition`, so an empty body is not a finding. No `license:` line moved. No entry was added or duplicated.

## Findings

### 1. BLOCKING. ijc.quote.ammianus-roman-luxury: new locus clause and new lens sentence rest on passages outside the source record's scope

- Field `sources[0].locus`, added words: "; lens note: XIV.9.7, lines 2387-2394, and XXI.16.18, lines 14735-14744".
- Field `modern_lens_note`, new sentence: "Elsewhere he says a man is a deacon, as the Christians call him, and that synods are what they call their meetings."
- The lines are real and say this. `cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt`, line 2392: "was brought in, a deacon, as the Christians call him ;". Lines 14742-14743: "priests, who went to and fro to different synods, as they / call the meetings".
- They are outside the license. `records/ijc/source/ijc.source.ammianus-marcellinus.md`, line 17 (`claim_guards`): "must not supply content from Ammianus beyond Book 27.3 (the 366 election riot, the Sicininus casualty figure, the bishopric-wealth remark); no other passage of the Res Gestae is ours to draw on, including the public-post and synod-travel material at 21.16.18". Line 19 (`work`): "Res Gestae, Book 27.3". XXI.16.18 is named by the guard itself.
- Why: this is a new positive sentence and a new locus clause that rest on passages the source record forbids. The brief makes that blocking.
- Fix: take out the added locus clause, so the locus reads again "Res Gestae XXVII.3.14-15 (cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, lines 23191-23207)". Ground the outsider point inside Book 27.3 instead. Line 23185 says the Basilica of Sicininus "is a Christian church", which explains the church to his readers. Suggested lens note: "'The everlasting Deity' is Ammianus's own way of naming the divine. He writes about Christians as an outsider. He tells his readers that the Basilica of Sicininus is a Christian church. He is not a believer conceding a point." If that sentence is kept, add "XXVII.3.13, line 23185" to the existing locus. That passage is inside the license. List XIV.9.7 and XXI.16.18 for the project lead as a possible widening (see below).

### 2. NON-BLOCKING. ijc.quote.ammianus-roman-luxury, `use_note.means`: "provincial clergy" is wider than the text

- Words: "contrasts it with plainer, abstemious provincial clergy." This sentence is in the changed `means` (the fixer changed its opening).
- Source: lines 23200-23201: "they were to live in imitation of some of the priests in the provinces".
- Why: Ammianus praises "some of" the provincial priests, not provincial clergy as a class. This is a mild universal. It was in the old sentence too.
- Fix: "... and contrasts it with some plainer, abstemious priests in the provinces."

### 3. NON-BLOCKING. ijc.quote.a-fine-talent-for-making-verses, `modern_lens_note`: "names" and "Yet"

- Words: "This is easy to read as a hobby. Yet in Jerome's short notice of Damasus, these verses are the only work he names."
- Source: `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 41382-41385: "had a fine talent for making verses and published many brief works in heroic metre. He died in the reign of the Emperor Theodosius at the age of almost eighty."
- Why: the fact is true. Jerome speaks of no other work. But he names no work by title, so "names" overstates a little. "Yet" also sets up a contrast with "hobby" that the notice does not make itself.
- Fix: "This is easy to read as a hobby. In Jerome's short notice of Damasus, these verses are the only works he speaks of."

### 4. NON-BLOCKING (consistency). ijc.quote.ammianus-roman-luxury and ijc.quote.ammianus-sicininus-massacre: "pagan" removed from `means` but kept in `speaker_or_author`

- `means` now reads "The historian Ammianus" (both records). `speaker_or_author` still reads "a pagan historian's outside verdict" (luxury, line 48) and "a pagan historian's outside account" (sicininus, line 37). The source record says "pagan Roman historian" (line 18) and "a hostile pagan witness" (body, line 46).
- Source: translator's preface, lines 750-752: "it is even uncertain whether he was a Christian or a Pagan; though the general belief is, that he adhered to the religion of the ancient Romans".
- Why: the change to `means` is right, because nothing in Book 27.3 settles his religion. But one record now says "pagan" in one field and avoids it in another. `speaker_or_author` may not be changed in this pass, so this goes to the project lead.

### 5. NON-BLOCKING. ijc.voice.craft, `flavor_notes[office-holder-scope]`: "Almost all" leans past the narrators the world uses most

- Words: "Almost all we tell was written by office-holders: a bishop, an emperor, a court."
- Source: the world's main continuous narratives are Socrates and Sozomen (`ijc.source.socrates-he`, `ijc.source.sozomen-he`). The editor's introduction to Socrates, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 870-871: "trained as a pleader or advocate, and practiced this profession for a time. Hence his cognomen of Scholasticus", and line 884: "Socrates was a layman and a lawyer."
- Why: the change is better than the old "chancery" wording, and it drops the archivist phrase "everything we have". But "almost all ... office-holders" is still a near-universal. The church historians who carry much of the narrative were not office-holders. This is a stance note, not a spoken sentence, so it is not blocking.
- Fix: "Most of what we tell was written by bishops, emperors and courts, or by our historians after them."

## Dates to restore

None. The diff changes no AD year or span in any of the four records. `identity` in `ijc.voice.craft` still reads "c. 312-451". `divergence_note` in the Jerome quote still reads "c. 393". All `use_note.years` are unchanged. "366" stays in both Ammianus `speaker_or_author` fields and in the sicininus `not_for[0]`.

## Rulings on the fixers' unsettled items

- ijc.voice.craft, `identity` "c. 312-451": a date question. Left for the project lead. Note that the world closes at 452, while this line says 451.
- ijc.voice.craft, `characteristic_concerns[0]` "Never settled in all our years": FAIR. Leo's letters 104-106 reject Canon 28, as `ijc.source.leo-letters` records. Within the world's years, where final authority rests stays contested.
- ijc.quote.a-fine-talent-for-making-verses, possible source record for Jerome's Apology against Rufinus: policy. Goes to the project lead.
- ijc.quote.a-fine-talent-for-making-verses, `confidence.divergence_note` "a bishop he had served as secretary" and "known as his defining public work": not a spoken field. "Secretary" is UNSUPPORTED within this world's licensed texts. `ijc.source.jerome-de-viris` is licensed for De Viris only, and ch. CIII does not say it. "Defining" is a STRETCH, a ranking. Minimal wording: "Documented as Jerome's own brief notice, written c. 393, and it praises Damasus. What it shows is that Jerome named Damasus's verse and no other work of his, within a decade of his death." Keep "c. 393" under the dates rule.
- ijc.quote.a-fine-talent-for-making-verses, dates "c. 393" and years 392-393: a date question for the project lead.
- ijc.quote.a-fine-talent-for-making-verses, `retrieve_when[0]` "whether this world's church is the same as any church today": not a spoken sentence. It does not fit a notice about Damasus's verse. Removing it would be fair, but no fault forces it.
- ijc.quote.ammianus-roman-luxury, `speaker_or_author` "pagan" and "366": policy, because the field is frozen. See finding 4.
- ijc.quote.ammianus-roman-luxury, years 378-391: a date question for the project lead.
- ijc.quote.ammianus-sicininus-massacre, `speaker_or_author` "pagan", and "366" in `speaker_or_author` and `not_for[0]`, and years 378-391: policy and dates. Go to the project lead.

## Held claims checked

- Damasus's verses on the martyrs' tombs, "the poems ARE the monuments", "physically reshaped the city's holy places". The hold is warranted. I searched `damasus` with `martyr|tomb|epigram|inscri|catacomb|verse` in npnf202, npnf203, npnf210, npnf212, npnf101 and the Paulinus file. The only hits are the editor's endnote at npnf203 lines 10222-10228, which quotes Northcote and Brownlow, and Theodoret's letter list at npnf203 line 36803. Theodoret's letters are outside `ijc.source.theodoret-he` (Ecclesiastical History only). No over-removal. The two `retrieve_when` lines removed with the claim had nothing left to answer them.
- "Jerome, once Damasus's secretary". The hold is warranted. `ijc.source.jerome-de-viris` licenses De Viris only ("Jerome's wider corpus belongs to the Hieronymian world").
- Ammianus's "pagan-philosophical language, not a Christian usage". The hold is warranted. Book 27.3 does not settle his religion. The preface calls it "uncertain" (lines 750-752).

## Second read of unchanged records

The set has four unchanged records. I read these three sentence by sentence: `ijc.quote.ambrose-dare-not-offer` (a causal frame and "privately"), `ijc.quote.ambrose-blessing-changes-nature` (an audience claim and three limits in `not_for`), and `ijc.quote.ambrose-emperor-in-church` (a setting claim).

- ijc.quote.ambrose-dare-not-offer. `text` matches npnf210 lines 44181-44186. "Privately" stands on Ep. LI.5, lines 44062-44064 ("I preferred to commend privately to your own consideration"), and LI.14, line 44188 ("I am writing with my own hand that which you alone may read"). "After the massacre at Thessalonica" stands on the letter itself: LI.6, lines 44074-44075, "There was that done in the city of the Thessalonians of which no similar record exists", and LI.13, "after shedding the blood of many". Paulinus, Life 24 (paulinus file, line 4278 onward) tells it too. The fixer's note says the letter's own words do not name the city. That note is mistaken, but the record is right. `not_for[2]` matches line 44182. No faulty sentence.
- ijc.quote.ambrose-blessing-changes-nature. `text` matches IX.50 (lines 33203-33205) and IX.54 (lines 33263-33270), with the ellipsis over IX.51-53. "Teaches the newly baptized" stands on ch. I §§1-2 (lines 32524-32535). The `modern_lens_note` gloss of "nature" fits IX.51-52, where rod, serpent, water and blood each have a "nature" that is changed. The objector in IX.50 ("Perhaps you will say") is imagined, so `not_for[2]` holds. No faulty sentence.
- ijc.quote.ambrose-emperor-in-church. `text` matches §36, lines 42660-42665. "Preaching during the ... basilica crisis" stands on §35, "The Church belongs to God, therefore it ought not to be assigned to Cæsar", and §36, "Some threaten us with fire, sword, exile". No faulty spoken sentence. NON-BLOCKING, not counted as a finding: `retrieve_when[1]` reads "participant asks what a bishop said to an emperor's face". This is a sermon to the congregation, and it may lead the voice to tell it as said to the emperor. The fixer noted this too. Suggested line: "participant asks what a bishop preached about the emperor's place".

## For the project lead

- A possible widening of `ijc.source.ammianus-marcellinus` to cover XIV.9.7 (lines 2387-2394, "a deacon, as the Christians call him") and XXI.16.18 (lines 14735-14744, "synods, as they call the meetings"). The source record's `claim_guards` now forbids both by name. Until it is widened, finding 1 stands.
- A possible source record for Jerome's Apology against Rufinus (npnf203 from line 50868; II.20 at lines 53850-53858). It would ground "once Damasus's secretary", which is held now.
- `speaker_or_author` "pagan" in both Ammianus quotes against the preface's "uncertain" (finding 4). The field is frozen in this pass.
- The dates the fixers listed: `identity` "c. 312-451" (the world closes at 452), "c. 393", years 392-393, years 378-391, and "366".

## For the build thread: same fault elsewhere

The fixers' notes for this set name no other record with the same fault. My own search turned up these, for information only:
- `ijc.figure.damasus`, body lines 54-55: "the epigraphic program (witnessed by Jerome, his own sometime secretary)". This is unspoken body text, but it carries both held claims.
- `ijc.source.jerome-de-viris`, line 16 ("sometime secretary to Damasus") and body line 36 ("the epigraphic program's"). This is a source record. It is listed only so the project lead sees the same claims there.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the four changed records and for `records/ijc/source/` (no source record changed). I read each record whole at `2b2fa4e6` and read each notes file.
- npnf203 lines 41375-41390 (De Viris CIII), 10215-10232 (the editor's Damasus endnote), and 36790-36806.
- The Ammianus file: lines 745-756 (preface), 2385-2395 (XIV.9.7), 14733-14745 (XXI.16.18), and 23170-23208 (XXVII.3.12-15).
- `records/ijc/source/ijc.source.ammianus-marcellinus.md` whole. The `work` and `edition` lines of every ijc source record.
- `damasus` near `martyr|tomb|epigram|inscri|catacomb|verse` in npnf202, npnf203, npnf210, npnf212, npnf101, and the Paulinus file.
- `secretary|catacomb|epigraphic|poetry in marble` and `pagan historian|pagan-philosoph` across `records/ijc`.
- npnf202 for `advocate|lawyer|scholasticus` (lines 870-884).
- npnf210: lines 44060-44085 and 44176-44192 (Ep. LI.5-6, 13-14), 42650-42668 (Sermon against Auxentius 35-36), 33195-33272 (On the Mysteries IX.50-54), and 32520-32536 (ch. I §§1-2). The Paulinus file at lines 4276-4330 (Life 24).
- `engine/m1/quote_verbatim.py`, lines 605-617, for how the quote checker finds the file. I read this code only and did not run it.

I could not check one thing. I did not run the readability or quote gates, because the brief bars running the CLI. The fixers' gate results (quote-verbatim 0) are taken as their claim.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
