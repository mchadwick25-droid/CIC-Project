# syr full-read fix pass: independent review, round 1, part 13 (quote records)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`. Set: the eight changed ids in `syr_RS12_changed.txt` and the nine unchanged ids in `syr_RS12_unchanged.txt`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 4 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| syr.quote.a-pearl-upon-the-palm | 1 (`modern_lens_note`), body cut, status | Pass |
| syr.quote.as-a-stonecutter-i-have-brought-stones | 1 into 2 (`modern_lens_note`), body cut, status | Pass |
| syr.quote.chronicle-flood-line | 1 guard (`not_for[2]`), body cut, status | Pass |
| syr.quote.on-a-certain-day-a-pearl | 3 into 4 (`modern_lens_note`), body cut, status | Pass; see finding 2 |
| syr.quote.pearl-mysteries | 2 into 4 (`modern_lens_note`), body cut, status | Pass; see finding 4 |
| syr.quote.permitted-to-erect-churches | 1 (`modern_lens_note`), body cut, status | Pass |
| syr.quote.tatian-barbaric-writings | 1 into 2 (`modern_lens_note`), body cut, status | Pass; see finding 3 |
| syr.quote.the-blasphemy-of-madmen | 3 into 5 (`modern_lens_note`), body cut, status | Pass; see finding 1 |

Protected fields: I loaded the front matter at base and at HEAD for all seventeen records and compared `text`, `speaker_or_author`, `license`, `confidence`, `modern_rendering` and `sources`. None changed in any of the seventeen. No confidence mark was raised. `use_note.status` is `provisional` on all eight changed records. All eight changed bodies are now empty. `use_note.means` is one sentence in each. `not_for` has at most four lines in each. No record-talk word appears in a changed spoken field. `modern_lens_note` is not a spoken field for quote records (`engine/m1/spoken_fields.py`, lines 117-122 list only `modern_rendering`, `text`, `speaker_or_author`, `sources`; `use_note.means` is shared at line 178), so its words "modern reader" are not a gate failure.

## Checks on each change

- a-pearl-upon-the-palm. New: "He is saying that one thing, looked at closely, can fill him in place of books and their explanations." Source npnf213, lines 21822-21825: "so does this pearl fill me in the place of books, and the reading thereof, and the explanations thereof." The quoted span in the field matches exactly. The old ranking "more than commentary on many" is gone, and nothing new is added. Supported.
- as-a-stonecutter. New: "\"Wrangling\" is quarrelsome dispute, and he says it cannot build anything up. He sets it against inquiry, which he commands." Source npnf213, lines 27086-27090: "hear thou these things from me without wrangling, and enquire concerning them with brethren who are apt for persuasion ... For wrangling cannot edify." Supported. The removed motive "for its own sake" is not in the passage; removal warranted.
- chronicle-flood-line. Removed the reason "since an interpolation dispute exists". I searched `cic/texts/chronicle-of-edessa_cowper.txt` for "interpol", "spurious", "genuine", "authentic". The only hit (line 368) is Cowper's note that "There had long been Christians in Edessa, as authentic records prove", which does not state a dispute. No vendored text states it. Removal warranted; the guard itself stays.
- on-a-certain-day-a-pearl. New four sentences. Source npnf213, lines 21798-21801: "I put it, my brethren, upon the palm of my hand, that I might examine it: I went to look at it on one side, and it proved faces on all sides. I found out that the Son was incomprehensible, since He is wholly Light." "Only then does he say ... since he is wholly Light" keeps the hymn's own reason and order. "The image carries the teaching" is fair on lines 21815-21825 ("types vocal without tongues ... fill me in the place of books"). "Turns the pearl in his hand" is a light paraphrase of "upon the palm of my hand ... I went to look at it on one side"; fair. The removed causal link (faces cause the conclusion) and the removed claim about what Ephrem "already held" are not in the passage; removal warranted.
- pearl-mysteries. New: "He sees mysteries in the pearl, and it becomes a fountain he drinks from. Later in the same hymn he calls what he finds there types that speak without tongues." Sources npnf213, lines 21794-21797 ("I saw in it mysteries ... it became a fountain, and I drank out of it") and line 21815 ("types vocal without tongues"). Supported. The held words "the pearl itself participates in ... the hidden truth it carries": I searched The Pearl I-VII in npnf213 for "partak", "particip", "share"; the hymns say what Ephrem saw in the pearl, not that it participates. Removal warranted, and the record id is gone from the field.
- permitted-to-erect-churches. New: "a mass execution of the magi, the Persian priestly tribe". Sources npnf202, lines 19172-19174 (Socrates VII.8: "the tribe of the magi should be decimated") and lines 28873-28876 (Sozomen II.9: "the Magi, who as a priestly tribe had from the beginning ... acted as the guardians of the Persian religion"). Supported. The council claim left in place checks against the Synodicon, lines 16155 ("En la 11° année du règne de Yezdegerd") and 16503 ("l'évêque Mar Marouta").
- tatian-barbaric-writings. New: "Tatian is a trained rhetorician, as he says himself. Among the things he says won him over was the plainness of these writings, which lacked the polish he had been taught." Sources anf02, lines 7249-7251 ("I have followed rhetoric, like yourselves") and lines 6974-6978 (five reasons: "the unpretending cast of the language, the inartificial character of the writers, the foreknowledge ... the excellent quality of the precepts, and the declaration of the government of the universe as centred in one Being"). Supported; the old sentence made one of five reasons the cause.
- the-blasphemy-of-madmen. New five sentences. Source `ephraim_prose-refutations_mitchell1912-1921.txt`, line 358: "by means of what is considered blasphemous, though it is not blasphemous, the blasphemy of madmen may perchance be refuted. For one cannot bring into the way a man who is walking outside of the way ... unless one goes a little from the way after him into the wilderness." "Ephrem knows how this sounds" stands on "considered blasphemous, though it is not". "In these discourses, Mani, Marcion and Bardaisan speak only in the lines Ephrem chose to quote" is true of a work by Ephrem; the file's preface (line 64) names discourses "against Mani, Marcion, and Bardaisan". "Bardaisan's teaching can also be heard in a dialogue that his disciple Philip wrote down": anf08, line 68879, "my son Philip,” said he to me" (the narrator is Philip), with source record `syr.source.bardaisan-book-of-laws` ("author: Philip, disciple of Bardaisan"). Fair, and it matches `syr.quote.blc-one-name`. The removed false limit ("Bardaisan's own books ... did not survive"; "the losers are now reconstructed from the sentences their opponent chose to quote") is contradicted by anf08, lines 67898-69032, and by Eusebius IV.30, npnf201, lines 26634-26642 ("committed them to writing in his own language"). Removal warranted. The removed universal "This world met disagreement with refutation rather than with courts or force" has no passage; removal warranted, and the `not_for` guard still covers it.

## Findings

1. NON-BLOCKING. syr.quote.the-blasphemy-of-madmen, `confidence.divergence_note` (unvoiced, unchanged): "Ephrem's opponents - Mani, Marcion, Bardaisan - are quoted only by him." After this pass the record contradicts itself: its `modern_lens_note` now says "Bardaisan's teaching can also be heard in a dialogue that his disciple Philip wrote down." The vendored Book of the Laws, anf08, lines 67898-69032, has Bardesan as speaker ("my son Philip,” said he to me", line 68879), with a source record in this world. Minimal fix: "In this work, Mani, Marcion and Bardaisan are quoted only by Ephrem. Bardaisan's teaching is also heard in the dialogue his disciple Philip wrote down." The fixer flagged this and left it; it is in an unvoiced field, so it does not block.
2. NON-BLOCKING. syr.quote.on-a-certain-day-a-pearl, `confidence.divergence_note` (unvoiced, unchanged): "the argument is carried by the image rather than stated beside it". The hymn states its conclusion outright at npnf213, lines 21800-21801: "I found out that the Son was incomprehensible, since He is wholly Light." The new `modern_lens_note` says this too, so the record now disagrees with itself. Minimal fix: "The argument moves through the image, and then the hymn states its conclusion."
3. NON-BLOCKING. syr.quote.tatian-barbaric-writings, body cut. The removed body disclosed that the quote starts mid-sentence and drops the dash before it. The file reads "evil,—retiring by myself" (anf02, line 6970); the record's `text` reads "Retiring by myself". The fixer reported this and did not fix it (correct, since `text` is protected). With the body gone and `divergence_note: null`, nothing in the record now says the start was cut and capitalized. Minimal fix: put one sentence in `confidence.divergence_note`: "The quote begins mid-sentence in ch. XXIX; the capital R and the dropped dash are not in the edition."
4. NON-BLOCKING. Consistency across the three Pearl quotes (unchanged spoken field). `syr.quote.pearl-mysteries` `modern_rendering` reads "In it I saw the mysteries of the Kingdom - pictures and signs of the Majesty ... I drank the mysteries of the Son." The two other records on the same lines read "In it I saw mysteries of the Kingdom, likenesses and symbols of the Majesty ... I drank mysteries of the Son." The source has no article: "mysteries pertaining to the Kingdom; semblances and types of the Majesty ... mysteries of the Son" (npnf213, lines 21794-21797). The field also uses a dash as punctuation. Not in this pass's diff. Minimal fix: use the shared wording from `syr.quote.a-pearl-upon-the-palm`.

No blocking finding. No over-removal: every held claim was searched against the vendored files with source records in this world, and none supports it.

## Dates to restore

None. The diff changes no AD year or span in any of the eight records. The only removed words with a date-like ring ("since an interpolation dispute exists") are not a date.

## Rulings on the fixers' unsettled items

- as-a-stonecutter, "written in 337" and `years` 337: policy (editor's endnote, npnf213 line 28561, "in the years 337 and 344, a.d.", converting Aphrahat's "six hundred and forty-eighth year", line 28556). Under "For the project lead". The unvoiced "in Persian territory": fair, on Aphrahat's "the thirty-fifth year of the Persian King" (line 28561).
- chronicle-flood-line, `years` 201: policy. Note that the vendored editor's note gives a different year: Cowper, line 368, "513 (A.D. 202)". Under "For the project lead".
- on-a-certain-day-a-pearl, `years` 340-373: policy. Its `divergence_note`: contradicted by lines 21800-21801; see finding 2.
- pearl-mysteries, `years` 340-373: policy.
- permitted-to-erect-churches, `years` 399-410 and "a few years later": policy (Chabot's note, Synodicon line 16427, "Yezdegerd (399)").
- tatian-barbaric-writings, "Tatian wrote before 200" and `years` 160-180: policy. The capital "Retiring": see finding 3.
- the-blasphemy-of-madmen, `divergence_note` "quoted only by him": contradicted for Bardaisan by anf08, lines 67898-69032; see finding 1. `years` 340-373: policy.

## Second read of unchanged records

I read three: syr.quote.theodoret-gnats, syr.quote.symeon-and-usthazanes, syr.quote.aphrahat-persecuted-litany.

- theodoret-gnats. `text` matches npnf203, lines 11174-11175. `use_note.means` "asked to curse the besieging Persians, called down no other curse than mosquitoes and gnats": lines 11171-11175, "besought the divine Jacobus to mount the wall to see the barbarians and to let fly at them the darts of his curse ... he discharged no other curse than to that mosquitoes and gnats might be sent forth upon them". Supported. "About a century later" and the siege years are standard dating; policy. No finding.
- aphrahat-persecuted-litany. `text` matches npnf213, lines 27954-27958. `not_for` "runs on through David to Jesus": line 27961 "David also was persecuted", and sec. 23 opens with Jesus (line 27980). `use_note.means` "during the Persian persecution": sec. 23, lines 27989-27990, "And also in our days these things happened to us also". Fair. No finding.
- symeon-and-usthazanes. `text` and `use_note.means` supported by npnf202, lines 28873-28877. One NON-BLOCKING item in the unvoiced `modern_lens_note`: "For a world living under Persian rule rather than Roman, being organized was itself the danger - which is the opposite of the imperial-church story a reader may be carrying over from the West." Sozomen gives growth in number, church forming and clergy (lines 28873-28877), then the Jews' charge that Symeon was "a friend of the Cæsar of the Romans" (lines 28883-28888). "Itself the danger" narrows several causes to one, and "the opposite of the imperial-church story" adds a contrast no passage makes. Both are Stretch classes, in a field the voice does not speak. Minimal fix: "Under Persian rule, a growing church with its own clergy angered the Magi, and the charge of friendship with Rome turned the king against its bishop."

## For the project lead

- AD years resting on editors' notes in these records (337, 344, 201, 340-373, 399-410, 160-180, 338-350) stay as they were, pending your ruling.
- chronicle-flood-line: the record's year 201 and the vendored editor's "A.D. 202" (Cowper, line 368) differ. Which one stands is part of the same dates question.
- Unvoiced fields (`divergence_note`) now disagree with the corrected lens notes in two records (findings 1 and 2). Whether unvoiced fields must meet the same standard is a policy question.
- Quote bodies: all eight changed quote bodies were emptied. The fixer says the quote checker resolves the vendored file from the source record's `edition` field and the records gate passes. I did not run the gate.

## For the build thread: same fault elsewhere

- syr.story.edessa-flood-201, `narrative_tier_justification` (not a spoken field): "carries a real named scholarly dispute (Bauer''s interpolation argument vs Barnard''s rebuttal)". The same dispute the fixer removed from the chronicle quote's guard rests on no vendored text. It also names later scholars.

## What was searched

- `git diff` base to HEAD for each changed record; whole records read at HEAD; fixer notes read for all eight changed records and the three second-read records.
- npnf213 lines 21790-21830 (The Pearl I), 27066-27095 (Dem X sec. 9), 27950-27992 (Dem XXI sec. 22-23), 28550-28565 (Dem XXII sec. 25 and endnote); The Pearl I-VII for "partak", "particip", "share".
- npnf202 lines 19148-19178 (Socrates VII.8), 28870-28892 (Sozomen II.9).
- anf02 lines 6964-6982 (Tatian XXIX), 7244-7253 (Tatian XXXV).
- anf08 lines 67845-67966, 68094-68102, 68875-68882 (Book of the Laws); "Philip" across that work.
- npnf201 lines 26630-26645 (Eusebius IV.30).
- `ephraim_prose-refutations_mitchell1912-1921.txt` line 358, preface headings; counts of "Bardai/Bardesan", "Marcion", "Mani".
- `chronicle-of-edessa_cowper.txt` lines 45-62 and 368; searched "interpol", "spurious", "genuine", "authentic".
- Synodicon (Chabot) lines 16082, 16155, 16229, 16427, 16503.
- npnf203 lines 11160-11180 (Theodoret II.26).
- `records/syr/` for "interpol" and "Philip"; `records/syr/source/` for Book of the Laws and Eusebius source records.
- `engine/m1/spoken_fields.py` and `engine/m1/gates.py` (horizon gate) for which quote fields are spoken.
- A read-only front-matter comparison, base against HEAD, of all seventeen records.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
