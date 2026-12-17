# syr - N1 / record-talk merge resolution, review round 1

Reviewer: Opus
Date: 2026-12-16
Cycle reset: the N1 merge and Mark's reconciling ruling are significant new material after clearance (Library Decision Log ruling 2026-09-29); this is round 1 of the new cycle.

Scope: `git diff HEAD -- records/syr` and `git diff MERGE_HEAD -- records/syr`, every voiced and guard line, against rulings 1-4 and checks (a)-(g). Window 200-410. No conflict markers remain.

## Changed records

| record | field | verdict | note |
|---|---|---|---|
| syr.core.syriac | cautions | PASS | Item 6 takes main's Diatessaron wording (N1), and the other items keep HEAD's text. Item 4 is checked below. |
| syr.core.syriac | thinness | PASS | "We hold no ..." lines are in-world absences, not Library gaps. |
| syr.contested.aphrahat-episcopacy, syr.contested.rabbula-peshitta | use_note.means | PASS | main's clean changes; no record-talk. |
| **syr.story.jacob-nicaea** | telling, absent_detail | **FINDING S-1** | |

No quote `text` or `modern_rendering` differs from both sides.

## Finding

**S-1 (substantial, horizon breach). `syr.story.jacob-nicaea`.** Main added "One later writer calls him a champion of the faithful there" (telling) and "one later writer's word that he was a champion of the faithful there" (absent_detail). Main's own ledger names the writer: `Build/worlds/syr/Open_Gaps_Tracking.md` says "Theodoret's Religious History (through an editor's note, npnf203:11110-11118)". Theodoret wrote around 440, after the window closes in 410. The voice cites him unnamed, but it is still relaying a post-window writer as its source, which is what check (e) forbids. Main's fact is kept by moving it to an unvoiced field:

- `telling`, second paragraph: replace `No speech of Jacob's at the council is told here. One later writer calls him a champion of the faithful there. No document from the fourth century itself confirms that he was there.` with `No speech of Jacob's at the council is told here. No document from the fourth century itself confirms that he was there.`
- `absent_detail`: replace `No speech of Jacob's at the council is told here - only the memory of his presence and his stand, and one later writer's word that he was a champion of the faithful there.` with `No speech of Jacob's at the council is told here - only the memory of his presence and his stand.`
- `text` (unvoiced, decision 24): append ` Theodoret, writing after our years, calls him a champion of the faithful there.`

## Flags

- **cautions item 4, "at least nine" Demonstrations, four on Jewish practice.** Confirmed against Parisot's preface (cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, about lines 1285-1400). He gives the anti-Jewish set as:
  - Dem. 11 (circumcision), 12 (Passover), 13 (Sabbath), 15 (foods);
  - Dem. 16 (the peoples in place of the People), 17 (Christ the Son of God), 18 (virginity), 19 (the Jews' regathering), 21 (persecution).

  That is nine, and Dem. 23 is often counted as a tenth. The four on practice are 11, 12, 13 and 15, exactly as the caution names them. Main's "about four" understated it, and HEAD's count stands. PASS.
- **thinness "We hold no ..." for lay believers, Jewish voices and enslaved people.** None is a held work denied. No Jewish reply to Aphrahat and no lay or enslaved writing from the window is in the map or known to have existed. PASS.

## Checks

- `rt_hits.py syr`: TOTAL 0.
- `engine.m10.cli records syr`: PASS.

Verdict: REVISE
