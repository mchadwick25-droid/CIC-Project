# ijc full-read fix pass: independent review, round 1, part 14

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Repo `/home/claude/cic-project`, diff `09aa8fc1..2b2fa4e6`.

VERDICT: REVISE (1 blocking, 6 non-blocking; 0 dates to restore; 3 unchanged records read a second time)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.quote.he-deferred-it-in-the-hope | modern_lens_note 2 sentences; not_for line 3; divergence_note; 1 new sources entry; body removed; status provisional | Changes sound. Finding 4 (non-blocking). |
| ijc.quote.he-held-aloof-for-a-short-time | modern_lens_note 2 sentences; 1 new sources entry; body removed; status provisional | Pass. |
| ijc.quote.hymns-and-psalms-should-be-sung | modern_lens_note rewritten (6 sentences); 1 new sources entry; body removed; status provisional | Finding 1 (blocking), finding 2 (non-blocking). |
| ijc.quote.jerome-damasus-verses | use_note.means; not_for lines 2 and 3; modern_lens_note; body removed; status provisional | Changes sound. Finding 3 (non-blocking). |
| ijc.quote.leo-sinner-be-glad | not_for line 1; body removed; status provisional | Pass. |

Front matter on all five: no confidence mark raised; `use_note.status` set to provisional; bodies emptied (allowed for quote records); `means` one sentence each; `not_for` at most three lines; `text`, `speaker_or_author` and `license` untouched; every new `sources` entry carries `source_id`, `locus` and `license: public-domain`, the value every other ijc entry for that source carries. No duplicate entry. No new 8-word quoted span in a spoken field. No record-talk words in the changed sentences.

Source scope: the one new Augustine entry (hymns record, lines 13764-13766) lies inside Confessions IX.7 (chapter opens at line 13741, "Chapter VII.—Of the Church Hymns Instituted at Milan"; section 16 starts at line 13777). Inside the licensed "Book 9 ch. 7". No Book 8 or other-book citation was added in this set. The two new Socrates entries cite the Ecclesiastical History, whose source record states no narrower scope.

## Findings

### 1. ijc.quote.hymns-and-psalms-should-be-sung, `modern_lens_note`. BLOCKING
Words: "A world asked whether its practices came from the apostles has, in this one case, an honest and different answer. This one began at Milan, in 386, after the Eastern manner, and almost all congregations later copied it."

The fixer rightly cut "this one started in Milan" as contradicted, then kept the frame that sets Milan's beginning against apostolic origin. The new clause "after the Eastern manner" makes the frame worse, not better: it says the custom came from the East, and this world's own historian traces the Eastern custom of responsive hymn-singing back to the apostles' circle.
- Socrates, Ecclesiastical History VI.8, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 17764-17781: "We must now however make some allusion to the origin of this custom in the church of responsive singing. Ignatius third bishop of Antioch in Syria from the apostle Peter, who also had held intercourse with the apostles themselves, saw a vision of angels hymning in alternate chants the Holy Trinity. Accordingly he introduced the mode of singing he had observed in the vision into the Antiochian church; whence it was transmitted by tradition to all the other churches."
- Paulinus, Life of Ambrose 13, `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3622-3623: "At this time antiphons, hymns, and vigils began first to be practiced in the church of Milan." So Milan's singing included antiphons by this world's own account.

Augustine (IX.7, lines 13770-13772) supports only that Milan took up the singing at that time "after the manner of the Eastern Church". He says nothing for or against an apostolic origin. The "different answer" sentence is an added contrast link that a vendored text with a source record in this world undercuts.
Minimal fix (replace the last two sentences): "A world asked where its practices came from can, in this case, say when one came to Milan. It began there in 386, after the Eastern manner, and almost all congregations later copied it."

### 2. ijc.quote.hymns-and-psalms-should-be-sung, held claim "against imperial troops". NON-BLOCKING (over-removal)
Old words: "a congregation occupying its basilica against imperial troops". The notes hold it as "Not in Confessions IX.7" and add that Ambrose's letters "may tell of soldiers". Two vendored texts with source records in this world support it, each inside its record's scope:
- Ambrose, Epistle XX to Marcellina (licensed: "Ep. 20 (to Marcellina, the 386 basilica siege)"), `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 41559-41560: "Before day when I left the house the basilica was surrounded by soldiers."
- Paulinus, Life of Ambrose 13, `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 3613-3614: "even an army under arms was sent to guard the doors of the church".
The new words ("The faithful kept guard in their church, ready to die with their bishop") keep the danger, so the record is not misleading. It is thinner than it need be.
Minimal fix (optional): after "ready to die with their bishop", add "Soldiers surrounded the church." and add a `sources` entry for `ijc.source.ambrose-epistles`, Ep. XX, lines 41559-41560, with the license that source's other ijc entries carry.

### 3. ijc.quote.jerome-damasus-verses, `retrieval.retrieve_when`. NON-BLOCKING (consistency)
Words: "participant asks what a bishop did with the tombs of the martyrs" and "participant asks how Rome advanced its own standing". The removed body tied these triggers to "Damasus setting his own verses over the martyrs' tombs", which rests only on a modern editor's note and is held in this world. Jerome's notice (De Viris 103, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` lines 41382-41385) says nothing of tombs: "had a fine talent for making verses and published many brief works in heroic metre. He died in the reign of the Emperor Theodosius at the age of almost eighty." A tombs question that pulls this quote invites the voice to bridge the gap with the held claim. The `not_for` guard ("this notice names any inscription, object, or method of proof") limits the risk, so this is not blocking.
Minimal fix: replace the tombs trigger with "participant asks what Damasus of Rome was known for".

### 4. ijc.quote.he-deferred-it-in-the-hope, new `sources` entry (Socrates V.22). NON-BLOCKING
The kept sentence is "Deferring baptism was rational in a world that treated sin after baptism as very hard to undo." The new locus, Socrates V.22 lines 16521-16523, reads: "At Cæsarea of Cappadocia they exclude from communion those who have sinned after baptism as the Novatians do. The same discipline was practiced by the Macedonians in the Hellespont, and by the Quartodecimans in Asia." Socrates gives this as one local and sectarian discipline among many customs, not as the world's. The entry is true but weak for "a world". A stronger ground with a source record in this world is Nicaea Canon XI (`ijc.source.canons-nicaea`), `cic/texts/npnf214_*.xml` lines 4124-4131: those who fell, "if they heartily repent, shall pass three years among the hearers; for seven years they shall be prostrators; and for two years they shall communicate with the people in prayers, but without oblation."
Minimal fix (optional): add or swap in a locus for Nicaea Canon XI, lines 4124-4131.

The other changes in this record are sound: Eusebius IV.61 (lines 67760-67762) says only "now for the first time received the imposition of hands with prayer"; "catechumen" is the editor's endnote 3358 ("These words seem to prove that the emperor now first became a catechumen", line 67762). "common" was rightly held; I found no ijc passage that calls deferral common.

### 5. ijc.quote.julius-custom (unchanged), body. NON-BLOCKING (unvoiced)
Words: "The primacy claim's earliest surviving voice within this world's own window". A ranking and archivist wording ("surviving"). The body is not voiced, and `not_for` already guards "a claim that this is the earliest Roman primacy assertion ever made". Minimal fix: "Within this world's years, an early voice of the primacy claim."

### 6. ijc.quote.lactantius-dream (unchanged), body. NON-BLOCKING (unvoiced)
Words: "a dream, the night before, on the shields". Lactantius ch. XLIV (`cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml` line 10620) says only "Constantine was directed in a dream to cause the heavenly sign to be delineated on the shields of his soldiers, and so to proceed to battle." "The night before" is not in the passage. Minimal fix: "a dream before the battle, on the shields".

### 7. ijc.quote.leo-rome-apostles (unchanged), body. NON-BLOCKING (unvoiced)
Words: "is Rome's own answer to the charge that its claim is merely political". Sermon LXXXII ch. 1 (`cic/texts/npnf212_leo-great-gregory-great.xml` lines 20998-21003) answers no charge; it contrasts Rome's founding by Romulus, who "defiled thee with his brother's blood" (lines 20994-20996), with its founding by the apostles. The "charge" is an added link. Minimal fix: "sets the apostles' founding of Rome against its earthly founding and rule."

## Dates to restore

None. No AD year or span was removed or changed in this set. The fixers listed every date (he-deferred 337-340; he-held-aloof "a century after Nicaea" and 439-451; hymns "386", "a decade later" and 397-400; jerome 392-393; leo 440-451) and left each as it was. The diffs confirm it.

## Rulings on the fixers' unsettled items

- he-deferred-it-in-the-hope, dates (use_note.years 337-340): a dates question, not a spoken-sentence fault. Left for the project lead.
- he-held-aloof-for-a-short-time, dates (divergence_note "a century after Nicaea", years 439-451): left for the project lead.
- hymns-and-psalms-should-be-sung, dates ("in 386" in the spoken `modern_lens_note`, "the 386 vigil" in `means`, and others): rest on the editor's notes and standard chronology; Augustine gives no year. Stay under the dates rule. Left for the project lead.
- jerome-damasus-verses, possible new source record (Jerome's Apology against Rufinus II.20, npnf203 lines 53850-53860, for Jerome's work for Damasus): policy. Listed for the project lead below.
- jerome-damasus-verses, dates (392-393): left for the project lead.
- leo-sinner-be-glad, dates (440-451): left for the project lead.
- lactantius-dream (unchanged record), `modern_lens_note` quotes "the letter [Chi], with a perpendicular line drawn through it and turned round thus at the top" where the file prints "the letter Χ" (line 10620): FAIR. The brackets openly mark the one substitution and the rest matches word for word. If an exact span is wanted: "the letter Chi (Χ), with a perpendicular line drawn through it and turned round thus at the top".

## Second read of unchanged records

The list held three records, so I read all three sentence by sentence against their sources.
- ijc.quote.julius-custom: `text` matches Athanasius, Apology against the Arians 35 (`cic/texts/npnf204_athanasius-select-works-letters.xml` lines 23549-23552). `modern_rendering` faithful. `means` fair ("required" is a little stronger than "the custom has been", but the protest form carries it). `not_for` guards true. Body: finding 5.
- ijc.quote.lactantius-dream: `text` matches line 10620. `modern_rendering` faithful. `modern_lens_note` "is the Chi-Rho monogram" supported by "(ΧР)" in the same sentence. `means` supported. Body: finding 6.
- ijc.quote.leo-rome-apostles: `text` matches lines 20998-21003 with the edition's note stripped. `modern_lens_note` on 1 Peter 2:9 supported by the edition's own cross-reference (line 21000) and by Leo's own words in Sermon XXIV (lines 15279-15282, per the notes; not re-opened). `means` supported. Body: finding 7.

## Consistency

- The Damasus secretary claim and the tombs inscriptions were removed from ijc.quote.jerome-damasus-verses but stand elsewhere (see below).
- The apostolic-origin contrast in finding 1 is also told in ijc.dw.ancient-custom (changed in this pass, not in my set), `text`: "it was not Milan's own before then" (true), and `positions`: "We did not claim antiquity where memory refuted it". The same Socrates VI.8 passage bears on how that record frames the Eastern custom. Its reviewer should check it.

## For the build thread: same fault elsewhere

- ijc.figure.damasus, body line 55: "the epigraphic program (witnessed by Jerome, his own sometime secretary)". Both the secretary claim and the inscriptions are held in this world.
- ijc.quote.a-fine-talent-for-making-verses, `confidence.divergence_note`: "written c. 393 about a bishop he had served as secretary". Same unsupported specific.
- ijc.limit.jesus-to-you, `why_sources_cannot_answer`: "Leo''s own Nativity preaching comes closer than anything else in the record to a direct address ..." and "it is this world''s own closest approach to that question". The same ranking the leo-sinner-be-glad fixer removed, plus archivist wording ("in the record").
- ijc.source.jerome-de-viris, `author`: "sometime secretary to Damasus", and body line 37: "someone who worked in Damasus's own chancery". Source metadata, not voiced; listed for completeness.

## For the project lead

- Dates: every year and span named in the rulings above rests on an editor's note or standard dating and stays until you rule.
- Possible widening: a source record for Jerome's Apology against Rufinus (npnf203, from line 50868; II.20 at lines 53850-53860: "He had given me some papers about church affairs to get copied") would ground Jerome's work for Damasus. The notes also cite Rufinus on the adulteration of Origen's works (npnf203 lines 45585-45597).
- Possible widening raised by the he-deferred notes: Augustine, Confessions I.11, would speak to deferred baptism as a practice, but lies outside the Confessions source record's licensed "Book 9 ch. 7 and Book 8 ONLY". The fixer did not cite it, which is right.

## What was searched

- Brief and world file; both assignment lists; the five diffs `09aa8fc1..2b2fa4e6`; all eight records whole; the eight notes files.
- Source records' `work:` lines for augustine-confessions, socrates-he, eusebius-vita-constantini, jerome-de-viris, leo-sermons, ambrose-epistles, canons-nicaea, paulinus-vita-ambrosii.
- Passages read at the lines given: Eusebius VC IV.61 (npnf201 67747-67766); Socrates I.8 (npnf202 2968-2984), V.22 (16515-16525), VI.8 (17704-17781); Augustine Conf. IX.7 (npnf101 13741-13778); Jerome De Viris 103 (npnf203 41378-41387); Leo Sermon XXI (npnf212 14498-14512), Sermon LXXXII (20990-21004); Athanasius Apol. 35 (npnf204 23545-23553); Lactantius ch. XLIV (anf07 10612-10622); Ambrose Ep. XX (npnf210 41555-41585); Paulinus 13 (3612-3626); Nicaea Canon XI (npnf214 4122-4137).
- Greps: "soldiers" in npnf210; "antiphon" across `cic/texts/`; "closest approach", "secretary", "chancery", "began at Milan", "birthday" across `records/ijc/`; "heroic" with "hexameter" was taken from the notes and not re-run.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
