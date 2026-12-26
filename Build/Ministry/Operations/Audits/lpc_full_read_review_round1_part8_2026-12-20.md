# lpc full-read fix pass, part 8 (quote records): independent review, round 1

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-lpc`, HEAD `81991cc6e1acc831fda00c280ae6e1fece18f4af`, base `ff184f9a2bf3c43d60c46791778be095ee7ca48b`. Set: the 14 changed quote records in `lpc_R8a_changed.txt`, plus a second read of five unchanged quote records from `lpc_R8a_unchanged.txt`.

VERDICT: REVISE. 3 blocking findings (1 in a changed record, 2 in unchanged records on second read), 4 non-blocking findings, 3 dates to restore.

## Table of changed records

| Record | Sentences changed | Result |
|---|---|---|
| lpc.quote.a-dreadful-plague-broke-out | 1 (modern_lens_note) | Pass |
| lpc.quote.a-hundred-thousand-sesterces | 3 (modern_lens_note) | Pass with non-blocking (findings 4, 5) |
| lpc.quote.ancient-venom-against-my-episcopate | 2 (modern_lens_note) | Pass with non-blocking (finding 7) |
| lpc.quote.apart-in-heart-united-in-body | 2 (means, claim_guards[0]) | Pass |
| lpc.quote.before-even-a-deacon | 1 (modern_rendering) | Pass |
| lpc.quote.bishop-of-bishops | 2 (means, retrieve_when) | Pass; 2 dates to restore |
| lpc.quote.clamour-and-tears | 2 (modern_lens_note), plus a sources entry and a retrieval line | Pass with non-blocking (finding 6); 1 date span to restore |
| lpc.quote.grief-and-not-without-tears | 2 (means, modern_lens_note) | Pass with non-blocking (finding 4) |
| lpc.quote.if-from-an-angel-what-was-the-angel | 2 (not_for[1], claim_guards[0]), plus locus | REVISE (finding 1) |
| lpc.quote.it-becomes-us-to-answer-to-our-birth | 1 (claim_guards[0]), plus locus | Pass |
| lpc.quote.let-us-too-be-beheaded-with-him | 1 (not_for[0]) | Pass |
| lpc.quote.longing-expectation-is-a-prayer-for-me | 1 field rewritten (modern_lens_note, 5 sentences), plus locus | Pass |
| lpc.quote.numidicus-remained-unwillingly | 2 (modern_lens_note, not_for[1]) | Pass |
| lpc.quote.pardon-through-a-wicked-clergyman | 1 (claim_guards[1]) | Pass |

Front matter on all 14: `use_note.status` is provisional; the body after the closing `---` is empty; `means` is one sentence; `not_for` has at most four lines; no confidence mark changed; `text`, `speaker_or_author` and `license` are untouched in every diff. No new record-talk words in changed emic fields. ("source" in the if-from-an-angel rendering translates Augustine's own "source"; "preserved" in numidicus quotes Cyprian.)

## Findings

1. BLOCKING. lpc.quote.if-from-an-angel-what-was-the-angel, `claim_guards[0]` and `use_note.not_for[1]` (and the same words in `sources[0].locus`).
   Words: "The next sentence, outside the quotation, gives the reason: evil could arise in the good because the good was made out of nothing, not out of God." and "...which the next sentence gives".
   Source: cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13932-13934. The quotation ends "but out of good." The next sentence is "I call that will bad which no evil has preceded; no evil works, of course, since they only proceed from an evil will, as from a corrupt tree." The reason comes in the sentence after that: "Nevertheless, that the evil will arose out of good, could not be, because that good was made by the good God, but because it was created out of nothing--not out of God."
   Why: the guard and the not_for line place the reason in "the next sentence". It is the second sentence after the quotation. The paraphrase of the reason is fair.
   Fix: in both fields, say "a sentence soon after" for "the next sentence". Guard: "The passage does not say that God caused the corrupt will. Two sentences later, outside the quotation, he gives the reason. Evil could arise in the good because the good was made out of nothing, not out of God. The speaker must not present that reason as part of the quoted words."

2. BLOCKING (second read, unchanged record). lpc.quote.chosen-while-still-a-neophyte, `modern_lens_note`.
   Words: "Pontius presses the point: Cyprian was chosen before he had any training, on the strength of what people could already see in him."
   Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml. Life of Cyprian 2, lines 27705-27707: "He may have had pursuits previously, and liberal arts may have imbued his mind while engaged therein". Lines 27707-27708: "when he had learned sacred knowledge". Lines 27723-27725: "when he had learned from the reading of Scripture certain things". Section 3, lines 27768-27775: "he immediately received the presbyterate ... many things which now as a presbyter he did". The passage itself (lines 27818-27821) says only "in the untaught season of his spiritual life" (Latin line 40556, "rudi", of his faith).
   Why: "before he had any training" is a universal. Pontius limits the untaught state to his spiritual life, allows that he had a liberal education, and says he had read Scripture and served as presbyter first.
   Fix: "Pontius presses the point: Cyprian was chosen while still new to the faith, on the strength of what people could already see in him."

3. BLOCKING (second read, unchanged record). lpc.quote.he-slept-with-his-fathers, `claim_guards[0]`.
   Words: "The passage does not give the day or the cause of death; the speaker must not supply either."
   Source: cic/texts/possidius_vita-augustini_weiskotten1919.txt, chapter XXIX ("Augustine's last illness", line 4135), lines 4146-4148: "And lo, in the third month of the siege he succumbed to fever and began to suffer in his last illness." This is the same work and the same source record (lpc.source.possidius-vita-augustini-weiskotten1919).
   Why: the first clause is true of the quoted lines. The ban on supplying a cause bars the voice from Possidius's own word "fever" and his "third month of the siege". The voice could then withhold or deny what its own teller gives. The fixer treated the same kind of guard as a false limit in if-from-an-angel.
   Fix: "The passage does not give the day or the cause of death. Possidius tells earlier that Augustine fell ill with a fever in the third month of the siege. The speaker must not present that as part of this passage." The not_for line "a claim about the day or the cause of his death" can stay, since it is about the passage.

4. NON-BLOCKING (over-removal). lpc.quote.grief-and-not-without-tears, `use_note.means` and `modern_lens_note`; lpc.quote.a-hundred-thousand-sesterces, `modern_lens_note`.
   Removed: "eight Numidian bishops" (grief) and "the Numidian bishops" (sesterces).
   The fixer searched only this letter and said that only a passage "in Cyprian's ... own words naming them as Numidian" could show it. One exists. Cyprian's council letter to Stephen, ANF Ep. LXXI (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 38296 and 38349-38352): "Cyprian and others, to Stephen ... as also in a letter which our colleagues previously wrote to our fellow-bishops presiding in Numidia". That letter is ANF Ep. LXIX. Its greeting (lines 38008-38014) names, among others, all eight men of Ep. LIX: Januarius, Maximus, Proculus, Victor, Modianus, Nemesianus, Nampulus, Honoratus. Latin: cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt, line 14359, "coepiscopos in Numidia praesidentes". Both letters fall under lpc.source.cyprian-epistles.
   Why non-blocking: "Numidian" for these eight is fair synthesis from Cyprian's own letters, but it needs the step of matching the names. The new wording, "eight bishops he names", is true and does not mislead.
   Fix (optional): restore "Numidian", for example "In reply to eight bishops of Numidia, Cyprian says...", and add the Ep. LXIX and LXXI lines to the locus.

5. NON-BLOCKING (over-shrink). lpc.quote.a-hundred-thousand-sesterces, `modern_lens_note`.
   Old: "the clergy and people of one church, collected for captives in another province." New: "the clergy and people of his own church."
   "Another province" rested on the editor's Argument (lines 36000-36004), so cutting it was right. But the letter itself says the money was sent away for captives. Lines 36087-36089: "collected here in the Church over which by the Lord's mercy we preside ... which you will there dispense". Lines 36011-36012 name "the captivity of our brethren and sisters".
   Fix: "What he says plainly is where it came from and where it went: the clergy and people of his own church gave it, and the bishops who wrote to him were to give it out there for the captives."

6. NON-BLOCKING. lpc.quote.clamour-and-tears, `modern_lens_note`, first sentence (not changed in this pass, but in a changed field).
   Words: "'they demanded it with clamor'".
   Source: cic/texts/possidius_vita-augustini_weiskotten1919.txt, lines 1816-1817: "they demanded it with great zeal and clamor".
   Why: the span in quotation marks drops "great zeal and". The meaning holds, but the quotation is not exact.
   Fix: "A modern listener may hear 'they demanded it with great zeal and clamor' and picture an orderly election." The new sentences in this field are supported. Pontius, Life 5, lines 27818-27820 says "by the judgment of God and the favour of the people, he was chosen". Lines 27836-27837 say "A crowded fraternity was besieging the doors of the house". The added sources entry is correct.

7. NON-BLOCKING. lpc.quote.ancient-venom-against-my-episcopate, `modern_lens_note`.
   Words: "He says the venom is aimed at his office as bishop, and that this means it is aimed at our suffrage and God's judgment."
   Source: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 32372-32374: "that ancient venom against my episcopate, that is, against your suffrage and God's judgment".
   Why: "He says ... our suffrage" puts the people's word in Cyprian's mouth. Cyprian writes "your". In the community's voice "our" is the people, so this is not wrong, but the line reads as if Cyprian spoke of his own vote. The fixer's main changes are right. The added contrast and the word "acclamation" were rightly cut.
   Fix: "He says the venom is aimed at his office as bishop, and so at the people's suffrage and God's judgment."

## Dates to restore

The lead has not yet ruled on voicing years given only by editors. Until then, these stay as they were.

1. lpc.quote.bishop-of-bishops, `use_note.means`. Old: "At the council of 256, Cyprian says no bishop makes himself a bishop of bishops, and each has his own right of judgment." Removed because the year rests on editor's text. Note for the lead: the vendored ANF editor's heading (lines 56836-56838) prints "a.d. 258", not 256. The ancient preface (lines 56851-56853) gives only "in the kalends of September". So no primary text contradicts 256, and the only vendored year on the page differs from it.
2. lpc.quote.bishop-of-bishops, `retrieval.retrieve_when`. Old: "participant asks what Cyprian said at the start of the council of 256". This changed only because of item 1.
3. lpc.quote.clamour-and-tears, `modern_lens_note`. Old: "a century and a half earlier". It was dropped with the "pattern" sentence, which was rightly cut as a stretch. The span is not a stretch itself. It can go back into the new sentence: "Pontius tells of Cyprian at Carthage, a century and a half earlier, chosen by the favor of the people while crowds pressed at his door."

Consistency note: with item 1 removed, this record's means no longer gives a year. Its own `sources[0].locus` ("the 256 Council preface") and `years` still say 256. So do at least six other lpc records, for example lpc.witness.communion-over-separation `means` ("In 256 Cyprian's council said...") and lpc.gravity.conciliar-authority-theory.

## Rulings on the fixers' unsettled items

- lpc.quote.ancient-venom-against-my-episcopate, `text` begins "Since" where line 32372 reads "since" mid-sentence. Ruling: the wording matches exactly and only the capital differs. This is a transcription-convention question, not a faithfulness fault. It goes to the lead.
- lpc.quote.longing-expectation-is-a-prayer-for-me, `text` begins "But" where line 9398 reads "but" mid-sentence. Ruling: same as above. It goes to the lead.
- lpc.quote.bishop-of-bishops, `use_note.years` 256. A code-like field; dates policy. It goes to the lead (see Dates to restore, item 1).
- lpc.quote.bishop-of-bishops, `modern_lens_note`, "the episcopate is one undivided office rather than a hierarchy of ranks". Ruling: supported. De Unitate 5, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 42285-42291: "prove the episcopate itself to be one and undivided ... The episcopate is one, each part of which is held by each one for the whole". "Rather than a hierarchy of ranks" is fair, given "neither does any of us set himself up as a bishop of bishops" (line 56871). A sources entry for lpc.source.cyprian-de-unitate should be added (non-blocking).
- lpc.quote.let-us-too-be-beheaded-with-him, the Pontius passage behind the not_for change is not in `sources`. Ruling: the new line "a claim that Pontius quotes this cry" is supported. Life 18, lines 28267-28276, reports "outspoken words" and a "general wish" to suffer, but quotes no cry. A sources entry is not needed for a not_for line (non-blocking).
- lpc.quote.numidicus-remained-unwillingly, the quoted span "'Burned, I should rather say preserved'". Ruling: fair. Same words in the same order. The ANF (line 32106) reads "burned (I should rather say, preserved)", so only the punctuation differs. The new sentence, "since he counts her, dying with the martyrs, as kept safe", is fair. It stands on "burned (I should rather say, preserved) together with the rest" and the Latin "conseruatam magis dixerim". Optional: copy the ANF punctuation.

## Second read of unchanged records

I read five, chosen for limits, dates and causal claims. I read each sentence of every spoken field against the source.

- lpc.quote.chosen-while-still-a-neophyte: one blocking finding (finding 2). The other sentences hold. The neophyte and favor of the people are in lines 27818-27821. The sacerdotium gloss matches Latin line 40554, "officium sacerdotii et episcopatus gradum". The not_for and guard lines are true of the passage.
- lpc.quote.earlier-councils-corrected-by-later: clean. The text matches lines 11301-11304 (On Baptism II.3.4). The lens line "to say Cyprian's council could be wrong without Cyprian being cut off" is fair. The same section, line 11296, opens: "You are wont ... to bring up against us the letters of Cyprian, his opinion, his Council; why do ye ... reject his example when it makes for the peace of the Church?" The rendering is faithful.
- lpc.quote.he-slept-with-his-fathers: one blocking finding (finding 3). The text, lines 4979-4981, matches. The lens line "Possidius and others were there" stands on "while we stood by and watched and prayed".
- lpc.quote.left-doubtful-a-kind-of-purgatorial-fire: clean. The text matches lines 22301-22310. The chapter 68 look-back in the guard is right: line 22290, "he is saved, but it is so as by fire". The guard "the speaker must not supply" a date for the Enchiridion is a dates-policy matter (see For the project lead).
- lpc.quote.a-standard-bearer-of-the-sect: clean. The lens line "Pontius turns each charge into praise" stands on Life 17, lines 28237-28245: "He had been a standard-bearer, who was accustomed to teach concerning the bearing of Christ's standard; he had been an enemy of the gods, who commanded the idols to be destroyed. Moreover, he gave example". "Did teach against idols" is a fair softening of "commanded the idols to be destroyed". The guard's "a year before his death" stands on line 28196, "the morrow, which a year before the divine...".

## For the project lead

- The dates question (Dates to restore, items 1 to 3), with this fact for it: the vendored ANF heading dates the Carthage council to a.d. 258, against the 256 that this record and at least six other lpc records use.
- Whether a quote's `text` may capitalize a first word that is lowercase mid-sentence in the source (ancient-venom, longing-expectation).
- Whether a guard may forbid a date that no ancient vendored text gives (left-doubtful: "The passage carries no date for the Enchiridion, and the speaker must not supply one").

## What was searched

- Every changed record: the full diff base to HEAD, the whole working-tree record, and the fixer's notes file under Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml: Pontius, Life 2-5, 9, 17-18. Epistles XXXIV, XXXIX, LIX, LXIX, LXXI. Seventh Council preface (lines 56830-56890). De Unitate 5. A full-file search for "Numid".
- cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt: a search for "numid" and for "uirus". Epistula XL (lines 5640-5662).
- cic/texts/cyprian_opera-spuria-vita-pontius-lat_hartel-csel3-pars3.txt: lines 40550-40556, 40780-40792 and 41310-41322.
- cic/texts/possidius_vita-augustini_weiskotten1919.txt: chapter IV (lines 1800-1820), chapters XXIX and XXXI. Endnote lines 5200-5206. A search for "fever" and "third month".
- cic/texts/npnf105_augustine-anti-pelagian-writings.xml: lines 13920-13936. cic/texts/npnf106_augustine-sermon-mount-harmony-gospels-homilies.xml: lines 9396-9398. cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml: lines 11296-11308. cic/texts/npnf103_augustine-holy-trinity-doctrinal-moral-treatises.xml: lines 22280-22310.
- records/lpc: a search for "Numidian" and for "256".
- Not checked: the Latin of Augustine's sermons (Migne PL 38) for apart-in-heart and pardon-through-a-wicked-clergyman. The changes there rest on the English and touch no Latin claim. I did not reread the Gebhardt Acta lines beyond the record's own citation.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
