# ijc full-read fix pass: independent review, round 3 (targeted recheck of the round 2 fixes)

Reviewer: independent Opus review, round 3 (targeted recheck)

Branch `claude/records-full-read-ijc`. Commit range reviewed: `086b052a..c0e2556d`, limited to `records/ijc` (five records, seven changed lines). Round 2 files these fixes answer: `ijc_full_read_recheck_round2_part{1,2,4,9,11,12}_2026-12-20.md`. Part 12's finding (`ijc.voice.craft` `guard`) and the optional half of part 11's finding (`ijc.core.imperial-juridical` `cautions` 1) were left for the project lead on purpose. That is not a finding here.

VERDICT: REVISE. 1 blocking finding, 0 non-blocking findings. Six of the seven changed lines pass. One changed locus points at the wrong lines.

## Each changed line

### 1. ijc.demo.ordinary-day, `exchange[1].text` (answers round 2 part 9)

New words: "One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius in the East, the younger one."

Passage opened: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7186-7227. Lines 7186-7190: "(1) From Valentinian the Emperor to Theodosius Augustus. (2) From Galla Placidia Augusta to Theodosius Augustus." Lines 7200-7210: "Letter LVI. (From Galla Placidia Augusta to Theodosius). To the Lord Theodosius, Conqueror and Emperor, her ever august son". The letter body (lines 7225-7227) asks him to act on the synod "held at Ephesus" and for "Flavianus, the bishop of Constantinople". So the addressee is the Theodosius who reigned in the East in the time of Leo and Flavian, the younger one. The passage does not use the words "East" or "younger", but it leaves no other reading, and it contradicts neither.

Sibling: `records/ijc/honest_limit/ijc.limit.f5-ordinary-day.md` line 30 reads the same words exactly ("to the emperor Theodosius in the East, the younger one"). The brief's shared shape is "to the younger Theodosius in the East". The rest of the exchange ("The women we tell of acting are mostly empresses", "Most of the others we know only through men's accounts") is unchanged and agrees. No date lost. No archivist word, no "modern". Plain reading.

Ruling: PASS.

### 2. ijc.dw.baptism-threshold, `sources` Paulinus locus (answers round 2 part 1)

New words: "Vita Ambrosii 48 (at the Easter vigil, many baptized infants are coming from the font; paulinus-milan_vita-ambrosii_kaniecka1928.txt lines 5759-5762)".

Passage opened: `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 5755-5768 (file has no carriage returns; `grep -n` and `nl -ba` agree). Line 5759: "kings or any powers, so neither did he for fear of God." (end of ch. 47). Line 5760: blank. Line 5761: "48. And then at the hour before daybreak in which he died, his". Line 5763: "same night in which we kept the vigil of Haster; and many". Line 5764: "baptized infants as they were coming from the font saw him, so".

The gloss is true to the passage ("many baptized infants as they were coming from the font"; "the vigil of Haster"). It now drops the pointing clause, which matches the shortened tension. But the line range is wrong. Lines 5759-5762 hold the end of chapter 47 and the first line and a half of chapter 48. They do not hold the vigil (line 5763) or the infants at the font (line 5764), which are the whole of what the gloss cites. The old range (5759-5765) also began in chapter 47, but it at least took in the cited words; the narrowing cut them out. See finding 1.

Ruling: gloss PASS; line range FAIL.

### 3. ijc.dw.baptism-threshold, `tensions[0]` (answers round 2 part 1)

New words: "Deferred baptism sat beside the baptism of children in the same church. Paulinus tells of baptized children coming from the font at the Easter vigil. So the custom was not one settled practice."

Passage: same file, lines 5761-5764 as quoted above. "Children" for "infants" follows round 1's ruling R3. "At the Easter vigil" is "the vigil of Haster". The sentence now says no more than the passage, and the clause that made the dead Ambrose seem alive at the font is gone. It agrees with the record's `text` (which no longer speaks of this scene) and with `not_for[2]` ("a claim that deferred baptism was this church's settled, uniform practice"). This is the wording round 2 proposed. No date lost; no archivist word; no "modern". Plain reading.

Ruling: PASS.

### 4. ijc.dw.women-authority-cost, `sources` Ambrose locus (answers round 2 part 2)

New words: "Ep. XX.6-7; Ep. XX.17-18 (npnf210 lines 41637-41672), women blamed for the trial, none of them named".

Passage opened: `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 41636-41674. Line 41638 opens paragraph 17. Lines 41641-41643: "we know that those temptations are more severe which arise through women." Lines 41669-41670: "Of women change follows on change, their hatreds alternate". Paragraph 18 names Jezebel and Herodias, both from Scripture, and names no woman of Ambrose's day. The line numbers did not change in this round; only the gloss did. The gloss now matches the plural of the passage. The range ends at 41672 while paragraph 18 runs to 41674, but every word the gloss rests on lies inside it (round 2 part 2 ruled the same).

Ruling: PASS.

### 5. ijc.dw.women-authority-cost, `tensions[0]` (answers round 2 part 2)

New words: "For Justina it is Ambrose, who speaks against women without naming one, then Augustine and later tellers."

Passage: as in item 4. "Speaks against women" stands on "temptations ... which arise through women" and "Of women change follows on change". "Without naming one" is true: no woman of his day is named in XX.17-18. It agrees with the record's `text` ("Ambrose's own letter names the emperor as the one acting on his own power"), with `positions[0]`, and with `not_for[0]` ("a claim that Ambrose's own letter names Justina as the actor behind the coercive measures"). Nothing in the record still says "a woman". This is the wording round 2 proposed. No date lost; no archivist word; no "modern". Plain reading.

Ruling: PASS.

### 6. ijc.gravity.episcopal-independence, `description` (answers round 2 part 4)

New words: "Its sharpest form, an emperor kept from the offering, has a short span." (replaces "Its short span limits how far it reaches.")

Passages opened: `cic/texts/npnf210_ambrose-select-works-letters.xml` line 44183 (Ep. LI): "I dare not offer the sacrifice if you intend to be present." `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 42194-42197 (Sozomen VII.25): "Ambrose rebuked the emperor, forbade him to enter the church, and excommunicated him. Theodosius publicly confessed his sin in the church". The sharpest form is told of one bishop and one emperor, in 390. "A short span" says no more than that.

Within the record: the field already says "As we tell it, only one bishop keeps an emperor from the offering" and "Others stood against rulers too. Liberius ... John ...". The new sentence now limits the short span to the sharpest form, so it no longer pulls against the Liberius and John lines. It agrees with `manifestations[2]` ("an emperor kept from the offering after a massacre") and with `use_note.means` ("we tell of an emperor kept from the offering only in Ambrose's career"). Dates 386, 388 and 390 all stand. No archivist word; no "modern". Plain reading.

Ruling: PASS.

### 7. ijc.core.imperial-juridical, `thinness` (answers the required half of round 2 part 11)

New words: "Fourth, tales of shared life or worship. We wrote mostly arguments and legal acts, not memoirs." ("We kept" became "We wrote".)

Passage opened: `cic/texts/npnf101_augustine-confessions-letters.xml` lines 13766-13775 (Confessions IX.7): "pious people kept guard in the church ... hymns and psalms should be sung". Worship is told there where it met the standoff, which the line allows ("mostly").

Within the record: the same field opens "We wrote most about the church's own offices and laws" and "What we wrote is thin to silent", and `thin_topics` note (line 64) says "we wrote of worship mostly where it met the authority contest". The new line now speaks in the same "we wrote" form. It does not disagree with `cautions` 3 ("Some institutions kept their papers"), which speaks of institutions, not of the voice. No date lost; no "modern". Plain reading.

Ruling: PASS.

## Findings

### 1. ijc.dw.baptism-threshold, `sources` (Paulinus entry, Vita 48 locus clause). BLOCKING

- What is wrong: the changed locus gives "lines 5759-5762". In `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt`, line 5759 is the last line of chapter 47 ("kings or any powers, so neither did he for fear of God."), line 5760 is blank, and chapter 48 begins at line 5761. The words the clause cites, "the vigil of Haster" and "baptized infants as they were coming from the font", stand at lines 5763 and 5764, outside the range. A reader who follows the locus does not find the passage. The record is marked `verified-direct`, so its loci must point at the cited words.
- Minimal fix: change "lines 5759-5762" to "lines 5761-5764" in that clause. Change nothing else.

## What was searched

- `git diff 086b052a c0e2556d -- records/ijc` (read-only).
- The findings sections of the six round 2 files named above; the review standard `/home/claude/work/p2/REVIEW_FULL_R2_IJC.md`; the world file `/home/claude/work/p2/WORLD_ijc.md`.
- The five changed records read whole at `c0e2556d`; the sibling line in `records/ijc/honest_limit/ijc.limit.f5-ordinary-day.md`.
- Passages opened: npnf212 lines 7165-7250 (letter at 7186-7227) (Leo Ep. LV-LVI); Paulinus lines 5755-5768 (ch. 47-48); npnf210 lines 41636-41674 (Ambrose Ep. XX.17-18) and line 44183 (Ep. LI); npnf202 lines 42185-42198 (Sozomen VII.25); npnf101 lines 13766-13775 (Confessions IX.7).
- `grep -rn` over `records/ijc` for the Paulinus line numbers, to see whether another record cites the same range (none does).
- Only read-only commands were run. No git command that changes anything was used.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 3 is the last round the build cycle allows; no fourth round was run. It found six of the seven changed lines sound and returned REVISE on the seventh, with 1 blocking finding: the Vita Ambrosii 48 locus in `ijc.dw.baptism-threshold`, which the build thread had narrowed in the round 2 fix to "lines 5759-5762", pointed two lines short of the words it cites. The build thread opened `paulinus-milan_vita-ambrosii_kaniecka1928.txt` at those lines (chapter 48 opens at line 5761; "the vigil" stands at line 5763 and "baptized infants as they were coming from the font" at line 5764) and set the locus to "lines 5761-5764", as the reviewer worded it (commit named in this world's Open Gaps entry for this read). The correction is a line range in a citation; it changes no claim, no confidence mark, no sourcing conclusion and no scope, so it is not a substantial revision and starts no new round. It has not been seen by a reviewer, and that is said here and in the Open Gaps entry so the project lead can weigh it. With it applied, no blocking finding stands, and the records of this pass stand at Cleared review.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
