# Review: ijc full-read fix pass, round 1, part 16

Reviewer: independent Opus review, round 1

Repo: `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`.
Set: 4 changed quote records, 4 unchanged quote records.

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed or added (spoken fields, use_note, sources) | Result |
|---|---|---|
| ijc.quote.sin-is-not-done-away-but-by-tears | 6 in `modern_lens_note`, 1 `not_for` line, 1 new `sources` entry | Pass, 1 non-blocking (finding 5) |
| ijc.quote.the-reading-of-all-the-documents | 3 in `modern_lens_note`, 1 new `sources` entry | Pass, 2 non-blocking (findings 2, 3) |
| ijc.quote.the-rewards-of-virginity-the-merits-of-widowhood | 4 in `modern_lens_note`, `use_note.means` | Pass |
| ijc.quote.the-rudiments-of-the-creed | 5 in `modern_lens_note`, 1 new `sources` entry | REVISE, 1 blocking (finding 1), 1 non-blocking (finding 4) |

Front matter in all four: no confidence mark raised; `use_note.status` set to provisional; body emptied (allowed for quote records); `use_note.means` one sentence; `not_for` at most three lines; `text`, `speaker_or_author` and `license` unchanged in the diff; new `sources` entries carry `source_id`, `locus` and `license: public-domain`, the same license the existing entry for the same source carries. The quoted lines stay first in the first locus in each. No new quoted span of 8 or more words was added (the two 8-word spans in the rudiments note, "every one who is to be born again" and "the length and breadth of the Holy Scriptures", were already there at base). No "modern", modern scholar's name, year after 452, "scholars", or archivist wording in any changed spoken sentence. No `ijc.source.auxentius-letter-ulfila` entry touched.

## Findings

### 1. BLOCKING. ijc.quote.the-rudiments-of-the-creed, `sources`, second entry: new locus clause cites a letter outside the source record's scope

Words: "...; Letter XVI (being born again joined to baptism; lines 4136-4141)"

Scope: `records/ijc/source/ijc.source.leo-letters.md` line 17, `work:` "Letters - esp. Ep. 28 to Flavian (the Tome, 449) and Ep. 104 (to Marcian), 105 (to Pulcheria), 106 (to Anatolius), the rejection of Chalcedon's Canon 28 (452); with the surrounding Chalcedon-era correspondence; also Ep. LIX ...; also Ep. IV ch. II ...". Letter XVI (to the Sicilian bishops, on baptism at Epiphany) is neither named nor Chalcedon-era correspondence. The pattern of "also Ep. LIX; also Ep. IV ch. II" shows letters outside the named set were added one by one. No other ijc record cites Letter XVI (searched `records/ijc` for "Letter XVI" and "Ep. XVI"). The passage itself does say what the clause gives: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 4138-4139, "the Lord who needed no remission of sin and sought not the remedy of being born again, desired to be baptized".

Why: a new locus clause resting on a passage outside the source record's stated scope. No spoken sentence needs it: "baptismal rather than academic" and "every baptismal candidate" stood at base, and "it comes before the new birth" stands on the Tome's own "every one who is to be born again" (line 5143).

Fix: cut the clause so the entry ends "...cic/texts/npnf212_leo-great-gregory-great.xml, lines 5135-5165)". List Letter XVI for the project lead as a possible widening (see below).

### 2. NON-BLOCKING. ijc.quote.the-reading-of-all-the-documents, `sources`, second entry: cites the volume's prolegomena under the Theodoret source record

Words: "Chalcedon, the acts as printed in the volume's prolegomena on Theodoret, the shouting of both parties ... (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 3231-3300)"

Scope: `records/ijc/source/ijc.source.theodoret-he.md` line 17, `work:` "Historia Ecclesiastica (covering 325-429) - including its embedded Damasus documents ... and ... (V.17)". Lines 3231-3300 are in the editor's prolegomena (line 3228-3229: "The scenes reported in detail are too characteristic ... to be omitted"), quoting the acts of Chalcedon from Labbe (note 84, line 3300). That is not the Historia. So by the letter of the rule this new entry is outside scope.

Why only non-blocking: the record's own `text` and its base entry (lines 3288-3292) already rest on the same embedded acts, and the base `modern_lens_note` already quoted lines 3272 and 3280 from this range. The new entry widens nothing the record did not already use. The same scene is not in `cic/texts/npnf214_seven-ecumenical-councils.xml` (searched "vulgar cries", "Cast out the Jew", "murderer Dioscorus": no hit), so it cannot simply move under `ijc.source.chalcedon-acts`.

Fix: none needed in this pass. The project lead should rule whether the prolegomena's quoted acts fall under `ijc.source.theodoret-he` (see below).

### 3. NON-BLOCKING. ijc.quote.the-reading-of-all-the-documents, `modern_lens_note`, last sentence keeps a superlative

Words: "even the cries that make the church look worst."

Passage: npnf203 lines 3238-3292 set down cries such as "Cast out the fighter against God! Cast out the Jew!" (3271-3272) and "Cast out the murderer Dioscorus!" (3280). Nothing ranks these as the cries that make the church look worst. The phrase was carried over from the old sentence, which the fixer otherwise cleared of its ranking ("decisive").

Fix: "even the cries that make the church look bad."

The rest of the rewrite holds: "They ruled that the shouting would help neither side, and they called for the papers" matches lines 3289-3292, "nor will they assist either side. Suffer, therefore, the reading of all the documents"; "Their way here was to read the documents" matches 3295-3300, "...that all shall be read in proper order. And at last they were silent, and Constantine ... read these documents." Removing "shorthand writers" and "the church's own clerks" was right: no line in 3200-3300 names who wrote the acts.

### 4. NON-BLOCKING. ijc.quote.the-rudiments-of-the-creed, `modern_lens_note`: "Leo calls it the rudiments"

Words: "The Creed is what 'every one who is to be born again' professes, so it comes before the new birth, and Leo calls it the rudiments."

Passage: npnf212 lines 5140-5142, "who has not even grasped the rudiments of the Creed?" Leo speaks of the rudiments of the Creed, not of the Creed as the rudiments. The sense is close and not misleading, but the words shift.

Fix: "...so it comes before the new birth. Leo speaks of the rudiments of the Creed."

The other new sentences hold: "He faults Eutyches for neglecting both" stands on lines 5135-5138 ("have recourse not to the prophets' utterances, not to the Apostles' letters, nor to the injunctions of the Gospel") and 5158-5163 ("not wishing to gain the light of knowledge by researches through the length and breadth of the Holy Scriptures, he might at least have listened attentively to that general and uniform confession"). "He treats the Creed as what a man must take in before he can learn from the Testaments" stands on 5140-5142. Cutting "the first thing anyone learns and the frame every later reading happens inside" was right (ranking and universal), and "before being baptized" rested on the editor's note 249 (lines 5143-5150).

### 5. NON-BLOCKING. ijc.quote.sin-is-not-done-away-but-by-tears, `modern_lens_note`: "bore much"

Words: "and that he bore much for love of him."

Passage: `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 44193-44195 (sec. 14), "I pass over other things, which I could have avoided, but I bore them for love of you, as I believe." The letter gives no measure.

Fix: "and that he bore other things for love of him."

The rest of the rewrite holds: "given the orders at Thessalonica in which so many perished" stands on sec. 3 (line 44045, "that which I feared in your commands, namely, lest some deed of blood should be committed"), sec. 6 (44074-44078, "which you yourself show by revoking it too late") and sec. 12 (44170-44171, "should not mourn that so many have perished"). "in debt to the emperor's kindness" and "he would not offer the sacrifice with the emperor present" stand on sec. 13 (44179-44183, "though a debtor to your kindness ... I dare not offer the sacrifice if you intend to be present"). "and he waited" is fair on sec. 15 (44206-44207, "You shall then make your offering when you have received permission"). The quoted span 'forgive any but those who repent.' matches lines 44165-44166. Removing "in a stadium", "thousands" and "owed him his position" was right; I found no line in npnf210 Letter LI that gives any of them. The new limit "This letter does not say what the wronged person should do while waiting" is true of Letter LI, read whole at lines 44030-44210. The old limit ("this world's record does not contain that page") was a false limit: Chrysostom, Homily XXII on Romans, `cic/texts/npnf111_chrysostom-homilies-acts-romans.xml` about lines 53772 and 53782, "If thine enemy hunger, feed him" and "For he that is wronged, when he is feeble...". That homily lies outside `ijc.source.chrysostom-homilies-romans` (scope Homilies V and XXIII), but it is used only to correct the limit, with no new entry or sentence built on it, which the brief allows.

### ijc.quote.the-rewards-of-virginity-the-merits-of-widowhood: no finding

"It reaches the same camp of the saints, but it is plainly a longer road and the ordinary one" matches lines 45075-45077, "Good too is that of marriage; being smooth and even it reaches the camp of the saints by a longer circuit. This way is taken by most." "Longest" to "a longer" in the note and in `means` corrects a ranking stretch. "Ambrose's answer about marriage here" rightly narrows "this world's answer". "lawful, honored, and third": the order is in sec. 40 (45072-45077), and Concerning Widows sec. 23 (lines 39196-39205) has "we so reverence widows as to reserve its own honour for wedlock". The readability rewording of the last sentence keeps its meaning. One nuance the record does not voice, for later work only: sec. 40 opens "A careful guide points out many paths, that each may walk along the one which he prefers and considers suitable to himself" (45069-45071), which softens "ranks" in `means`. Not a finding: the `not_for` line on the bishop's argument already guards it.

## Dates to restore

None. No AD year or span was removed or changed in the four diffs. `use_note.years` (390, 451, 396, 449) and the 396 in `divergence_note` are unchanged.

## Rulings on the fixers' unsettled items

- sin-is-not-done-away-but-by-tears, dates (390): policy, left as is. Under "For the project lead".
- sin-is-not-done-away-but-by-tears, `divergence_note` record-talk: a confidence field, not spoken. Not a gate failure. No ruling needed on a spoken sentence.
- the-reading-of-all-the-documents, `divergence_note` ("reach us", "preserved", "a notary was writing it down"): not spoken, so no gate failure. On content: "a notary was writing it down" is unsupported. No line in npnf203 3200-3300 names who wrote the acts, and the fixer reports npnf214 shows notaries only reading documents (lines 20040-20042). Minimal true wording, if the build thread edits it: "what a shouting room sounded like is set down in the acts."
- the-reading-of-all-the-documents, `retrieve_when` "survive scholarly checking": a trigger line, not spoken. Fair as it stands.
- the-reading-of-all-the-documents, whether the citation should move to `ijc.source.chalcedon-acts`: policy. It cannot move as is, because npnf214 does not print this scene. Under "For the project lead".
- the-rewards-of-virginity-the-merits-of-widowhood, dates (396): policy, left as is.
- the-rudiments-of-the-creed, dates (449): policy, left as is.

## Second read of unchanged records

Read: ijc.quote.secular-ruler-ecclesiastical-cause, ijc.quote.socrates-damasus-election, ijc.quote.vc-conquer-by-this. No faulty sentence found.

- secular-ruler-ecclesiastical-cause: `text` matches `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml` lines 11652-11660. "Treves is Trier, then an imperial capital" is fair: Chronica II.49 has Maximus "as victor, entered the town of the Treveri" (11613-11614) and II.50 has the accused "brought before the king" (11639-11640). "His objection is entirely about jurisdiction: who may impose which penalty" is fair: Martin grants the bishops' sentence and expulsion and objects to bloodshed and to "a secular ruler" judging "an ecclesiastical cause" (11654-11660). `not_for` lines are true. The year 385 in the speaker line is standard dating, left as is.
- socrates-damasus-election: `text` matches npnf202 lines 14203-14214. `means` "secret ordination" matches "induced certain bishops of little distinction to ordain him in secret" (about line 14201); "at Rome" matches the chapter title "Damasus ordained Bishop of Rome" (about line 14172). `not_for` "Socrates gives a casualty figure" is a true guard: the figure near line 14190 is in an editor's note, not Socrates's text. "Rome's chief magistrate" for the city prefect is a gloss in a modern-facing field; fair.
- vc-conquer-by-this: `text` matches npnf201 lines 61203-61208. `means` "at midday" fits "about noon" and the chapter title "at Mid-day" (61185); "witnessed by his army" sits inside "Constantine's own account", which keeps the army's sight as his report (entry 41). `not_for` "Constantine's telling long afterward" matches "the victorious emperor himself long afterwards declared it to the writer of this history" (about 61197-61198).

Not read sentence by sentence: ijc.quote.sozomen-thessalonica-law.

## For the project lead

- Leo's Letter XVI (npnf212 lines 4136-4141, being born again joined to baptism) as a possible widening of `ijc.source.leo-letters`. Finding 1 asks that the clause come out until you rule.
- Whether the acts of Chalcedon quoted in the npnf203 prolegomena (lines 3231-3300) may stand under `ijc.source.theodoret-he`, whose scope is the Historia Ecclesiastica. The scene is not in npnf214. The record's base text already rests on it.
- Chrysostom's Homily XXII on Romans (npnf111 about lines 53760-53790) is outside `ijc.source.chrysostom-homilies-romans` and was used only to show a false limit. A possible widening if records are to speak about how the wronged should act.
- Dates: the years in these four records rest on standard chronology and were left as they were, pending your ruling.

## For the build thread: same fault elsewhere

The fixers' notes for these four records name no other record with the same fault. In passing I saw archivist wording in fields outside this set, not checked further:
- ijc.story.emperor-builds-another-basilica, `modern_contrast`: "Both halves of this world's record are true at once".
- ijc.term.homoios, a `not_for` line: "which this world's record does not directly reconstruct".

## What was searched

- Diffs `git diff 09aa8fc1 2b2fa4e6` for all four changed records; each record read whole at HEAD; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- npnf210 Letter LI, lines 44030-44210, read whole; Letter LXIII sec. 40, lines 45062-45082; Concerning Widows sec. 23, lines 39194-39206.
- npnf203 prolegomena, lines 3200-3300.
- npnf214 for "vulgar cries", "Cast out the Jew", "murderer Dioscorus", "reading of all".
- npnf212 Tome, lines 5125-5170; Letter XVI, lines 4125-4145.
- npnf111 Homily XXII on Romans heading (line 53549) and lines 53760-53792.
- `records/ijc` for "stadium", "owed him his position", "longest", "this world's record", "shorthand", "Thessalonica", "prolegomena", "Letter XVI".
- Source record scopes (`work:` lines and bodies): ambrose-epistles, theodoret-he, leo-letters, chalcedon-acts, chrysostom-homilies-romans, sulpicius-chronica.
- For the unchanged records: npnf211 lines 11596-11670; npnf202 lines 14170-14216; npnf201 lines 61185-61210.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
