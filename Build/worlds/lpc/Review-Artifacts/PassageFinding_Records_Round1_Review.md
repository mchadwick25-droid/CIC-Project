Simulated review — informational only, not an Article 31 substitute.

Reviewer model: Opus 5.5
Drafter model: Sonnet 5.5
Reviewer agent: passage-finding record reviewer, round 1
Drafter agent: passage-finding record drafters (four Sonnet agents)
Round: 1
Truncation check, method 1: Each of the 25 files was printed whole with an end marker appended after it. For every file the closing frontmatter `---` was followed by its one-line body: the quote records end on the sentence citing the NPNF file and line range (for example "...lines 6554-6565."), and the source records end on their one-sentence description (for example "...in the NPNF translation.").
Truncation check, method 2: Line counts from `wc -l`, matched against the printed output: quote records 47-56 lines each (a-pious-man 51, all-sins 50, as-the-eternal-life 48, but-since-no-one 52, cut-off-then 52, if-from-an-angel 52, if-the-souls 49, if-thou-hast-lent 52, in-the-beginning 47, it-is-true 55, it-was-not-i 51, one-principal-reason 54, origen 56, since-therefore 52, that-man 49, the-authority 55, the-father-is-god 51, what-you-call-sunday 52, who-should-despair 50); source records 27 lines each, except on-christian-doctrine at 33.


VERDICT: DOES NOT CLEAR

Nine substantial findings. Each `text` was checked against the cited lines of the vendored file and matches word for word. Speakers are right in every record. No record presents a view Augustine quotes from Faustus, Julian, Petilian or Origen as his own. The findings concern loci, years, and the meaning and guards of six records.

## Substantial findings

### 1. Reply to Faustus loci leave out the book, and each book restarts its section numbers

Contra Faustum numbers its sections again from 1 in each of its 33 books. "Section 21", "section 75" and "section 5" therefore do not name a place in the work. The file shows the book for each passage.

- **1a.** `records/lpc/quote/lpc.quote.it-is-true-that-christians-pay-religious-honor.md`, `sources[0].locus` and body. The passage is in Book XX: `<div3 type="Book" ... n="XX" ...>` at line 6983 of `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, with section 21 at line 7154.
  - locus → `"Reply to Faustus the Manichaean, Book XX, section 21; English at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 7154-7158"`
  - body → `Reply to Faustus the Manichaean, Book XX, section 21. English in the NPNF translation at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 7154-7158.`
- **1b.** `records/lpc/quote/lpc.quote.since-therefore-a-righteous-man-serving-it.md`, `sources[0].locus` and body. The passage is in Book XXII (`n="XXII"` at line 7391), with section 75 at line 8142.
  - locus → `"Reply to Faustus the Manichaean, Book XXII, section 75; English at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 8142-8147"`
  - body → `Reply to Faustus the Manichaean, Book XXII, section 75. English in the NPNF translation at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 8142-8147.`
- **1c.** `records/lpc/quote/lpc.quote.what-you-call-sunday-we-call-the-lords-day.md`, `sources[0].locus` and body. The passage is in Book XVIII (`n="XVIII"` at line 6515, "Book XVIII." at line 6518), with section 5 at line 6556.
  - locus → `"Reply to Faustus the Manichaean, Book XVIII, section 5; English at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 6554-6565"`
  - body → `Reply to Faustus the Manichaean, Book XVIII, section 5. English in the NPNF translation at cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 6554-6565.`

### 2. On Christian Doctrine canon list: the locus has no book, chapter or section, and the years run too late

File: `records/lpc/quote/lpc.quote.the-authority-of-the-old-testament.md`. Fields: `sources[0].locus`, `use_note.years`, body.

The passage sits in `Book II` (div2 at line 49796 of `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml`), `Chapter 8.—The Canonical Books.` (line 50126), section 13 (line 50159). The work's own introductory note says: "three books were written a.d. 397; the fourth was added 426" (lines 48168-48169). Book II was therefore written in 397. A range of 397-426 dates this list as possibly late, which the file contradicts.

- locus → `"On Christian Doctrine, Book II, chapter 8, 'The Canonical Books', section 13; English at cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 50171-50209"`
- years → `{from: 397, to: 397}`
- body → `On Christian Doctrine, Book II, chapter 8, "The Canonical Books", section 13. English in the NPNF translation at cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 50171-50209.`

### 3. On Marriage and Concupiscence: both loci leave out Book II, and one body note is false

Both passages are in Book II (`<div2 type="Book" n="II" ...>` at line 13147 of `cic/texts/npnf105_augustine-anti-pelagian-writings.xml`). Chapter numbers restart in each book, so "chapter 25" and "chapter 48" without a book are incomplete.

- **3a.** `records/lpc/quote/lpc.quote.it-was-not-i-who-devised-the-original-sin.md`, `sources[0].locus` and body.
  - locus → `"On Marriage and Concupiscence, Book II, chapter 25 [XII.], 'Augustin Not the Deviser of Original Sin'; English at cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13578-13583"`
  - body → `Augustine, On Marriage and Concupiscence, Book II, chapter 25. English in the NPNF translation at cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13578-13583. The passage closes the chapter, which answers an opponent's claim that original sin was Augustine's own invention.`
- **3b.** `records/lpc/quote/lpc.quote.if-from-an-angel-what-was-the-angel.md`, `sources[0].locus` and body.
  - The body says the passage "is the last part of the chapter's answer". It is not. Chapter 48 runs on after the quote, from line 13933 to line 13939: "I call that will bad which no evil has preceded ... because it was created out of nothing—not out of God. What, therefore, becomes of his argument ..." Chapter 49 starts at line 13941.
  - locus → `"On Marriage and Concupiscence, Book II, chapter 48, 'Original Sin Arose from Adam's Depraved Will. Whence the Corrupt Will Sprang'; English at cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13929-13933"`
  - body → `Augustine, On Marriage and Concupiscence, Book II, chapter 48. English in the NPNF translation at cic/texts/npnf105_augustine-anti-pelagian-writings.xml, lines 13929-13933. The passage answers an opponent who argued that if sin comes from nature, then nature is evil.`

### 4. Letter CIV years: the file dates the letter, and the record gives the range of the whole correspondence

File: `records/lpc/quote/lpc.quote.that-man-therefore-obtains-heaven.md`. Field: `use_note.years`.

The record has `{from: 386, to: 429}`, the corpus-map range for all 138 letters. The letter's own heading reads `(a.d. 409.)` at line 41849 of `cic/texts/npnf101_augustine-confessions-letters.xml`. The years are wrong for this passage.

- years → `{from: 409, to: 409}`

### 5. Sermon XXI on the unforgivable sin: the record hides what the sin is, and a frightened participant could be misled

File: `records/lpc/quote/lpc.quote.all-sins-then-are-forgiven-to-them.md`. Fields: `use_note.means`, `use_note.not_for[1]`, `claim_guards`.

In the same section Augustine names the sin as "this sin of an impenitent heart against the Holy Ghost" (line 12755 of `cic/texts/npnf106_augustine-sermon-mount-harmony-gospels-homilies.xml`). In section 21 he calls it "the persevering hardness of an impenitent heart", which "cannot be taken hold of in any one ... as long as he is still in this life" (line 12742). The gate's accepted claim names it too. The record says only "one sin", and `not_for[1]` refers to "this one" without ever saying what it is. One of the record's `retrieve_when` lines is "what your people meant by the sin against the Holy Spirit". A voice drawing on this record cannot answer that truthfully. It could also leave a participant afraid they have already committed an unforgivable act. That reverses the sermon's point.

- means → `"Augustine tells his congregation that one sin is never forgiven, the lasting hardness of a heart that will not repent, and that it blocks the forgiveness of every other sin."`
- not_for[1] → `"a claim that any single act or word, rather than refusing to repent until death, is the sin that is never forgiven"`
- claim_guards → replace with two entries:
  - `"The passage does not say who commits this sin; the speaker must not name a person or a group as guilty of it."`
  - `"The speaker must not tell a participant that they may have committed this sin. In the same sermon Augustine says it is impenitence held to the end of life, and cannot be found in anyone while he still lives."`

### 6. Sermon XXVII on the forgiven crime of killing Christ: no guard against reading it as guilt of the Jews as a people

File: `records/lpc/quote/lpc.quote.who-should-despair-of-the-forgiveness-of-his-sins.md`. Fields: `use_note.means`, `claim_guards`.

The record is retrieved for "whether your people blamed the Jews for Jesus's death". Its only guard is about harm done in daily life. In its setting the sentence refers to particular people: the hearers of Peter's Pentecost sermon in Acts 2, "who ... understanding as they did that they were guilty of the Blood of Christ ... received for answer; 'Repent, and be baptized'" (lines 13577-13578). The record's `means` says "those who were guilty of it" without saying who they were. Nothing stops a voice from saying that the Jews, as a people or in Augustine's own day, bore the guilt of Christ's death. That is the anti-Jewish reading CLAUDE.md requires guards against.

- means → `"Augustine tells his congregation that the crime of killing Christ was forgiven to the people of Jerusalem who heard Peter preach, repented and were baptized."`
- claim_guards → replace with two entries:
  - `"The passage speaks only of those in Jerusalem who heard Peter at Pentecost. The speaker must not say from it that the Jews as a people, or the Jews of any later time, bore guilt for Christ's death."`
  - `"The passage does not say what Augustine's people did to Jews in daily life; the speaker must not speak of harm done, or of any teaching that stirred it up, from this passage."`

### 7. On the Gift of Perseverance: the record can be heard as "salvation, once given, cannot be lost"

File: `records/lpc/quote/lpc.quote.but-since-no-one-has-perseverance-to-the-end.md`. Fields: `use_note.means`, `claim_guards`.

The record is retrieved for "whether a person could lose their salvation". In the setting, Augustine's claim is close to true by definition. Perseverance "is given" only "when the end itself has come, and he to whom it has been given has been found to have persevered unto the end". Other gifts "may be kept and lost" before the end (lines 21811-21812, and line 21813 right after the quote: "nor others which he could lose before the end"). The current `means` ("once given it cannot be lost") and the single guard do not stop a voice from telling a participant that a believer cannot fall away. The passage says the opposite about gifts held before the end.

- means → `"Augustine writes that perseverance to the end can be won by prayer, and that it cannot be lost, since a person has it only when he has in fact persevered to the end."`
- claim_guards → replace with two entries:
  - `"The speaker must not say from this passage that a believer cannot fall away. Augustine says in the same chapter that other gifts can be lost before the end, and that perseverance is only said to be given once the end has come."`
  - `"The speaker must not say that anyone can know in life that he holds this gift."`

### 8. Reply to Faustus XXII.75 on soldiers: the `means` gives the premise as the claim and leaves the war-by-God's-authority conclusion unguarded

File: `records/lpc/quote/lpc.quote.since-therefore-a-righteous-man-serving-it.md`. Fields: `use_note.means`, `claim_guards`.

The sentence argues from the lesser case to the greater. A soldier who obeys even an unrighteous king's command is innocent. So "how much more must the man be blameless who carries on war on the authority of God". In context this means the wars of Moses that Faustus attacked (section 74, line 8128: "the account of the wars of Moses will not excite surprise or abhorrence"). The record's `means` states only the premise. Neither `not_for` nor the guards touch the conclusion, which is the sentence's main clause. A voice could then call a war blameless because it was waged in God's name. War needs especially careful guards.

- means → `"Augustine argues that a righteous man who fights at his king's order may be innocent even if the command is unjust, and that much more is a man blameless who wars on God's own authority, as he says Moses did."`
- claim_guards → replace with two entries:
  - `"The speaker must not say from this passage that all Christians served in the army, or that any order of a ruler excuses a soldier."`
  - `"The speaker must not say that a war is blameless because people claim to wage it in God's name. Augustine argues here about the wars of Moses in Scripture, which he holds God commanded."`

### 9. City of God I.9: one `retrieve_when` line asks for the very use the record forbids

File: `records/lpc/quote/lpc.quote.one-principal-reason-why-the-good-are-chastised.md`. Field: `retrieval.retrieve_when[2]`.

The passage concerns temporal punishments God sends on "the profligate manners of a community" (lines 1900-1903 of `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml`). The record's own `not_for` excludes "a claim about why a child falls sick or why a prayer for healing goes unanswered", and its guard says the same. Even so, `retrieve_when[2]` is "What did you say to someone whose prayer wasn't answered?" That would bring a passage saying the good are punished because they love this present life to a participant grieving an unanswered prayer. The record contradicts itself, and the trigger points the passage at the most vulnerable case.

- retrieve_when[2] → `"Why did good people suffer along with the wicked when disaster struck your city?"`

## Non-blocking notes

1. `lpc.quote.a-pious-man-should-eject-an-impious-man`: the guard says "seats of authority". In the passage the seats are the places "unlawfully usurped" (the Donatists' churches, called "your places" just above), and the authority is what the pious man uses to remove them. Suggested guard: "The speaker must not say this passage covers any use of force beyond removing men, by lawful authority, from church places they hold unlawfully. It answers one charge from Petilian the Donatist." The rendering's "seats" is defensible but could be read as political seats. Years `{400, 401}` could be narrowed to 401, since the map dates Book II "c. 401".
2. `lpc.quote.the-authority-of-the-old-testament`: "these forty-four books" refers back to a list the quote leaves out (lines 50159-50199), and that list includes Tobit, Judith, two books of Maccabees, Wisdom and Ecclesiasticus. One retrieve_when line is "whether the Bible was the same as ours". A guard is worth adding: "The speaker must not name the forty-four books from this passage alone, or say they match a modern Protestant Old Testament." The rendering's 45-word Paul sentence is a list; it could be broken after "Paul".
3. `lpc.quote.that-man-therefore-obtains-heaven`: the guard begins "The passage does not say whether anyone outside the way is lost". The passage does say the other ways do not "finally reach heaven". The guard's instruction (do not judge a person of another religion) is right, but its premise should read: "The passage speaks of ways, not of any person; the speaker must not judge a person of another religion from it."
4. `lpc.quote.if-thou-hast-lent-thy-money-on-usury-to-man`: the locus could add "section 5" (line 5097 shows "5."), as the file shows it.
5. `lpc.quote.but-since-no-one-has-perseverance-to-the-end`: one rendering sentence runs to 29 words ("For once a man has persevered to the end, we need not fear ..."). It could split after "to the end".
6. `lpc.quote.it-was-not-i-who-devised-the-original-sin`: the rendering's "and so you are ... a heretic" adds a causal link that "you, who deny it, are" only implies. "But you, who deny it, are beyond doubt a heretic who brings in something new" keeps the original's shape.
7. `lpc.source.augustine-on-marriage-and-concupiscence`: `formation_confidence: Dominant Modern Reconstruction` looks carried over from the map's rating of the date. The record states no date, and the authorship is not in doubt. `Documented`, as on its sibling source records, would fit. This does not overstate confidence, so it is not blocking.
8. `lpc.quote.as-the-eternal-life-of-the-saints-shall-be-endless`: the retrieve_when "Isn't eternal punishment for a short life just unjust?" goes beyond the passage, which argues from the parallel wording of Matthew 25:46, not from justice. A not_for line ("a claim that this passage answers whether endless punishment is just") would cover it.
9. Source records: all six `shelf_row` values match corpus-map row ids exactly. Edition volumes (NPNF I vols. II, III, IV, V, V, VII) and file names match the rows' `source_file`. The commentary check (`tools/check_live_commentary.py --surface records`) flags none of the 25 files.
