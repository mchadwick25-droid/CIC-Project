# lpc full-read fix pass: independent adversarial review, round 1, part 2

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`.

VERDICT: REVISE (1 blocking, 5 non-blocking; 3 dates to restore)

## Changed records

| Record | Sentences changed (fixer count) | Result |
|---|---|---|
| lpc.force.organized-carthaginian-church | 2 | Pass. One date to restore. |
| lpc.force.plague-of-cyprian | 8 | Pass with one non-blocking finding (4). One date to restore. |
| lpc.force.recurring-contest-failed-member | 1 | Revise. One blocking finding (1). |
| lpc.force.standing-legal-condition-unlicensed-religion | 10 | Pass with one non-blocking finding (5). |
| lpc.force.transmission-asymmetric-span-133-year-silence | 12 | Pass with non-blocking findings (2, 3, 6). |
| lpc.force.valerianic-persecution | 2 | Pass. One date (span) to restore. |
| lpc.force.vandal-invasion-siege-of-hippo | 1 | Pass. |

Front matter, all seven: no confidence mark changed in any diff. The record body is now empty in all seven (each file ends at the closing `---`). None of these force records has a `use_note` block, so the `use_note` checks do not apply; `status` stays `ready` in all seven. All are register etic, so the emic record-talk check does not apply. No quote records are in this set. Every new `source_id` resolves to an existing record under `records/lpc/source/`.

## Findings

### 1. BLOCKING. lpc.force.recurring-contest-failed-member, `description` paragraph 4
Words (added in this pass): "But the old quarrel over the lapsed does not return."

This is a new limit, and the vendored texts with source records in this world tell against it. The Donatist quarrel of Augustine's years turns on men who failed under persecution:
- Augustine, On Baptism, Book II ch. 9 (source record lpc.source.augustine-on-baptism-against-the-donatists), cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 11369-11372: "Or is it perhaps that schismatics, when received without baptism, bring no infection, but that it is brought by those who deliver up the sacred books? ... For that there were traditors of your number is proved by the clearest testimony of history."
- Optatus, Against the Donatists, Book I (source record lpc.source.optatus-against-the-donatists), cic/texts/optatus_against-the-donatists.txt, lines 177-179 and 187: "some Bishops of that period ... impiously betrayed the records of the law of God" and "since I have shown, that men who were guilty of Betrayal were your first fathers, it follows that Betrayers were also the originators of your Schism."
- Augustine also still uses Cyprian's On the Lapsed against those who sacrificed in persecution: cic/texts/npnf101_augustine-confessions-letters.xml, lines 40026-40031 ("most blessed Cyprian wrote in his letter concerning the lapsed, when, rebuking those who in the time of persecution had sacrificed to idols").

The fixer's own test of this limit was a search for "confessor" only (notes, Change 1), which cannot test a claim about the lapsed. The sentence tells a participant that failure under persecution was no longer a live quarrel in Augustine's time. That is misleading.

Minimal fix: "The old quarrel over the lapsed comes back in a new shape. The Donatists charged that bishops had handed over the sacred books in persecution, and Augustine answers that charge."

### 2. NON-BLOCKING. lpc.force.transmission-asymmetric-span-133-year-silence, `description` paragraph 5
Words: "The quarrel over the lapsed and the tension between confessors and bishop belong to the first phase, though Augustine still speaks of the Church's rule on penance."

True of the Decian lapsed as such. But read beside finding 1, it can suggest that failure under persecution dropped out of the second phase. Same passages as finding 1 (npnf104 lines 11369-11372; Optatus lines 177-187). Suggested wording, if finding 1 is fixed: add "The charge that bishops handed over the sacred books runs through the Donatist quarrel." Keep the two records telling the same story.

### 3. NON-BLOCKING. lpc.force.transmission-asymmetric-span-133-year-silence, `description` paragraph 4
OLD: "Second, those years are spoken of in writings that belong to the Donatist church, not to ours. We do not fill the silence from them." NEW: "Second, much of what is told of those years is told through the quarrel with the Donatist church. Optatus tells of them against the Donatists ... We do not fill the silence from that quarrel."

The new words are supported (Optatus Book I, lines 150-187; line 177 "sixty years and more have passed since the storm of persecution"). But the fixer's class "FALSE LIMIT / CONTRADICTED" overstates the fault in the old words. Donatist writings from those years do exist in the vendored corpus: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, which REGISTRY.yaml lines 1272-1283 describe as a Donatist sermon headed 340 and the Passio Marculi and Passio of Isaac and Maximian (348). That file has no lpc source record, so under this pass's rule it cannot carry a spoken claim, and the removal is not an over-removal. The rewrite is thinner, though: it drops the point the honest-limit record still makes (lpc.limit.the-silent-century, `not_for`: "a claim that fills the silence from a neighboring communion's writings"). No change required. See "For the project lead".

### 4. NON-BLOCKING. lpc.force.plague-of-cyprian, `description` paragraph 2
Words: "It struck without sorting anyone. The righteous died as well as the unrighteous. Yet Cyprian taught that it still searched each heart."

Supported in part. On the Mortality ch. 15, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 47027-47033: "without any difference made between one and another, the righteous die as well as the unrighteous, is no reason for you to suppose that it is a common death for the good and evil alike. The righteous are called to their place of refreshing, the unrighteous are snatched away to punishment." Cyprian denies at once that the plague failed to sort, so "without sorting anyone" gives only half his point. Ch. 16 (lines 47050-47056, "searches out the righteousness of each one") is rendered correctly. Pontius chs. 9-10 (lines 27939-27994) carry paragraph 3 as written, and "Pontius, who wrote his life, tells" attributes him rightly as a teller.

Suggested wording: "It struck the righteous and the unrighteous alike. Yet Cyprian taught that their deaths were not the same. He said it searched each heart."

### 5. NON-BLOCKING. lpc.force.standing-legal-condition-unlicensed-religion, `description` paragraph 5
Words: "A chosen man could hold back, and a congregation could overcome him by acclamation. Cyprian withdrew in humility, thinking himself unworthy, and the people crowded his doors. Augustine wept when the people of Hippo seized him to be ordained a presbyter."

Each sentence checks: Pontius ch. 5, anf05 lines 27826-27832 ("he humbly withdrew, giving place to men of older standing, and thinking himself unworthy ... A crowded fraternity was besieging the doors of the house"); Possidius ch. IV, cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 1808-1818 ("they laid hands on him ... they demanded it with great zeal and clamor, while he wept freely"). The fixer was right to remove the old link to legal danger. But this record is about the legal condition, and Augustine's case came after the faith was established. Placed here with no marker, a listener may take his tears as a sign of legal danger. Suggested change: begin the Augustine sentence with "Even after the faith was established, Augustine wept ...".

### 6. NON-BLOCKING. lpc.force.transmission-asymmetric-span-133-year-silence, `description` paragraph 1 (removed sentence) against lpc.limit.the-silent-century
Removed: "Nine sermons that may come from those years are not yet read, and a manuscript names one of them as a sermon of Optatus of Milevis."

The removal is allowed under the brief: cic/texts/augustine_sermones-guelferbytani-lat_morin1917.txt has no lpc source record, and the fixer's point that most of the nine are not from the gap fits Morin's title (the pieces are by "SS. Optati Milevitani, Quodvultdei Carthaginiensis episcoporum aliorumque ex Augustini schola"). But lpc.limit.the-silent-century still gives those sermons as a ground for not calling the silence settled (`not_for`: "a handful of old sermons have not been weighed yet"; `why_sources_cannot_answer` cites Morin lines 10849-10850). The two records now give different grounds for the same "not complete" judgment. They do not contradict each other. Flagged for consistency only.

## Checked and found sound (changed sentences)
- organized-carthaginian-church p3, new: "Cyprian, the confessors, the clergy and the bishops had agreed that nothing new would be done about the lapsed until all met and decided together." Epistle XXXIX sec. 3, anf05 lines 32420-32428: "it was once arranged as well by us as by the confessors and the city clergy, and moreover by all the bishops appointed either in our province or beyond the sea, that no novelty should be introduced in respect of the case of the lapsed unless we all assembled into one place". Supported. The removed counterfactual ("A loose community could not have run one") had no passage; removal warranted.
- organized-carthaginian-church manifestation: "the one at Carthage that ruled on the baptism of heretics", Seventh Council, anf05 lines 56853-56862. Supported.
- recurring-contest p4: "Augustine still speaks of penance by name. He notes the Church's rule that no one who has done penance for an offense may join the clergy. Yet he would receive returning Donatist clergy in their offices, for the sake of peace." Correction of the Donatists, npnf104 lines 19816 ("the evil is cured by the compensating power of peace itself"), 19824-19834 ("no one who had been called upon to do penance for any offense should be admired into holy orders"), 19836 ("let them be in it clergy, let them be bishops"). Supported. The old limit ("does not continue under its own name") was rightly removed.
- standing-legal p1: "The emperors could order all who did not keep the Roman religion to take up Roman rites." Acta 1, cic/texts/cyprian_opera-spuria-vita-pontius-lat_hartel-csel3-pars3.txt, lines 41417-41418 ("eos qui Romanam religionem non colunt, debere Romanas caeremonias recognoscere", OCR corrected). Fair. "Persecution came in waves, under Decius and again under Valerian": Optatus line 2142, "This was the persecution under Decius and Valerian" (a later teller, voiced in an etic record). Fair. Removal of "Punic" and "Berber" and "no recourse": no passage given; removal warranted.
- standing-legal p3: "Cyprian writes to his people as the bishop they made with love and eagerness." Epistle XXXIX sec. 4, anf05 lines 32441-32442: "the priest, whom you made with so much love and eagerness". Supported.
- transmission p2: "Yet Cyprian himself was still kept in memory as a martyr. Monica stayed a night at an oratory in his memory, and offerings were made to God at the martyrs' shrines in memory of Cyprian." Confessions V.8, npnf101 lines 8102-8104 ("an oratory in memory of the blessed Cyprian"); Reply to Faustus XX.21, npnf104 line 7157 ("No one officiating at the altar in the saints' burying-place ever says, We bring an offering to thee, O Peter! or O Paul! or O Cyprian! The offering is made to God ... while it is in memory of those thus crowned"). Fair synthesis.
- transmission p3: "A line of bishops crossed it too: Optatus speaks of the chair of Cyprian, which Caecilian, bishop at Carthage, still held." Optatus Book I, lines 153 ("nor was it Caecilian who separated himself from the Chair of Peter, or from the Chair of Cyprian") and 187 ("although Caecilian was already the Bishop"). Fair: a chair implies a succession, though Optatus names only Caecilian. The grace crossing: On the Gift of Perseverance ch. 36, npnf105 line 22251 ("this, Cyprian most faithfully saw and most fearlessly explained"). Supported. Ranking "carries the most" rightly removed.
- transmission, removal of "the gap was not felt as a gap": no passage gives inner experience; removal warranted.
- valerianic p3: "It also ends Cyprian's own writings." Pontius's Life tells his passion after the fact (anf05, section iv.iii). Supported.
- vandal manifestation: "which the chronicler Prosper, who lived in the same age, also set down." Prosper entry 1304, cic/texts/prosper_chronica-minora-1-lat_mommsen1892.txt, lines 54202-54209 ("moritur V. kl. Sept.", OCR corrected), under the consuls of 430. Supported. "writing in Gaul" has no vendored passage; removal warranted.

## Dates to restore
Removed because they rest on an editor's dating or are not in a primary text. Per the dates rule these go back as they were until the project lead rules.
1. lpc.force.organized-carthaginian-church, `manifestations[0]`. Old words: "councils of dozens of bishops, including the council of 256". Note: the ANF editor's heading gives "a.d. 258" (anf05 lines 56836-56840). That is an editor's heading, not a primary text, so it does not contradict 256. This world follows 256 elsewhere: lpc.source.cyprian-seventh-council-of-carthage (lines 15-24) and the gravity records collegial-communion-preserved, conciliar-authority-theory and pastoral-office-flock-keeping all say "the Council of 256". Leaving it removed also makes this record the odd one out.
2. lpc.force.plague-of-cyprian, `manifestations[0]`. Old words: "De Mortalitate, Cyprian's own treatise directly addressing the plague of c. 249-262". The same range still stands in `name`.
3. lpc.force.valerianic-persecution, `description` paragraph 2. Old words: "The man who had spent seven years deciding what to do with those who failed the first test". (A span, removed as an unsupported specific.)

## Rulings on the fixers' unsettled items
- plague-of-cyprian, Pontius's licensed content: the spoken sentences that use Pontius chs. 9-10 are SUPPORTED by anf05 lines 27961-27994 ("On the people assembled together in one place he first of all urged the benefits of mercy"; "the ministrations are constantly distributed according to the quality of the men"; "to all men, not to those only who are of the household of faith"). Whether the source record's licensed scope must be widened is a policy question (below).
- plague-of-cyprian, `name` "c. 249-262": policy (below).
- recurring-contest-failed-member, section numbers of Correction lines 19824-19840: not a spoken sentence. The vendored text numbers them 44-47 (lines 19815, 19824, 19836, 19842). The locus is accurate.
- standing-legal-condition, stale `divergence_note`: not spoken; policy (below).
- transmission-asymmetric-span, Morin source record: policy (below).
- transmission-asymmetric-span, "391" in `manifestations[0]`: unchanged in this pass, so it stays under the dates rule; policy (below).
- transmission-asymmetric-span, stale `divergence_note`: not spoken; policy (below).
- valerianic-persecution, Montanus and Lucius used only in notes: no spoken sentence depends on it. "It also ends Cyprian's own writings" is SUPPORTED by Pontius alone.
- vandal-invasion, "Gallic" in `divergence_note`: not spoken; policy (below).

## Second read of unchanged records
Only one unchanged record was assigned, so I read it: lpc.force.transmission-institutionally-dominant-side.
- "Cyprian gathered his own letters into a dossier and sent it on, telling the Roman clergy that thirteen letters, sent out at different times, would show them what he had done." Epistle XIV sec. 2, anf05 lines 30188-30190: "these thirteen letters sent forth at various times declare to you, which I have transmitted to you". Supported.
- "He knew his letters were read beyond the person they were written to." Same letter, whose heading says he sent to Rome "Copies of the Letters Which He Had Written to His People" (lines 30169-30171). Fair.
- "In one letter, the handwriting, the content and even the paper made him suspect that something had been cut or changed from the original. He sent it back to be checked against the original." Epistle III sec. 2, anf05 lines 28932-28937. Supported. The manifestation quote matches exactly.
- Retractationes: prologue, cic/texts/augustine_retractationes-lat_knoll-csel36.txt, lines 1511-1513 ("cum quadam iudiciaria seueritate recenseam et, quod me offendit, uelut censorio stilo denotem"). The English renders it fairly. "Near the end of his life" and "a deliberate act of shaping what would outlast him": Possidius ch. XXVIII, lines 3924-3935. Fair.
- Manifestation limit "our own corpus holds no complete English translation of it, and none of this passage": I searched all of cic/texts for "judicial severity", "censor's pen" and "censorial"; no hit is this prologue. True as far as searched.
- "Some 170 years on": a round span on standard dating; unchanged, so it stays under the dates rule.
No faulty sentence found. The `sources[].locus` values still say "see this record's own body text", and the body gives no locus (below).

## For the project lead
1. Dates rule: three removals above wait on your ruling. The ANF heading's "258" for the Seventh Council differs from the 256 used across this world.
2. Force records have no `use_note` block, and `status` stayed `ready` in all seven changed records. Decide whether changed force records should be marked provisional some other way.
3. Pontius source record: its licensed content names the election and the Curubis exile; plague-of-cyprian now voices chs. 9-10.
4. `name` of plague-of-cyprian still carries "c. 249-262".
5. Morin 1917 has no lpc source record; lpc.limit.the-silent-century still relies on it, the force record no longer does (finding 6).
6. Donatist writings from the gap are vendored (monumenta-vetera-donatistarum_migne-pl8.txt) with no lpc source record (finding 3).
7. Stale `divergence_note` text in standing-legal-condition (says no source is cited), transmission-asymmetric-span (Morin "not yet assessed"; sources were said to be empty) and vandal-invasion ("Gallic").
8. "391" for Augustine's ordination rests on Weiskotten's notes; the ancient texts give "almost forty" years of ministry before a death in 430.
9. transmission-institutionally-dominant-side keeps placeholder loci; exact loci are in its notes file.

## What was searched
- `git diff` base..HEAD for each of the seven changed records; each record read whole in the working tree; each notes file read.
- Every new locus opened and read at the cited lines in anf05, npnf101, npnf104, npnf105, the Hartel CSEL 3.3 text, Possidius (Weiskotten), Optatus and Prosper (Mommsen).
- For the limit in finding 1: npnf101 through npnf108 for "lapsed", "traditor" and "surrender" (counts per volume; npnf104 has 79 "traditor" hits, npnf101 has 29); Optatus Book I read at lines 150-190.
- For finding 3: REGISTRY.yaml for Donatist-authored texts; records/lpc/source for Marculus, Isaac and Maximian (no lpc source record).
- For the council date: records/lpc for "256" (source records and three gravity records).
- For the unchanged record's limit: all of cic/texts for "judicial severity", "censor's pen", "censorial", and file names for "retractations".
- records/lpc for "tradit", "handed over", "sacred books" (no force record tells the traditor charge).
- Not checked: the Passio of Montanus and Lucius line the fixer used only in notes; the Prosper "a. 258" margin, which is unchanged.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
