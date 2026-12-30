# Review of the lpc full-read fix pass, round 1, part 9 (quote records R8b)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`. Set: 13 changed quote records (`lpc_R8b_changed.txt`) and 39 unchanged quote records (`lpc_R8b_unchanged.txt`), of which five were read a second time.

VERDICT: REVISE (1 blocking, 7 non-blocking; 0 dates to restore; 2 rulings on unsettled items)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| lpc.quote.shut-up-in-two-cells | 2 (modern_lens_note) | Pass |
| lpc.quote.stewards-and-future-bishops | 2 (use_note.means, modern_lens_note) | Pass |
| lpc.quote.such-a-one-with-his-friends | 1 (use_note.means) | Pass |
| lpc.quote.thanks-be-to-god | 1 (modern_lens_note, clause removed) | Pass |
| lpc.quote.that-man-therefore-obtains-heaven | 2 (not_for, claim_guards) | Pass |
| lpc.quote.the-mildest-condemnation-of-all | 3 (modern_lens_note rewritten) | Pass with non-blocking (finding 4) |
| lpc.quote.the-people-kept-watch-at-the-door | 1 (modern_lens_note) | Pass with non-blocking (finding 3) |
| lpc.quote.they-first-dwelt-together-in-unity | 1 (claim_guards, split in two) | Pass |
| lpc.quote.thousands-of-certificates-daily | 3 (modern_lens_note; one substantive) | REVISE (finding 1) |
| lpc.quote.two-hear-one-scorns-one-rises | 2 (claim_guards, modern_lens_note) | Pass |
| lpc.quote.very-many-make-moan-over-the-eternal-punishment | 1 (modern_lens_note) | Pass |
| lpc.quote.what-is-done-by-you-he-does-in-you | 1 (claim_guards, quoted span) | Pass |
| lpc.quote.who-should-despair-of-the-forgiveness-of-his-sins | 2 (use_note.means, claim_guards) | Pass with non-blocking (finding 2) |

Front matter, all 13: `text`, `speaker_or_author` and `license` untouched (no diff line touches them); no confidence line changed; `use_note.status` is provisional in each; the body after the closing `---` is empty in each; each `use_note.means` is one sentence; `not_for` has at most four lines (thousands-of-certificates-daily has exactly four); no record-talk word (source(s), record(s), survives, reach us, evidence, attested, documented, preserved) occurs in any `modern_lens_note` or `modern_rendering` of the set. No `years` field changed.

Every new quoted span of three or more words was checked against the vendored line and matches: 'the brightness itself' (anf05 line 30711); 'will be involved in the mildest condemnation of all' and 'greatly deceives both himself and others' (npnf105 line 2558); 'beget the Monasteries' (npnf108 line 26733, "did even beget the Monasteries"); 'He doeth in thee what is not done by thee' (npnf106 line 10701); 'soften down everything that seems hard' and 'directly' (npnf103 lines 23615-23618).

## Findings

### 1. BLOCKING. lpc.quote.thousands-of-certificates-daily, modern_lens_note, second sentence (over-removal; misleading; inconsistent with the same pass)

Record words now: "The 'wicked certificates' were papers some got from the magistrate so they would not have to sacrifice."

Old words (diff): "The 'wicked certificates' are the Decian papers saying a person had sacrificed."

The fixer's note says "What the papers said is not given by Cyprian." That is wrong. Cyprian says what the paper professed, in a work with a source record in this world (lpc.source.cyprian-de-lapsis). De Lapsis 27, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 44358-44364: "who, although they have not polluted their hands with abominable sacrifices, yet have defiled their conscience with certificates. That profession of one who denies, is the testimony of a Christian disowning what he had been. He says that he has done what another has actually committed". The Roman clergy's letter in Cyprian's collection says the same, Epistle XXX section 3, lines 31641-31645: "they were held fast by the very fact that they had testified to him ... since they had certainly asserted their presence".

So "saying a person had sacrificed" stood on Cyprian's own words. Only "Decian" rested on the editor (see Ruling 2). The new sentence drops the supported part and puts in its place the holder's own excuse. That excuse is a speech Cyprian imagines in the holder's mouth, Epistle LI section 14, lines 33696-33707: "when he by whom the certificate has been received may say ... I either went or charged some other person going to the magistrate, to say that I am a Christian, that I am not allowed to sacrifice ... and that I pay a price for this purpose, that I may not do what is not lawful for me to do." Spoken as fact, the new sentence makes the papers sound harmless. Yet the quotation itself calls them "wicked certificates" that "infected their consciences" (anf05 lines 30200-30201).

It also tells the same thing two ways in this pass. The fixer kept, in lpc.term.libelli, "who nonetheless held a document saying they had" (senses.informational) and "The libelli were papers saying a person had sacrificed" (quick_meaning, line 88).

Minimal fix: "The 'wicked certificates' were papers saying a person had sacrificed. Some got one from the magistrate without sacrificing."

### 2. NON-BLOCKING. lpc.quote.who-should-despair-of-the-forgiveness-of-his-sins, claim_guards[0] and use_note.means (over-strict removal)

Old: "The passage speaks only of those in Jerusalem who heard Peter at Pentecost." New: "The passage speaks only of those Jews who heard Peter after the Holy Spirit came."

The new words are true (npnf106 line 13577: "after that the Holy Ghost had been received, when all they on whom the Holy Ghost had come, spake with the tongues of all nations"), so nothing is wrong. But "Pentecost" was fair synthesis, not an unsupported specific. The sermon quotes Acts ii. 38 for this very scene (npnf106 lines 13578-13580), and Augustine himself names the day in this world's sources: npnf108 line 26751, Exposition on Psalm 133 section 2, "on whom when gathered into one place the Holy Spirit descended on the day of Pentecost". Dropping "Jerusalem" is sound; the sermon does not name the city. Optional fix: "The passage speaks only of those Jews who heard Peter at Pentecost, after the Holy Spirit came."

### 3. NON-BLOCKING. lpc.quote.the-people-kept-watch-at-the-door, modern_lens_note (fixer's reason is wrong; the new words are fine)

Old: "keeping watch in the street." New: "keeping watch before the officer's door." The new words match Pontius, anf05 lines 28185-28186, "kept watch before the officer's door". But the fixer's note says "Neither names a street" and classes the old words as an unsupported specific. The Acta, with a source record in this world, does put them in the street: cic/texts/knopf_ausgewaehlte-maertyrerakten-lat-grc-deu_krueger1929.txt, line 4881, "quoniam omnes in uico ante ianuam hospitii principis manserant". The sister record lpc.quote.the-whole-people-of-the-brethren-came voices this (modern_lens_note, "gathered in the street outside the officer's lodging"). No change to the record is needed. The fixer's tally should not count this as unsupported.

### 4. NON-BLOCKING. lpc.quote.the-mildest-condemnation-of-all, modern_lens_note, third sentence

Record words: "He says that a man who teaches they will not be condemned 'greatly deceives both himself and others'." The source has "That person" (npnf105 line 2558: "That person, therefore, greatly deceives both himself and others, who teaches"). "A man" narrows it for no gain. Fix: "He says that anyone who teaches they will not be condemned 'greatly deceives both himself and others'."

The rest of the rewrite is sound. "Or that he spares them" names the view the passage answers ("who teaches that they will not be involved in condemnation"), and the old "He is neither [gentle]" did overstate against his own word "mildest".

### 5. NON-BLOCKING (second read). lpc.quote.the-branch-cut-from-the-vine, modern_lens_note, first sentence (added contrast link)

Record words: "A modern listener may hear 'schismatic sacraments are empty', which is close to the Donatist position Augustine is arguing against." The passage and its section are not an argument with Donatists. Sermon 21 (Maurist 71) is on the sin against the Holy Spirit. Its only naming of Donatists is as a divided party (npnf106 line 12466: "The Donatist and Maximianist ... both are divided against themselves"). Section 32 says only that the washing "is not repeated in their case" (line 12931). The likeness to the Donatist view is fair, since Augustine rejects rebaptism in this world's sources (On Baptism, against the Donatists). But "is arguing against" reads as the sermon's own aim. Fix: "A modern listener may hear 'schismatic sacraments are empty'. That is close to the Donatist view, which Augustine rejected."

### 6. NON-BLOCKING (second read). lpc.quote.shepherd-wounded-in-the-flock, modern_lens_note, second sentence (hard to read; slightly beyond the words)

Record words: "Cyprian states it as a claim about his own office's own nature: a shepherd's own wound is not sympathy offered from outside the flock's own suffering, but the same wound, felt at its own worst point." The sense is fair. De Lapsis 4, anf05 lines 43726-43733: "it is the shepherd that is chiefly wounded in the wound of his flock ... My limbs are at the same time stricken with those darts of the raging enemy"; Latin, cic/texts/cyprian_de-lapsis-lat_hartel1868-csel3-tei.txt, line 214, "quando plus pastor in gregis sui uulnere uulneretur". But "felt at its own worst point" goes past "plus" ("more"), and the stacked "own" makes the sentence hard to follow. Fix: "Cyprian says it of the shepherd as such. The shepherd is wounded most when his flock is wounded. He says the enemy's darts struck his own limbs too."

### 7. NON-BLOCKING (second read). lpc.quote.the-psalms-hung-upon-the-wall, modern_lens_note, second sentence

Record words: "Possidius gives a man who had taught that even good Christians must repent before death". Possidius says Augustine said this in private talk with his friends. cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 4921-4925: "in private conversations frequently told us that even after baptism had been received exemplary Christians and priests ought not depart from this life without fitting and appropriate repentance"; Latin line 4884, "dicere nobis inter familiaria colloquia consueverat". "Had taught" suggests public teaching. Fix: "Possidius gives a man who often told his friends that even good Christians should repent before death, doing it himself".

### 8. NON-BLOCKING (second read). lpc.quote.the-trees-and-the-trembling-executioner, use_note.not_for, third line (not spoken)

Record words: "a claim that anyone else tells these details, since the Acta tells none of them". The Acta does tell one detail the quotation shares: Cyprian covered his eyes with his own hand. Knopf lines 4924-4927: "beatus Cyprianus manu sua oculos sibi texit. qui cum lacinias manuales ligare sibi non potuisset, Iulianus presbyter et Iulianus subdiaconus ei ligauerunt." The spoken modern_lens_note is correct ("The Acta tells none of this" follows the strengthened hand and Zacchaeus), but the not_for line is broad. Fix: "a claim that the Acta tells of the trees, Zacchaeus or the strengthened hand".

## Dates to restore

None. No `years` field, AD year or span was removed or changed in the 13 changed records.

## Rulings on the fixers' unsettled items

1. lpc.quote.thanks-be-to-god. The item concerns a claim guard ("an early compilation with an unnamed compiler, not a court transcript") against the source record lpc.source.acta-proconsularia-sancti-cypriani, which calls the Acta "the official trial record". No spoken sentence is involved. This is a policy question and goes under "For the project lead" unchanged.
2. lpc.quote.thousands-of-certificates-daily, "Decian". Ruling: unsupported as a description of these certificates. Cyprian's letters in Hartel's Latin never name Decius (search of cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt for deci: 0 hits); he says "the emperor" or "the tyrant". Hartel's index entry "Decius tyrannus sacerdotibus inimicissimus ... Deciana persecutio" (cic/texts/cyprian_opera-spuria-vita-pontius-lat_hartel-csel3-pars3.txt, lines 24071-24072) is the editor's. Augustine names a persecution "by Decius" only in a list others reckon (npnf102 line 37347, "the seventh by Decius"), with no word of certificates. Leaving "Decian" out is right. The sentence's other half is not settled the same way: see finding 1.

## Second read of unchanged records

Five read sentence by sentence against their sources: lpc.quote.the-trees-and-the-trembling-executioner (limit on the Acta), lpc.quote.shepherd-wounded-in-the-flock (claim about the office), lpc.quote.the-psalms-hung-upon-the-wall (causal link from teaching to deathbed), lpc.quote.origen-was-even-more-indulgent (claim of the Church's condemnation), lpc.quote.the-branch-cut-from-the-vine (contrast with the Donatists).

- the-trees-and-the-trembling-executioner: text matches anf05 lines 28254-28267. The modern_lens_note limit "The Acta tells none of this" is true (Acta 5.2-5.6, Knopf lines 4917-4927: in agrum Sexti, no trees, no Zacchaeus, no trembling hand), and "the cloths over Cyprian's eyes were tied by two clergy" is the Acta's. Finding 8 on not_for only.
- shepherd-wounded-in-the-flock: text matches anf05 lines 43724-43730; modern_rendering faithful. Finding 6.
- the-psalms-hung-upon-the-wall: text matches Weiskotten lines 4924-4938; Latin lines 4887-4899; modern_rendering follows the Latin as the divergence note says. Finding 7.
- origen-was-even-more-indulgent: text matches npnf102 lines 43958-43970; "tender-hearted Christians the chapter has just described" stands on lines 43953-43954; "especially" is fairly rendered "Above all". No finding.
- the-branch-cut-from-the-vine: text matches npnf106 lines 12936-12937; the claim guard's line 12932 pairing is right. Finding 5.

## For the project lead

1. The Acta Proconsularia is called "the official trial record" in its source record (lpc.source.acta-proconsularia-sancti-cypriani) but "an early compilation with an unnamed compiler, not a court transcript" in the guards of lpc.quote.thanks-be-to-god and lpc.quote.the-whole-people-of-the-brethren-came. Which description governs is yours to rule.
2. Whether a persecution may be named for an emperor ("Decian") when the ancient author names no emperor and only editors and indexes do. This is close to the open dates question; the fixer has left it out, and this review agrees for now.

## What was searched

- Each changed record: the diff from base to HEAD, the whole record in the working tree, and the fixer's notes file in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- Passages opened: anf05 lines 30684-30730, 29936-29949, 30198-30207, 31630-31645, 33690-33712, 34036-34044, 43715-43734, 44354-44372, 28181-28186, 28250-28268; Hartel epistles lines 3290-3310; Hartel De Lapsis lines 208-220; Knopf lines 4876-4882, 4910-4932 (Acta 5.2-5.6 at 4917-4927); npnf105 lines 2556-2559; npnf106 lines 10692-10701, 12924-12937, 13570-13586, 16776-16781, 19858-19868, 19899; npnf103 lines 23613-23620; npnf108 lines 26730-26766; npnf101 Letter CIV section 12 (per the record locus); npnf102 lines 37343-37349, 43945-43972; PL 38 lines 51044-51052, 51148-51158; Possidius lines 4880-4940.
- Limits searched across the 53 vendored files that lpc records cite: "Deo gratias" in all; "thanks be to God" in npnf101-108; "Deo laudes"; "brightness" in all lpc records; "Pentecost" in npnf108; "deci" (Decius, Decian) in Hartel's epistles, Hartel De Lapsis, Pontius and Acta (Hartel pars 3), Augustine's City of God (Latin and English) and Prosper; "Donat" and "rebapti" in Sermon 21 (npnf106 lines 12415-13022) and PL 38 Sermon 71; "certificat" in anf05; "libell" and "wicked certificate" in all lpc records.
- Front matter checked by script on all 13 changed records: body length after the closing `---`, `use_note.status`, `not_for` count, diff lines touching `text`, `speaker_or_author`, `license` or confidence, and record-talk words in `modern_lens_note` and `modern_rendering`.
- Not checked: Hartel's Latin for Epistle LI section 14 and De Lapsis 27 line by line (the English was read); the readability scores the fixer reports.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
