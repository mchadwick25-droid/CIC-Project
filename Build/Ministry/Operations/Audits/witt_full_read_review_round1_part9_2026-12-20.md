# Witt full-read fix pass: independent review, round 1, part 9 (terms: sacrament of the altar to the devil)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Read-only; this file is the only write.

VERDICT: REVISE (4 blocking, 4 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed (per diff) | Result |
|---|---|---|
| witt.term.sacrament-of-the-altar | 2 (not_for line, prefer_instead line) | Changes sound. Gate word left in evidential (finding 4). |
| witt.term.satisfaction | 1 (personal) | Change sound. Gate word left in evidential (finding 4). |
| witt.term.sects-and-new-spirits | 4 (informational, personal, translational, not_for) + locus | Changes sound. Same false limit left in prefer_instead (finding 2). Gate word (finding 4). |
| witt.term.sin | 8 (plain_meaning, world_word, informational, evidential, personal, translational, quick_meaning, means, not_for) + Apology source | Changes sound. Unvoiced note now contradicts the record (finding 7). |
| witt.term.spiritual-and-temporal-estate | 6 (plain_meaning, informational, personal, translational, quick_meaning, means) + loci | Changes sound. One reworded sentence still reads two ways (finding 5). Build talk in evidential (finding 4). |
| witt.term.spiritual-geysterey | 5 (plain_meaning, informational, personal, quick_meaning, means) + locus | "Equally holy" fix sound. Changed personal and means keep an unsupported "in scare-quotes" (finding 3). Evidential (finding 4). |
| witt.term.temptation | 3 (plain_meaning, personal, evidential) + locus | Changes sound. "Attested" kept (finding 4). |
| witt.term.the-ban | 3 (plain_meaning, personal, translational) + loci | Changes sound. Table vs fellowship now told two ways (finding 6). Gate word (finding 4). |
| witt.term.the-cross | 1 (informational) + span fix + Apology source | Changes sound. Gate word (finding 4). |
| witt.term.the-devil | 5 (plain_meaning, false_friend, personal, translational, not_for) + sources | Changes sound. Unvoiced note now contradicted (finding 8). Gate word (finding 4). |

Front matter on all ten: no confidence mark changed; `use_note.status` is `provisional`; body is empty; `use_note.means` is one sentence; `not_for` has at most four lines. No quote records in the set.

## Findings

### 1. BLOCKING. witt.term.saints (unchanged record): "never invoked" is a false limit our founder's own Magnificat contradicts
- Fields and words: plain_meaning "We do not pray to them for help."; world_word "remembered and imitated, never invoked"; quick_meaning "Remembered and imitated, never prayed to."; use_note.means "those remembered and imitated but never invoked"; personal "without asking anything of them"; `years: {from: 1517, to: 1546}`.
- Source: `cic/texts/luther_works-v3-selected_various1930.txt`, lines 8629-8633 (The Magnificat, 1520-21): "We ought to call upon her, that for her sake God may grant and do what we request. Thus also all other saints are to be invoked, so that the work may be every way God's alone." This work has a source record in this world: `records/witt/source/witt.source.luther-magnificat-translated-and-explained.md` (author Luther, vendored in that file).
- Why: the record voices a timeless "we" across 1517-1546 that never invoked or asked of the saints. Our founder in 1521 taught calling on Mary and the saints. The refusal is the confession's (1530): `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt`, lines 622-624, "the Scripture teaches not the invocation of saints or to ask help of saints". The fixer's notes say all vendored files were searched for invoking saints and "No passage of ours teaches invoking them"; this passage was missed.
- Minimal fix: plain_meaning "We remember the saints and try to follow their example. Our confession teaches no calling on them for help. Christ alone is our mediator." world_word "saints -- remembered and imitated; our confession refuses their invocation". quick_meaning "Remembered and imitated. Our confession refuses prayer to them. Christ alone is our mediator." means "Saints meant those remembered and imitated, whose invocation our confession refuses, Christ alone being the Mediator." personal "We remember and imitate the saints. Our confession asks nothing of them and puts the one Mediator in the place of the 'helper in need.'" Optionally add to informational: "Early on our founder still said Mary and the saints may be called on, so that the work is God's alone."

### 2. BLOCKING. witt.term.sects-and-new-spirits: the same false limit left in retrieval
- Field and words: retrieval.prefer_instead[0] "the participant wants the radicals' own account of themselves -- our library does not carry it" (record line 45).
- Source: the fixer's own note, change 1, on the same claim. Kidd, `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt`, line 24433 "Grebelius. Spiritum Dei tempori mihi alligare videntur qui ..."; line 25212 "No. 210. The opinions of Grebel and Hübmaier."; line 25214 "(i) From a letter of Grebel to Münzer, 5 Sept. 1524." Kidd is vendored for this world: its path is named in `witt.source.leo-bull-exsurge-domine` and `witt.source.peace-of-augsburg-1555`.
- Why: the fixer removed this exact limit from personal, translational and not_for as false, and fixed the same kind of line in witt.term.sacrament-of-the-altar's prefer_instead, but left it here. The record now contradicts itself.
- Minimal fix: "the participant wants the radicals' own account of themselves -- this entry gives only our charge".

### 3. BLOCKING. witt.term.spiritual-geysterey: changed sentences keep "in scare-quotes", which rests on a translator's printing
- Fields and words: senses.personal (changed) "We mock this claimed status openly, in scare-quotes, and hold that every calling can please God."; use_note.means (changed) "mocked in scare-quotes". Same words unchanged in world_word "mocked in our own scare-quotes", false_friend "a claimed status we mock", translational "mocked by us in scare-quotes", divergence_note.
- Source: the only text is the 1930 English, `cic/texts/luther_works-v3-selected_various1930.txt`, lines 20993-20995: "few people will become monks and “‘spiritual,’’ because the Gospel is beginning to shine, and it reveals that “spirituality”!", footnote at line 21027 "1Geysterey." No vendored German text of To the Knights of the Teutonic Order was found (fixer's notes agree). The quotation marks are the translator's typesetting.
- Why: the record voices a modern translator's punctuation as our own act of mockery. The mocking itself is supported ("the Gospel ... reveals that 'spirituality'"); the quotation marks are not.
- Minimal fix: personal "We mock this claimed status openly, and hold that every calling can please God." means "... a status claimed by monks and clergy and mocked by us, since every calling can please God." world_word "'spiritual' -- Geysterey, a claimed status we mock". translational "... we mean a claimed status over other Christians, which we mock."

### 4. BLOCKING (gate). Record-talk and build talk in `senses.evidential`, a spoken field in term records
Each line: record, exact words, minimal fix.
- sacrament-of-the-altar: "Attested at both catechisms, the confession, and the founder's own sacramental treatises, entire in the Large Catechism." Fix: "Both catechisms, our confession and our founder's own treatises on the sacrament teach it. The Large Catechism gives it a whole part."
- satisfaction: "Both senses attested in the confession itself, side by side". Fix: "Our confession uses the word both ways, side by side. It refuses one claim and rests on the other."
- sects-and-new-spirits: "Attested at the founder's own generic polemics and the confession's specific, named condemnation." Fix: "Our founder names them in general. Our confession names them and condemns them."
- spiritual-and-temporal-estate: "Luther-only, cross-register, for this exact pairing" (build talk). Fix: "Our founder makes this pairing. Our confession speaks instead of 'states' and 'estates of life.'"
- spiritual-geysterey: "Attested at the founder's own text, whose translator supplies the German lemma directly from what the text itself carries." (record-talk, and a modern translator voiced in an emic field; the fixer removed "our own translator" from informational for the same reason). Fix: "Our founder mocks the claim in his own letter, and our confession names it."
- temptation: "Attested at both catechisms, the founder's own original-language gloss for this word, and the Apology." Fix: "Both catechisms teach it. Our founder gives the old Saxon word, and the Apology speaks of it too."
- the-ban: "Attested at the founder's own treatise and the confession's condemnation of its abuse." Fix: "Our founder wrote a treatise on it, and our confession condemns its abuse."
- the-cross: "Attested from the founding Theses through both confessional documents." Fix: "We speak of it from the Ninety-Five Theses through both our confessions."
- the-devil: "Attested at every register we speak in -- sermon, catechism, hymn, table and confession -- with no register missing." Fix: "We name him in sermon, catechism, hymn, table talk and confession." Also translational "named in every register we speak" to "named in every way we speak".
- Unchanged records, same fault: saints "Attested at the household catechism's own catalog ..." (fix: "Our catechism lists the old way, our confession refuses it, and the Apology tells how the decline came."); scripture-against-tradition "The sharp form is the founder's own, single-register; the confession attests a milder, additive form separately." (fix: "Our founder says it sharply. Our confession says it more gently, in its own words.").

### 5. NON-BLOCKING. witt.term.spiritual-and-temporal-estate, senses.informational, last sentence still reads two ways
- Words: "The Apology mocks the claim that vows make ''holier and higher states than the rest,'' such as marriage and rulership."
- Source: `cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 9764-9767: "more perfect ... than do other kinds of life [that they are states of perfection, i.e., holier and higher states than the rest, such as marriage, rulership]."
- Why: the fixer rewrote this because the old cut made marriage and rulership sound like the "states of perfection". The new sentence, read fast, can still hang "such as marriage and rulership" on the holier states. Nothing is false.
- Fix: "The Apology mocks the claim that vows make 'holier and higher states than the rest.' The rest are lives such as marriage and rulership."

### 6. NON-BLOCKING. witt.term.the-ban: "table" and "visible fellowship" now told two ways
- Changed personal and translational say "the visible fellowship"; unchanged plain_meaning says "excludes someone from our table" and quick_meaning "Exclusion from the table".
- Source: `cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt`, lines 1150-1152 (chief function "to deprive guilty Christians of the holy sacrament") and lines 1189-1191 (the greater ban "forbids even burial, selling, trading, all association"). Both readings stand, but the record is uneven.
- Fix: quick_meaning "Exclusion from the table and the visible fellowship, for correction, by the Word alone, never by force."

### 7. NON-BLOCKING. witt.term.sin: unvoiced divergence_note now contradicts the record
- Words: divergence_note "the Apology's own Article II (150-541) remains unread by this build".
- The record now cites Apology Art. II four times in `sources` and says in evidential "The Apology defends it at length." Fix: "Documented at the Augsburg Confession's definition (AC II) and the Apology's defense of it (Art. II)."

### 8. NON-BLOCKING. witt.term.the-devil: unvoiced divergence_note contradicted by the texts and by the record's own translational
- Words: "the apocalyptic reading of our whole adversary frame is a modern reconstruction, unread and not built on here".
- Source: `cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt`, line 4293 "I have hopes that the judgment day is at the door"; lines 4944-4945 "I verily believe the judgment day is at the door". Translational now says "Our founder did believe the judgment day was at the door." The fixer flagged this.
- Fix: "Documented at every way we speak. Our founder expected the judgment day soon; the claim that this hope frames the whole movement is not built on here."

## Dates to restore

None. The diffs remove or change no AD year or span. "In 1522" (the-ban), "of the 1522 disorder" and "Our 1529 hymn" (the-devil) stand as before.

## Rulings on the fixers' unsettled items

- sacrament-of-the-altar, divergence_note (unvoiced, Marburg in the library): not spoken; it is already true. Leave.
- sacrament-of-the-altar, evidential "Attested": gate failure; see finding 4 for wording.
- sects-and-new-spirits, Kidd Grebel and Hubmaier and the Marburg reports as possible source records: policy; under "For the project lead".
- sin, `years {from: 1529, to: 1530}`: code field; policy; leave.
- spiritual-geysterey, the German word Geysterey resting only on the translator's footnote (line 21027): FAIR as voiced. The footnote reports the original word, not an editor's opinion, and informational now says "in our founder's German, Geysterey" without naming the translator. Whether a modern edition's footnote may carry a word voiced as the founder's is a policy question; listed for the project lead.
- spiritual-geysterey, evidential naming the translator: the sentence is accurate as record-talk but fails the gate; see finding 4.
- the-ban, "In 1522": dates rule; stays as it was. No ruling needed until the lead rules on dates.
- the-devil, "1522" and "1529": same.
- the-devil, divergence_note: CONTRADICTED by Christian Nobility, lines 4293 and 4944-4945; see finding 8.

## Second read of unchanged records

The set has two unchanged records; both were read sentence by sentence.
- witt.term.saints: quotations checked (Large Catechism lines 453-455; AC lines 620-626; Apology lines 7606-7610), all match. Finding 1 (false limit, blocking) and finding 4 (evidential gate).
- witt.term.scripture-against-tradition: quotations checked (1539 preface `luther_works-v1-selected_jacobs-spaeth1915.txt` lines 269, 283-284, 315-324; Christian Nobility lines 2413-2416 per notes; AC lines 632-633). The limit "no such Latin formula occurs in any of our own texts" holds: I searched all 16 vendored files named by this world's source records for sola scriptura, scriptura sola, solam scripturam, solis scripturis, and allein die Schrift / Schrifft allein (with c/f and spelling variants). No hit. "Our confession keeps the rule" is fair: AC line 1342 "when they teach or ordain anything against the Gospel" and line 1374 "bishops have no power to decree anything against the Gospel". Only finding 4 (evidential gate).

## For the project lead

- Whether a modern translator's footnote that gives the original-language word (Geysterey) may carry a word voiced as "our founder's German".
- Whether Kidd's Grebel and Hubmaier pieces (No. 197, No. 210) and the Weimar 30/3 Marburg reports should get source records for use beyond testing limits.
- The dates question stands as briefed; no date in this set was touched.

## For the build thread: same fault elsewhere

- "scare-quotes" voiced as our act: also in witt.term.spiritual-geysterey's unchanged world_word and translational (finding 3). A grep of `records/witt` finds the word only in this record.
- "Attested" and build talk in `senses.evidential` likely recur in other witt term records outside this set; a grep for "Attested at" across `records/witt/term` will find them.

## What was searched

- `git diff` base to HEAD for all ten changed records; each record read whole in the working tree; each notes file read.
- Passages opened and read at the lines cited: Apology lines 266-280, 368-378, 396-406, 1494-1498, 5300-5306, 6486-6498, 7600-7612, 9758-9770, 9996-10008; Augsburg Confession lines 190-206, 494-501, 618-634, 972-986, 1036-1054; Large Catechism lines 128-160, 450-457, 1046-1055, 1704-1718, 3628-3636, 3670-3682, 3818-3828; works v1 lines 265-286, 315-325, 2266-2271; works v2 lines 1145-1230, 2155-2168, 2243-2258, 2296-2302, 4290-4295, 4940-4946, 14638-14645, 14694-14754, 15618-15652; works v3 lines 8610-8662, 20985-21030; works v4 lines 16740-16752; Currie letters lines 12740-12768; Kidd lines 834-838, 24405-24440, 25212-25214.
- Greps over the 16 vendored files named by `records/witt/source/*.md`: Latin and German "Scripture alone" formulas; invoking, calling upon or praying to saints, angels or Mary.
- Greps over `records/witt`: "library does not carry", "do not have", "scare-quote", "never invoked", "never prayed to"; source records naming the Magnificat, Kidd and Weimar 30/3.
- Could not check: no vendored German text of To the Knights of the Teutonic Order, so whether the original prints Geysterey with any marking cannot be read.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
