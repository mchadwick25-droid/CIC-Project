# Witt full-read fix pass: independent review, round 1, part 14

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE (2 blocking, 5 non-blocking; 1 date to restore, in three places)

## Records reviewed

The set has six changed records and no unchanged records.

| Record | Sentences changed | Result |
|---|---|---|
| witt.story.augsburg-before-cajetan | 7 change items (text, telling, absent_detail, modern_contrast, not_for[3], unvoiced fields) | Non-blocking findings 3 and 4; one date to restore |
| witt.story.brussels-martyrs | 4 change items (text x2, modern_contrast, means) | Blocking finding 1 |
| witt.story.composing-the-magnificat | 6 change items (text x2, tellable_as, absent_detail, modern_contrast, not_for[3]) | Blocking finding 2; non-blocking finding 5 |
| witt.story.diet-of-augsburg-1530 | 5 change items (text x2, telling, absent_detail, modern_contrast, not_for[1]) | Non-blocking finding 7 |
| witt.story.first-german-mass-sung | 8 change items (text x2, telling, absent_detail, modern_contrast, not_for x2, prefer_instead, tier note) | Clean |
| witt.story.household-and-kate-on-prayer | 9 change items (text x3, telling, tellable_as, means, absent_detail, modern_contrast, claim_guards) | Non-blocking finding 6 |

Front matter, all six: no confidence mark raised (the diff touches only `divergence_note` wording). `use_note.status` is `provisional` in all six. The body after the front matter is empty in all six. `use_note.means` is one sentence in all six. `not_for` has 3 or 4 lines in each. None of the six has `telling_short` or `telling_medium`, so the 103 and 184 word ceilings do not apply. I found no "survives", "evidence", "attested", "documented", "preserved", "reach us", "record(s)" or "source(s)" in `tellable_as`, `text`, `telling`, `absent_detail` or `modern_contrast` of any of the six. The build-thread edit to the claim guard of witt.story.household-and-kate-on-prayer ("it must not be filled out into a fuller portrait") changes no meaning; it restates the guard the fixer wrote.

## Findings

### 1. BLOCKING. witt.story.brussels-martyrs, `modern_contrast`: a false limit

Words: "What we have from Luther's hand is a song and a letter, written by a man who was not there."

Passage: Luther's own The Burning of Friar Henry in Dithmarschen, cic/texts/luther_works-v4-selected_various1931.txt, lines 8733-8739: "Of these your Henry Zutphen doth verily outshine all ... Howbeit John and Henry of Brussels, the first martyrs of all, became likewise two bright and shining lights through their good death, being offered as a sacrifice to God for a sweet smelling savor."

Why: a third writing of Luther's own names the two Brussels men, in a volume this world's source records name (the v4 volume is vendored and named by witt.source.luther-admonition-to-peace and others). The fixer's notes say they searched for "Brussels" and list v4 lines 4877 and 8544, both editors' notes; they missed line 8736, which is Luther's text. The new sentence says there are only two. The world's own martyr accounts also name Henry von Zutphen (witt.term.martyr, witt.figure.brussels-martyrs-john-and-henry), so this limit also sits badly with the world's count of martyr accounts.

Fix: "What we have from Luther's hand is a song, a letter, and a few words in a later writing, all by a man who was not there."

### 2. BLOCKING. witt.story.composing-the-magnificat, `modern_contrast`: an added link the passage cuts against

Words: "He kept at it while he did not know if he would come home safe from the Diet."

Passage: Luther's Easter letter as quoted in the editor's introduction, cic/texts/luther_works-v3-selected_various1930.txt, lines 6357-6362: "The fourth quire is still in press and I must defer it until my return. Your Grace will understand that, being summoned to the Diet, I must let everything lie. If God grant me a safe home-coming, your Grace shall have it without delay."

Why: the only passage that shows him unsure of a safe return is the same passage in which he says he is laying the work down. No vendored text shows him working on it while unsure of coming home from the Diet. The sentence turns his stopping into his keeping on. The record's own `text` says the opposite: "he must let everything lie until he came home."

Fix: "When he was summoned to the Diet, he had to lay it down. He promised the prince the rest if God granted him a safe homecoming."

### 3. NON-BLOCKING. witt.story.augsburg-before-cajetan, `use_note.not_for[3]`: an editor's date line given as the letters' own

Words: "since the story says 'the 9th of July' but his letters from Augsburg date from October"

Passage: cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 4236-4242 and 4316-4322. In both letters the date ("October 14, 1518." and "October 17, 15 18.") stands between the editor's italic note and the salutation. The letters close "Martin Luther, Augustinian." with no date of their own (letter XXVIII, lines 4312-4313). Nothing in the vendored file shows the date line as Luther's.

Why: the guard sets Luther's own words ("the 9th of July", Table Talk line 3438) against what is, in this file, the editor's dating. See also "Dates to restore".

Fix: "a precise date for the meeting, since the story gives 'the 9th of July' and the editor dates his letters from Augsburg to October"

### 4. NON-BLOCKING. witt.story.augsburg-before-cajetan, `retrieval.retrieve_when[1]`: the removed ranking stays in a guard

Words: "a participant asks what happened when Rome first tried to make Luther recant in person"

Why: the fixer removed "the first time Rome tried, in person" from `text` as an unsupported ranking (notes, change 1). The same ranking stays here. It is not a spoken field, but it steers retrieval toward a claim the record no longer makes.

Fix: "a participant asks what happened when the Pope's legate tried to make Luther recant in person"

### 5. NON-BLOCKING. witt.story.composing-the-magnificat, `text`: the Easter letter is told before it is sent

Words: "Then he was summoned to the Diet at Worms. He wrote to the prince that, being summoned, he must let everything lie until he came home. Before he left, he sent on what he had. On Easter Sunday ... Luther sent his young prince three quires of the exposition."

Passage: v3 lines 6334-6362. The words "being summoned to the Diet, I must let everything lie" are from the letter that went with the three quires on Easter Sunday.

Why: as written, a listener hears two letters, one saying he must stop and a later one sending the quires. Nothing is false, but the order misleads a little.

Fix: "Then he was summoned to the Diet at Worms. On Easter Sunday, three days before he left Wittenberg, he sent his young prince three quires of the exposition. A quire is a gathering of printed pages. The letter of dedication went with them. Being summoned, he wrote, he must let everything lie until he came home."

### 6. NON-BLOCKING. witt.story.household-and-kate-on-prayer, `text`, `absent_detail`, `modern_contrast`: who heard what

Words: "Here is one question, written down by one who heard it" (`text`); "first the notes of one who heard it" (`absent_detail`); "written down by someone who heard it" (`modern_contrast`).

Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3143-3149: "When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it ..." The question is Luther's report of what she said. Aurifaber's testimony (lines 132-145) says Lauterbach "wrote out of the holy mouth of Luther".

Why: "it" can be heard as her question. What the note-taker heard was Luther telling it. The record's own `text` frames it rightly elsewhere ("Luther told how his wife had been sick").

Fix (`text`): "Here is one question. Luther told it at his table, and one who heard him wrote it down. It passed through later hands." Same change in the other two fields: "one who heard Luther tell it".

### 7. NON-BLOCKING. witt.story.diet-of-augsburg-1530, `absent_detail`: could be stronger

Words: the new `absent_detail` names Jonas's report and the Confutation's prologue, but gives nothing of how the Emperor took the Confession.

Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3648-3654: "The Emperor, said Luther, censured understandingly and discreetly ... he found our Confession to be far otherwise than the Papists had informed him ... For this cause, the Emperor sent our Confession and Apology to all the universities". Also Currie lines 14486-14487: "we hear that no one at the Diet was kinder and more moderate than the Emperor".

Why: the old text said the Emperor's reaction was not held, which was false. The fix dropped the false limit, which is right, but it did not say what is held. Nothing written is wrong.

Fix (add): "At his table Luther later said the Emperor judged the Confession with care and found it far from what he had been told."

## Dates to restore

1. witt.story.augsburg-before-cajetan. `text`, old words: "how it had gone at Augsburg, in the summer of 1518"; `telling`, old words: "In the summer of 1518 Luther was summoned to Augsburg"; `confidence.divergence_note` (unvoiced), old words: "in Augsburg in July 1518". The fixer removed "summer" and "July" because Currie's date lines put Luther's Augsburg letters in October (notes, changes 1, 3, 7). In the vendored file those date lines are the editor's (see finding 3). Luther's own Table Talk words give "In the year 1518, the 9th of July, when I ... was cited and summoned, I came and appeared" (line 3438). Under the dates rule these stay as they were until the project lead rules. Note for the lead: the standard chronology puts the meeting in October, so restoring "summer" voices a season that the standard dating contradicts; the Table Talk's "9th of July" may be the date of the summons, not the meeting.

No other year or span was removed or changed in this set. I checked every "1518", "1520", "1521", "1523", "1526", "1530", "seventeen-year-old", "nine years before", "some forty years" and "within months" in the six diffs.

## Rulings on the fixers' unsettled items

- witt.story.augsburg-before-cajetan, dates: "1518" is supported by Luther's own Table Talk words (line 3438). Whether "summer" or "October" may be voiced is a policy question; see "Dates to restore" and "For the project lead".
- witt.story.augsburg-before-cajetan, "students": the old word is unsupported in the early texts. Aurifaber's testimony names Lauterbach and himself as note-takers (Table Talk lines 132-145); Bell's title says the talks were "held with divers learned men and pious divines" (lines 177-181); only Morley's modern introduction calls Aurifaber "a disciple" (line 96). The new wording, "those who sat with him", is fair. Whether the world may keep "students" elsewhere is for the project lead.
- witt.story.brussels-martyrs, dates: "the first of July, 1523" rests on Bacon's bracket (hymn heading, line 1745) and the hymn's own heading says "MDXXII" (line 1744). "Within months" and "within the year" rest on the same dating. Policy question; left for the project lead.
- witt.story.composing-the-magnificat, dates and ages: "seventeen-year-old", "30 October 1520", "the last day of December", "late February", "Easter Sunday", "10 March 1521" and "10 June" rest on the editor's introduction (v3 lines 6300-6335) and Currie's date lines. Policy question; left for the project lead.
- witt.story.composing-the-magnificat, "When the papal bull Exsurge Domine appeared against Luther": rests on the editor's introduction only (v3 line 6302). It is a time frame, not an AD year. Fair as a frame if the lead allows editors' dating; otherwise reword to "Late in 1520, a seventeen-year-old prince named John Frederick wrote to him."
- witt.story.diet-of-augsburg-1530, "In 1530" and "nine years before": Luther's letters of 1521 and 1530 and the Confession's title support them. Policy question for the AD years; the span is fair.
- witt.story.diet-of-augsburg-1530, `retrieval.prefer_instead[1]` "no such account survives": unvoiced. A true limit about a village congregation's experience; nothing in the vendored files gives one. Fair. The word "survives" is record-talk but the field is not spoken.
- witt.story.first-german-mass-sung, `use_note.years` 1526: rests on the v6 title and the standard chronology. Policy question.
- witt.story.first-german-mass-sung, `divergence_note` "in his old age": Bacon's words (line 740) in an unvoiced field. Fair there.
- witt.story.household-and-kate-on-prayer, `use_note.years` 1531 to 1546: rests on the standard chronology. Policy question.
- witt.story.household-and-kate-on-prayer, `divergence_note` "the only household scene in this library with a named, speaking participant on the household's own side": unvoiced. The letters report her words only in passing (Currie lines 10701-10703, 13877, 20549, 21928); none is a scene. Fair as it stands.

## Second read of unchanged records

The set has no unchanged records, so there was none to read.

## For the project lead

- Dates rule and "summer of 1518": see "Dates to restore". Restoring follows the rule, but it voices a season the standard dating contradicts.
- "Students" for the Table Talk hearers: the fixers in this set replaced it everywhere in their records. It stays in other witt records (see below).
- `modern_contrast` opens with "A modern reader" in all six records. The brief calls "modern" a gate failure in emic spoken fields. If `modern_contrast` is a spoken field, every record in the world fails the same way; if it is not, nothing here fails. The fixer of witt.story.brussels-martyrs changed one later "modern reader" to "a reader today" but kept the opening. A ruling on the field is needed, not a fix per record.

## For the build thread: same fault elsewhere

- witt.story.worms-1521, `text` (line 75): "Luther told his students". Same unsupported specific as the "students" fixed in witt.story.augsburg-before-cajetan and witt.story.household-and-kate-on-prayer.
- witt.story.prayer-for-rain-1532, line 76 ("not his students") and `retrieval.retrieve_when` line 31: the same "students" framing; check whether the source supports it there.
- witt.figure.luther, `sources` locus (line 30): "collected by students" (not spoken).

## Consistency

- Marburg, the visitation and "a father is a priest in his own house" do not come up in this set.
- Martyr accounts: witt.story.brussels-martyrs now says Luther wrote "a song and a letter" about the Brussels two. witt.term.martyr and witt.figure.brussels-martyrs-john-and-henry also name Henry von Zutphen through Currie's letter to Brismann. Luther's Burning of Friar Henry (v4) is not named by any record I found, though it names both the Brussels two and Henry von Zutphen. See finding 1.
- Women's words: witt.story.household-and-kate-on-prayer now holds Katharina's one question, the letter line "This book tells all about me", and her words reported in passing. witt.story.composing-the-magnificat's `retrieval.prefer_instead` still says "this library holds no text written by a woman". These agree: the letter line is Luther's report, not her writing.
- The Confutation: witt.story.diet-of-augsburg-1530 now holds the Confutation's Latin prologue from corpus-reformatorum vol. 27. Luther's table remark that "the Papists' confutations are kept in darkness" (Table Talk lines 3686-3687) is about his own day and does not clash.
- Within each record after the changes, I found no sentence that contradicts another, except finding 2 and the guard in finding 4.

## What was searched

- The six diffs between the base and HEAD, the six records whole, and the six notes files.
- The vendored files named by records/witt/source/*.md: corpus-reformatorum_v27, kidd_documents-illustrative-of-the-continental-reformation, luther_bondage-of-the-will_cole1823, luther_hymns_bacon-allen, luther_large-catechism_bente-dau1921, luther_letters-of-martin-luther_currie1908, luther_small-catechism_smith1994, luther_table-talk_bell1886, luther_werke-kritische-gesamtausgabe-bd-30-abt-3, luther_works-v1, v2, v3, v4 and v6, melanchthon_apology-augsburg-confession_bente-dau1921, melanchthon_augsburg-confession_anon-pg275.
- Searches across all of those: "Brussel" (found v4 line 8736, finding 1); "nephew" (only the v3 footnote, line 6527, and unrelated hits); "Wartburg" in Currie and the Table Talk (only Currie's headings, index and introduction); "Beyer", "Brück", "Pontanus" (no second account of the 1530 reading); Kate, Kathie, Katharine, "my wife" with speech words in Currie; "October" in Currie lines 3900-4800 (all date lines or editor's notes).
- Passages read: Table Talk lines 90-182, 3005-3018, 3138-3153, 3430-3465, 3634-3720; Currie lines 4196-4330, 5870-5952, 6060-6095, 6495-6520, 8130-8160, 8285-8335, 10698-10704, 13270-13300, 13874-13879, 14440-14540, 26695-26720; v2 lines 11410-11440; v3 lines 6296-6385, 6495-6530; v4 lines 4840-4882, 8725-8745; v6 lines 8555-8580, 14020-14045; Bacon lines 735-790, 870-884, 1738-1850; Augsburg Confession lines 44-84, 1545-1568; Confutation lines 3650-3730.
- I could not check whether Currie's date lines copy dates from the letters' originals. The vendored file does not show it.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
