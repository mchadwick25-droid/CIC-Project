# Brief: era 10 completeness sweep, at the eras 7 to 9 detail

Repo: /home/user/CIC-Project. Read only. Write ONLY in your own scratch folder, given in your prompt. Read CLAUDE.md first. Invent no source, date, name or fact. No metered model API calls. Do not commit or push.

## Why

Mark, 2026-12-10: "Can we now do the library scan for era 10 with the same detail as other eras". Shown three scopes, he chose (a). The ruling is in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`, "The era 10 completeness sweep starts, at the eras 7 to 9 detail (Mark)", 2026-12-10.

Era 10 runs from 1906 to about 2010. Its global sweep of 2026-11-09 (`Build/Ministry/Features/Atlas-World-Map/Design/StepZero-Eras/CiC_Step0_Era10_GlobalSweep_V1_0.md`) covered Africa; Latin America and the Caribbean; Asia and the Pacific; and Eastern Europe, the former Soviet world and the Middle East. It tested traditions only. It did not cover North America or Western, Southern and Northern Europe.

Era 10 is frozen, so anything you propose comes to Mark as a change order. Nothing on the tree changes in this sweep.

## Your pass: full or complementary

Your prompt says which.

- **Full pass** (North America; Western, Southern and Northern Europe): every river, all six kinds, the names table. Everything below applies.
- **Complementary pass** (the four regions swept on 2026-11-09): look for what that sweep did not look for: stories inside a tradition, gap stories, people (Who), visitor names, and items named with no source held. Do NOT re-test a tradition the 2026-11-09 gate ruled in (it is now a row, or a named line in one). DO test again (a) that sweep's candidates in your region classed "hold" or "enter once" whose condition is not yet met, with the earlier ruling shown as context; and (b) the places its section 2 "Not swept" list gives for your region, which you sweep in full, traditions included. Your prompt lists these.

## Read first

- The roster: `cic-website/data/world-census.json`, key `movements`, the 71 rows with `era` 10 (and the era 9 rows of your region, since a story may run across). Read name, shortName, laneLabel (the "river"), regions, modernCountries, dates, people, relationsSummary, longDescription, timeline. Do not propose what a row already carries; say which row carries it.
- The 62 gap stories: the same file, key `stories` (title, year, text). Do not propose one that exists.
- Search names already given: `cic-website/data/search-names.json`. Items already named with no source: `cic-website/data/named-no-source.json`.
- The era 10 records before this one: `CiC_Step0_Era10_V2_0.md`, `CiC_Step0_Era10_Movements_V1_0.md` and `CiC_Step0_Era10_GlobalSweep_V1_0.md` (all in `Build/Ministry/Features/Atlas-World-Map/Design/StepZero-Eras/`), and their gate rulings in `Build/Ministry/Features/Atlas-World-Map/Decision-Log.md` ("ERA 10 GATE", 2026-11-08; "ERA 10 GLOBAL SWEEP GATE", 2026-11-09). Show an earlier ruling beside a candidate as context; it is never a reason to drop, hold or narrow it (Decision-Log, "The sweep does not rest on earlier rulings", 2026-12-04).
- People already scored: `Build/Ministry/Operations/Audits/2026-11-12_who-scan-era10/Who_Scan_Era10.md` (and the two Opus check notes beside it). A person scored there keeps that score; cite the row. Propose a Who only for a person not in it, or one scored WANTED for whom a held source now exists (say which file).
- The model to match: the eras 7 to 9 sweep, `Build/Ministry/Operations/Audits/2026-12-04_eras7-9-sweep/` (`Sweep_Brief.md`, and one pass folder under `passes/`, e.g. `eras8-9-north-america/`). Match its depth and its file shapes.
- The standard: `Build/reference/L3B-World-Build-Methodology/CiC_L3B_Step0_Movement_Scope_Methodology_V1.0.docx` (python-docx is installed): the Section A floor, B1 to B5 and the tiers.
- The evidence rule for recent movements (Atlas Decision-Log, "Change order: evidence for recent movements (era 10)", 2026-11-08): a defined movement needs its own dated founding texts AND a standard scholarly study. Each item verified or [S].
- Mark's uniqueness test (2026-11-09): "check that they are unique and not tied to other movements, like jesuites moving around the world, that is a single movement". A candidate tied to a movement the tree already carries is not split off.
- The Who test (Church-Family-Tree Decision-Log, 2026-11-15): a Who changed or defended church history or theology beyond their own house or town, and the held sources show it. Living people: follow the era 10 Who-scan rulings (Decision-Log, 2026-11-12); era 10 ends about 2010.
- Mark's directions of 2026-12-04 (Church-Family-Tree Decision-Log): go with what the sources say and give visitors names that lead to the true story; what has no opened source is still named; an open source in any language is a primary source ("or a german translation that is open source when english may not be"); dates may be general where the sources are unclear.
- A story is about the Christians in it: they act, speak or suffer at its center. A happening that only mentions them is a card line, not a story (`Build/Ministry/Features/Church-Family-Tree/Engine/kinds/home.md`, M31, 2026-12-10).

## Era 10's hard part: rights

The Library takes a text printed in 1930 or earlier on its date; an American book of 1931 to 1963 whose copyright was not renewed (R7); and owner-declared free texts. Most of era 10 falls after this reach. So:

- For each candidate, say what the Library holds (`cic/texts/`, `cic/corpus-map/`; grep `cic/texts/REGISTRY.yaml` and the era 10 sections of `Build/Ministry/Features/Source-Library/CFT-Wants.md`), and what it lacks.
- Say whether the wanted source is inside the Library's reach (before 1931, R7, owner-declared free) or only cite-and-link. A candidate whose sources are all cite-and-link is still named; say so plainly.
- Online primary texts count only when opened raw and read (curl the raw text; a fetched summary never counts as read). Studies may be cited with their verification state.

## Rivers to cover

Catholic; Orthodox (Eastern and Oriental); Protestant and Evangelical (Anglican included); Pentecostal and charismatic; Syriac and other Eastern churches; Eastern Catholic churches; Non-Nicene traditions; and independent, indigenous, migrant or diaspora Christianity where present.

For each river: what existed in era 10 in your region that a historian of world Christianity would expect on a family tree, and is it on the roster?

## The six kinds

Sort every candidate into one kind, trying them in this order, and say why it landed there.

1. **Tradition.** A community with its own life over time that passes the uniqueness test and the Step 0 standard. A movement outside church bodies needs the four marks: a beginning, carriers, a name, and recognition as a movement in a study.
2. **Story inside a tradition.** One documented episode whose tradition already has a row. Name the row.
3. **Gap story.** One documented episode that belongs to no single tradition on the map.
4. **Who.** A person who passes the Who test. Name the row they are told within, or "told within no tradition".
5. **Label or search name.** Already told; only the name a visitor would look for is hidden. Give the name and the row that tells it.
6. **Named, no source held yet.** Real, but no source is held or opened. Name the kind it would be once sourced, where it would sit, how far the evidence goes (a study's details only, or nothing opened), and the source wanted. It tells no story.

## Sources and verification

- Primary texts first in `cic/texts/` (grep, rg); then open editions online, read raw.
- Studies: regional histories, ideally by scholars from or of the region; studies the repo already cites come first.
- Non-English sources where the region calls for them, with a published translation beside the original where one exists.
- States: V (you opened the item and confirmed the detail), V-s (a study's details only), [S] (snippet, summary or unopened). Only V carries a sentence. Never upgrade a state.

## Output (in your scratch folder)

- `candidates.md`: a river-by-river table (river | roster has | gap | candidate). Then one section per candidate:
  - kind (one of the six) and the reason; span;
  - dates, region, countries and river;
  - for a tradition: Section A on a dated statement or "not yet assessable", B1 to B5, the tier, and the four marks where they apply;
  - the evidence list with verification states; "Library holds" and "Library lacks" as two lines; inside reach or cite-and-link;
  - overlap with existing rows, gap stories, search names and the era 10 Who scan;
  - an "Earlier ruling on this ground" line where one exists;
  - a recommendation;
  - one question for Mark, with options and a recommendation.
  Rank candidates by weight in the era's global story. Pass ids: your pass code, then a number (e.g. NA-01).
- `names.md`: names a general visitor would look for in era 10 in your region (at least 20 for a complementary pass, at least 30 for a full pass), each with the row or story that tells it, or "not told", and the way-in name.
- `candidates.json`: the candidates, structured (id, title, kind, span, region, countries, river, rows_overlapping, evidence[{item, state}], library_holds, library_lacks, reach, earlier_ruling, recommendation, question{text, options, recommended}).
- `summary.md`: the river table, the ranked list with kinds and recommendations, what you did not reach, and at most 10 notes.
- `progress.md`: one line as each section is finished, so a stopped pass can be picked up.

Do NOT draft census copy. Return the summary only.
