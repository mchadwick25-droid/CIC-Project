# Horizon guard review: pahc, round 2 (targeted recheck)

- World: pahc (Post-Apostolic Household-Church Christianity, 70-200)
- Round: 2
- Reviewer: Opus
- Date: 2026-12-14
- Verdict: **REVISE** (0 blocking, 3 minor)

Checks run: `scan.py pahc` prints `pahc 0`. `gates_world.py pahc` against the baseline: readability 93 to 80, cells-required 8 to 0, horizon 34 to 0, reciprocity 2 and status-ready 2 unchanged. No finding key (record and field) appears that was not in the baseline.

## R1 findings: status

| R1 # | status |
|---|---|
| 1 | Fixed as specified. The Trajan date is gone and the authorship doubt is back in the text. See R2 finding 3 for the same claim in `positions`. |
| 2 | The coordinator's rendering "the new Socrates" is sound. Lucian's Greek is *kainon Sokraten*, and "new" is the plain English for *kainos*. The record's text keeps the 1905 "the modern Socrates" untouched, and the body note on the quotation marks refers to that text. The not_for change ("the English phrasing") is correct. |
| 3 | Applied as specified, but the result is a fragment after a colon. See R2 finding 1. |
| 4-16 | Fixed as specified. Each replacement matches the R1 text. |
| 17 | Applied, but the added sentence is not supported by the record's own `sources` and says more than Dionysius does. See R2 finding 2. |

## Findings

| # | record id.field | severity | what is wrong | the fix |
|---|---|---|---|---|
| 1 | pahc.core.house-church.horizon | minor | "The generations after the apostles' deaths: bishops not yet settled everywhere, no closed list of writings, and no safety in law." has no main verb. The rest of the horizon is in the third person, so the fix keeps that. | Replace that sentence with: "These communities lived in the generations after the apostles' deaths. Bishops were not yet settled everywhere, no list of writings was closed, and the law gave them no safety." |
| 2 | pahc.story.first-clement-corinthian-dispute.telling; .sources | minor | The record's only source is `pahc.source.first-clement` (1, 44, 47), and that letter names no author. The added "Our churches knew it as the letter written through Clement." rests on Dionysius of Corinth (c. 170), who reaches us only through Eusebius, Church History 4.23. The record does not cite that. The sentence also widens Dionysius's witness: he speaks for Corinth ("the former letter written to us through Clement"), not for "our churches" in general. The world already has the source record `pahc.source.eusebius-historia-ecclesiastica`, cited at 4.23 for this same point in pahc.force.transmission-network. | Telling: replace "Our churches knew it as the letter written through Clement." with "Decades later, the church at Corinth still read it as the letter written to them through Clement." Sources: add `- source_id: pahc.source.eusebius-historia-ecclesiastica` / `locus: "4.23 (Dionysius of Corinth on reading the earlier letter written to Corinth through Clement)"` / `license: public-domain`. |
| 3 | pahc.witness.scholarly-standing.positions[1] | minor | R1 finding 1 removed from `text` a claim that the Ignatian letters "come from one writer". This position still says "The letters carrying most of its vivid material come from one writer, and his authorship and date are not certain." That states single authorship as fact and then doubts it in the same sentence. The voice can still voice the claim R1 removed. | Replace that sentence with: "The letters carrying most of its vivid material bear one man's name, and who wrote them, and when, is not certain." |

## Round-2 edits checked beyond the findings

I read every round-2 change in `git diff -- records/pahc/` against the R1 replacement text: scholarly-standing text, house-church horizon, cautions 1 and 2, the Egypt thin-topic note, the two not_for lines, state-pressure, transmission-network, contemporary-rival-movements, two-ways-catechetical-inheritance, rivals-undefeated, god-and-argument text and means, presbyteros not_for, ignatius-guarded-journey and the first-clement story. None adds a new fact, date or certainty, apart from finding 2. None brings in later framing or project language. No quote.text, story.text or living_traditions field changed, and no record was deleted.
