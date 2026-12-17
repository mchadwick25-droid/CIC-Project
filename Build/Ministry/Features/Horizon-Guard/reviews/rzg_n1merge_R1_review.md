# rzg: N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: the 10 conflicted rzg records and `rzg.limit.no-teaching-on-wealth-or-marriage` (auto-merged, edited by the drafter), read against main and against this branch. Window: to 1650.

## Checks

- `rt_hits.py rzg`: TOTAL 0.
- `python -m engine.m10.cli records rzg`: PASS (existing waiver: no search_record).
- `gate_absence_voiced` / `gate_unvendored_but_mapped` (rzg): 0 findings. `python -m engine.m9.enforce` on the merged tree reports nothing for rzg.
- Quote `text` / `modern_rendering`: unchanged. `rzg.quote.zwinglis-last-words` changed only a `not_for` line (g passes).

## Findings (substantial)

**R1. `rzg.core.the-reformed-cities-zurich-and-geneva`, `thin_topics[].note` (ordinary practice).** The resolution turned main's "No surviving account of ordinary daily or lay religious practice at either city" into "We hold no account of ordinary daily or lay religious practice at either city." Inside the window the cities did hold such accounts: Geneva's Consistory registers are the main one, and this world's own resolved records now say "The Consistory kept those registers". The line therefore voices a Library gap (the registers are not in the Library) as the world's own absence, which N1 forbids. It also contradicts the resolved `rzg.limit.consistory-case-narrative`. Replacement, in the same field:
> We give no account of ordinary daily or lay religious practice at either city. Doctrine and confession are richly held; daily texture is almost entirely absent.

## Changed records with no finding

- `rzg.witness.not-a-death-he-sought`: PASS. Main's "we tell no saint's life of him" corrects this branch's "we hold no hagiography anywhere among our writings". The `not_for` "a claim that we hold his last words from someone who heard them spoken" keeps the limit.
- `rzg.force.1541-ecclesiastical-ordinances-consistory-founding`: PASS. The dated draft is main's fact. Dropping "not in our hands" is right under N1, because the draft is in the Library. The Library facts went to `confidence.divergence_note`, which keeps the limit (the registers are not in the Library).
- `rzg.force.synod-of-dort-international-dimension`: PASS. Main's delegates, Deodatus and Tronchin for Geneva, are correct, and this branch's "No text of ours tells it" was false.
- `rzg.gravity.consistorial-church-discipline`: PASS. "Geneva's own weekly practice, case by case, we cannot show" voices the limit as the speaker's own.
- `rzg.limit.consistory-case-narrative`: PASS. The registers are said to exist, and "We do not tell them here" keeps the limit.
- `rzg.limit.dentiere-and-womens-voice`: PASS. Main's text: the 1539 Epistre to Marguerite of Navarre, signed M. D., with its argument given. The unabridged-edition limit is kept in `why_sources_cannot_answer`, and "what it cost her herself ... we cannot say" stays voiced.
- `rzg.limit.hagiography-refused`: PASS. Crespin's martyrs' book (in the window and in the Library) is named and "not told here", and the refusal of saints' lives stays.
- `rzg.limit.marburg-bolsec-perrinist-narrative`: PASS on (a) to (e). Not a finding, under (f): the resolved `use_note.means` is one 40-word sentence. Suggested split: "The Marburg Colloquy, the Bolsec controversy and the Perrinist crisis are events we know of. Men who sat in the room reported Marburg. For Bolsec and the Perrin conflict, the first-hand telling is Calvin's own letters."
- `rzg.limit.no-teaching-on-wealth-or-marriage` `not_for` (not a conflict): PASS. "beyond what its draft says" matches the 1545 draft ordinance named in `why_sources_cannot_answer`.
- `rzg.core...` `body`, the Dort sentence and the thinness paragraph: PASS. "is thin" and "Calvin's own words give the general teaching plainly" replace "thin evidence" and "well attested" with nothing lost. The `cautions` guard ("Rest no claim on Geneva's consistory registers, on Beza's letters or his Tabula praedestinationis, or on anything of Marie Dentiere's beyond what her 1539 letter says") is a guard, not a voiced absence, and stands. The Beza note ("no part of what we can speak from") states a speaking limit and denies nothing the world had.

## Rulings on the drafter's flags

- **Geneva 1541 Ordinances: is the limit kept?** Yes. The draft is in the Library, so "we do not hold" was false and had to go. The fact that the draft and the 1576 revision are held, and the registers are not, now sits in `confidence.divergence_note` on both the 1541 force and the consistorial gravity.
- **Consistory registers: is the limit kept, and does the gravity record need a home for it?** The limit is kept in three places: voiced in the gravity ("Geneva's own weekly practice, case by case, we cannot show"), voiced in `rzg.limit.consistory-case-narrative` ("The Consistory kept those registers ... We do not tell them here"), and unvoiced in the gravity's own `confidence.divergence_note` ("Geneva's Consistory registers are not in the Library"). The flag's premise is wrong: the gravity record did have a free unvoiced field (`divergence_note` was null on this branch), and the merge now fills it. No further home is needed.
- **No "has come down to" in voiced fields:** confirmed.

## Outside the resolution (not counted)

This branch's own lines outside the conflict set should get the R1 test in a follow-up sweep: `rzg.limit.ordinary-daily-practice` `statement` ("we do not hold in our own words"), `rzg.limit.material-culture-and-worship-space` `statement` ("No text we hold describes it directly"), and `rzg.witness.what-a-stranger-would-notice` `text` ("No account we hold describes these rooms directly").

Verdict: REVISE
