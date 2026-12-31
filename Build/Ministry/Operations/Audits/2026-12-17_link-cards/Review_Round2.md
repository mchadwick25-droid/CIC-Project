# Review, round 2 of 3: the twelve LINK items on the tree (2026-12-17)

Reviewer: independent Opus, round 2, a targeted recheck. Scope: only the fixes listed under "Round 1 changes" in `Record.md`, read in `git diff main -- cic-website/data/world-census.json`, `Lines.md` and `Contested_Claims.json`, plus any new defect those fixes brought in. M1 and M10 were left for Mark on purpose and are not rechecked.

Commands run:
- `node tools/validate-census.mjs --skip-quotes cic-website/data/world-census.json`: 631 movements, 738 edges, 10 eras, 0 errors, 4 warnings (the four existing shortName warnings).
- `node --test Build/tools/generate_tree_pages.test.mjs`: 68 tests, 68 pass, 0 fail.

## Item by item

| Item | Result |
|---|---|
| B1, IX.74 headline | Resolved. The 1950 period reads "Raids on the religious orders in Czechoslovakia and Hungary". Both lines hold it: Vlček has "přepadeny mužské kláštery" for Czechoslovakia and "vtrhly do desítek mužských i ženských klášterů" for Hungary. "Closed" and "men's orders" are gone from the census and the regenerated tree page. |
| B1, IX.74 `why` | Resolved as to the blocking point: no "closed", no "governments". The sentence is credited to Vlček. A smaller wording point remains (N1 below). |
| B1, IX.74 teaser | Resolved. "the raids on the religious orders in 1950" says no more than the two lines. |
| B2, VIII.55 | Resolved. The basis now ends "The tree carries it on in The Maronite Church After 1906." That matches the new row's name and the edge. The rest of the row is unchanged. |
| B2, VIII.60 | Resolved. The basis now ends "The tree carries it on in Vietnamese Catholicism After 1906." That matches the new row's name. No other census text says the tree lacks a successor for these two rows. VIII.52's clause still stands, as it should. |
| M2 | Resolved. The `uncertain` entry says "General Ríos Montt" and "Amnesty International (1987)". "The army's leader" no longer appears anywhere. |
| M3 | Resolved. The address's own word "mandate" is used, and the line ends "once the Supreme Court's mandate was turned over to the federal district court". |
| M4 | Resolved. (a) "Hansard is the record of debates in Parliament." (b) The note is the plainer wording, and it states the Bell reading as an inference. |
| M5 | Resolved. `when` is "1998". The reference reads "vol. 4 (1999 reprint)". The note says the passage was read in the 1999 reprint and the first edition was presented in April 1998. Volume 1 supports this (the speech of 24 April 1998). |
| M6 | Resolved. The Murphy source note says the chapter prints no date and that the year rests on the mirror's address (26 November 2009). |
| M7 | Resolved. "complaints of child sexual abuse against clerics". |
| M8 | Resolved. "two other East Asian traditions". "Entries" is barred by the validator, so this word is acceptable. |
| M9 | Resolved. `Contested_Claims.json` has a `scope` line. It says all four sides come from REMHI, that no other source has been opened, and that the Contested grade rests on ruling Q12. |
| Lines.md | Resolved. The E-83 rights phrase reads "所賜予" in `Lines.md` and in the census source list. The E-06, E-30, E-50 and E-62 rows match the revised card text. |

## New finding

### N1. MINOR (not blocking): IX.74 `why` still joins the two countries a little too closely.
The `why` reads: "In 1950, Vlček writes, raids on monasteries and convents removed monks and nuns in Czechoslovakia and Hungary." Read plainly, this puts convents and nuns in both countries. But Vlček's line for Czechoslovakia is about men's houses only ("mužské kláštery", "řeholníci", Action K). Convents and nuns come only in his Hungarian line. The sentence is credited to Vlček, so it gives him a claim the card does not show. It is not false history: Czech convents were also cleared in 1950. That is why this is minor. The wording also followed round 1's own suggestion. A tighter version would be: "In 1950, Vlček writes, raids removed the monks of Czechoslovakia's monasteries, and in Hungary the monks and nuns." Fixing it does not need another review round. A spot check of the one string is enough.

No other new defect was found in the changed strings. Each one is short, active and plain, with no assistant-voice tells.

## Verdict

**Both blocking findings (B1, B2) are resolved. M2-M9 and the Lines.md fix are resolved. No blocking finding is open.** I recommend fixing N1 in the same pass before merge, but it is not a condition. On this round, the change is approved to proceed. M1 and M10 still go to Mark, as directed.
