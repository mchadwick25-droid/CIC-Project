# Wittenberg full-read fix pass: review, round 1, part 5 (term records, assurance to conscience)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Notes read from `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.

VERDICT: REVISE. 2 blocking findings (one of them covers six records), 3 non-blocking findings. Dates to restore: 0.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| witt.term.assurance | 1 (`senses.personal`), plus a new Large Catechism source locus | Change correct. Blocking gate word left in `senses.evidential` (Finding 1). |
| witt.term.baptism | 2 (`senses.personal`, `senses.translational`), plus loci | Changes correct. Blocking gate word left in `senses.evidential` (Finding 1). |
| witt.term.both-kinds | 3 (`senses.personal`, `senses.translational`, `use_note.not_for[2]`), plus locus | Changes correct. New guard line could deny a Wittenberg preacher's teaching (Finding 3, non-blocking). Blocking gate word in `senses.evidential` (Finding 1). |
| witt.term.calling | 1 (`senses.informational`), plus locus | Change correct. Process talk in `senses.evidential` (Finding 5, non-blocking). |
| witt.term.catechism | 3 (`senses.informational` twice, `senses.evidential`), plus loci and a new Currie source | Changes correct. New Currie locus gives wrong lines (Finding 4, non-blocking). |
| witt.term.chastity | 1 (`senses.evidential`), plus a new Christian Nobility source | Change correct. Pass. |
| witt.term.christ-alone | 1 (`senses.evidential`), plus locus | Change correct. Pass. |
| witt.term.comfort | 1 (`senses.evidential`), plus loci | Change correct. Pass. |
| witt.term.confession-and-absolution | 2 claims across 5 fields (`plain_meaning`, `world_word`, `senses.personal`, `senses.translational`, `use_note.means`), plus loci | Changes correct. Blocking gate word in `senses.evidential` (Finding 1). |
| witt.term.conscience | 6 claims across 9 fields, plus loci and two new sources | Changes correct. Pass. |

Front matter in all ten: no confidence mark raised (no `confidence` lines in any diff); `use_note.status` is `provisional` in all ten; body is empty in all ten; each `use_note.means` is one sentence; no `not_for` list is longer than three lines. No AD year or span was removed or changed in any diff.

## Findings

### Finding 1. BLOCKING. "Attested" / "attests" in `senses.evidential` (gate word in a spoken field)

The brief says `senses.evidential` is a spoken field in this world and that "Attested" in it is a finding. The fixers left the word in place in four changed records, saying in their notes that "senses.evidential is not a registered spoken field, so left as it is" (assurance notes, `## Checked and left as it is`; christendom and congregation notes, `## Not settled`). The same word stands in both unchanged records of this set.

- witt.term.assurance, `senses.evidential`: "Attested at the founding Theses, both catechisms, the confession's own logic, and the founder's own hymn." Fix: "We say it in the founding Theses, in both catechisms, in our confession's own logic, and in our founder's own hymn."
- witt.term.baptism, `senses.evidential`: "Attested at the founder's own baptism treatise and both catechisms." Fix: "We say it in our founder's own treatise on baptism and in both catechisms."
- witt.term.both-kinds, `senses.evidential`: "Attested across three distinct periods of our own history -- 1519, 1522, 1530." Fix: "We said it at three times in our own history: 1519, 1522 and 1530." (Years kept, as the dates rule requires.)
- witt.term.confession-and-absolution, `senses.evidential`: "Attested at both catechisms, the founder's own personal testimony, and the confession before the Emperor." Fix: "We say it in both catechisms, in our founder's own witness, and in our confession before the Emperor."
- witt.term.christendom (unchanged), `senses.evidential`: "Weighted to Luther as our preferred word over 'Kirche'; the confessional voice attests it once, in bracketed German text." "attests" is a gate word, and "bracketed German text" is talk about a later edition's brackets (melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 5622-5627, the words stand inside "[ ... ]"). Fix: "Our founder names it as the best German word for the church. Our confession uses it once, in its German wording: 'this cause, which is not only ours, but that of all Christendom.'"
- witt.term.congregation (unchanged), `senses.evidential`: "Attested at both voices, with the German glosses given by the founder himself, in the text." Fix: "We say it in our founder's voice and in our confession's. The German words are our founder's own."

### Finding 2. BLOCKING. witt.term.congregation (unchanged record): entry into the church named as knowing the three parts (contradicted)

- `senses.translational`: "we mean an assembly of people under Christ, known by Word and sacrament, entered by knowing three parts, kept by coming to the table together."
- `senses.personal`: "membership is knowing the three parts and coming to the table."

The Large Catechism names baptism as the entry: luther_large-catechism_bente-dau1921.txt, lines 3769-3770: "we take up Baptism, by which we are first received into the Christian Church." Again at lines 4499-4500: "since they are baptized and received into the Christian Church". The passage the fixer gives for the record's claim, lines 231-233, makes knowing the parts a condition, not the entry: "so that he who does not know this could not be numbered with the Christians nor be admitted to any Sacrament". So "entered by knowing three parts" is contradicted, and "membership is knowing the three parts and coming to the table" turns a condition into a definition and leaves out baptism.

Fix, `senses.personal`: "We define ourselves by marks, Word and sacrament rightly held, not by building or office. We are received into the church by baptism. One who does not know the three parts is not counted among Christians or let come to the Sacrament."
Fix, `senses.translational`: "Do not hear 'church' as a building or institution, or 'communion' as a private act. We mean an assembly of people under Christ, known by Word and sacrament, entered by baptism, held by knowing the three parts and coming to the table together."

### Finding 3. NON-BLOCKING. witt.term.both-kinds, `use_note.not_for[2]`: "a claim that our preachers taught the cup should be forced by law"

The fixer was right that the old line ("a claim that Wittenberg compelled the cup by law") was contradicted by the Fifth Sermon (luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15385-15388: "some people in this city had begun to receive the sacrament in both kinds. You should have allowed it to remain thus and not have forced it into a law"). But the new line can be read as denying that any Wittenberg preacher pressed it as required. The same vendored volume quotes Karlstadt, then preaching in Wittenberg: lines 14446-14447, "In my opinion, he who partakes only of the bread, sins." "In all things of divine appointment, the divine law must be taught and observed, even if it cause offence." It reports that citizens "demanded of the three councillors ... the restitution of the cup" and that the council's ordinance of January 24, 1522 met "the popular demands" (lines 14473-14482). These are the editor's words with Karlstadt quoted inside them (source record witt.source.andreas-theses-and-sermons-of-1521-as, marked "(context)"), so this is a guard that could mislead, not a spoken error. Fix: "a claim that our founder taught the cup should be forced by law".

### Finding 4. NON-BLOCKING. witt.term.catechism, new `sources` locus for witt.source.luther-letters-currie

Locus: "Currie 13704-13711 (to the Elector John, the young 'so well instructed in Scripture and Catechism'), 26712-26717 (to Katherine Luther ...)". In luther_letters-of-martin-luther_currie1908.txt, lines 13704-13711 are about God's friendship ("you dearly, seeing He considers you worthy to suffer so / much enmity for conscience' sake"). The quoted words are at lines 13716-13717: "The young people, too, are so well instructed in / Scripture and Catechism that I feel quite touched". The Katherine quotation is at lines 26716-26717. The locus also gives no file name, unlike the other new loci. Fix: "luther_letters-of-martin-luther_currie1908.txt, to the Elector John, May 20, 1530, lines 13716-13719; to Katherine Luther, February 7, 1546, lines 26713-26717". The spoken sentence in `senses.evidential` ("Our founder writes to the Elector that the young in his land are well taught in Scripture and Catechism") is supported by those lines; "his land" reads as the Elector's land ("your Grace's land", line 13710), which is right.

### Finding 5. NON-BLOCKING. witt.term.calling, `senses.evidential` (unchanged in this pass): "Weighted to the confessional register; the founder's own texts more often say 'office' or 'estate' for this same ground."

"Weighted to the confessional register" is build talk in a spoken field. The second half holds (the fixer's counts; I did not recount). Fix: "We speak of it most in our confession. Our founder's own writings more often say 'office' or 'estate' for the same ground."

### Checks that found nothing wrong (changed sentences)

- assurance `senses.personal`: "a promise that 'cannot fail or deceive me.'" matches luther_large-catechism_bente-dau1921.txt, line 3123: "commandment and promise, which cannot fail or deceive me." Removal of "the whole purpose of our doctrine" warranted: no vendored passage ranks assurance so; the Apology names justification as "the chief topic" (lines 561-562).
- baptism: "renewed every day" stands on luther_small-catechism_smith1994.txt, lines 404-406 ("drowned by daily sorrow and repentance ... a new person daily come forth"). The comfort when "sins and conscience oppress us" stands on LC lines 4013-4015. Priesthood on v2 lines 2175-2176. I searched all sixteen witt vendored files for "deathbed", "death-bed" and "death bed": no hit ties baptism to the deathbed (hits: Currie 13659, 17094; v1 11833; v2 14772, 14800; v3 7979; v4 4521, 7142, none about baptism). The Sermon on Preparing to Die is named only in a list at v1 line 6314 and is not vendored. Removal warranted.
- both-kinds: "a test case" and "a test of whether even a right change may be forced" stand on v2 lines 15373-15390; the same sermon series applies the rule to handling the host (lines 15362-15372), so "a test", not "the test", is right.
- calling: "The Apology says" is right; the passage is in Article XXVII Of Monastic Vows (Apology heading at line 9561; quoted words at lines 10010-10019), well before the end of the book (Article XXVIII begins at line 10198).
- catechism: "many who think they know it 'throw the book into a corner'" matches LC lines 86-89; the "common people" of line 80 are said of the Gospel. "[and privately]" restored correctly from Apology lines 6898-6899. Removal of "the whole of our 1529 output" and of the false limit warranted.
- chastity: "unchaste chastity" stands at v2 line 3691 (Christian Nobility, "this wretched unchaste chastity") and v3 line 20891 (to the Knights). I searched all witt vendored files for "unchaste": no other use of the phrase.
- christ-alone: the "Hear ye Him, Him, Him" passage stands under the heading "THAT DOCTRINES OF MEN ARE TO BE REJECTED" (v2 lines 15816, 15895), lines 16022-16027. "treatise" is right.
- comfort: AC Article XX (heading line 494; words at lines 546-549). Apology Article IV opens at line 552 with "necessary and most abundant consolation to devout consciences" (lines 566-567) and sums up at lines 1422-1429 ("this alone brings sure and firm consolation to pious minds") before Article III Of Love begins at line 1457. "opens and closes on this word" is fair.
- confession-and-absolution: "we usually give the Lord's body only to those first examined and absolved" matches AC XXV, lines 906-908: "it is not usual to give the body of the Lord, except to them that have been previously examined and absolved." "Our founder would force no one to it" matches v2 lines 15703-15705: "Yet I would force no one to it". "most-loved" removal warranted.
- conscience: "our teaching on faith" stands on AC XX lines 546-553 ("This whole doctrine is to be referred to that conflict of the terrified conscience"). "more than a guide" stands on v3 lines 19404-19409 (Answer to Emser: "I should sin unceasingly against my conscience") and v2 lines 15916-15919 ("may inform their consciences how they may do so with God's approval"). "so that no ruler would lord it over a man's conscience" is fair: v3 lines 11914-11915 ("lord it over men's conscience and faith") and Part Two, lines 13137-13141 ("how far its arm extends ... lest it extend too far and encroach upon God's kingdom"). The count holds: "terrified" occurs 29 times in melanchthon_apology-augsburg-confession_bente-dau1921.txt (anxious 2, troubled 5, timid 3, afflicted 4, alarmed 4). "liberty ... only to poor, humble, captive consciences" is rightly moved to That Doctrines of Men (v2 lines 15916-15917).

### Consistency

Within the set the changed records agree. Compulsion is told one way in both-kinds ("never a forced law"; a right change not to be forced) and in confession-and-absolution ("Our founder would force no one to it", with the AC XXV practice of examining before the Sacrament). That practice also agrees with catechism `senses.personal` ("as the gate to the Sacrament"). "many absolutions" is used the same way in baptism, comfort, confession-and-absolution and conscience. None of the cross-world matters named in the brief (Marburg, martyr accounts, the matron of Eisleben, "a father is a priest in his own house", the Confutation's text, the visitation) appears in these twelve records. Finding 2 also bears on consistency: baptism's record makes baptism the ground of the priesthood, while congregation's record makes knowing the three parts the entry.

## Dates to restore

None. No diff in this set removed or changed an AD year or span. Kept as before: both-kinds `senses.informational` "In 1522", "By 1530" and `senses.evidential` "1519, 1522, 1530"; catechism `senses.evidential` "1529".

## Rulings on the fixers' unsettled items

- assurance: case differences in quoted spans ("the assurance of salvation" against "The assurance", v1 line 1348; "grief drove me" against "Grief drove me", hymns line 1288). Fair: only the first letter changes to fit the sentence.
- baptism: "..." across "and die with all sins and evil lusts, and, in turn," (SC lines 404-406). Supported: the ellipsis marks the cut and the meaning holds.
- both-kinds: the years 1519, 1522, 1530. Under the dates rule they stay. They match the works' own datings in the edition (v2 Blessed Sacrament 1519; Eight Sermons 1522; AC 1530). Policy, for the project lead.
- calling: "callings are personal" against "Callings are personal" (Apology line 10016). Fair.
- catechism: the years "1529" and "from 1520" stay under the dates rule. The `confidence.divergence_note` ("Inferential/Thin") is not a spoken field; for the project lead.
- christ-alone: "He did not say, Hear ye" against "He did not say. Hear ye" (v2 line 16026). Fair: the full stop is an OCR or print slip mid-sentence.
- comfort: the hymn lines in small letters against capitals (hymns lines 1675-1676). Fair.
- confession-and-absolution: "first, a person admits his sin; second, a person" against "First, a person admits his sin Second, a person" (SC lines 420-421). Fair: the vendored line lacks a stop; the record's punctuation gives the same sense.
- conscience: the Worms words "neither safe nor prudent to do aught against conscience" stand only in Bacon's introduction (hymns lines 644-650), a later teller. No spoken sentence uses them. Leaving them out is right.
- christendom and congregation: "attests" and "Attested" in `senses.evidential`. Ruled a gate fault; see Finding 1.

## Second read of unchanged records

The unchanged list has two records, so I read both, sentence by sentence.

- witt.term.christendom: every quotation found (v1 lines 12786-12817, Papacy at Rome; v2 lines 2408-2411, Christian Nobility; LC lines 2836-2842; Apology line 5626). "once" holds: "Christendom" occurs once in the Bente Apology and not at all in the AC file. I searched corpus-reformatorum_v27-confutatio-et-apologia-confessionis-augustanae-lat-deu_bindseil1859.txt for "christenh" and "christianit": three hits, at lines 10360, 12754 and 12802, all inside the Latin Confutatio (the adversaries' text, which the file's own note places at lines 3640 to about 12804), none in the Apology. Only fault: the `senses.evidential` wording (Finding 1).
- witt.term.congregation: quotations found (v2 lines 262-264 and 290-294; LC lines 2800-2801 and 2827-2842; AC VII lines 276-278). Faults: Finding 2 (entry by baptism) and Finding 1 (evidential wording).

## For the project lead

- Whether `senses.evidential` is a spoken field. The fixers in this set worked as if it were not; the brief says it is. 43 term records in this world carry "Attested", "attested" or "attests" in that field (count by search below).
- Whether `confidence.divergence_note` on witt.term.catechism should move from "Inferential/Thin" now that two letters speak of the catechism in practice (fixer's own flag).
- Dates: both-kinds and catechism keep editor-dated years as required; no ruling needed from this review beyond the open dates question.

## For the build thread: same fault elsewhere

"Attested", "attested" or "attests" stands in `senses.evidential` in these term records (all of `records/witt/term/`): assurance, baptism, both-kinds, christendom, confession-and-absolution, congregation, contrition, death, doctrines-of-men, fasting, fear-and-love-god, given-for-you, good-works, gospel, grace, images, law-and-gospel, letter-and-spirit, marriage, merit, must-and-free, neighbor, obedience, office, pastor, patience, pope-and-antichrist, repentance, sacrament-of-the-altar, sacrament, saints, spiritual-geysterey, temptation, the-ban, the-cross, the-devil, the-keys, the-mass, the-sword, the-word, vows, we-are-all-priests, worthy-unworthy. I did not read these outside my set.

## What was searched

- Diffs `538bd05a..7cca0c00` for all ten changed records; the whole working-tree record and notes file for all twelve.
- Source records in `records/witt/source/` for the vendored file paths (sixteen files under `cic/texts/`).
- All sixteen witt vendored files for: "deathbed", "death-bed", "death bed"; "Preparing to Die", "Preparation for Death", "Bereitung zum Sterben"; "unchaste"; "received into the" (LC, SC, v1).
- Bente Apology for counts of "terrified", "anxious", "troubled", "timid", "afflicted", "alarmed", and the terr- family; for "Christendom"; AC file for "Christendom".
- CR v27, Kidd and Weimar 30.3 for "christenh" and "christianit".
- v2 editor's introduction to the Eight Sermons (lines 14438-14530) and Kidd No. 50 (lines 6703-6730) on Karlstadt and both kinds.
- `records/witt/term/` for evidential lines with "Attested", "attested", "attests".
- Not checked: the fixer's word counts for "office", "estate", "calling" (calling `senses.evidential`); I did not recount them.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
