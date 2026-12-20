# Witt full-read fix pass: independent review, round 1, part 3 (force records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE (1 blocking, 10 non-blocking; 0 dates to restore; 3 borderline year removals listed for the project lead)

Set: ten CHANGED force records. The UNCHANGED list for this part is empty, so there was no second read.

## Results by record

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.force.absent-inputs-1525-and-1555 | 1 | Pass. One non-blocking item (stale divergence_note, finding 11). |
| witt.force.confessional-territorial-transformation | 7 | Pass with non-blocking (finding 6). |
| witt.force.friars-conviction | 7 | Pass with non-blocking (finding 10). |
| witt.force.imperial-force-ongoing | 5 | Pass with non-blocking (findings 2, 5, 6, 7). |
| witt.force.imperial-frame | 7 | Pass with non-blocking (findings 4, 5, 11). |
| witt.force.inheritance-refused | 6 | REVISE (finding 1). Also findings 9, 11. |
| witt.force.internal-fracture-fenced | 6 | Pass. One non-blocking item (finding 11). |
| witt.force.internal-radical-force | 6 | Pass with non-blocking (finding 8). |
| witt.force.laitys-need-for-assurance | 6 | Pass. |
| witt.force.papal-force-initiating | 4 | Pass with non-blocking (finding 3). |

Front matter, all ten: no confidence mark was changed in any diff. Each body is now empty (0 lines after the closing `---`). Force records carry no `use_note` block, so the check that `use_note.status` is provisional cannot apply. `status: ready` stands unchanged on all ten (see "For the project lead"). I found no record-talk words ("source", "record", "survives", "evidence", "attested", "documented", "preserved", "modern", "contested", or a scholar's name) in any `description` after the changes.

## Findings

### 1. BLOCKING: witt.force.inheritance-refused, description, last paragraph
Words: "From the same refusal came vows, chastity and marriage, since the founder was a friar and the world's martyrs were monks."
This sentence was not changed. But the fixer's own change on the same paragraph ("its one martyr story" became "a martyr story in song") rests on the founder's letters about other martyrs. Those letters do not call them monks:
- `cic/texts/luther_letters-of-martin-luther_currie1908.txt` 9359-9361: "Our Henry von Zutphen, the Bremen evangelist, was hanged and burned with cruel fanaticism in Dietmarschen."
- same file 11163-11165, on Leonhard Kaiser: "In addition, he is not only a priest, but a true bishop, nay pope".
Why: "the world's martyrs were monks" is a universal. The texts this world holds support it only for the two Brussels youths ("Their monkish garb from them they take", `cic/texts/luther_hymns_bacon-allen.txt` 1789). For Henry von Zutphen and Leonhard Kaiser it is unsupported, and the record now points the listener toward more martyrs than one song.
Minimal fix: "since the founder was a friar and the Brussels martyrs were monks."

### 2. NON-BLOCKING: witt.force.imperial-force-ongoing, description, fifth paragraph
Words: "It also gave embattled Christendom a milder voice."
The next two sentences limit this to the Confession, and AC 629-631 supports that: "nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers." But the sentence speaks of embattled Christendom as a whole. The Apology belongs to the same Augsburg work, and it still says: "Thus the Papacy also will be a part of the kingdom of Antichrist if it thus defends human services as justifying" (`cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt` 6729-6731). The founder still writes "the Antichrist in Rome" in 1545 (`cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt` 408-409). witt.force.papal-force-initiating says this plainly; this record does not.
Minimal fix: "In the Confession, embattled Christendom spoke in a milder voice."

### 3. NON-BLOCKING: witt.force.papal-force-initiating, description, last paragraph
Words: "The Confession of 1530 speaks in a milder voice. Yet in 1545 the founder still names "the Antichrist in Rome." That later stage belongs to the papal force in its ongoing form (1522-1531) and to the ongoing imperial force."
After the rewrite, "That later stage" now reads as the 1545 naming. That year falls outside "1522-1531", so the reference is misleading.
Minimal fix: "The Confession of 1530 speaks in a milder voice. That stage belongs to the papal force in its ongoing form (1522-1531) and to the ongoing imperial force. Yet in 1545 the founder still names "the Antichrist in Rome.""

### 4. NON-BLOCKING: witt.force.imperial-frame, description, last paragraph
Words: "When the founder asks in 1522 for "the aid of the authorities," he means the rulers of this frame (v2 14764-14766)."
The quoted span matches. But the founder does not ask for that aid. He rebukes the hearers for acting without it: "If, beforehand, you had called upon God in earnest prayer, and had obtained the aid of the authorities, one could be certain that it had come from God" (`cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt` 14764-14766).
Minimal fix: "When the founder says in 1522 that they should have "obtained the aid of the authorities," he means the rulers of this frame."

### 5. NON-BLOCKING: witt.force.imperial-force-ongoing and witt.force.imperial-frame, sources, Currie locus
Locus: "Currie 6171-6230 (... "a terrible Edict" issued against us)".
Letter LIX (6171-6230) has "Spalatin writes that a terrible Edict has been issued" (6206). The words "against us" are in the next letter, LX, to Amsdorf, also dated by Currie May 12, 1521: "For a terrible Edict has been issued against us" (6272-6273). The spoken sentence in imperial-force-ongoing ("a terrible Edict" had been issued against us) is supported, but the locus points to the wrong letter.
Minimal fix: add "6260-6273 (to Amsdorf, the same day: "a terrible Edict has been issued against us")" to both loci.

### 6. NON-BLOCKING: witt.force.confessional-territorial-transformation (and imperial-force-ongoing locus), "call the pope "Antichrist""
Words: "The fighting writings of 1520 call the pope "Antichrist."" The locus given is v2 2507-2536.
Those lines say "the power of the devil and of Antichrist" (2507-2508) and "they are in truth the communion of Antichrist and of the devil" (2536). They do not name the pope as Antichrist outright. The same treatise does so at v2 4253-4254 ("If there were no other evil wiles to prove the pope the true Antichrist") and 4295 ("if he is not Antichrist, then let some one else tell who he can be!"). The sentence is supported; the locus is weak.
Minimal fix: add v2 4253-4254 and 4295 to the Christian Nobility locus in both records.

### 7. NON-BLOCKING: witt.force.imperial-force-ongoing, held claim "the Confutation was read before the Emperor"
Removing "read" is fair. The reading on 3 August stands only in Bindseil's Latin apparatus (CR v27 file, e.g. 288 "publice praelecta", 12883-12884). But the Apology itself says more than the kept "in this assembly": "the Confutation which they had the presumption to obtrude upon His Imperial Majesty" (Ap 5867-5868). The rewrite is thinner than the texts allow, though not wrong.
Minimal fix, if wanted: "Our Apology says the authors of the Confutation laid it before the Emperor and condemned our teaching "in this assembly."" Add Ap 5867-5868 to the locus.

### 8. NON-BLOCKING: witt.force.internal-radical-force, held claim on Karlstadt's part in the changes
The fixer held "Karlstadt and Zwilling ran their own program" as resting only on the v2 editor. A letter the world holds ties Carlstadt to the changes: "You began without me, so carry it on without me. What you have done is wrong, no matter how many Carlstadts approve of it" (Currie 7204-7206, a fragment dated by Currie "Perhaps December 1521"). It also names "attacks on the mass, pictures, and the sacrament" (Currie 7172-7174). The record still says "against Karlstadt's pace" (description, third paragraph), so nothing misleading is left, but the opening sentence no longer ties him to the changes.
Minimal fix, if wanted: after "changes ran ahead in Wittenberg," add "Our founder wrote that they were wrong, "no matter how many Carlstadts approve of it."" Add the Currie letter to the sources.

### 9. NON-BLOCKING: witt.force.inheritance-refused, sources
The description and manifestations quote the Brussels hymn (Hy 1789-1800). No hymn source is listed. The fixer noted this. The quotation matches `cic/texts/luther_hymns_bacon-allen.txt` 1789-1800.
Minimal fix: add `witt.source.luther-ein-neues-lied-wir-heben` with locus "Hy 1789-1800".

### 10. NON-BLOCKING: witt.force.friars-conviction, sources, LC locus
Words: "Once refused, indulgences come back in our catechism only as a thing of the past (LC 3805-3807)."
I checked the limit. The Large Catechism names indulgences twice. Both are past: LC 1316-1319 ("a matter which has hitherto been neglected and despised, when, instead, everybody ran in the devil's name, into convents or to pilgrimages and indulgences") and LC 3805-3807. The sentence is true. The locus gives only one of the two.
Minimal fix: add LC 1316-1319 to the locus.

### 11. NON-BLOCKING: stale divergence notes (not spoken)
- absent-inputs-1525-and-1555: still says "Inferential-Thin for this world's own placing of 1525 as the hardest test", but the spoken text no longer makes that claim.
- imperial-frame: still says "Widely Accepted as to the editorially reported events (the Edict, the council ordinance)". The ordinance is no longer voiced.
- inheritance-refused: still says "Widely Accepted for the seedbed and the Order's secularization". The secularization is no longer voiced.
- internal-fracture-fenced: still says "Karlstadt's own exit and chronology, editorial and independently confirmed".
Minimal fix: bring each note in line with the spoken text.

### Consistency across the set
- Antichrist and "the Church of Rome": confessional-territorial-transformation, imperial-force-ongoing and papal-force-initiating now agree on the main point. The Confession does not rename the enemy; it says our doctrine does not vary "from the Church of Rome as known from its writers." Only imperial-force-ongoing widens this to "embattled Christendom" (finding 2).
- Martyr accounts: inheritance-refused now says "a martyr story in song", which agrees with the martyr-song wording elsewhere in the world. Its "the world's martyrs were monks" does not agree with Zutphen and Kaiser (finding 1).
- Confutation: imperial-force-ongoing voices the Apology's words, not the Confutation's own text. Nothing else in the set says otherwise.
- Visitation: internal-fracture-fenced cites the Kemberg passage from the November 22, 1526 letter, which Currie heads "The church visitation". It voices only the Carlstadt request, not the visitation. No conflict.
- Marburg, the matron of Eisleben, and "a father is a priest in his own house" do not appear in this set.
- 1555: absent-inputs and imperial-frame both voice the Peace from Kidd No. 149 in the same terms. imperial-force-ongoing says "One piece is not told here: this force's legal settlement of 1555", and confessional-territorial-transformation says "We claim nothing here about 1555." Each of those last two speaks of its own record, so there is no contradiction.

## Dates to restore

None. No AD year or span was removed or changed only because an editor dated it.

Borderline, not counted, for the project lead: three years went out together with a whole claim. In each case the event itself stands only in an editor's text or in an unvendored work:
- witt.force.confessional-territorial-transformation, description. Old: "After 1545, this form carried forward the pair of confessional documents and the two catechisms. These entered the Book of Concord in 1580 by reference."
- witt.force.imperial-force-ongoing, description. Old: "The Edict of Worms and the Council of Regency's edict of January 1522 are widely accepted." (The Regency edict stands only in v3 11681, an editor's introduction.)
- witt.force.inheritance-refused, description. Old: "The Teutonic Order was turned into a hereditary duchy, and Albert married in 1526. We have this only at one remove." (Only v3 20761-20789, the editor's introduction. I searched Currie for "Prussia", "Albrecht", "Teutonic" and "Dorothea" and found no letter that tells it.)

## Rulings on the fixers' unsettled items

- absent-inputs-1525-and-1555, dates (1525, 1529, 1530, 1555, May 1525): fair; they stay under the dates rule. No vendored text contradicts any of them.
- confessional-territorial-transformation, "1580": not a date-only removal (see borderline list). Policy matter, for the project lead.
- confessional-territorial-transformation, "the Book of Concord is vendored but has no source record in this world": partly wrong. A source record exists, `records/witt/source/witt.source.book-of-concord.md`, but it is `kind: unvendored` and names the Kolb and Wengert edition, not the vendored `cic/texts/book-of-concord_symbolical-books-evangelical-lutheran-church_jacobs1911.txt`. So the held claim was rightly held under the brief. Policy matter, for the project lead.
- confessional-territorial-transformation, the AC locus sentence on the 1580 Book of Concord: not spoken; no ruling.
- imperial-force-ongoing, "from 4 May 1521 to 6 March 1522": fair; it stays under the dates rule. No vendored text from the world's own years gives either day. Currie's year-note "Luther returned to Wittenberg, March 7" (Currie 7399-7400) is the editor's own. Currie dates the letter from Borna "on the way to Wittenberg" March 5, 1522 (7508-7512), which fits either day.
- imperial-frame, "1555" (newly added, from Kidd's heading at 20568), "1522", "1517": fair as voiced. The new 1555 is a policy question (see below).
- inheritance-refused, "1526": went out with a held claim (see borderline list). Hymn source missing: the quotation is supported; add the source (finding 9).
- internal-fracture-fenced, "out of Saxony by 1524", "in Switzerland from 1529": fair; they stay. Nothing vendored contradicts them. Currie's 1532 letters place Carlstadt in Zurich ("Carlstadt has succeeded Zwingli in Zurich", 16706). The 1526 Kemberg letter is now voiced as coming "between those years". Divergence note: see finding 11.
- internal-radical-force, "9 March", "1522", "1529-31": fair; they stay. The unvendored Karlstadt theses source: policy, for the project lead.
- papal-force-initiating, "15 June 1520", "MDXVII", "1520-21", "1545": fair; they stay. "MDXVII" is the letter's own date (v1 1089). The "we" voice guard on "Antichrist" and the Exsurge Domine locus mismatch: policy, for the project lead.
- friars-conviction and laitys-need-for-assurance: no unsettled items.

## Second read of unchanged records

The UNCHANGED list for this part (`/home/claude/work/p2/assign/witt_R3_unchanged.txt`) is empty, so no unchanged record was read.

## For the build thread: same fault elsewhere

- `records/witt/gravity/witt.gravity.embattled-christendom.md` (changed in this pass, outside my set), description lines 98-99: "the shift in naming from "Antichrist" to "the Church of Rome,"". Lines 110-111: "In the confession written for the Emperor, its naming shifted: "Antichrist" in the polemical writing became "the Church of Rome" in the confessional writing. The names changed, but the frame did not." Three fixers in my set judged this renaming contradicted by AC 629-631 and v1 408-409, and I agree.
- Same record, lines 111-112: "It also refuses the help once sought from the saints, and against the devil it puts the Word, "the true holy water and holy sign"". This is the same saints-to-Word link that the inheritance-refused fixer judged a stretch: LC 130-138 says nothing of saints, and the saints are at LC 449-461.

## For the project lead

- Force records have no `use_note` block. Their spoken descriptions changed while `status: ready` stayed. If spoken changes should be marked provisional, force records need a place to mark it.
- imperial-frame now voices "The peace made at Augsburg in 1555". The year comes only from Kidd's heading ("The Peace of Augsburg, 25 Sept. 1555", 20568); the extracted sections do not state it. The same year was already voiced in absent-inputs-1525-and-1555. It is new in this record, so it falls under your open ruling on editor-only years.
- The three borderline year removals above.
- `witt.source.book-of-concord` points to an unvendored edition, while a Jacobs 1911 Book of Concord sits in `cic/texts/`. Whether to point the source record at the vendored file is yours to decide. Until then, the held Book of Concord sentence correctly stays out.
- papal-force-initiating: "Later tellers count twelve known editions" voices Schmauk's 20th-century introduction (v1 12304-12309) as "later tellers", as the house wording allows. You may prefer "later editors".

## What was searched

- Every diff for the ten records (`git diff` base..HEAD), each record whole, and each notes file under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.
- The vendored files named by this world's source records (v1, v2, v3, v4, v6 selected works, Large and Small Catechism, Augsburg Confession, Apology, Currie letters, Table Talk, Kidd, hymns, CR v27), read at the lines each change cites.
- Augsburg Confession: 60-90, 625-635, 785-790, 1550-1567. Searched for "Antichrist" (no hit).
- Apology: 90-165, 4138-4150, 4203-4210, 4696-4704, 5864-5872, 6720-6742, 7680-7690, 7914-7922. Searched for "Confutation", "Emperor", "Antichrist".
- v2 Christian Nobility: 2500-2540, 3355-3366, 3844-3857, 4176-4181, 4248-4297. Searched for "Antichrist" and for section headings. Eight Sermons: 14724-14730, 14760-14780, 14993-15000, 15200-15216, 15714-15726.
- v1: the 1545 preface 300-415. Theses 1139-1520 (searched for "faith": no hit). Staupitz letter 1610-1760 (dated "Day of the Holy Trinity, MDXVIII"). Letter to Albrecht 1085-1095. 12300-12310.
- v3: Teutonic Order exhortation 20866-20895. Searched for "false chastity", "regency", "righteousness of God", "tower", "justitia".
- LC: 68-73, 128-139, 445-462, 1308-1322, 3466-3486, 3798-3810, 4302-4307. Searched for "indulgen".
- Currie: 6165-6280, 7150-7225, 7395-7420, 7500-7515, 7625-7635, 7681-7706, 9325-9365, 10518-10630, 11130-11175, 16700-16762, 16978-16988. Searched for "terrible", "Carlstadt", "Kemberg", "Zwilling", "Gabriel", "Kaiser", "Zutphen", "Prussia", "Teutonic", "Dorothea", "Borna", "regency".
- Table Talk: 3060-3065. Searched for "tower" and "righteousness of God".
- Kidd: 2420-2470, 6840-6905, 6960-7000, 20555-20595. Searched for "justitia/iustitia", "1545", "Regency/regiment", "Ordinance", "fide" within the Latin Theses.
- CR v27: 280-295, 1425-1436, 12878-12892.
- Hymns: 1785-1802.
- Source records: witt.source.book-of-concord, witt.source.luther-disputation-on-the-power-and-efficacy, witt.source.print-history-evidence-embedded. I listed which source records name the Kidd, CR v27, hymn and Table Talk files.
- Across `records/witt`, I searched for the same faults ("Church of Rome", "renam", "one martyr", "only martyr", "martyrs were monks", "Confutation was read", "softened its naming").

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
