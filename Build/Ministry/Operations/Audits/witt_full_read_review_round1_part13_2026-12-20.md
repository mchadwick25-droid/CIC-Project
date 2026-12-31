# Witt full-read fix pass: independent review, round 1, part 13 (figures and contested claims)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE (3 blocking, 7 non-blocking; 0 dates to restore)

## Table of changed records

| Record | Sentences changed | Result |
|---|---|---|
| witt.figure.brussels-martyrs-john-and-henry | bridge_line s3-s4; divergence_note; sources added; body cut | Pass with one non-blocking note (N1) |
| witt.figure.johann-walter | bridge_line s3; locus lines; body cut | Pass |
| witt.figure.katharina-von-bora | bridge_line whole; divergence_note; locus lines; body cut | Pass |
| witt.figure.melanchthon | claim_guards; divergence_note; sources added; body cut | Pass (ruling on dates.display below) |
| witt.figure.speratus | bridge_line s1; locus lines; body cut | REVISE: an unchanged sentence beside the change is a false limit (B1); N5 |
| witt.contested.household-catechism-reception | held_against[1], [3]; concedes (2 sentences); LC locus; status | REVISE: the new wording "not a visitor's report" is contradicted (B2); N3 |
| witt.contested.justification-accounted-and-made | held_against[1], [2]; status | Pass |
| witt.contested.theses-door-posting | held_against[0], [3]; concedes; sources added; status | REVISE: held_against[2] now contradicts the fixer's own fix in held_against[0] (B3); N4 |
| witt.contested.two-governments-historical-scope | held_against[3]; status | Pass |

Front matter, all nine: no confidence mark raised. Bodies are empty. The four contested records moved `use_note.status` from reviewed to provisional. The five figure records carry no `use_note`. No `claim` field changed in any contested record. I found no record-talk word in a changed emic spoken field. The build thread's edit to witt.figure.melanchthon `claim_guards` ("which we must not supply") changes no meaning. It only repeats the guard's sense.

## Findings

### B1. BLOCKING. witt.figure.speratus, `bridge_line` sentence 2

Words: "We know almost nothing else about him."

The fixer left this sentence as it was. The notes say: "searched all witt vendored files for Speratus. Only Bacon (lines 105-109, 685-692), an editor's introduction in Weimar 30.3 (lines 39505-39516 ...) and de Wette ... name him." That search report is not accurate. Two vendored files that this world's source records name also tell of him:

- cic/texts/luther_works-v6-selected_various1932.txt (named by witt.source.luther-formula-missae), lines 3527-3531: "Hausmann soon expressed the wish that this Formula, which had been published in Latin only, might be available in German also. Luther commissioned I'aul Speratus to translate it. This translation appeared in the course of a few months, and was accepted as the authorised German version of this important document." The same edition marks Speratus's German renderings in its notes (for example line 4844: "Speratus renders this sentence thus").
- cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt (named by witt.source.leo-bull-exsurge-domine and witt.source.peace-of-augsburg-1555), lines 10069-10070: "Speratus in Wittenberg, 1523, and in Konigsberg with Amandus, 1524"; lines 11184-11185: "the preachers, who arrived in Konigsberg 1523-4 ... and Paul Speratus"; lines 11206-11207: "Speratus, now 'bishop' of Pomesania, set out the theory of the authority by which they had been carried through".

These are editors' words, so they cannot be voiced as our own knowledge. But they do contradict a limit spoken in the community's voice. The texts say Luther gave him the German Mass order to translate, and that he served in Prussia as a bishop. "We know almost nothing else" is a false limit.

Minimal fix (v6 has a source record in this world): "Later tellers add that Luther asked him to put the Latin order of the Mass into German." Or remove the sentence.

### B2. BLOCKING. witt.contested.household-catechism-reception, `held_against[3]`

Words (new in this pass): "That is the founder's own word, not a visitor's report, and nothing in this library can test it against the parishes."

The old wording was "the founder's rhetoric, not a visitor's protocol". The fixer changed "protocol" to "report". The new word is contradicted. Luther's own preface to the Small Catechism is a visitor's report in his own voice. It is vendored in Kidd No. 97, cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt, lines 12205-12214: "I have been compelled and driven by the wretched and lamentable state of affairs which I discovered lately when I acted as inspector. Merciful God, what misery I have seen, the common people knowing nothing at all of Christian doctrine, especially in the villages!" It is still testimony and not the visitors' written protocols. So the record's main point stands, but the sentence as written is false.

Minimal fix: "That is the founder's own word, not the visitors' written protocols, and nothing in this library can test it against those protocols."

Non-blocking addition, for the lead: this is the founder's strongest testimony on reception, and the record does not cite it. witt.source.luther-small-catechism names only the Smith translation, which has no preface (searched cic/texts/luther_small-catechism_smith1994.txt for "visit", "miserable", "deplorable": no hits). Citing Kidd No. 97 needs a locus added to that source record.

### B3. BLOCKING. witt.contested.theses-door-posting, `held_against[2]` (consistency)

Words (unchanged): "an unread secondary source is understood to dispute a modern editor's own unsourced narrative claim".

In `held_against[0]` the fixer removed "carrying no primary citation of its own" as contradicted, because the 1915 editor's "mid-day" carries a footnote (cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, line 474 "mid-day[3]" and line 853 "[3] Cf. _Weimar Ed._, I, 229."). The fixer also added that two earlier editors, Morley (cic/texts/luther_table-talk_bell1886.txt, lines 100-103) and Currie (cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 3109-3112 and 3400-3402), tell the same posting. `held_against[2]` still says one "modern editor's own unsourced" claim. The record now says two things that disagree.

Minimal fix: "an unread secondary source is understood to dispute what later editors tell, a telling that gives no period account".

### N1. Non-blocking. witt.figure.brussels-martyrs-john-and-henry, `confidence.divergence_note`

Words: "\"Augustinian\" does not occur anywhere in the vendored text in connection with them."

With Currie now added as a source, "the vendored text" is unclear. Currie's own headnote calls them "Augustine monks" (Currie line 8295: "Heinrich Voes and Johann Esch, Augustine monks"). The fixer's notes say this, but the record does not.

Fix: "\"Augustinian\" does not occur in the ballad. Only Currie's headnote, an editor's, calls them Augustine monks."

### N2. Non-blocking. witt.figure.melanchthon, `dates.display` (ruling on the fixer's open item)

Words: "no vendored source held here gives any other date for him."

Contradicted. The Apology (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, line 97, "Philip Melanchthon Presents His Greeting to the Reader") is a second dated work by him. The Confession's own title page in this edition gives "by Philip Melanchthon, 1497-1560" (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, line 35). Currie heads dated letters "To Philip Melanchthon" (lines 6319, 13335, 13516, 13648, 13769). Non-blocking only because the fixers were told not to edit `dates`. Fix: "Documented in this library as the Augsburg Confession's drafter, 1530, and as the author of its Apology."

### N3. Non-blocking. witt.contested.household-catechism-reception, `held_against[3]`

Words: "its part on the Sacrament of the Altar adds that there is need \"of daily exhortation\" (LC 4262-4265)."

The quote is exact (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 4262-4263: "it is not enough to teach and instruct only, but there is need also of daily exhortation"). But in context it is a general rule used to urge people to the Sacrament (lines 4258-4261: "that the simple-minded and the weak ... be the more incited"). It is not testimony that catechism teaching was failing. The fixer correctly moved it out of "the preface". The record still counts it as part of the founder's testimony that reception was failing, and that reading is thin. Fix: "its part on the Sacrament adds, of coming to the Sacrament, that there is need \"of daily exhortation\"."

### N4. Non-blocking. witt.contested.theses-door-posting, `held_against` (could be stronger)

Luther's own words on how the Theses first went out are vendored and bear on the claim. They are not used as held-against evidence:
- Letter to Leo X, v1 lines 1893-1894: "It was made public at our University and for our University only". The fixer put this in the locus only.
- Letter to Christoph Scheurl, 5 March 1518, Currie lines 3683-3690: "I did not wish to have them widely circulated. I only intended submitting them to a few learned men for examination ... But now they are being spread abroad and translated everywhere".

Neither names a door, so the record is not wrong without them. Also, the removal of "in print" from `concedes` was warranted (only the 1915 editor says "printed", v1 lines 488-490). The Scheurl letter's "spread abroad and translated everywhere" would support a fuller concession in Luther's own words.

### N5. Non-blocking. witt.figure.speratus, `confidence.divergence_note`, `retrieval.prefer_instead`, `dates.display`

Words: "No biographical detail about Speratus survives in this library beyond his authorship of the hymns themselves"; "none is attested in this library"; "no other biographical detail, is given by any vendored source held here".

The same false limit as B1, in fields that are not spoken. Same passages (v6 lines 3527-3531; Kidd lines 10069-10070, 11184-11185, 11206-11207). Fix: "Beyond the hymns, only later editors tell of him: his German version of Luther's Mass order and his later office in Prussia."

### N6. Non-blocking. witt.figure.luther (second read), `confidence.divergence_note` and body

See "Second read of unchanged records" below.

### N7. Non-blocking. Fixer notes accuracy, witt.figure.speratus

The notes' search report is incomplete (see B1). This is not a record fault in itself. I list it because the brief asks the fixers to search every vendored file this world's source records name.

## Dates to restore

None. I checked every diff for removed or changed AD years and spans.
- witt.figure.brussels-martyrs-john-and-henry: "in 1523" and "in 1524" (Zutphen) were kept. The editor's place "Holstein" was replaced by Luther's own "Dietmarschen" (Currie line 9361). That is a place, not a date.
- witt.contested.two-governments-historical-scope: "and only through 1531" was removed. It was a limit, and a vendored text contradicts it (v6 lines 19622-19623, "A NEW PREFACE TO THE PROPHET EZEKIEL 1545", and 19880-19883: "the old, worldly, temporal government remains in all the world, and does not at all prevent the establishment of the new, spiritual, everlasting rule and kingdom of Christ"). The removal was warranted. It is not a date to restore. `use_note.years` 1522-1531 was left, as the rule requires.
- No other year changed.

## Rulings on the fixers' unsettled items

- Brussels: new source record for "The Burning of Friar Henry" (v4). Policy, for the lead. The held names (Caspar Tauber, George the bookseller) are in v4 lines 8740-8742 only. That work has no witt source record, so the removal was warranted under this pass's rule.
- Brussels: the dates "1523" and "1524". Left, as the rule requires.
- Johann Walter: the Luther record's Walter locus "(1526)". This is a locus, not spoken. The letter says "Some forty years ago" (hymns lines 751-752). 1526 rests on the standard date of the German Mass, not on the letter. It is fair as an event date. It is wrong as the letter's date. For the lead.
- Katharina: de Wette Theil 4 holds her own Latin words. Policy, for the lead (no witt source record for that file). The record's spoken line "the one question of hers that our table talk holds" stays true, since de Wette is not table talk. Supported.
- Melanchthon: `dates.display`. Contradicted. See N2.
- Speratus: the date "1524". Left. It rests on Bacon (hymns lines 685-688).
- Household catechism: `held_against[2]` still names four scholars as unread. Etic, not spoken, and stated as unread. Fair. Whether that is enough ground for the contested label is policy, for the lead.
- Justification: `held_against[1]` names McGrath, Mannermaa and the 1999 Joint Declaration as leads. Etic, not in `claim`. Fair. Policy for the lead.
- Justification: `held_against[3]` says the term is in use "in more than one living tradition today". It rests on no vendored text and is stated as a boundary of the record, not voiced. Fair as a boundary. For the lead.
- Theses: `claim` readability. Policy, for the lead.
- Theses: `concedes` quotes "loyal correction, not rebellion" from Doc_09. That is a project document, not a vendored text. The letter to Albrecht supports the sense (v1 lines 1068-1079: "pray your Most Reverend Fatherhood ... that you would deign to look [on this matter] with the eye of fatherly care"). Fair as a reading. Quoting a build document as if it were a source is a policy matter for the lead.
- Theses: Luther's words to Leo X. Supported. See N4.
- Two governments: new source record for the v6 Bible prefaces. Policy, for the lead.
- Two governments: `held_against[2]` names Cargill Thompson (1969) and Wright (2010). Etic, stated as unrowed. Fair. Policy for the lead.
- Two governments: `divergence_partners` "a modern academic systematization". Not spoken, rests on no vendored text. Fair as the record's own framing. For the lead.

## Consistency

- Women's words: witt.figure.katharina-von-bora no longer says hers is the only sentence by a woman. That fits the Eisleben matron's words in Table Talk (cic/texts/luther_table-talk_bell1886.txt, lines 2838-2841, "Yea, why not? for all things are possible to God"). No record in my set says otherwise.
- Martyr accounts: witt.figure.brussels-martyrs-john-and-henry now holds the Brussels two (ballad, Currie line 8310) and Henry von Zutphen (Currie lines 9359-9361). It does not name Leonhard Kaiser, though Currie holds Luther's letter to him and a letter about his death (lines 10837-10843, 11140-11155). "He told of another who died" does not say "only one", so nothing in the record is false. Other records that name Kaiser should not be contradicted by this one.
- The visitation as told in Luther's letters: Currie tells of the visitation (for example line 10941: "The Prince sent me the report of the visitation to see if it was worth printing"; line 12057: "the business connected with the church visitation has increased so enormously"). Those letters report no findings on what villagers knew. The finding that matters is the Small Catechism preface in Kidd No. 97 (see B2).
- Marburg, "a father is a priest in his own house", the Confutation's text: none appears in my nine records.
- Two-governments, `use_note.years` 1522-1531, beside a held_against that no longer limits the usage to 1531: consistent with the dates rule, not a fault.

## Second read of unchanged records

The unchanged list has one record, witt.figure.luther. I read all of it.

- `bridge_line` s1 "The friar who wrote privately to an archbishop about indulgences in 1517": v1 lines 1090-1098, "From Wittenberg on the Vigil of All Saints, MDXVII ... Brother Martin Luther." Supported.
- s2 "remembered standing before a cardinal and then an emperor rather than take back his words": Table Talk lines 3444, 3456, 3557-3560, as the fixer cites them. I did not open these lines myself, so I take this sentence as fair on the fixer's reading.
- s3 "after hiding, he came home to preach his congregation back from its excesses": fair (Eight Sermons, v2; Currie letters from the Wartburg and Borna).
- s4 the ballad: hymns lines 1744-1760. Supported.
- s5 "worked out a German Mass tone by tone with his musician": hymns lines 751-765 ("consult with him as to the character and the proper notation of the Eight Tones"; "he himself made the notes ... and sung them over to me to get my judgment thereon"). Fair.
- s6 "led his town in prayer through a drought": Table Talk lines 3152-3158 ("Luther called together the whole assembly into the church"). Supported.
- `claim_guards` "no birth date, no physical description": I found no physical description in the witt files searched (v1-v3, Table Talk, for "Mosellanus", "Kessler", "middle height", "his eyes"). The guard holds.

N6, non-blocking: `confidence.divergence_note` says Luther is "directly attested across nine of this library's own vendored sources". The body says the library has not vendored "his correspondence beyond the Albrecht letter and Walter's". Currie's Letters of Martin Luther is vendored and has a source record (witt.source.luther-letters-currie). Neither field is spoken, and the body stays because the record did not change. Fix when the record is next edited: "and in Luther's letters (Currie)".

## For the project lead

- Can editors' facts (later tellers) be voiced to answer a limit like "We know almost nothing else about him"? B1's fix uses one such fact, framed as later tellers.
- Should witt.source.luther-small-catechism carry Kidd No. 97 (the 1529 preface) as a locus? It is the founder's own testimony from the visitation. It is the best text this world has on the household-catechism reception question.
- New source records proposed by the fixers: The Burning of Friar Henry (v4); de Wette Theil 4 (Katharina's own Latin words); the v6 Bible prefaces (Ezekiel 1545).
- `dates.display` fields with false limits (Melanchthon, Speratus): may these be edited?
- The Walter letter's date "(1526)" in the Luther record's locus.

## For the build thread: same fault elsewhere

- witt.figure.luther: `divergence_note` and body (correspondence beyond Albrecht and Walter "not vendored"). The fixer noted this.
- witt.story.speratus-hymn-under-the-window: I did not open it. If it says nothing else is known of Speratus, the B1 passages apply.

## What was searched

- Each diff base..HEAD for the nine changed records, each record in the working tree, and each notes file.
- Brussels: hymns file lines 1740-1760; Currie lines 8288-8314, 9330-9364; Currie for "Kaiser", "Zutphen".
- Walter: hymns lines 736-800.
- Katharina: Table Talk lines 3138-3160, 3008-3016, 2826-2842, and every "wife", "Kate", "my wife" hit (lines 264-281 are Captain Bell's wife, not hers); Currie for "Katherine", "housewife".
- Melanchthon: AC lines 30-42, 1548-1570; Apology lines 95-101; Currie lines 6319, 13335, 13516, 13648, 13769; Table Talk lines 2746-2752, 3224-3229.
- Speratus: hymns lines 103-110, 683-693; Speratus in Currie, Table Talk, v1-v4, v6, hymns, Kidd; v6 lines 1878-1883, 3524-3534; Kidd lines 10064-10072, 11178-11215, 11558-11585.
- Household catechism: LC lines 45-56, 85-92, 239-244, 331-337, 4255-4268; Apology lines 6885-6903; "Strauss", "Kittelson", "Karant" in the witt files (only Jacob Strauss in Currie); Currie for "visitation", "visitors", and words for misery and ignorance; the Smith Small Catechism for "visit", "deplorable", "miserable"; Kidd table of contents lines 425-450, Kidd No. 97 lines 12175-12230.
- Justification: Apology lines 1078-1090, 1184-1212.
- Theses: v1 lines 465-492, 850-855, 1066-1080, 1086-1098, 1884-1900; Table Talk lines 98-104; Currie lines 3106-3113, 3398-3403, 3470-3560, 3668-3712; Currie for "theses", "propositions".
- Two governments: v6 lines 19618-19626, 19874-19886.
- Luther figure: v1 lines 1086-1098; v1-v3 and Table Talk for physical description words.
- Source records in records/witt/source/ for which vendored files they name.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
