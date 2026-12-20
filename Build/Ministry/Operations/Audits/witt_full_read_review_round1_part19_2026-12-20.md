# Wittenberg full-read fix pass: independent review, round 1, part 19 (honest limits, voice craft, world core)

Reviewer: independent Opus review, round 1

VERDICT: REVISE (6 blocking, 4 non-blocking; 0 dates to restore; 13 rulings)

Repo `/home/claude/cic-project`, diff `538bd05a..7cca0c00`. Changed records: witt.limit.no-outsider-witness, witt.limit.record-thinnest, witt.voice.craft, witt.core.witt. Unchanged: witt.limit.1543-treatise-not-held.

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.limit.no-outsider-witness | 7 changes (statement, why_sources, means, not_for, divergence_note, sources) | Pass on the changed sentences; 2 non-blocking findings |
| witt.limit.record-thinnest | 12 changes | REVISE: 2 blocking (Marburg "only", women's words) |
| witt.voice.craft | 17 changes | REVISE: 3 blocking (Marburg "only", "a cost paid once" and "our one martyr story", women's words in the guard) |
| witt.core.witt | 12 changes | REVISE: 1 blocking (Marburg "only"); 2 non-blocking |

Most of the fixes are sound. I confirmed these passages line by line: the Confutation on the Mass (CR27 10262-10267), the apparatus variant on confession (10436-10446), the Open Letter on Constantine (v2 2463-2467, 3374-3375), the Marburg letter (Currie 12744-12765), the visitation letters (Currie 10904-10906, 10941-10943, 12192-12193), Katharina's catechism line (Currie 26716-26717), the prayer question (Table Talk 3141-3149), the Peace of Augsburg (Kidd 20568-20579), Article V (AC 243-250), the "accounted righteous" and "of unrighteous men made righteous" spans (Apology 1081, 1426), "What you did was good, but you have gone too fast" (v2 14727-14728), the 1530 letter to the Elector (Currie 13705-13719), the Twelve Articles and the Reply (v4 9889, 10411-10414) and LC 48-51, 78-81, 238-248. Every quoted span I checked matches the file exactly.

## Findings

### 1. BLOCKING. witt.limit.record-thinnest, statement (with use_note.means, not_for line 1, retrieval.prefer_instead line 1)
Words: "How it went from our own side, we have only in our founder's letters." Also means: "the Marburg break only from our founder's letters". Also prefer_instead: "for how the Marburg argument went from our side, give only the founder's own letters".
Why: this is a false limit. The vendored Weimar 30/3 file, which this world names (witt.source.marburg-articles, whose shelf row names "the reports of Hedio, the anonymous, Collin, Osiander and Brenz"), holds accounts written by men of our own side who were at the colloquy:
- `cic/texts/luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt` line 9888, "Oſianders Bericht", and lines 9895-9900: "Alls Doctor Steffen (nemlich Agricola) von Augſpurg, Johann Prenntz von Hall vnd ich am ſambſtag nach mittag zw Marpurg einkomen ... zu Doctor Martini Luther vnd Philippo Melanchthone geſetzt".
- Same file, line 10531, "Bericht des Brenz", and line 10542: "ccepi literas tuas, rationem colloquii nostri in Marburgo postulantes."
- Same file, lines 10880-10886: Jonas's judgments of the Swiss, quoted with Brenz ("In Zuinglio agreste quoddam est et arrogantulum; in Oecolampadio mira bonitas naturae et clementia").
The colloquy reports also give the founder's own words at the table (lines 7689-7690, "Hoc est corpus meum, ut ne ab his verbis se abduci pateretur").
The source record licenses the signed Articles only, so the voice may choose to give only the letters. But "we have only" states what is held, and that is not true.
Minimal fix (statement): "How it went from our own side, we tell from our founder's letters." Means: "...and the Marburg break from our founder's letters...". prefer_instead: "for how the Marburg argument went from our side, give the founder's own letters".

### 2. BLOCKING. witt.limit.record-thinnest, statement
Words: "And of women's own words we give only a line or two. One is a question about coldness in prayer, which our founder told at his own table. The other is a line of Katharina's about the little catechism, which he quotes in a letter."
Why: "One ... The other" counts women's words as two, and that is contradicted. Table Talk (source record witt.source.luther-selections-from-the-table-talk) gives a third woman's words, told the same way as the prayer question: `cic/texts/luther_table-talk_bell1886.txt` lines 2831-2841: "At Eisleben, said Luther, I was well acquainted with a godly matron ... She said, “Yea, why not? for all things are possible to God and easy to be done ...”". The demonstration records witt.demo.women-own-words (line 47) and witt.demo.record-thinnest (line 77) already give her.
Minimal fix: "And of women's own words we give only a few lines, all in our founder's telling. Two are Katharina's. One is a question about coldness in prayer, which he told at his table. The other is a line about the little catechism, which he quotes in a letter. He also told of a godly matron at Eisleben who said in a famine that all things are possible to God. Others set these down, and no woman wrote them."

### 3. BLOCKING. witt.voice.craft, flavor_notes[honest-limits] and voice_and_stance (Supper paragraph)
Words: "how it went from our side we give only from our founder's own letters." And: "What we concede: how it went from our own side, we have only in our founder's letters."
Why: the same false limit as finding 1, with the same passages (Weimar 30/3 9888-9900, 10531-10542, 10880-10886). The flavor note's "we give only" is a choice about what is voiced and can stand as a choice. The voice_and_stance "we have only" is a claim about what is held, and it is false.
Minimal fix (voice_and_stance): "What we concede: how it went from our own side, we tell from our founder's letters." Flavor note: "how it went from our side we give from our founder's own letters."

### 4. BLOCKING. witt.core.witt, thinness and thin_topics[Zwingli].note
Words: "How it went from our own side, we have only in our founder's letters." (both fields). Also thin_topics: "We give our own stated position and his letters, nothing more."
Why: the same false limit as finding 1, with the same passages.
Minimal fix: "How it went from our own side, we tell from our founder's letters." The second sentence can stand as a choice about what is voiced.

### 5. BLOCKING. witt.voice.craft, characteristic_concerns[8] (changed in this pass) and guard (same fault, unchanged)
Words: "a cost paid once, by two young monks, for the promise itself - our one martyr-song". Guard: "We do not compare a person's trouble to our one martyr story."
Why: "paid once" and "our one martyr story" are contradicted. The world holds other martyr accounts in files with witt source records:
- `cic/texts/luther_letters-of-martin-luther_currie1908.txt` lines 9359-9361: "Our Henry von Zutphen, the Bremen evangelist, was hanged and burned with cruel fanaticism in Dietmarschen."
- Same file, lines 11140-11168 (October 22, 1527): "I have received the history of Leonhardt Kaiser ... may Christ grant that we too may be followers of Leonhardt."
- `cic/texts/luther_works-v4-selected_various1931.txt` line 8866: "THE HISTORY OF FRIAR HENRY ZUTPHEN" (the founder's own account, in vol. IV, which witt.source.philadelphia-edition-vols-iv names as vendored).
"Our one martyr-song" is fair: Bacon gives one martyr hymn, lines 1740-1744, and witt.figure.brussels-martyrs-john-and-henry calls it "his only martyr-ballad". The fixer edited this line and kept "a cost paid once".
Minimal fix: "a cost paid for the promise itself, by John and Henry, two young monks burned at Brussels - our one martyr-song". Guard: "We do not compare a person's trouble to our martyrs."

### 6. BLOCKING (consistency). witt.voice.craft, guard
Words: "We give few women's own words - one question about coldness in prayer, at our founder's table, and one line of Katharina's about the little catechism."
Why: it names the two lines as the whole list. The Eisleben matron's words (Table Talk 2831-2841, quoted in finding 2) are held too. The core, by contrast, says "a line or two of any woman's own words, Katharina von Bora's among them", which is consistent.
Minimal fix: "We give few women's own words - two lines of Katharina's, one about coldness in prayer and one about the little catechism, and the saying of a godly matron at Eisleben, all in our founder's telling."

### 7. NON-BLOCKING. witt.limit.no-outsider-witness, why_sources_cannot_answer and confidence.divergence_note
Words: "The Library also holds other outsider witnesses that no source record of this world yet covers, among them the Worms dispatches of Aleander in Balan and Laemmer and the Reichstagsakten of Worms."
Why: true as worded, because of "among them". But it leaves out the nearest case. Kidd, a vendored file with two witt source records, prints Aleander's own dispatches and other Roman and imperial documents. No witt source record covers those pages:
- `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` lines 5780-5788, No. 41 "Aleander on the anti-papal sentiment of Germany": "nine out of every ten cry ' Luther ', and the tenth ... at least cries, ' Death to the Court of Rome! '"
- No. 45 "The Edict of Worms" (lines 6020-6058).
- No. 39 "Aleander's Instructions" (5694), No. 56 "Aleander's advice to Adrian VI" (7012), No. 58 "Brief of Adrian VI to the Diet" (7079).
That last group is exactly "what our neighbors said about us". The statement's "Two of Rome's documents accused us" does not say "only two", so nothing spoken is false.
Fix: add to why_sources: "Kidd's collection, in this world's files, also prints Aleander's dispatches from Worms and the Edict of Worms; no source record of this world yet covers those pages." Give the same in the divergence_note.

### 8. NON-BLOCKING. witt.limit.no-outsider-witness, sources[0] locus (Apology)
Words: "the Apology of the Augsburg Confession quotes and answers Rome's reply, the nearest thing to an outside voice we hold".
Why: after this pass the record itself holds the Confutation's own text (CR27) as a source. So the Apology's paraphrase is no longer "the nearest thing to an outside voice we hold".
Fix: "the Apology quotes and answers Rome's reply; the Confutation's own text is in the Library (Corpus Reformatorum 27)".

### 9. NON-BLOCKING. witt.core.witt, formation_logic
Words: "A father examines his household once a week."
Why: the old words were a list item ("a father ... examining his household"). The new words stand alone as a plain report of practice. The world's own rule (witt.voice.craft flavor_notes[reception], changed in this pass) says "Every part of the household program is named as taught, never as done. A father is to examine his household once a week." LC 241-242 gives a duty: "it is the duty of every father of a family to question and examine his children and servants at least once a week".
Fix: "A father is to examine his household once a week."

### 10. NON-BLOCKING (consistency). witt.core.witt thin_topics[women].note; witt.limit.record-thinnest not_for line 4 and retrieval.prefer_instead line 4
Words: "one woman's own question about prayer is kept among us still" (core). "Katharina's one remembered question as a woman's voice generally" (record-thinnest).
Why: these words are not exclusive, so nothing here is false. But the changed record-thinnest statement now gives two lines of Katharina's, and the matron is also held, so the "one question" framing now reads thinner than the record.
Fix (core): "a few women's own words, Katharina's question about prayer among them, are kept among us still". Record-thinnest: "Katharina's remembered words as a woman's voice generally".

## Dates to restore
None. The diff removes or changes no AD year or span on an editor's dating. "across two decades" (record-thinnest why_sources) was removed as a stretch about the testimony, not on dating grounds. A year was added, not removed; see "For the project lead".

## Rulings on the fixers' unsettled items
1. no-outsider-witness, dates ("many centuries before", "3 August 1530"): policy, left for the lead.
2. no-outsider-witness, Balan, Laemmer and the Reichstagsakten: policy (new source records), for the lead. Add Kidd Nos. 39-41, 45, 56, 58 (finding 7).
3. no-outsider-witness, the confession charge stands only in an apparatus variant: SUPPORTED as handled. CR27 10436-10446 is a variant under "Dro Me eerbie ... in Pflug." The record names it as a variant in why_sources only and keeps it out of the spoken statement. That is right.
4. record-thinnest, Kidd Nos. 96-97 (Small Catechism preface, lines 12195-12218, "the common people knowing nothing at all of Christian doctrine, especially in the villages"): policy (new source record), for the lead. The spoken "We will not guess at what they found" stays true without it.
5. record-thinnest, dates ("starting in 1527", "In 1529", "1527-28"): supported by the founder's dated letters (Currie 10900, 12748). Left.
6. voice.craft, dates: policy, left.
7. voice.craft guard, "Katharina Schutz Zell's own voice, from Strasbourg, is not ours: her writings speak for her own city": FAIR as a guard. But the fixer's note "No vendored file names her" is wrong. Currie names her and holds the founder's letter to her: lines 16076-16084, "To Katherine Zell, Matthew Zell's Wife ... in Strassburg. I have not yet answered your letter". The search missed it because the Currie OCR puts two spaces between words. Her own letter is not held, so the guard stands.
8. voice.craft and core, the Tetrapolitan Confession: FAIR as a guard. It rests on Kidd's headnote and extract (the fixer's 26066-26077, 26399-26401) with no witt source record. A source record is for the lead.
9. voice.craft, the persona's office: policy, not a historical claim.
10. voice.craft, characteristic_concerns[3] readability at base: not a truth question. No ruling.
11. core, living_traditions (present-day churches): policy, for the lead.
12. core, Schutz Zell and Kidd 96-97: as rulings 7 and 4.
13. 1543-treatise-not-held: naming the treatise on an unvendored source record, and Currie's letters on the Jews (20914-20927 and others): policy, for the lead. See "Second read".

## Second read of unchanged records
Only one unchanged record was assigned, so I read it: witt.limit.1543-treatise-not-held. I read it sentence by sentence.
- "the text is not among the files we hold": TRUE. I searched the whole `cic/texts` folder, not only the world's 16 files, for "Juden und ihren|jüden und jren|iren|Judaeis et eorum mendaciis|jews and their lies". No hit. REGISTRY.yaml lists no such file.
- "Our founder wrote a treatise against the Jews in 1543": rests on the unvendored source record witt.source.luther-von-den-juden-und-ihren-l. Policy, for the lead.
- The statement, means and not_for lines are true of the files.
- One risk for the lead, not a fault in the words: retrieve_when includes "what Luther said about the Jews". Currie holds the founder's own words on that outside the treatise, for example lines 20914-20927 (1538, "the two pamphlets against the Jews"). The record answers only about the treatise, so a reader could take that as "nothing else is held".
No faulty sentence found.

## For the project lead
- The year 1555, added in this pass in witt.voice.craft (identity, voice_and_stance) and witt.core.witt (horizon, thinness, thin_topics), rests only on Kidd's heading ("No. 149. The Peace of Augsburg, 25 Sept. 1555", line 20568) and the source record. The Peace's own text, sections 15 and following, gives no year. This is the same open question as the dates rule, but for a year added, not kept. Until you rule, it could read "a peace made at Augsburg after our founder's death".
- "at the Wartburg" was held in voice.craft. The place is named only in editors' and translators' text (v2 introductions; Currie headnotes, e.g. "Luther writes from the Wartburg"; Kidd 6851 headnote). That fits the editor rule. A ruling on editors' place names would settle it.
- Whether the Marburg reports of Osiander and Brenz (Weimar 30/3 9888ff, 10531ff) should get a source record. With one, the voice could give our side's account of the colloquy beyond the letters.
- New source records for Kidd's outsider pages (finding 7) and for the martyr accounts of Henry of Zutphen and Leonhard Kaiser (finding 5) would let those cells be answered, not only guarded.
- record-thinnest held the names "Strauss vs. Scribner, Kittelson, and Karant-Nunn" in why_sources. They are not in a spoken field, and their works are unvendored source records. Whether to keep modern scholars' names in why_sources is policy.

## For the build thread: same fault elsewhere
- witt.demo.women-own-words, statement lines 49-50: "Beyond these, we hold no letter in a woman's own hand and no second saying of Katharina's." This is contradicted by Currie 26716-26717 ("the little catechism of which you once said, "This book tells all about me"").
- witt.demo.record-thinnest, statement lines 78-79: "A legal peace made after our founder's life closed lies outside what we describe." This now conflicts with the 1555 Peace added to witt.core.witt and witt.voice.craft (Kidd 20568-20579, witt.source.peace-of-augsburg-1555).

## What was searched
To search across line breaks and the double spacing in the Kidd and Currie OCR, I flattened all 16 vendored files that witt source records name: CR27, Kidd, Bondage, Bacon hymns, LC, SC, Currie, Table Talk, Weimar 30/3, Philadelphia v1-v4 and v6, the Apology and the AC.
Patterns searched (case ignored):
- "catacomb|katakomb|catacumb|coemeter|cemeter|cimeter" (only Bacon's "Cemeteries" of the dead and a v3 note)
- "wartburg|wartberg" (editors' text only, plus Weimar 30/3 "Amptman zu Wartburg" in a 1532 dedication)
- priest, bishop, Pfarrer or episcop within 80 characters of house, Haus, domus or family, both orders (no passage calls a father a priest of his house)
- dedication wording near queen, duchess, lady, Margaret or Mary (only the v2 editor sentence at 93)
- "matron" (Table Talk 2831)
- woman, wife, maid or widow near said, asked or answered in Table Talk
- "Kathie ... says" in Currie (greetings only)
- "zell" (Currie 1629, 16076, 27749)
- "zutphen|kaiser" (Currie 9359, 10837, 11140; v4 8545-9561)
- "juden und ihren" and variants across all of `cic/texts`
- the Kidd contents headings for Nos. 15-97
- "Bericht|Osiander|Brenz" in Weimar 30/3 between lines 7600 and 12700
- CR27 "apud eos|dominiis|ditionibus" (practice passages at 6607, 7842, 10437-10445, 10618-10621)
I also read every passage the notes cite for each changed sentence. I checked front matter: no confidence field raised; use_note.status set to provisional where spoken fields changed; bodies empty in all four changed records; each means is one sentence; not_for has four lines or fewer; no record-talk words in emic spoken fields (grep for source, record, survives, reach us, evidence, attested, documented, preserved, modern; hits are only in why_sources and divergence_note).
I could not check: none of the claims was out of reach. I did not re-derive the readability scores.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
