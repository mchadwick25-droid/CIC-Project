# Horizon guard recheck: gallic, round 3

World: gallic (Gallic Christianity: Tours, Marseilles and Lérins, c. 360-450). Round: 3 (targeted recheck, at the review cap). Reviewer: Opus. Date: 2026-12-14.
Verdict: **PASS**

Input: `git diff -- records/gallic/`, compared line by line with the round 2 diff to isolate the round 3 edits; the "Round 3" section of `Build/Ministry/Features/Horizon-Guard/sweep/gallic.md`; the untracked source record `gallic.source.celestine-letter-to-the-gallic-bishops`; and lines 21219-21282 of `cic/texts/facundus-ferrandus-caesarius-dionysius-pl67-lat_migne1865.txt`.

Checks run:
- `scan.py gallic` printed `gallic 0`.
- `gates_world.py gallic` against the baseline: reciprocity 14 (baseline 14), readability 43 (44), status-ready 3 (3), use-note-present 0 (7), cells-required 123 (132), horizon 0 (9). No gate is above its baseline. The gate output is identical to round 2's.
- Scope: round 3 changed 17 files, and only in the fields named below. No `quote.text`, `story.text`, `modern_rendering`, `living_traditions` or `register` change; no notes added; no records deleted.

## R2 findings

| R2 # | status |
|---|---|
| 1 | Applied word for word in all 12 fields: gravity.interior-road description and not_for; story.germanus-scruple-at-morning-service absent_detail and not_for; world_core thinness and the chastity thin-topic note; the not_for lines of quote.germanus-troubled-after-the-nights-teaching, quote.one-substance-three-persons, term.virgin-virginity, term.illusion, term.purity-of-heart and term.brethren. No "has not come down to you" remains in gallic. |
| 2 | Applied word for word in force.africa-and-rome-pressure, gravity.monk-bishop and gravity.grace-and-effort. No "at a distance" remains. The letter's warning about the bishops' rights is supported by the letter itself ("sciant se ... vobis esse subjectos", lines 21277-21279; "quid in Ecclesiis vos agitis, si illi summam teneant praedicandi?", 21281-21282) and by Gibson's prolegomena in the NPNF volume, which the force still cites. |
| 3 | Done by the coordinator (see below). |
| 4 | Applied word for word in all five force descriptions. The remaining uses of "world" in these records are the monks' own sense ("leaving the world", "renounced the world"). |

## The Celestine locus and the divergence_note

The locus now reads lines 21219-21277 in both the force's `sources[]` and the source record's `discovery_channel`. The range is accurate. It opens at the salutation (Venerius named first, 21219-21221) and closes on "conquerentes" (21276) and the start of "Habetote, fratres charissimi" (21276-21277). In between it holds everything `force.contest-over-antiquity` rests on: Prosper and Hilary present and complaining of certain presbyters (21236-21240), "vestrae dilectioni justius imputamus" (21253), "corripiantur hujusmodi ... desinat, si ita res sunt, incessere novitas vetustatem" (21267-21270), and "Recurrerunt ad apostolicam ... sedem ... conquerentes" (21274-21276). The locus text names only the opening complaint, but it says nothing wrong.

The divergence_note is accurate. The letter documents its own direction: it lays the blame on the bishops (21253) and fears their silence is connivance ("Timeo ne connivere sit hoc tacere", 21262). The quotation it gives for Heurtley's Appendix III ("the connivance of certain bishops of Southern Gaul with the unsound teaching of their clergy") is verbatim in `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, line 14869. The confidence levels are right: Documented for Vincent's quotation and for the letter's direction; Contested for whether Vincent held the Massilian position. The field is unvoiced.

## Findings

None. Nothing in round 3 is wrong, unsupported, misleading or a breach.

## For the coordinator

These are outside the round 3 fields and were not introduced in round 3. None is blocking at the cap.

1. force.africa-and-rome-pressure.description. "Celestine's line that novelty should cease to assail antiquity comes to us as Vincent quotes it." Since round 3, the same description says the letter itself came back to the bishops of Gaul, so the line did not reach us only through Vincent. Replace with: `Vincent also quotes Celestine's line that novelty should cease to assail antiquity.`
2. world_core.thinness. "Of the island's own customs, day by day, we have nothing." and "it is the house we know least from inside" put the visitor's gap in the mouths of people who lived on the island. Replace with: `Of the island's own customs, day by day, nothing has come down to you.` and `The island mattered greatly to us, and it is the house you can see least from inside.`
3. Optional. force.contest-over-antiquity.sources[celestine].locus could name all it now covers. Append to the locus: `; the blame laid on the bishops; 'let novelty cease to assail antiquity'; their running back to the apostolic see`. force.africa-and-rome-pressure could also cite `gallic.source.celestine-letter-to-the-gallic-bishops` with locus `cic/texts/facundus-ferrandus-caesarius-dionysius-pl67-lat_migne1865.txt, lines 21219-21282: the salutation naming Venerius first; the presbyters to be subject to the bishops`, since it now states the letter's content as fact.
4. Carried from round 2: several `not_for` lines still route by record id ("which sits in gallic.term.monk-solitary"). They predate the sweep.
