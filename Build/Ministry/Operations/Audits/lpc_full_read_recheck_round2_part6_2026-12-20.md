# lpc full-read fix pass: independent recheck, round 2, part 6

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 state `81991cc6`. Base `ff184f9a`.
Set: 9 records from lpc_R6_changed.txt, 3 from lpc_R6_unchanged.txt, and 2 extras changed for round 1 finding 2 (lpc.witness.blamed-for-the-worlds-troubles, lpc.witness.constantine-did-not-corrupt).

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 2 non-blocking findings. Every round 1 finding is fixed. No dates to restore, and none went missing.

## Round 1 items and their state

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | lpc.limit.the-lapsed-own-account | yes, in statement and means; source entry added | ANF 5 Epistle XX, lines 30572-30575, 30617-30626; Epistle XXX, lines 31710-31719 |
| Finding 2 | lpc.witness.blamed-for-the-worlds-troubles (tensions) | yes | npnf101 Letter XVI, lines 23402-23430 |
| Finding 2 | lpc.witness.constantine-did-not-corrupt (prefer_instead) | yes; old body line that named the same absence cut and kept in notes | npnf101 Letter XVI, lines 23402-23430 |
| Finding 3 | lpc.limit.the-lapsed-own-account (statement, first sentence) | yes | ANF 5 Epistle XXI, lines 30697-30702 |
| Finding 4 | lpc.limit.the-silent-century (statement) | yes | Optatus, lines 67 and 837 |
| Finding 5 | lpc.limit.ordinary-interior-life ("otherwise" sentence; quote case in statement and why_sources_cannot_answer) | yes, both parts, both fields | npnf101 line 13731 |
| Finding 6 | lpc.limit.rural-punic-berber-life (why_sources_cannot_answer; optional statement sentence) | yes, in other words; source entry added | npnf101 Letter XVII, lines 23494-23522; Letter XVI, line 23404 |
| Finding 7 | lpc.ambient.council-assembly-scale (detail) | yes | Hartel CSEL 3, lines 15551-15552, 16407-16411 (per round 1 and the fixer's notes) |
| Finding 8 (optional) | lpc.limit.womens-own-voice (statement) | partly: sentence added in other words, "older" held; see finding 1 below | npnf105, lines 14375-14379, 15770-15774 |
| Rulings 1-6 | 411-gesta-unread, ordinary-interior-life, rural-punic-berber-life, the-silent-century, council-assembly-scale | none found a sentence faulty except ruling 4 (grammar, same as finding 4, fixed); the rest are with the project lead | n/a |
| Dates to restore | none listed | n/a; `git diff ff184f9a 6e31db8d` shows 411, 258, 391, 246-430 and "About a hundred and thirty years" all stand | each record's diff from base |

Not changed this round, as expected (no round 1 fix asked): lpc.limit.411-gesta-unread, lpc.limit.apostolic-origin-undefended, lpc.limit.no-chain-of-witnesses, lpc.limit.the-outsiders-own-view, lpc.ambient.two-cities-scale, lpc.ambient.church-administrative-objects.

## New and changed sentences, checked

- the-lapsed-own-account, statement: "Our first crisis turned on the lapsed, and they left us nothing in their own words." Fair. "Almost every account we have of the lapsed is a bishop's, written to decide what should be done. A few come from others, like Celerinus, a confessor who grieved for his sister. None is in the lapsed person's own words." ANF 5, lines 30572-30574: "grieve with me at the (spiritual) death of my sister, who in this time of devastation has fallen from Christ; for she has sacrificed". Supported. The means now says "nearly every", matching the statement. The new source entry's lines exist and say what the locus says.
- blamed-for-the-worlds-troubles, tensions: "We cannot rank what an outsider found strangest about us. One outsider, Maximus of Madaura, did tell Augustine in his own letter what he mocked in us." npnf101, line 23373: "From Maximus of Madaura to Augustin"; lines 23402-23405: "who can bear to find Mygdo honoured above that Jupiter ... or the arch-martyr Namphanio (oh horror!) above all the immortal gods together?"; lines 23428-23430: "that God whom you Christians claim as belonging specially to you, and pretend to see present among you in secret places". Supported. It now agrees with lpc.limit.the-outsiders-own-view. The not_for line "a claim about what an outsider found strangest about them" still fits. The new source entry (lpc.source.augustine-general-correspondence, Letter XVI SS2-3) checks: section 2 starts at line 23400, section 3 at line 23422.
- constantine-did-not-corrupt, prefer_instead: now names only the catacombs absence. This matches the-outsiders-own-view: "Our writings never tell of us hiding there."
- the-silent-century: "It means this account gives few words from our own pastors for those years." Grammar fixed; claim unchanged.
- ordinary-interior-life: "Our own two voices, Cyprian and Augustine, are bishops." No longer reads as about Celerinus. The quote now reads "How greatly did I weep in Thy hymns and canticles", matching line 13731 in both fields.
- rural-punic-berber-life, statement: "Augustine also defended Punic names when an outsider mocked them." npnf101 Letter XVII, lines 23494-23497: "As to your collecting of certain Carthaginian names of deceased persons, by which you think reproach may be cast ... against our religion"; lines 23509-23511: "you could not have so forgotten yourself when writing to Africans as to think that Punic names were a fit theme for censure." Supported. The fixer was right to drop the round 1 wording "the Punic names of our martyrs": only Maximus calls Namphanio a martyr (line 23404), and Augustine says "Carthaginian names of deceased persons". The new source entry, lines 23494-23522, checks.
- council-assembly-scale, detail: "Their acts give the judgments of eighty-seven bishops, one after another." Fixed as round 1 asked. With "Two who could not come sent their vote with a colleague" it now reads true.
- womens-own-voice, statement: "Augustine did read an account of the martyr Perpetua's dreams. He says it may be her own, or may be another's." npnf105, line 14379: "nor does the saint herself, or whoever it was that wrote the account, say"; line 15774: "St. Perpetua, for instance, seemed to herself in dreams to be wrestling with an Egyptian". Both claims are supported. The new source entry's books check: line 14375 sits under Book I (div2 at line 14232), line 15770 under Book IV (div2 at line 15394). See finding 1 for where it was placed.
- Body cuts (council-assembly-scale, womens-own-voice, constantine-did-not-corrupt): each removed body is kept verbatim in the notes file. No spoken field lost by it. Not a finding.

## Findings

### 1. NON-BLOCKING. lpc.limit.womens-own-voice: the new Perpetua sentences break the next sentence's link, and sit right after "no text a woman wrote herself"

Field: statement. It now reads: "From our own two cities, in our years from 246 to 430, we have no text a woman wrote herself. That holds in our early years and our later ones. Augustine did read an account of the martyr Perpetua's dreams. He says it may be her own, or may be another's. That is not because one half of our writings is thinner than the other."

Source: npnf105, line 14379: "nor does the saint herself, or whoever it was that wrote the account, say that the boy ... died without baptism"; line 15774: "St. Perpetua, for instance, seemed to herself in dreams to be wrestling with an Egyptian".

Why: The two new sentences are true. But they were put between "That holds in our early years and our later ones" and "That is not because one half of our writings is thinner than the other." Now the second "That" seems to point at Augustine's doubt about who wrote the account, which makes no sense. And coming right after "we have no text a woman wrote herself", with no word on when the account was written, a listener can hear "it may be her own" as taking back the line before. The fixer was right to hold "older", since no vendored text with an lpc source record dates it. The project lead can settle that. Moving the sentences is enough for now.

Minimal fix: put the second "That" sentence back next to the first, and move the Perpetua sentences to the end. "That holds in our early years and our later ones. It is not because one half of our writings is thinner than the other. [Quartillosia sentences, unchanged.] Augustine also read an account of the martyr Perpetua's dreams. He says it may be her own, or may be another's."

### 2. NON-BLOCKING. lpc.limit.rural-punic-berber-life: a missing comma in the new list (review-facing)

Field: why_sources_cannot_answer: "Letter CCIX SS2-3 (Fussala, forty miles from Hippo, and the search for a bishop who knew Punic) Letter LXVI SS1-2 (the Mappalian peasants, and Punic translation for them), and Letter XVII SS2 ..."

Why: The comma after the Letter CCIX bracket was lost when "and" was removed, so the list runs two items together. The field is not spoken. The content is right.

Minimal fix: add a comma after "(Fussala, forty miles from Hippo, and the search for a bishop who knew Punic)".

## What was searched

- The round 1 review, read whole. `git diff 81991cc6 6e31db8d` for all 14 records (eight changed: council-assembly-scale, both witness records, ordinary-interior-life, rural-punic-berber-life, the-lapsed-own-account, the-silent-century, womens-own-voice). `git diff --name-only 81991cc6 6e31db8d -- records/lpc` to confirm the other six were not touched.
- Each record's "Round 1 review fixes" notes section in records_full_read_2026-12-20/lpc/.
- Dates: `git diff ff184f9a 6e31db8d` per record, scanning removed and added lines for years and spans.
- Passages opened: npnf101 Letter XVI (23362-23432) and Letter XVII section 2 (23488-23524); npnf105 On the Soul and its Origin I.12 (14370-14385) and IV.26 (15768-15778), plus the Book I and Book IV div2 headers (14232, 15394) and every "Perpetua" hit in that file; ANF 5 Epistle XX (30566-30580).
- Source records read: lpc.source.augustine-general-correspondence, lpc.source.augustine-anti-pelagian-corpus, lpc.source.gillette-augustine-and-perpetuas-words (for the Perpetua dating question).
- Whole reads after the fixes: lpc.limit.the-lapsed-own-account, lpc.limit.womens-own-voice, the positions, tensions, text and not_for of lpc.witness.blamed-for-the-worlds-troubles, the statement of lpc.limit.the-outsiders-own-view, and the means and status of the changed honest_limit records.
- Consistency greps over records/lpc for "strangeness", "absence", "outsider", "strangest", "every account" and "bishop's account". No other record still claims an outsider's own words are missing, or that every account of the lapsed is a bishop's.
- cic/texts listing, grepped for "Perpetua", to see whether a vendored text could date the account. Several vendored files name her, but none has an lpc source record, so dating is left with the project lead.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
