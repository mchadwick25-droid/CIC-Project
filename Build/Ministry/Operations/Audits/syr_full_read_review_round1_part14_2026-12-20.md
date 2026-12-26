# syr full-read fix pass: review, round 1, part 14 (quote records)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: PASS WITH NON-BLOCKING (blocking 0, non-blocking 4; dates to restore 0)

The eight changed quote records hold up. Every changed or added sentence stands on the lines the notes give. No quote's `text`, `speaker_or_author` or `license` changed. No confidence mark rose. Every changed record is `provisional` and has an empty body. The four findings are small: two attribution or link points worth tightening, and two places where the wedding-feast record could say more or say it more evenly.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.quote.a-man-called-wise-amongst-the-jews | 3 in modern_lens_note; locus added | Pass |
| syr.quote.aphrahat-one-innocent | 1 not_for line | Pass |
| syr.quote.basil-credits-a-syrian | 1 in modern_lens_note; locus added | Pass |
| syr.quote.death-knew-his-kingdom-was-to-be-made-void | 2 in modern_lens_note (one split into two); locus widened | Pass |
| syr.quote.ephrem-keeper-of-strangers | 2 in modern_lens_note; source added | Pass, non-blocking finding 1 |
| syr.quote.tatian-born-assyrian | 2 in modern_lens_note (now 4 sentences); loci added | Pass, non-blocking finding 2 |
| syr.quote.the-scribes-and-the-prefects-over-the-archives | 2 in modern_lens_note; locus added | Pass |
| syr.quote.the-wedding-feast-continues-for-but-seven-days | 3 in modern_lens_note; source added | Pass, non-blocking findings 3 and 4 |

What I checked for each changed sentence:

- a-man-called-wise. "put to him in person, by a man who knows the Christian scriptures well enough to quote them to him" stands on npnf213 lines 27422-27423, "It happened one day, that a man, who is called wise amongst the Jews, questioned me", and line 27433, "the words that he quoted to me". "argued with it in more than one writing" stands on XVII.1 (lines 27100-27101, "(This is) a reply against the Jews") and XXI.1 (lines 27420-27421, "the Jews also reproach us"). "in this passage the other side speaks only through the mouth of the man answering it" is true of the passage. The ranking "The hardest" is gone.
- aphrahat-one-innocent. "which this passage does not make" is true of Hallock line 38 (VII.1). The passage speaks of sin reigning since Adam, not of guilt.
- basil-credits-a-syrian. "someone without the learning he himself had" stands on npnf208 lines 16731-16732, "as ignorant in the wisdom of this world as he was versed in the knowledge of the Truth". Basil's own schooling is in the same volume's front matter (for example line 1076, "proceeded in 351 to Athens"). The causal link to being "qualified to preach" is gone.
- death-knew-his-kingdom. "Death tasted what was deadly to him" stands on npnf213 lines 28061-28062, "Death tasted the medicine that was deadly to him". "Jesus left with him, as a poison, the promise of life" matches lines 28077-28078 word for word: "He left with him, as a poison, the promise of life". The fixer is right that the old "swallowed a body" ran against lines 28074-28075, "to devour Him like all the dead, he counted it not pleasure". "this passage does not describe a single event" is a true narrowing. Lines 28070-28072 show a coming event: "when He shall come in the fulness of time, He will bring forth all the prisoners".
- ephrem-keeper-of-strangers. The new sentence stands on npnf213 lines 27123-27129: "the venerated name of Godhead has been applied also to righteous men, and they have been held worthy to be called by it ... I have made thee a God unto Pharaoh". The old line "nothing in this world's theology would let a crowd address a deacon as God" was a false limit against that passage, so removing it was right. "means running a guest-house or hostel" drops the Greek term. The fixer searched for that term and found nothing in the right place (see the held claims below).
- tatian-born-assyrian. "The Greeks called non-Greeks barbarians and mocked them for it" stands on anf02 lines 7014-7016: "not to rail at those who are better than yourselves, nor if they are called Barbarians to make that an occasion of banter". "he takes their word for his own school" stands on line 7458, "a disciple of the barbarian philosophy". The universal "every" and the wrong "agreeing with them" are gone. Line 5684 shows Tatian arguing against the Greeks: "Be not, O Greeks, so very hostilely disposed towards the Barbarians". The last sentence is finding 2.
- the-scribes-and-the-prefects. "Later editors judge that a chronicler three centuries later copied it out of the archives" stands on Cowper line 32, Assemani: "He seems, indeed, to have lived about the year of Christ 550 ... That he copied it out of the archives of the Edessene church". "No other entry of the chronicle names the men who wrote it down" is a true limit. I searched the whole Cowper file for scribe, notar, record, archiv, wrote and written. Inside the entries, only line 59 names writers. Line 219 is Justinian writing the synods into the diptychs.
- the-wedding-feast. "this passage contains exactly one fact" and "In this passage married people are described only as..." are true of npnf213 lines 25941-25947. "the Book of the Laws of Countries says that our brethren in Parthia do not take two wives" stands on anf08 lines 68967 and 68976-68977: "the new race of us Christians ... The brethren who are in Gaul do not take males for wives, nor those who are in Parthia two wives". "our brethren" is a fair rendering, given "us Christians" two lines earlier.

Front matter, all eight: no confidence field changed. The new `license:` lines in the diff belong only to new `sources` entries. `use_note.status` is `provisional`. The body is empty. `means` is one sentence. `not_for` has four lines or fewer (Basil has four). Every new locus range opens on the words the locus describes.

## Findings

1. NON-BLOCKING. syr.quote.ephrem-keeper-of-strangers, modern_lens_note. Words: "Aphrahat does say that the name of Godhead was given as an honor to righteous men, as when God made Moses a god to Pharaoh." The sentence is true (npnf213 lines 27123-27125, "the venerated name of Godhead has been applied also to righteous men"). Placed right after the crowd's "thou art God", though, it invites a link the texts do not make. Aphrahat wrote in Persia and never comments on this Edessene crowd. The next sentence ("Read it as a witness to what the Syriac text on the page actually said rather than to what anyone believed") partly guards against this. The `not_for` line "a claim that anyone in this world believed Ephrem was God" stands. Minimal fix: add after it, "He is not speaking of this crowd or of Ephrem."

2. NON-BLOCKING. syr.quote.tatian-born-assyrian, modern_lens_note. Words: "Later editors place it in Mesopotamia, between the Euphrates and the Tigris." The ANF editor's line supports "between the Euphrates and the Tigris": anf02 lines 5545-5546, "another Assyrian follows the Star of Bethlehem, from Euphrates and the Tigris". The word "Mesopotamia" comes from the translator, who reports Epiphanius and does not place it himself: lines 5631-5634, "know nothing very definite either as to the time or place of his birth. Epiphanius (Hær., xlvi.) declares that he was a native of Mesopotamia". So the sentence gives a later teller's claim to the editors, and the translator holds back. Minimal fix: "A later teller, Epiphanius, says he came from Mesopotamia. A later editor places him by the Euphrates and the Tigris."

3. NON-BLOCKING (could be stronger). syr.quote.the-wedding-feast-continues-for-but-seven-days, modern_lens_note. The fixer rightly removed "That is the vantage the whole surviving corpus was written from" (a universal) and "Most people in this world married" (no share is given). The record now has nothing to set Aphrahat's own view of marriage beside his put-down. Aphrahat does give that view: Parisot lines 47848-47851, Dem. XVIII.8, "Coniugium autem a Deo in mundo constitutum, absit nobis vitio quodam modo vertere ... Nihilominus alia inveniuntur aliis meliora" (marriage was set in the world by God, far be it from us to fault it, yet some things are better than others). syr.limit.marriage, also changed in this pass, now cites this passage. As it stands, a reader can take "the losing term in a comparison" for contempt. Minimal fix: add, "Aphrahat also wrote that God set marriage in the world and that he would not fault it, though he held the single life better." If you also want the scope point back, add this fair line from syr.limit.marriage's own reading: "Much of what this world kept was written from the side of the vow."

4. NON-BLOCKING (consistency). syr.quote.the-wedding-feast-continues-for-but-seven-days, use_note.not_for line 2. Words: "married people's own view of marriage, which we do not hold here". This is a limit on the whole world, which no search can easily test. In the same pass the fixer narrowed the same kind of line in syr.quote.aphrahat-one-innocent ("which we did not frame in those terms" became "which this passage does not make"). The new modern_lens_note line also points to other writings about married believers. Minimal fix: "married people's own view of marriage, which this passage does not give".

## Dates to restore

None. The diffs change no AD year or span. Each record keeps its `use_note.years`. The scribes record keeps "(201 CE)" in its locus and "three centuries later" in its spoken text. The wise-amongst-the-Jews record keeps "killed under a Persian king".

## Rulings on the fixers' unsettled items

- syr.quote.a-man-called-wise-amongst-the-jews. Dates (years 344; the Persian king clause). Dates rule: these stay as they are, for the project lead. The clause "your people are being killed under a Persian king" is supported, not just a date: npnf213 line 27991, "wherein many confess and are slain", and line 28561, "the thirty-fifth year of the Persian King".
- syr.quote.aphrahat-one-innocent. Dates (337). Dates rule, stays. The source is Hallock's note at line 37, "issued in 336-337 A.D."
- syr.quote.basil-credits-a-syrian. Dates (370-378). Dates rule, stays.
- syr.quote.death-knew-his-kingdom-was-to-be-made-void. Dates (344). Dates rule, stays.
- syr.quote.ephrem-keeper-of-strangers. Dates (372-373). Dates rule, stays.
- syr.quote.tatian-born-assyrian. Dates (160-180). Dates rule, stays.
- syr.quote.the-scribes-and-the-prefects-over-the-archives. "three centuries later", "(201 CE)" and years 201. Dates rule, stays. "three centuries later" is now voiced as the editors' judgment ("Later editors judge"), and that is fair to Cowper line 32.
- syr.quote.the-wedding-feast-continues-for-but-seven-days. Dates (337). Dates rule, stays. On the item about syr.limit.marriage: that record was changed in this pass. It now cites the Laws of Countries passage (anf08 lines 68966-68985) and Aphrahat XVIII.8, and it no longer says that the writings show marriage only from the vow's side. Its statement reads "the texts we kept praise the single life far more than they describe the married one." So nothing is left open there for this set.

Held claims, checked:
- a-man-called-wise. "a neighbor", "in a shared idiom" and "borrowed its ways of reading" were held rightly. I searched npnf213, Hallock, Mitchell's Ephrem and anf09 for "the Jews say", "as the Jews", "Jewish tradition", "tradition of the Jews", Targum, haggad and midrash. The only near hits are an NPNF editor's note on Ephrem citing the Targum of Onkelos (npnf213 line 13657) and Ephrem reporting what "the Jews say" about Elijah (Mitchell line 1569). Neither shows this world taking a Jewish reading.
- ephrem-keeper. The Greek term for the guest-house was held rightly. Clarke's Greek-based English (line 471) gives "hospitaller", not the Greek term.
- tatian. "the Aramaic-speaking East" was held rightly. No vendored line on Tatian names his homeland's language.
- scribes. "most of what this world knows about itself arrives without any of those links named" was held rightly. It is a claim about the whole corpus that no passage makes.
- wedding-feast. "Most people in this world married" and "Almost nothing survives in their own voice" were held rightly, as stated. See finding 3 for a supported line that could take their place.

## Second read of unchanged records

I read these three sentence by sentence: syr.quote.aphrahat-anti-jewish-frame (limits and counts), syr.quote.the-temple-of-the-church-of-the-christians (limits, date, "civic clerk" claim) and syr.quote.sozomen-melodies (a later teller's claim about practice).

- syr.quote.aphrahat-anti-jewish-frame. No faulty sentence. "at least nine of his Demonstrations (XI to XIII, XV to XIX and XXI, read in Parisot's Latin)" checks out against the Parisot headings: XI line 27896, XII 29850, XIII 31508, XV 42667, XVI 44150 ("De gentibus loco populi suffectis"; the fixer's notes left this one out), XVII 45397, XVIII 46968, XIX 48453 ("Adversus Iudaeos") and XXI 53461. Parisot's preface (lines 1284-1303) ties XI to XIII to the learned Jew. "and in Ephrem too" stands on Mitchell line 541, "as the Jews blaspheme against the New Testament". The two limits ("No Jewish reply from that time and place was kept"; "no Christian of this world is on record objecting") are negative claims. I found nothing against them in the files this world names. "in 344" falls under the dates rule.
- syr.quote.the-temple-of-the-church-of-the-christians. No faulty sentence. "listed among the flood's damage alongside the royal palace" stands on Cowper line 53, "overthrew the great and beautiful palace of our lord the king ... And they destroyed the temple of the church of the Christians". "a civic clerk's, not a believer's" is fair given line 59, where the city's scribes and archivists close the entry. "the entry names the building and not one thing that happened inside it" is true of line 53. The not_for limit "a death toll that any other teller backs" holds. The Chronicle's own later note on the floods (section 106) gives no toll. I searched anf08, Bar Hebraeus vol. 3, npnf201, npnf202, npnf203, the Synodicon and Addai for Daisan or Scirtus and found no other telling of this flood. "written down in 201" falls under the dates rule.
- syr.quote.sozomen-melodies. No faulty sentence. use_note.means ("Syrians still often sang Harmonius's melodies, though not his exact words") matches npnf202 lines 32088-32090, "even now the Syrians frequently sing, not the precise copies by Harmonius, but the same melodies". Line 32088 calls Harmonius "the first to subdue his native tongue to meters", which supports the not_for line "a claim that Ephrem invented Syriac hymnody". Lines 32094-32101 have Ephrem answering with poems in the same metres.

## For the project lead

- The dates question is still open for every record in this set, as the fixers listed it. Nothing was removed while it waits.
- Policy note. Quote records' `modern_lens_note` uses words like "survives", "record" and "modern" (for example the scribes record: "and his copy is what survives"). engine/m1/spoken_fields.py lists only `modern_rendering`, `text` and `speaker_or_author` as spoken for quotes. That is why I did not count these words as gate failures. But engine/m4/reading_context.py passes `modern_lens_note` to the voice as the "reads differently today" context. If those lines are to be voiced in the world's own voice, these words would need another look.

## For the build thread: same fault elsewhere

- None open. The wedding-feast fixer's flag on syr.limit.marriage is already handled in this pass (see Rulings). I searched records/syr for the other removed wordings ("address a deacon as God", "Aramaic-speaking East", "borrowed its ways of reading", "rarer than it sounds", "whole surviving corpus", the Greek guest-house term). No other record carries them.

## What was searched

- `git diff` base..HEAD for all eight changed records and all nine unchanged ones. The nine unchanged records show no diff.
- Every locus line range cited in the changed records and notes: npnf213 (Aphrahat XVII.1-3, XXI.1-2, XXI.23, XXII.4-5, XXII.25, VI.6), Hallock VII.1-8, npnf208 (Hexaemeron I, II, III; front matter for Athens), anf02 (Tatian chs. I, XXX, XXXV, XLII; editors' notes at 5545 and 5631-5635), anf08 (Laws of Countries 68960-68990), Cowper (lines 26-36, 42-59, 255-285, whole-file term search), Palladius Budge line 1293 and Clarke line 471, Parisot (preface 1284-1330; headings for XI to XXI; XVIII.8 at 47848-47858), npnf202 Sozomen III.16 (32070-32102).
- Term searches across the files this world's source records name: Jewish-reading terms (above), Daisan and Scirtus, "two thousand" in Cowper, and the removed wordings across records/syr.
- engine/m1/spoken_fields.py, engine/m2/builders.py and engine/m4/reading_context.py, to see how `modern_lens_note` is used.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
