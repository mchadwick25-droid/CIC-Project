# ijc - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/ijc` and `git diff MERGE_HEAD -- records/ijc`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). Window 312-452. No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| ijc.demo.hypocrisy | exchange | PASS | main's Paulinus fact (Life of Ambrose, Callinicum) kept; "We do not give that community's voice" keeps the limit with no claim of lack. |
| ijc.limit.later-questions | statement, sources | PASS | Chrysostom checked verbatim against cic/texts/npnf111_chrysostom-homilies-acts-romans.xml line 40367: "it is not right to trust in faith only. For it is deeds also into which that tribunal will enquire." The paraphrase is faithful. Chrysostom is inside the window. The limit is kept ("one preacher's answer ... not an answer to your question put in your terms"). |
| ijc.source.chrysostom-homilies-romans | work | PASS | |
| ijc.story.altar-of-victory | absent_detail | PASS | see flag ruling; readability advisory. |
| ijc.story.tome-that-would-not-bend | telling, absent_detail | PASS | main's correction (the full acts exist; this telling quotes extracts). |
| ijc.story.vigil-in-basilica | absent_detail | PASS | Paulinus (c. 422) and Codex Theodosianus 16.1.4 (Valentinian II, January 386; the Code of 438) are both inside 452. The law is correctly identified. |
| **ijc.demo.someone-like-me** | exchange | **FINDING I-1** | |
| **ijc.demo.argued-about** | exchange | **FINDING I-2** | |
| **ijc.core.imperial-juridical** | thin_topics.note (Homoian) | **FINDING I-3** | |
| **ijc.dw.women-authority-cost** | positions | **FINDING I-4** | |
| **ijc.story.letter-that-outranked-a-council** | absent_detail | **FINDING I-5** | |

No quote `text` or `modern_rendering` differs from both sides.

## Findings

**I-1 (substantial, unsupported claim). `ijc.demo.someone-like-me`.** The drafter's own fix for the clean-merge "Our record keeps no such words" reads "No such words were written down, for you or for anyone." That turns "not kept" into "never written", a new claim no source supports. Replace with:

> We did not set such words down, for you or for anyone.

This matches the turn's own "Almost every voice we set down is a bishop, an emperor, or a court".

**I-2 (substantial, rulings 2 and 3). `ijc.demo.argued-about` exchange.** "that confession's own fullest account of itself is not in our hands". Under Constantius II and Valens the Homoian confession was this world's own imperial church. It held its own account, and that account was lost after the window. Replace `We must tell you what we do not have: that confession's own fullest account of itself is not in our hands. Almost everything we know of it comes through the very side that eventually defeated it.` with:

> We must tell you what we cannot give you: that confession's own fullest account of itself. Almost everything we can tell of it comes through the very side that eventually defeated it.

**I-3 (substantial, rulings 2 and 3). `ijc.core.imperial-juridical` thin_topics note (Homoian).** "is in our hands only in one scrap" is a Library-possession claim the map does not bear out. The ijc map holds the Homoian creeds of 359-360 (Athanasius, De Synodis, in the PG 26 row) and the Ariminum synodal letters (Hilary's Collectanea). Replace the note with:

> the Homoian establishment's own word about itself is given here only in part; most of what we tell of it comes from its opponents

**I-4 (substantial, ruling 2). `ijc.dw.women-authority-cost` positions.** "Neither woman's own words on holding or losing power are in our hands" uses library phrasing for words the world held. Replace the item with:

> both cases share one cost. Their authority is told of, but their voice is not. We cannot give you either woman's own words on holding or losing power

**I-5 (substantial, rulings 2 and 3). `ijc.story.letter-that-outranked-a-council` absent_detail.** Julius received the Eusebian party's letter at Rome, so the world held it, and it was lost later. Replace `- the one he was answering - is not in our hands independently; we have their side of the argument only through their opponents.` with:

> - the one he was answering - we cannot give you apart from his answer; their side of the argument is told here only in their opponents' words.

## Flags

- **altar-of-victory, "carried only as far as we wrote of it"; HEAD's dropped clause.** The dropped clause, "we did not write down how they were enforced", was false by main's facts. Theodoret (Marcellus of Apamea), Socrates and Sozomen (the Serapeum) are in-world writers who tell of enforcement, and all three wrote before 452. Main corrected it, and its correction governs. "Carried only as far as we wrote of it" is the in-world form of main's "at the level the sources allow". No limit was lost. PASS.
- **someone-like-me clean-merge fix.** Ruled as I-1.

## Checks

- `rt_hits.py ijc`: TOTAL 0.
- `engine.m10.cli records ijc`: PASS.

## Advisory (not substantial)

- altar-of-victory `absent_detail`, second sentence (about 45 words). Suggested split: `The wider legal suppression of the old cults is carried only as far as we wrote of it. We know the laws existed. Theodoret tells of Marcellus, bishop of Apamea, pulling down the temples of the idols. Socrates and Sozomen tell of the destruction of the Serapeum.`
- vigil-in-basilica `absent_detail`, "Also missing if told as a bare power grab: ..." predates the merge and runs far past 25 words.
- women-authority-cost `text` (unchanged by the merge): "Neither left us her own voice" and "nothing beyond it in her own words". Leo's letters in the Library carry "Letter LXXVII. From Pulcheria Augusta to Leo" (npnf212_leo-great-gregory-great.xml line 7908; NPNF prints only its summary). Register in `Build/worlds/ijc/Open_Gaps_Tracking.md` and re-test against N1.

Verdict: REVISE
