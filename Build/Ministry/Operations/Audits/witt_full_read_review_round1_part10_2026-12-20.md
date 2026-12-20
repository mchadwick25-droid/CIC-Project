# Witt full read: independent review, round 1, part 10 (term records: the Turk to worthy/unworthy)

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Read-only; this file is the only write.

VERDICT: REVISE. 6 blocking, 6 non-blocking. Dates to restore: 0.

The five changed records are sound in what the fixers rewrote. Every changed or added sentence I checked stands on the passage its notes give, and every quoted span matches. The blocking findings are elsewhere in the same records and in the three unchanged records I read again: the `senses.evidential` field still carries build talk ("Attested", "this build", "lexicon", "registers", "documented"), and in two records it states a limit that a vendored file contradicts.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| witt.term.the-turk | 1 guard line (`use_note.not_for`), status | Change sound. No finding on the change. |
| witt.term.the-two-governments | 1 sentence in `senses.informational` (split into 3), sources locus, status, body | Change sound in substance. Non-blocking wording points (findings 7, 8). Unchanged `senses.evidential` blocking (finding 2). |
| witt.term.the-word | `world_word`, 1 clause in `senses.informational`, `senses.personal`, sources loci, status, body | Changes sound. Unchanged `senses.evidential` blocking (finding 3). |
| witt.term.we-are-all-priests | `plain_meaning` 1 sentence, `senses.informational` 1 sentence, `senses.personal`, sources, status, body | Changes sound. Unchanged `senses.evidential` blocking (finding 4). |
| witt.term.what-does-this-mean | `plain_meaning`, `senses.informational`, `senses.evidential`, `quick_meaning`, sources, status, body | Changes sound. Non-blocking points (findings 9, 10). |

Front matter in all five: `use_note.status` is `provisional`; the body is empty; no confidence mark changed (no `confidence` line in any diff); `use_note.means` is one sentence; `not_for` has four lines or fewer. No AD year or span was removed or changed in any diff.

## Findings

### 1. BLOCKING. witt.term.transubstantiation, `senses.evidential` (unchanged record, second read)

Words: "A single work, single register -- the weakest evidentiary base of any term in our lexicon."

Three faults. It is build talk in a spoken field ("evidentiary base", "lexicon", "register"). It is a ranking against every other term that no text can support. And "a single work" is a false limit. The world's vendored Kidd file, which this world's source records name (witt.source.leo-bull-exsurge-domine, witt.source.peace-of-augsburg-1555), holds the Wittenberg Concord. `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt`, line 18198: "The Concord of Wittenberg, 29 May 1536." Lines 18200-18201: "Concordia inter Doctores Wittebergenses et Doctores civitatum Imperii in Germania superiori." Line 18208: "Et quanquam negant fieri transubstantiationem". The fixer's own note also points to Apology X (`cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 4747-4754) as bearing on the subject. The Concord has no source record of its own in this world.

Minimal fix: "Our founder calls it a monstrous word in his book on the captivity of the Church." If the build thread adds a source record for the Concord, it may add: "The concord made at Wittenberg with the doctors of the upper German cities also denies it." The divergence note ("Documented at a single work") is not spoken but should follow.

### 2. BLOCKING. witt.term.the-two-governments, `senses.evidential` (unchanged sentence)

Words: "Attested at both voices; the treatise's own main part on the limits of obedience remains unread by this build, disclosed as a real gap."

Build talk ("Attested", "this build", "disclosed as a real gap") in a spoken field. It is also a false limit. The treatise's second part is in the world's vendored file. `cic/texts/luther_works-v3-selected_various1930.txt`, lines 13133-13134: "PART TWO / How Far Secular Authority Extends". Line 11755-11756 (the editor's introduction): "The main line of discussion is contained in the second part. This takes up the question, in how far secular authority should be obeyed." Read by a participant, "remains unread" says our own people never read their founder's main argument.

Minimal fix: "Our founder teaches it in his book on secular authority, and our confession teaches it before the Emperor."

### 3. BLOCKING. witt.term.the-word, `senses.evidential` (unchanged sentence)

Words: "The best-attested word in our whole lexicon, in six of eight registers we speak in; the two absent are named rather than papered over."

Build talk ("best-attested", "lexicon", "registers") and a ranking over every other term that no vendored text can carry. "The two absent are named" points to nothing the voice holds.

Minimal fix: "Our founder speaks of it in his treatises, his sermons, his catechisms and his hymns, and our confession speaks of it too." Support: Christian Liberty, `cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt`, lines 11678-11680; Second Wittenberg Sermon, same file, lines 14917-14918; Large Catechism, `cic/texts/luther_large-catechism_bente-dau1921.txt`, lines 3861-3864; Hymn XXVI, `cic/texts/luther_hymns_bacon-allen.txt`, line 3695; Augsburg Confession XXVIII, `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt`, lines 1287-1290.

### 4. BLOCKING. witt.term.we-are-all-priests, `senses.evidential` (unchanged sentence)

Words: "Weighted to Luther for the exact formula 'we are all priests'; the Apology attests the same substance in its own sacrifice argument."

Build talk ("Weighted to Luther", "attests") in a spoken field. The content is fair: "if we are all priests" is Luther's (`luther_works-v2-selected_jacobs-spaeth1916.txt`, line 2412), and the Apology cites "An holy priesthood, to offer up spiritual sacrifices" (`melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 8720-8721).

Minimal fix: "The words 'we are all priests' are our founder's. Our Apology says the same when it speaks of 'an holy priesthood, to offer up spiritual sacrifices.'"

### 5. BLOCKING. witt.term.the-mass, `senses.evidential` and `senses.translational` (unchanged record, second read)

Words: evidential "Attested across three periods and, where the pace differs, both voices -- the doctrine unchanged, its public form documented as changing." Translational "one doctrine, a documented change of public form."

Record talk ("Attested", "documented") in spoken fields. The content is supported (see the second read below).

Minimal fix: evidential "Our founder speaks of it before the sermons, in the sermons and again later, and our confession speaks of it too. The teaching stays the same. The way we hold the service changes." Translational: replace "a documented change of public form" with "and a change in how we held it in public."

### 6. BLOCKING. witt.term.to-have-a-god-is-to-trust, `senses.evidential` (unchanged record, second read)

Words: "Luther-only, cross-register, confirmed -- the confession echoes the same logic once, but not this definition."

Build talk ("cross-register, confirmed") in a spoken field. The limit "Luther-only" holds: I searched every vendored file the world names for "to have a God", "make both God and an idol" and "first commandment"; the definition is only in the Large Catechism (lines 407-415). "The confession echoes the same logic once" I could not tie to one passage.

Minimal fix: "Our founder gives this definition in our large catechism, where he explains the first commandment."

### 7. NON-BLOCKING. witt.term.the-two-governments, `senses.informational` (changed sentence)

Words: "The Word has its own limit as well: 'we have the jus verbi, but not the executio.' We preach, and leave the outcome to God."

The quote and division are right: Second Sermon (heading line 14827), `luther_works-v2-selected_jacobs-spaeth1916.txt`, lines 14864-14866: "We have the _jus verbi_[4], but not the _executio_[5]; we should preach the Word, but the consequences must be let to God's own good pleasure." But in the passage the limit is on the preacher, not on the Word. Lines 14856-14857 say "His word should do the work alone, without our work." witt.term.the-word, in this same set, uses the same quote to say the Word "acts, on its own." The two records now pull the quote two ways. This wording came over from the old sentence ("the Word's own limit"), so it is not new, but the fixer kept it.

Minimal fix: "Our preaching has its own limit as well: 'we have the jus verbi, but not the executio.' We preach, and leave the outcome to God."

### 8. NON-BLOCKING. witt.term.the-two-governments, `senses.informational` (changed sentence)

Words: "Our founder also says a right reform should first have obtained the aid of the authorities."

First Sermon (heading line 14634), same file, lines 14759-14766: "all those have erred who have consented and helped to abolish the mass--in itself a good undertaking, but not accomplished in an orderly way ... If, beforehand, you had called upon God in earnest prayer, and had obtained the aid of the authorities, one could be certain that it had come from God." The passage is about the change in the mass. "A right reform" widens it a little and drops the prayer he names first. Fair, but closer is better. witt.gravity.two-governments (line 114) already tells it with the prayer.

Minimal fix: "Our founder also says the change in the mass should first have come with earnest prayer and the aid of the authorities."

### 9. NON-BLOCKING. witt.term.what-does-this-mean, `senses.evidential` (changed sentence)

Words: "Our German order of service already asks it of children and servants at home: what each part means and how they understand it."

The passage is right: `cic/texts/luther_works-v6-selected_various1932.txt`, lines 8775-8780: "repeated or read aloud evenings and mornings in the homes for the children and the servants ... with each part they should be asked questions and give answer, what each part means and how they understand it"; line 8794: "What does this mean: Thy Name be hallowed?" But "already" sets the order of service before the catechism. That order rests only on the editor's heading "1526" (line 8562). Under this pass's dates rule, that ordering should not be newly voiced.

Minimal fix: drop "already": "Our German order of service also asks it of children and servants at home: what each part means and how they understand it."

### 10. NON-BLOCKING. witt.term.what-does-this-mean, `sources` locus and `confidence.divergence_note` (not spoken)

The Large Catechism locus still reads "the father's staged question ('My dear, what sort of a God have you?' ...)". The fixer's own change 2 found, rightly, that no father is named there (`luther_large-catechism_bente-dau1921.txt`, lines 2605-2606: "As if you were to ask a little child: My dear, what sort of a God have you?"). The divergence note still says "Luther-only, single register (catechesis)" after the fixer added the German Mass. Neither is spoken.

Minimal fix: locus "the Large Catechism, the question put as if to a little child". Divergence note: drop "single register (catechesis)".

### 11. NON-BLOCKING. witt.term.to-have-a-god-is-to-trust, `plain_meaning` (unchanged record, second read)

Words: "Whatever the heart clings to for help, that is its true god."

The text says "That now, I say, upon which you set your heart and put your trust is properly your god" (`luther_large-catechism_bente-dau1921.txt`, lines 415-416). The same passage keeps "true" for the true God: "if your trust be false and wrong, then you have not the true God" (lines 412-413). "Its true god" can be heard as saying an idol is a true god.

Minimal fix: "Whatever the heart clings to for help, that is really its god."

### 12. NON-BLOCKING. witt.term.the-mass, `senses.informational` (unchanged record, second read)

Words: "''private Masses were discontinued.''" The vendored text reads "Private Masses were discontinued among us" (`melanchthon_augsburg-confession_anon-pg275.txt`, line 816). One capital letter differs. The fixer flagged it and left it.

Minimal fix: "''Private Masses were discontinued.''"

## Dates to restore

None. No AD year or span was removed or changed in the five diffs. Dates left in place and noted by fixers: witt.term.what-does-this-mean `use_note.years` 1529 to 1529; witt.term.the-mass "In 1522" and "By 1530"; witt.term.transubstantiation `use_note.years` 1520 to 1520. All stand as before.

## Rulings on the fixers' unsettled items

- witt.term.the-turk: whether the voice should say, when asked, that our founder set the Turk beside the devil. Not a spoken sentence; policy. Moved to "For the project lead". For the record, the lines exist: Table Talk, `luther_table-talk_bell1886.txt`, line 1791, "neither is the devil idle, with Turk and Pope"; Currie letters, `luther_letters-of-martin-luther_currie1908.txt`, lines 21405-21406, "For the devil never sleeps, and the Turk never fails to use an opportunity".
- witt.term.the-two-governments, `senses.evidential` "remains unread by this build": CONTRADICTED. Part Two is in `luther_works-v3-selected_various1930.txt`, lines 13133-13134. Rewording in finding 2.
- witt.term.the-word, `senses.evidential` "six of eight registers", "best-attested word in our whole lexicon": UNSUPPORTED as a spoken claim (build talk and a ranking no text carries). Rewording in finding 3. The divergence note carries the same words but is not spoken.
- witt.term.what-does-this-mean, years 1529 to 1529 and the German Mass: policy (dates rule). Moved to "For the project lead".
- witt.term.what-does-this-mean, divergence note "single register": not spoken; non-blocking (finding 10).
- witt.term.transubstantiation, `senses.evidential` process claim: CONTRADICTED in its limit "A single work" (Wittenberg Concord, Kidd lines 18198-18208) and UNSUPPORTED in its ranking. Rewording in finding 1.
- witt.term.the-mass, quote case "private Masses": a one-letter quote mismatch; fix in finding 12. Dates "In 1522", "By 1530": policy, left.
- witt.term.to-have-a-god-is-to-trust, `senses.evidential` process statement: UNSUPPORTED as spoken (build talk); "Luther-only" itself holds. Rewording in finding 6.

## Second read of unchanged records

I read these three sentence by sentence: witt.term.transubstantiation, witt.term.the-mass, witt.term.to-have-a-god-is-to-trust. I chose them for a limit and a ranking (transubstantiation), voiced dates and a causal chain (the mass), and a causal "follows from" claim (to have a god).

- witt.term.transubstantiation. Babylonian Captivity, `luther_works-v2-selected_jacobs-spaeth1916.txt`: "a monstrous word for a monstrous idea" (lines 7104-7105); heated iron (lines 7121-7123); "believe with a simple faith that Christ's body and blood are truly contained in whatever is there" (lines 7146-7148); "I permit other men to follow the other opinion ... only let them not press us to accept their opinions as articles of faith" (lines 7221-7224). `plain_meaning`, `informational`, `personal`, `translational`, `quick_meaning` and `use_note.means` are supported or fair. `evidential` fails (finding 1). The body still carries the old build note; the record was not changed, so that is not a finding in this pass.
- witt.term.the-mass. Babylonian Captivity lines 7228-7231 and 7320-7321; Second Sermon lines 14846-14853, 14893 and 14917-14918; AC XXIV lines 787-790 and 816; Apology XXIV lines 8641-8642 and 8671-8673. All quotes match except the one capital letter (finding 12). The "but ... so 'I let it live'" link is fair: lines 14891-14893 set "leave it in God's hands" and "I let it live in God's name" side by side, and line 14917 gives the reason the Word must act. `personal` "refusing to force a right reform ahead of the Word" is fair from lines 14759-14761. Dates left per the rule. `evidential` and `translational` carry record talk (finding 5).
- witt.term.to-have-a-god-is-to-trust. Large Catechism lines 407-416, 430-433, 486-488, 557-564, 674-680; Small Catechism line 59; Table Talk line 2401. The `personal` causal claim "Every commandment after the first follows from this one being kept" is supported by Large Catechism lines 678-680: "where the heart is rightly disposed toward God and this commandment is observed, all the others follow." Findings 6 and 11.

Seen in passing, not read in full: `senses.evidential` in witt.term.the-keys ("Attested across the founder's polemics"), witt.term.the-sword ("Attested in the founder's own treatises"), witt.term.vows ("Attested at the confession and the Apology XXVII, read entire this pass; the book Melanchthon reiterates on this subject is itself not in our library") and witt.term.worthy-unworthy ("Attested at both catechisms") carry the same build talk. The vows line also speaks of "our library" (De votis monasticis is unvendored per witt.source.luther-de-votis-monasticis, so the limit is true of the build, but it is spoken as the world's own). These want the same plain rewording.

## Consistency

- The jus verbi quote is read two ways in this set: as the Word's limit (witt.term.the-two-governments) and as proof the Word acts alone (witt.term.the-word). Finding 7.
- "A father is a priest in his own house": witt.term.we-are-all-priests now says "A father teaches the faith in his own home", supported by `luther_large-catechism_bente-dau1921.txt`, lines 241-244 ("it is the duty of every father of a family to question and examine his children and servants") and the Small Catechism headings (`luther_small-catechism_smith1994.txt`, line 51 and others). I searched every vendored file the world names for priest or bishop near house, home, household or family, and the German file for "Hausvater" and "Bischof" near "Haus"; nothing calls the father a priest. Consistent with the fixer.
- witt.term.what-does-this-mean now says a father puts the question to his household, and the large catechism question is "as if one asked a little child". That matches the Small Catechism headings and Large Catechism lines 2605-2606.
- No other matter from the brief's list (Marburg, martyr accounts, the matron of Eisleben, the Confutation, the visitation) appears in my twelve records.

## For the build thread: same fault elsewhere

- witt.demo.who-held-authority, `sources` locus for witt.term.we-are-all-priests (line 16): "the father a priest in his house". The term record no longer says this, and no vendored text does.
- `senses.evidential` build talk ("Attested", "read entire this pass", "our library") in witt.term.the-keys, witt.term.the-sword, witt.term.vows, witt.term.worthy-unworthy (above).

## For the project lead

- witt.term.the-turk: should the voice, when asked, say that our founder set the Turk beside the devil (Table Talk line 1791; Currie lines 21405-21406)? The guard keeps it from calling whole peoples the devil's instruments; the narrower question is open.
- witt.term.what-does-this-mean: should `use_note.years` widen from 1529 now that the German Mass shows the same question? The earlier date rests on the editor's heading "1526".
- witt.term.transubstantiation: should the record take in the Wittenberg Concord (Kidd, in-window, no source record of its own), and widen `use_note.years` past 1520?
- `senses.translational` uses "modern" in witt.term.the-turk ("in the modern sense") and witt.term.the-two-governments ("as moderns do"). By schema this field is the today-versus-world bridge (`engine/m1/gates.py`, lines 350-353) and shows on the card page; the horizon gate does not read it. Whether "modern" is allowed there is a policy call. If not: "as people hear it now" and "as later people do".

## What was searched

- Diffs of the five changed records between base and HEAD; each record read whole; each fixer note read whole.
- Every passage the notes cite, opened at the lines given: `luther_works-v2-selected_jacobs-spaeth1916.txt` (sermon headings 14634, 14827; lines 14750-14770, 14836-14870, 14884-14896, 14910-14936; Christian Nobility 2174-2258, 2389, 2412-2416; Christian Liberty 11676-11682; Babylonian Captivity 7100-7150, 7215-7232, 7318-7323, 7558-7566, 7830-7842); `luther_large-catechism_bente-dau1921.txt` (139-148, 238-246, 328-334, 380-388, 405-416, 428-434, 484-489, 555-565, 578-586, 674-682, 2600-2610, 2795-2803, 3859-3865); `luther_small-catechism_smith1994.txt` (every heading and every "What does this mean?", 22 in all); `luther_works-v6-selected_various1932.txt` (8555-8565, 8758-8802); `melanchthon_augsburg-confession_anon-pg275.txt` (380-386, 780-792, 812-818, 1280-1292); `melanchthon_apology-augsburg-confession_bente-dau1921.txt` (8636-8644, 8668-8674, 8712-8726); `luther_table-talk_bell1886.txt` (1789-1792, 2401); `luther_letters-of-martin-luther_currie1908.txt` (21400-21410, 22144-22148); `luther_hymns_bacon-allen.txt` (1798-1801, 3690-3697); `luther_works-v3-selected_various1930.txt` (11755-11756, 13133-13134).
- Searches across every vendored file this world's source records name (luther_works v1, v2, v3, v4, v6; both catechisms; Augsburg Confession; Apology; Currie letters; Table Talk; hymns; Bondage of the Will; Kidd 1911; Corpus Reformatorum v27; Weimar Bd 30.3): "transubstantia" (hits only in v1 editor matter, v2 Babylonian Captivity and notes, and Kidd 4998, 18208, 20251); "devil" with "Turk"; priest or bishop near house, home, household, family; "Hausvater", "Bischof" near "Haus"; "first commandment", "to have a God", "make both God and an idol"; "simple-minded"; "given to Peter alone"; "silly prattle"; Secular Authority's Part Two.
- Source records: witt.source.luther-formula-missae (edition covers the German Mass in v6), witt.source.luther-von-den-juden-und-ihren-l (unvendored), witt.source.luther-de-votis-monasticis (unvendored); which source records name Kidd.
- The horizon gate's own rules (`engine/m1/horizon.py`, `engine/m1/gates.py`, `engine/m1/data/horizon_definition.yaml`), run read-only on my twelve records. It reads only `plain_meaning`, `quick_meaning` and `use_note.means` for terms and found nothing in them; the `senses` findings above come from the brief's rule that `senses.evidential` is spoken.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
