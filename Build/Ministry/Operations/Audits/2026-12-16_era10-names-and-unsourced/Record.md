# E10S-3 and E10S-4: era 10 search names and items named with no source held (2026-12-16)

Rulings: Mark, 2026-12-14, "Era 10 gate questions all recommended": Q9 (a), one batch of era 10 search names, each resting on its row's own words; E-100 (a); Q10 (b), the 66 group F items in a per-era list on the method page. Mark, 2026-12-16, "Add the told here label" (the kind shown in search). No metered model spend.

## E10S-3: search names (data release 64)

- 94 rows added to `cic-website/data/search-names.json` (now 134). Draft: `E10S-3_Draft_Table.md` and `E10S-3_rows.json` (Sonnet). Every basis is a word-for-word line of the target entry, checked by `tools/validate-census.mjs`.
- Kinds: 92 rows are "told here", shown in search as "told in this entry": a person, event, body or place the entry tells. Two are "other name": Religious Right and Underground church (Ukraine), which name the whole entry. Cane Ridge, added on 2026-12-05, moves to "told here".
- Held: 38 lines, listed with reasons in the draft table. Among them: names told only in a gap story (Hebrides Revival, Le Chambon, Uniting Church, Karen Christians), which a search name cannot target; Jonestown, whose word stands only in source titles; Billy Graham, whose item (E-07) is not told yet; and three AF names outside the ruled batch (Coptic Orthodox Church, Copts, Ethiopian Orthodox Tewahedo Church).

## E10S-4: named with no source held

- 66 rows added to `cic-website/data/named-no-source.json` (now 114), `loggedIn` "era 10", none with a source held. Draft: `E10S-4_Draft_Table.md` and `E10S-4_rows.json` (Sonnet). Names carry no date; the method page lists them under "Era 10 (1906-c. 2010)".
- "Held" follows the 2026-12-05 rule: a Library file recorded against the item and bearing on it. E10S-1 vendored for only two group F passes (AF-04 and NA-06). Neither bears on its item as named: the Bazin lives serve Foucauld's own Who entry (the item is "The monks of Tibhirine"), and Bryce and the Meriam report serve the schools story (E-24).
- E-117 is named "Latino Christians in the United States": the Chávez fast at Forty Acres has a held, checked source (Dorothy Day, *Catholic Worker*, June 1969) and goes to E10S-5.
- Code: the validator, the page generator and the method page take "era 10"; the page's count paragraph names both checks.

## Reviews (Opus; three rounds, the cap)

- Round 1: `Review_Round1_E10S-3.md`, `Review_Round1_E10S-4_and_Library.md`. Revise.
- Round 2: `Review_Round2_E10S-3.md`, `Review_Round2_E10S-4_and_Library.md`. Revise (two E10S-4 rows, one E10S-3 row).
- Round 3: `Review_Round3.md`. Approved to proceed, E10S-3 subject to Mark's answer on the label, given the same day.
