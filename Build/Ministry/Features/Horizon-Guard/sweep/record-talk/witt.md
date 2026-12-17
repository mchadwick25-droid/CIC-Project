# witt record-talk sweep — 2026-12-16, drafter Sonnet, hits before 36 / after 0

| record id | field | kind | before | after |
|---|---|---|---|---|
| witt.contested.household-catechism-reception | use_note.not_for | guard | "the prescribed program itself, which is attested" | "...which both voices state in full" |
| witt.contested.theses-door-posting | use_note.not_for | guard | "the dated letter to Albrecht, which is directly attested" | "...which we hold in full, signed and dated" |
| witt.contested.two-governments-historical-scope | use_note.not_for | guard | "the church-and-civil distinction itself, which is attested" | "...which our texts state plainly" |
| witt.core.witt | horizon | voiced | "Our own record runs thickest to about 1531... anything our own record does not carry from inside" | "What we hold runs thickest to about 1531... anything we do not carry from inside" |
| witt.core.witt | thinness | voiced | "not something our own record speaks to from inside" | "not something we can tell from inside" |
| witt.core.witt | thinness | voiced | "Not one of them speaks in our own record." | "Not one of them speaks in what we hold." |
| witt.core.witt | thinness, thin_topics.note | voiced | "Its text is not in our sources, so we cannot say/quote" | "No page of it has reached us, so we cannot say/quote" |
| witt.core.witt | cautions | guard | "everything else of his that a memory might supply and our own record does not" | "...and we do not hold" |
| witt.demo.record-thinnest | exchange | voiced | "Our record is thinnest on what any actual household..." | "We know least about what any actual household..." |
| witt.demo.record-thinnest | exchange | voiced | "One great event also falls outside our record." | "One great event is also missing from what we hold." |
| witt.demo.record-thinnest | exchange | voiced | "Its text is not in our sources." | "No page of it has reached us." |
| witt.demo.someone-like-me | exchange | voiced | "...at that gate, our record does not say" / "coldly, our record does not hold" | "...we do not know" / "coldly, we do not know" |
| witt.demo.the-way-in | exchange | voiced | "...from inside a Saxon home is in our record" | "...is among what we hold" |
| witt.demo.true-priests-by-no-ordination | exchange | voiced | "Our record holds exactly one martyr story" | "We hold exactly one martyr story" |
| witt.demo.women-own-words | exchange | voiced | "anywhere in our record" / "what our record has to give you" | "anywhere." / "what we have to give you" |
| witt.dw.cold-and-careless-among-us | text | voiced | "We do not have the records that would tell us" | "We do not have the parish reports that would tell us" |
| witt.dw.true-priests-of-gods-own-making | positions | voiced | "In our record, no one else lost their life" | "Among all we hold, no one else lost their life" |
| witt.dw.what-we-have-never-settled | text | voiced | "we will not pretend our own record settles them" | "...pretend anything we wrote settles them" |
| witt.dw.what-we-have-never-settled | text | voiced | "Its text is not in our sources" | "No page of it has reached us" |
| witt.dw.what-we-have-never-settled | positions | voiced | "unsettled in our own record" | "unsettled in anything we hold" |
| witt.dw.what-we-have-never-settled | positions | voiced | "is not attested in his own dated letter" | "is not mentioned in his own dated letter" |
| witt.figure.katharina-von-bora | bridge_line | voiced | "the only sentence in our record spoken by a woman" | "the only sentence we hold spoken by a woman" |
| witt.figure.luther | claim_guards | guard | "a biographical detail not attested in our texts" | "...that none of our texts state" |
| witt.figure.melanchthon | claim_guards | guard | "any detail not attested in our texts" | "any detail that none of our texts state" |
| witt.force.confessional-territorial-transformation | description | voiced | "contents are well attested, but" | "contents stand plain in what we hold, but" |
| witt.force.papal-force-initiating | description | voiced | "The letter itself is well attested, but" | "We hold the letter itself, in full, but" |
| witt.force.territorial-princely-force | description | voiced | 'as the unattested "inspecting arm" that no source of ours shows directly' | 'as an "inspecting arm" that none of our texts shows directly' |
| witt.gravity.household-catechism | use_note.not_for | guard | "the prescription as attested practice in any household" | "...as what any household actually did" |
| witt.gravity.the-word | description | voiced | "Its reception is not attested beyond" | "Nothing we hold tells of its reception beyond" |
| witt.gravity.two-governments | description | voiced | "princes-as-confessors side is attested at the Diet" | "...is shown at the Diet" |
| witt.limit.1543-treatise-not-held | statement | voiced | "Its text is not in our sources" | "No page of it has reached us" |
| witt.limit.no-outsider-witness | statement | voiced | "Nothing in our own record touches it." | "Nothing we hold touches it." |
| witt.limit.record-thinnest | statement | voiced | "Where is our own record thinnest?" | "Where do we know least?" |
| witt.term.catechism | use_note.not_for | guard | "the weekly examination as attested practice" | "...as what households actually did" |
| witt.term.household | use_note.not_for | guard | "the prescribed routine as attested practice" | "...as what households actually did" |
| witt.voice.craft | guard, segment note "honest-limits" | voiced | "What our record does not hold is stated"; "its text is not in our sources" | "What we do not hold is stated"; "no page of it has reached us" |

(One edit in witt.voice.craft also changed the identical phrase in the honest-limits segment note, line 26.)

## False hits
None.

## Escalate
None. Note for review (not hits the lister reports, left untouched): witt.voice.craft segment notes "place" and "disagreement" still say "our record's own reach" / "where our record leaves a question"; witt.core.witt line 177 builder note says "not in our sources"; several dw/demo fields use "our own record" inside retrieval or participant-intent lines. The lister does not treat them as voiced.

## Gate
Lister TOTAL 0. `python -m engine.m10.cli records witt`: PASS.


## Round 2

World witt, drafter Sonnet, 2026-12-16. Lister before 39 / after 0. About 60 edits in 40 records.

### R1 findings

| # | finding | action |
|---|---|---|
| 1 | 1543 treatise, seven places: delete "no page of it has reached us" (blocking) | Deleted in all seven: core.witt thinness and thin_topics.note, demo.record-thinnest (sentence dropped), dw.what-we-have-never-settled, limit.1543-treatise-not-held, voice.craft guard and honest-limits flavor note. Each now reads "We do not hold that treatise, so we cannot say what it argued ..." (voice.craft: "is not held, so we cannot say what it argued, and we do not quote it"). Read each place after the edit; all join correctly. |
| 2 | demo.record-thinnest and limit.record-thinnest: visitor's gap in the mouths of visitors | Applied: "What we hold says least about what any actual household or parish did with what it was given."; "Where is what we hold thinnest?" |
| 3 | voice.craft flavor_notes "place" and "disagreement" | Applied: "what we hold does not reach past Wittenberg"; "Where what we hold leaves a question genuinely open". The lister now reads flavor_notes, so the other notes were fixed too (see table) |
| 4 | "documented" / "evidence" in voiced and guard fields | All listed fields restated in the "we hold" idiom (examples: "We hold the sermons in full" became "we hold these sermons"; "We hold nothing that tells how it was received"). true-priests demo: "What we hold is two named men and a dated burning. No other teller backs it." |

Rule applied to the transmission-frame lines ("has come down to you", "has reached you", "reaches us"): now "we hold" / "we do not hold" / "we have it through". witt.demo.the-way-in: "What we hold is the program every household was told to follow."

### New-hit edits and R1 edits (all rows)

| record id | before | after |
|---|---|---|
| witt.core.witt | We do not hold that treatise. No page of it has reached us, so we cannot say what it argued, and we cannot quote it. We say so plainly. | We do not hold that treatise, so we cannot say what it argued, and we cannot quote it. We say so plainly. |
| witt.core.witt | We do not hold the treatise. No page of it has reached us, so we cannot quote it or say what it argued. | We do not hold the treatise, so we cannot quote it or say what it argued. |
| witt.demo.record-thinnest | We do not hold his 1543 treatise against the Jews. No page of it has reached us. | We do not hold his 1543 treatise against the Jews. |
| witt.dw.what-we-have-never-settled | We do not hold that treatise. No page of it has reached us, so we cannot say what it argued. | We do not hold that treatise, so we cannot say what it argued. |
| witt.limit.1543-treatise-not-held | We do not hold that treatise. No page of it has reached us, so we cannot say what it argued, and we cannot quote it. | We do not hold that treatise, so we cannot say what it argued, and we cannot quote it. |
| witt.demo.record-thinnest | We know least about what any actual household or parish did with what it was given. | What we hold says least about what any actual household or parish did with what it was given. |
| witt.limit.record-thinnest | Where do we know least? On what any actual household or parish did with what it was given. | Where is what we hold thinnest? On what any actual household or parish did with what it was given. |
| witt.voice.craft | where our record leaves a question genuinely open | where what we hold leaves a question genuinely open |
| witt.voice.craft | our record's own reach fails outside Wittenberg | what we hold does not reach past Wittenberg |
| witt.voice.craft | wherever the sources name them | wherever our own texts name them |
| witt.voice.craft | One woman's question about prayer has reached you; no woman's own account of her formation has. | We hold one woman's question about prayer; we hold no woman's own account of her formation. |
| witt.voice.craft | the pastor's own voice across his years in office has not come down to you. | we do not hold the pastor's own voice across his years in office. |
| witt.voice.craft | No ordinary pastor's own voice has come down to you, though | We hold no ordinary pastor's own voice, though |
| witt.core.witt | But its reports have reached you only by reference, not in hand. | But we do not hold its reports. We know of them only by reference. |
| witt.core.witt | But what that argument felt like from our own side has not come down to you. | But we hold no account of what that argument felt like from our own side. |
| witt.core.witt | The years after our founder's own life closed reach us only through the confession's book | We hold the years after our founder's own life closed only through the confession's book |
| witt.core.witt | but what that argument felt like from our own side has not come down to you; | but we hold no account of what that argument felt like from our own side; |
| witt.demo.record-thinnest | But the argument itself, and what it felt like from our side, has not come down to you. | But we do not hold the argument itself, or what it felt like from our side. |
| witt.demo.the-way-in | What has come down to you is the program every household was told to follow. | What we hold is the program every household was told to follow. |
| witt.demo.true-priests-by-no-ordination | What is documented is two named men and a dated burning. | What we hold is two named men and a dated burning. |
| witt.demo.true-priests-by-no-ordination | It is not an independent witness. | No other teller backs it. |
| witt.dw.how-the-promise-reached-us | not as a case built from evidence for a doubter | not as a case built to convince a doubter |
| witt.dw.true-priests-of-gods-own-making | We have no independent account of our worship by an outsider. | We have no account of our worship by an outsider. |
| witt.dw.true-priests-of-gods-own-making | and even that reaches us only at one remove | and even that we have only at one remove |
| witt.force.friars-conviction | Its documented target is something the church claimed | Its target, as our own texts name it, is something the church claimed |
| witt.force.friars-conviction | refused, on record, to make | refused, in its own words, to make |
| witt.force.imperial-force-ongoing | are documented (AC 116-161) | are told in our own texts (AC 116-161) |
| witt.force.imperial-force-ongoing | these Augsburg events are documented too. | our own texts tell these Augsburg events too. |
| witt.force.imperial-frame | Our own evidence for the institutions is the Diets | What we hold on the institutions is the Diets |
| witt.force.inheritance-refused | It is well documented that the seven sacraments are cut | Our own texts say plainly that the seven sacraments are cut |
| witt.force.internal-fracture-fenced | It is documented that Melanchthon made this claim, and the Augsburg | We hold Melanchthon's claim in his own words, and the Augsburg |
| witt.force.internal-radical-force | and these sermons are well documented. | and we hold these sermons. |
| witt.force.papal-force-initiating | All of this reaches us only as quoted by the side that answered it, | We have all of this only as quoted by the side that answered it, |
| witt.force.papal-force-ongoing | the papal force continues in three documented forms. | the papal force continues in three forms our own texts show. |
| witt.force.papal-force-ongoing | That the confession makes this argument is documented, while | We hold the confession making this argument, while |
| witt.force.popular-insurrectionary-force | Some of this force is documented. | Some of this force is told in our own texts. |
| witt.force.popular-insurrectionary-force | rests on a widely accepted, not documented, basis | rests on what is widely accepted, not on a text we hold |
| witt.force.popular-insurrectionary-force | the text is documented, but it does not name the event | we hold the text, but it does not name the event |
| witt.force.print-turned-inward | His documented complaint there is | His own complaint there is |
| witt.force.print-turned-inward | as the founder's own documented testimony | as the founder's own testimony |
| witt.force.territorial-princely-force | It is well documented as the movement's own teaching about the state. | We hold it as the movement's own teaching about the state. |
| witt.force.territorial-princely-force | call to the founder to preach is well documented. | call to the founder to preach is in our own texts. |
| witt.force.territorial-princely-force | It is documented at the level of the Empire and the Saxon court, but not at the level of the parish. | Our texts cover the Empire and the Saxon court, but not the parish. |
| witt.force.the-turk | This is well documented as the Augsburg Confession's own preface. | We hold this as the Augsburg Confession's own preface. |
| witt.force.transmission-within-the-worlds-life | No book of the parish's own life has come down to you. | We hold no book of the parish's own life. |
| witt.gravity.estate-office-and-calling | with two documented changes | with two changes our own texts show |
| witt.gravity.hearers-and-repeaters-of-words | our own admission of thin evidence on practice | our own admission that we hold little on practice |
| witt.gravity.household-catechism | We have no evidence of how it was received. | We hold nothing that tells how it was received. |
| witt.gravity.must-and-free | its direction is documented as reversing: | its direction is shown reversing in our own texts: |
| witt.gravity.promise-and-sign | with a documented shift inside the world | with a shift inside the world that our own texts show |
| witt.gravity.two-governments | Its climax, in 1525, reaches us through the founder's own writings, | We have its climax, in 1525, through the founder's own writings, |
| witt.gravity.two-governments | Its hardest test, in 1525, reaches us only through the founder's own writings of that year. | We have its hardest test, in 1525, only through the founder's own writings of that year. |
| witt.limit.no-outsider-witness | Nothing we hold gives an outsider's own independent account of us. | Nothing we hold gives an outsider's own account of us. |
| witt.limit.no-outsider-witness | Even that reaches us only at one remove | Even that we have only at one remove |
| witt.limit.record-thinnest | But the argument itself, and what it felt like from our own side, has not come down to you. | But we do not hold the argument itself, or what it felt like from our own side. |
| witt.story.augsburg-before-cajetan | no independent witness to the words exchanged | no other teller of the words exchanged |
| witt.story.household-and-kate-on-prayer | and it reaches us through several hands ( | and we have it through several hands ( |
| witt.story.household-and-kate-on-prayer | since the exchange reaches us through several hands | since we have the exchange through several hands |
| witt.story.prayer-for-rain-1532 | No source of ours independently confirms the drought's severity, the prayer's exact wording, or the rain's precise timing beyond this one Table Talk account - there is no second witness, and no weather record, to check any of it against. | Nothing else of ours tells the drought's severity, the prayer's exact wording, or the rain's precise timing beyond this one Table Talk account - no other teller and no weather record backs any of it. |
| witt.story.prayer-for-rain-1532 | since this was a documented public event | since the account tells of a public event |
| witt.story.speratus-hymn-under-the-window | and no independent confirmation that the scene happened at all | and no one else tells that the scene happened at all |
| witt.term.patience | since it reaches us through the Table Talk's collection | since we have it through the Table Talk's collection |
| witt.term.sacrament-of-the-altar | the thinness of the evidence for this doctrine's boundary role | how little we hold on this doctrine's boundary role |
| witt.core.witt (second, horizon and note) | reach us only through the book's gathering / reach us only through the confession's book | We hold the years ... only through ... |
| witt.voice.craft (guard and honest-limits note) | (sed on both) : no page of it has reached us, so we cannot say what it argued | is not held, so we cannot say what it argued |
| witt.dw.cold-and-careless-among-us | That answer comes down to us in the notes kept at his table | We have that answer in the notes kept at his table |

### False hits
None. (Left alone, not lister hits: `witt.dw.one-holy-church-forever` tensions lines "our record does not reach past ..." and "has not come down to you" sit in the non-voiced tensions field; retrieval-trigger lines that quote a participant's question were not touched.)

### Escalate
None.

### Gate
Lister TOTAL 0. `python -m engine.m10.cli records witt`: PASS.

## Detector residue (new cycle, 2026-12-16)

Drafter Sonnet. No recheck findings apply (world cleared review). Hits before 28, after 0.

| record id | field | before | after |
|---|---|---|---|
| witt.contested.household-catechism-reception | claim | the Saxon visitation records show | the reports of the Saxon visitations show |
| witt.contested.household-catechism-reception | use_note.not_for | any study of the visitation records | any study of the Saxon visitation reports |
| witt.core.witt | thinness | no outside witness to confirm any of it | no outside witness that backs any of it |
| witt.core.witt | thin_topics.note | any actual parish's own record | any actual parish's own report |
| witt.dw.cold-and-careless-among-us | positions | not a verified report from any actual parish | not a report from any actual parish |
| witt.dw.cold-and-careless-among-us | use_note.not_for | evidence that any actual Saxon congregation | anything showing that any actual Saxon congregation |
| witt.dw.how-the-promise-reached-us | text | weighs evidence | weighs a claim |
| witt.dw.true-priests-of-gods-own-making | use_note.not_for | as verified reportage | as reported fact |
| witt.dw.what-we-have-never-settled | use_note.not_for | evidence that households did or did not keep | anything showing that households did or did not keep |
| witt.force.papal-force-ongoing | description | the Table Talk records these exact words | the Table Talk gives these exact words |
| witt.force.popular-insurrectionary-force | description | is known to us only from a source several steps removed | we know only from a telling several steps removed |
| witt.force.the-turk | description | no text of ours records any military event | no text of ours tells of any military event |
| witt.gravity.german-for-the-people | description | testimony records late in | testimony tells of late in |
| witt.gravity.household-catechism | description | No visitation record ... confirms that any household did it | No visitation report ... tells that any household did it |
| witt.gravity.two-governments | use_note.not_for | the war is known to us only from a source several steps removed | we know the war only from a telling several steps removed |
| witt.story.brussels-martyrs | use_note.not_for | as verified reportage | as reported fact |
| witt.story.first-german-mass-sung | absent_detail | no order of service of ours confirms what else | ... tells what else |
| witt.story.household-and-kate-on-prayer | use_note.not_for | a dated, verified transcript | a dated, word-for-word transcript |
| witt.story.household-and-kate-on-prayer | claim_guards | than the source supports | than what we hold supports |
| witt.story.household-catechism-lesson-typical-practice | telling | No source names a single household | No text of ours names a single household |
| witt.story.household-catechism-lesson-typical-practice | absent_detail | No source of ours; no visitation record ... confirms | No text of ours; no visitation report ... tells |
| witt.story.household-catechism-lesson-typical-practice | use_note.not_for | no visitation record or register confirms it | no visitation report or register tells of it |
| witt.story.prayer-for-rain-1532 | absent_detail | no weather record backs | no weather log backs |
| witt.story.prayer-for-rain-1532 | use_note.not_for | as independently verified | as backed by any second teller |
| witt.story.speratus-hymn-under-the-window | use_note.not_for | verified fact | sure fact |
| witt.term.martyr | use_note.not_for | a bare fact record | a bare list of facts |
| witt.voice.craft | flavor_notes | where a checked quote record backs the exact wording | where we have checked the exact wording |

Noted, not edited (not flagged by the lister): "verified reportage" remains in prefer_instead lines of witt.dw.true-priests-of-gods-own-making, witt.story.brussels-martyrs and witt.demo.true-priests-by-no-ordination, and "visitation records" in the use_note.means of witt.contested.household-catechism-reception. The detector does not read those fields.
False hits: none. Escalate: none.
Gate: lister TOTAL 0; `python -m engine.m10.cli records witt` PASS.

### Detector residue, round 2

Drafter Sonnet. Recheck: reviews/witt_recordtalk_residue_R1_review.md, one finding, applied in the reviewer's wording.

| record id | field | before | after |
|---|---|---|---|
| witt.voice.craft | voice_craft[quotation].note | We quote only where we have checked the exact wording. | We quote only where a checked quote backs the exact wording. |

False hits: none. Escalate: none.
Gate: lister TOTAL 0; `python -m engine.m10.cli records witt` PASS.

## Merge with the N1 absence rule (#2017), under Mark's reconciling ruling, 2026-12-16

Method: every conflict hunk took main's factual text (the 1543 treatise is named, not "not held"; Rome's Confutation and the 1527 visitation letters are in the Library; the 1525 writings are quoted), then every record-talk hit in it was rewritten in the world's own words. Hunks in voiced fields only, so no unvoiced-field preference applied. No quote `text` or `modern_rendering` was touched.

| record id | field | main's text | HEAD's text | resolved text | why |
|---|---|---|---|---|---|
| witt.contested.household-catechism-reception | use_note.not_for | "the prescribed program itself, which is attested"; "visitation records, since none is quoted here" | "which both voices state in full"; "since we hold none" (denied the visitation protocols) | "which both voices state in full"; "the visitation reports, since none is quoted here" | main's fact (reports not quoted, not "not held"); HEAD's wording for "attested" |
| witt.demo.record-thinnest | exchange | Marburg told in full; "has not come down to you"; "falls outside our record"; names the 1543 treatise, does not quote | "we do not hold" the argument, Zwingli unnamed, 1543 "not held" | main's Marburg and 1543 facts; "falls outside what we hold"; "how the argument felt from our side, we do not tell" | main's corrections; comedown line voiced as a plain limit |
| witt.dw.cold-and-careless-among-us | text | "We cannot tell you whether he was right about how bad it really was" | "We do not have the parish reports that would tell us" | main's text | no record-talk; avoids denying the reports |
| witt.dw.true-priests-of-gods-own-making | text | "We give you no outsider's account... the Confutation... Our own Apology quotes it and answers it." | "We have no account... only at one remove... We never have it in its own words." | main's text | Confutation is vendored; HEAD denied it |
| witt.dw.true-priests-of-gods-own-making | positions | "we give no outsider's account..."; Luther's ballad is for these two, he later named others | "we hold no independent outside account..."; "Among all we hold, no one else lost their life" | main's text | main's fact (Luther named other martyrs) |
| witt.dw.what-we-have-never-settled | text | "We name that treatise. We do not quote it, and we do not describe its argument." | "We do not hold that treatise, so we cannot say what it argued." | main's text | main's fact |
| witt.dw.what-we-have-never-settled | positions | "is not attested in his own dated letter"; "We quote the 1525 writing... name the 1543 treatise" | "is not mentioned"; "We do not hold the 1543 treatise" | "is not named in his own dated letter"; main's 1525 and 1543 line | "attested" is record-talk; main's fact |
| witt.dw.what-we-have-never-settled | use_note.not_for | "evidence that households did or did not keep..."; "1543 treatise, which we do not quote" | "anything showing that households..."; "not among what we hold" | "anything showing that households..."; main's "which we do not quote" | "evidence" is record-talk; main's fact |
| witt.force.internal-radical-force | description | "these sermons are well documented. The outcome, which we see only at one remove" | "we hold these sermons. The outcome, which we have only at one remove" | "and we hold these sermons. The outcome, which we see only at one remove" | "documented" is record-talk |
| witt.force.papal-force-initiating | description | "Luther's answers quote Alveld and Emser, and we give their words only as he quotes them." | "We have all of this only as quoted by the side that answered it..." | main's text | no hit; main's fact |
| witt.force.papal-force-ongoing | description | "That the confession makes this argument is documented... We give the Roman side... only as the answering side quotes it." | "We hold the confession making this argument... appears in our texts only as..." | "We hold the confession making this argument,..."; main's last sentence | "documented" is record-talk |
| witt.force.territorial-princely-force | description | "the 'inspecting arm,' which Luther's 1527 letters on the visitation show at work" | "none of our texts shows directly" | main's text | main's fact (the 1527 letters are vendored) |
| witt.force.the-turk | description | "This is well documented as the Augsburg Confession's own preface... no text of ours reports a Turkish army reaching Saxony" | "We hold this as the... preface... no text of ours tells of any military event" | "We hold this as the Augsburg Confession's own preface"; main's last sentence | "documented" is record-talk; main's narrower fact |
| witt.force.transmission-within-the-worlds-life | description | "No book of the parish's own life has come down to you... their reports are not told here" | "We hold no book of the parish's own life... we do not hold their reports" | "We give no book of the parish's own life. The visitors wrote down... but their reports are not told here." | comedown rule; the reports exist in the Library, so no "do not hold" |
| witt.gravity.household-catechism | description | "Our only report of how it was received is two letters of Luther's from 1530." | "We hold nothing that tells how it was received." | main's text | main's fact; no hit |
| witt.gravity.promise-and-sign | description | "with a documented shift... Luther's German Mass of 1526 sets out the service order." | "with a shift inside the world that our own texts show... We hold no service order of our own." | "with a shift inside the world that our own texts show"; main's German Mass sentence | "documented" is record-talk; main's fact |
| witt.gravity.two-governments | description | "is attested at the Diet. We do not describe its legal settlement of 1555... is told here through" | "We have its climax... Its legal settlement of 1555 lies outside every text we hold" | main's text, "attested" changed to "shown" | "attested" is record-talk |
| witt.limit.1543-treatise-not-held | statement | "We name that treatise. We do not quote it, and we do not describe its argument." | "We do not hold that treatise, so we cannot say what it argued" | main's text | main's fact; the limit stays (not quoted, not described) |
| witt.limit.no-outsider-witness | statement | Two of Rome's documents accused us (the 1520 bull, the 1530 Confutation); neither describes us as an outsider saw us | "Nothing we hold gives an outsider's own account of us... only at one remove" | main's text | main's fact |
| witt.limit.record-thinnest | statement | Marburg told; "has not come down to you"; "in more than one of his letters" | "we do not hold the argument... No text we hold names Zwingli... once" | main's Marburg facts; "how the argument felt from our own side, we do not tell" | main's corrections; comedown line |
| witt.story.first-german-mass-sung | absent_detail | "What Walter wrote is told here as others quote it... this telling does not say..." | "We do not hold Walter's letter as a document in its own right" | main's text | no hit; avoids the denial |
| witt.story.household-and-kate-on-prayer | absent_detail | "One line of a letter of Luther's quotes her... it reaches us through several hands" | "We hold no other recorded words from Katharina... we have it through several hands" | main's text, "it reaches us" changed to "we have it" | main's fact (the letter line); "reaches us" is record-talk |
| witt.story.household-catechism-lesson-typical-practice | telling, absent_detail | "No source describes a single household keeping it"; one letter of Luther's names a father, son and two boys | "No text of ours names a single household"; no visitation report, parish register, lay witness | main's text, "No source" changed to "No text of ours" | main's fact (the one letter); "source" is record-talk |
| witt.voice.craft | flavor_notes (honest-limits stance) | "One woman's question about prayer has reached you; no woman's own account... has"; 1543 treatise named, not quoted | "we hold one woman's question... 1543 treatise is not held" | "We give one woman's question about prayer; we give no woman's own account of her formation."; main's 1543 sentence | comedown rule; main's fact |
| witt.voice.craft | guard | "Few women's own words come down to us... one line of Katharina's"; "No ordinary pastor's own voice has come down to you" | "No woman's own word is among what we hold - one question"; "We hold no ordinary pastor's own voice" | "We give few women's own words - one question... and one line of Katharina's"; "We give no ordinary pastor's own voice" | comedown rule; main's fact (Katharina's line) |
| witt.core.witt | horizon | "Our own record runs thickest... anything our own record does not carry"; years after told through the book | "What we hold runs thickest... What is not ours is anything we do not carry from inside" | HEAD's wording; main's "told here through the book's gathering" | "our own record" is record-talk |
| witt.core.witt | thinness | Visitation reports "not quoted here"; "Almost none of them speaks in our own record"; "has not come down to you"; 1543 named | "we do not hold its reports. We know of them only by reference"; "we hold no object and no outside witness" | main's facts (reports not quoted; Katharina's line; 1543 named); "speaks in what we hold"; "how that argument felt from our own side, we do not tell"; "We give only a line or two of any woman's own words" | record-talk and comedown rules; main's corrections |
| witt.core.witt | cautions | "Few women's own words come down to us"; 1543 "we do not quote"; "we name the treatise" | "We do not hold that treatise" | main's text, "We give few women's own words" | comedown rule; main's fact |
| witt.core.witt | voice_craft note (visitation reports) | "Those reports were made. We do not tell them here." | "we do not hold them" | main's text | main's fact; no hit |
| witt.core.witt | voice_craft note (1543) | "We name the treatise. We do not quote it..." | "We do not hold the treatise" | main's text | main's fact |
| witt.core.witt | voice_craft note (after founder's life) | "are told here through the confession's book" | "We hold the years... only through" | main's text | no hit |

Comedown fields outside the conflict hunks, same ruling: witt.dw.one-holy-church-forever `text` and witt.limit.record-thinnest were rewritten to "how the argument felt from our own side, we do not tell" (a limit voiced as the world's own, not as a loss after its years).

Gates: `rt_hits.py witt` TOTAL 0; `python -m engine.m10.cli records witt` PASS; no conflict markers; no "come down to you/us" in any voiced field.

### Flags for the builder

- No `modern_rendering` was in conflict; none taken from main.
- witt.dw.one-holy-church-forever `tensions` (unvoiced) still says "has not come down to you" and "our record does not reach past our founder's own lifetime". Left as is: the field is not voiced and the detector does not read it. A builder may reword it.
- The Marburg felt-experience limit ("how the argument felt from our own side, we do not tell") is voiced as the world's own limit. I could not tell from the record whether the world never wrote it down or it was lost later. If lost after 1580, the builder should move it to `why_sources_cannot_answer` or a `divergence_note`.
- witt.dw.cold-and-careless-among-us, witt.dw.true-priests-of-gods-own-making and witt.story.first-german-mass-sung took main's text unchanged; the three describe works now known to be in the Library (parish reports, Confutation, Walter's letter as quoted).

### Merge, round 2 (after witt_n1merge_R1_review)

| record id | field | before | after | finding |
|---|---|---|---|---|
| witt.demo.record-thinnest | exchange | One great event also falls outside what we hold. | One great event also falls outside what we tell. | W1 |
| witt.core.witt | thin_topics[].note (Marburg) | ...but we hold no account of what that argument felt like from our own side; we hold our own stated position, not the argument's own felt memory. | Our fellowship broke plainly with the cities who read the Supper differently. How that argument felt from our own side, we do not tell. We give our own stated position, not the argument's own felt memory. | W2 |
| witt.limit.no-outsider-witness | statement | ...It is not ours to answer from inside. Nothing we hold touches it. | ...It is not ours to answer from inside. | W3 |
| witt.voice.craft | flavor_notes (place) | what we hold does not reach past Wittenberg | what we can tell of households does not reach past Wittenberg | W4 |
| witt.story.household-and-kate-on-prayer | absent_detail | we hold no letter of her own and no second conversation. | we give no word of hers and no second conversation. | W5 |
| witt.contested.household-catechism-reception | use_note.means | ...and the visitation records it rests on are held only as a named absence. | ...and the visitation reports it rests on are not quoted here. | W6 |
| witt.figure.luther | claim_guards | a biographical detail that none of our texts state - no birth date | a biographical detail we must not supply - no birth date | retrieval-negatives-structured (outside the resolution) |
| witt.figure.melanchthon | claim_guards | any detail that none of our texts state - only | any detail we must not supply - only | retrieval-negatives-structured (outside the resolution) |

## Reading bar for the fields the sweep touched (regate), 2026-12-17

| record id | field | before (FK/FRE) | after (FK/FRE) | full new text |
|---|---|---|---|---|
| witt.contested.household-catechism-reception | claim | 23.6/9.7 | 7.0/63.6 | From 1529 on, the founder and the confessional voice laid down a program of household catechism. It failed at the parish level, in substance. The Saxon visitations reported on it. They found it preached, printed and administered. They found that Saxon homes and congregations did not, in fact, learn it or hold to it. |
| witt.dw.cold-and-careless-among-us | positions[1] | 15.2/41.6 | 7.2/63.5 | that testimony is real, but it is only testimony. It is not a report from any actual parish. We do not let it stand as proof of what any specific congregation was actually like |
| witt.dw.how-the-promise-reached-us | positions[3] | 12.6/57.9 | 4.8/79.0 | the resurrection is confessed, not argued. The household's own weekly creed states it as a settled 'Yes, this is true.' It is not a case built to convince a doubter |
| witt.dw.what-we-have-never-settled | positions[0] | 22.6/9.7 | 6.6/63.3 | we cannot say if ordinary households took in the household catechism program. It may have been only preached and printed. Practice may have fallen short. That is genuinely unsettled in all we hold. Our founder's word is not a village's own report of itself |
| witt.dw.what-we-have-never-settled | positions[2] | 14.3/52.9 | 5.8/75.4 | even our founder's most famous act is not named in his own dated letter from those same days. That act is nailing his theses to a church door. The letter speaks only of a private, deferential request |
