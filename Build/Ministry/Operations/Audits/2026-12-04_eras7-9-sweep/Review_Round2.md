# Eras 7-9 sweep: review round 2 (targeted recheck)

- **Reviewed:** `Merged_Record.md` and `Merged_Record.json` as regenerated after round 1.
- **Scope:** A targeted recheck, not a full re-read. It covers the round 1 findings, the three Decision-Log entries of 2026-12-04, the ten "Earlier ruling on this ground" lines, group F, section 8, Q9 and the counts.
- **Verdict: revise.** There are 3 blocking findings, each small and mechanical.

## Blocking findings

1. **S-24's earlier-ruling line misstates the ruling.** The line reads "Gap sweep 2026-11-09 item 21 ('leave out / hold for now')". In `2026-11-08_tree-gap-sweep/Outcomes.json`, item 21 is a principle (P3), and the outcome reads: "Held as a named gap; dashed thread on the map; wanted texts queued with the source-research thread; built when they arrive." The words "leave out" come only from the recommendation column of `candidates.md`, line 44. The fix: quote the outcome as it stands.

2. **Group F names say more than the group's rule allows.** The rule, from the Decision-Log entry "What has no opened source is still named" and the record's own heading, is name, kind, place, evidence state and source wanted. Several entries add dates or history with no state:
   - S-94 and S-87 drop the [S] that NA's holds table gives: H-2 reads "1699 to 1803 [S]" and H-3 reads "1573 to 1704 [S]".
   - S-116 ("Lucaris's gift to Charles I"), S-109 (1637), S-110 (1606), S-105 (1817), S-83 (1634/1649), S-90 (1569) and S-82 (1549-1650/1630-54) carry dates or events that the passes give with "no source opened". They should either be marked [S] or be cut.
   - S-100 adds "(Hervormde Kerk)", which appears in no pass.

   The fix: carry each pass's state on every date and event, or cut it, and drop the S-100 addition.

3. **S-01's Holland fold-in puts two V-s facts under a V.** The Amsterdam bullet places Smyth's arrival in August 1608 and his excommunication before March 1609 in a sentence marked only "(V)". In `passes/Pilgrims_in_Holland.md`, section (b), line 42, both facts are V-s (the editor's details). The "V" belongs to the Latin application alone. The fix: mark those two facts V-s.

## Round 1 findings: status

| # | Finding | Status |
|---|---|---|
| 1 | Briggs (S-36) | Fixed. The existing story is named and the gap is defined. I confirmed the Part I and Part III trial papers held are named. Options (a)-(c) are real. |
| 2 | Seabury, D5 | Fixed. D5 is removed, and the span separates the consecration (Dowden, V) from the return (White, V; the 1785 year is [S]). |
| 3 | Laval, Têtu-Gagnon (S-13, Q3) | Fixed. Laval's own letters are listed under "Library holds", and Q3 limits its premise to the years after Laval. The new D9 (12 or 16 June 1659) is fair: it quotes both editors and leaves the date open. |
| 4 | Pilgrims and Mark's direction | Fixed in S-01: (a) is recommended and no search-name option is offered. |
| 5 | S-01 scope | Fixed. Both Decision-Log entries are cited, and the scope options are set out separately as (a)-(d). The fold-in is faithful apart from finding 3 above. |
| 6 | Library lines | Fixed in the entries I sampled. |
| 7 | Re-raised rulings | Replaced by the Decision-Log entry "The sweep does not rest on earlier rulings". Not re-raised; the lines were checked below. |
| 8 | Hubmaier, Bucer | Fixed. S-65 names `huldrych-zwingli` and S-67 names `thomas-cranmer`, each with what the row does not tell. |
| 9 | S-16, S-27 | Fixed. Both are moved to Hold, and the reasons given hold. |

## Earlier-ruling lines (10)

I checked each against its source document. S-03 and S-07 (G89-8), S-08 (G89-28 a), S-17 (G89-39 a), S-28 and S-29 (G89-1 b, LA8-2), S-30 (gap-sweep ruling 7, Nonjurors B), S-88 (Step 0, line 275, and LA8-1) and S-98 (G89-46) are accurate. G89-47 (a) on S-24 is accurate. S-24's item 21 is not (finding 1).

## Spot checks

- **Holland fold-in (5 claims):**
  - The Leyden reply of 12 February 1609 is V. Faithful.
  - Dexter's trades are V-s. Faithful.
  - The Walaeus certificate of 25 May 1628 is V. Faithful.
  - The four reasons and Winslow's two extra reasons are V. Faithful.
  - The Smyth dates are V-s, shown as V (finding 3).
  - The pass's limits are kept, and no line number is carried as verified.
- **Group F:** I sampled 20 entries: S-100 to S-123 in full, and S-82, S-83, S-87, S-90 and S-94. Every name exists in its pass. No V-s or [S] is shown as read. The excess detail is listed in finding 2.
- **Section 8:** It invents no assessment. The Carpathian entry ("stays inside `ruthenian-uniate-18th-century`", P5) and the Armenians in Poland entry ("Left out.", P6) match `Outcomes.json`. AP12 and AP13 (held) match `Slices.md`.
- **Q9:** One question, real options, a recommendation, and no public wording drafted. Non-blocking: recommendation (d) defers the choice instead of choosing among (a)-(c). This is acceptable because the display is open for the gate.
- **Counts:** 123 candidates, D1 to D9 and Q1 to Q9. The JSON counts by kind add up to 123 and match the Markdown.

## Not checked

- The candidates outside the round 1 findings and group F were not re-read.
- No Library quote was re-verified beyond the Holland pass and the Laval and Briggs lines.
