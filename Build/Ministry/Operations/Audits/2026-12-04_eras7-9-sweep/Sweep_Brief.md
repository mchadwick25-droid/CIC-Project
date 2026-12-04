# Brief: eras 7 to 9 completeness sweep, one pass, every river

Repo: /home/user/CIC-Project. Read only. Write ONLY in your own scratch folder, given in your prompt. Read CLAUDE.md first. Invent no source, date, name or fact. No metered model API calls. Do not commit or push.

## Why

Mark, 2026-12-04: "lets look at era 7 - 9 (ten will be another challents), i feel like we are missing a lot of movements, like pilgrims, great awakeinging?, what about other parts of the world".

The eras 8 and 9 sweep of 2026-11-10 covered Africa; Latin America and the Caribbean; Asia and the Pacific; the Middle East, Caucasus, Russia and Eastern Europe. It did not cover North America or Western and Northern Europe. Era 7 (1517 to 1650) has had no global sweep. This sweep covers those holes. Your prompt gives your era and region.

Eras 7 to 9 are frozen, so anything you propose comes to Mark as a change order. Nothing on the tree changes in this sweep.

## Read first

- The roster: `cic-website/data/world-census.json`, the movements of your era or eras. Read name, shortName, laneLabel (the "river"), regions, modernCountries, dates, people, relationsSummary and longDescription. Read the rows of the era before and after in your region too: a story may run across. Do not propose what a row already carries; say which row carries it.
- The 62 gap stories on the map, in `cft-website/index.html` (search "DocStor"). Do not propose one that exists.
- The earlier sweep and its rulings, so nothing ruled is raised again: `Build/Ministry/Features/Atlas-World-Map/Design/StepZero-Eras/CiC_Step0_Eras8-9_GlobalSweep_V1_0.md`, and in `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md` the entries "P2-G89 at Mark's gate" and "P2-G89b carried out" (2026-11-10). Two breaks it left uncovered: the Scottish church after 1650, and the Swedenborgian New Church after 1815.
- The standard: `Build/reference/L3B-World-Build-Methodology/CiC_L3B_Step0_Movement_Scope_Methodology_V1.0.docx` (python-docx is installed): the Section A floor, B1 to B5 and the tiers.
- Mark's uniqueness test (2026-11-09): "check that they are unique and not tied to other movements, like jesuites moving around the world, that is a single movement". A candidate tied to a movement the tree already carries is not split off.
- The Who test (Decision-Log, 2026-11-15): a Who changed or defended church history or theology beyond their own house or town, and the held sources show it.

## Leads Mark named

Test each one that falls in your era and region. They are leads, not findings.

- The Pilgrims. Test whether any row tells them. The Puritanism and Baptists rows carry the word only in the title of Bunyan's book.
- The Great Awakening. The first has a row, "The Evangelical Awakening in New England", shown on the map as "New England". The second has a row shown as "Camp Meetings".
- Mark: "a story would be like brazil between the fransicans and jesuites at equasu". Report what the held or opened sources carry about the missions on the Iguazú, Paraná and Uruguay rivers: a Franciscan and Jesuit story, the Jesuits and Guaraní against the two crowns after the treaty of 1750, both, or neither. Say plainly what you could not find.

## Rivers to cover

Catholic, Orthodox (Eastern and Oriental), Protestant and Evangelical (Anglican included), Syriac and other Eastern churches, Eastern Catholic churches, Non-Nicene traditions, and independent, indigenous or slave-born Christianity where present.

For each river: what existed in your era and region that a historian of world Christianity would expect on a family tree, and is it on the roster?

## The six kinds

Sort every candidate into one kind, trying them in this order, and say why it landed there.

1. **Tradition.** A community with its own life over time that passes the uniqueness test and the Step 0 standard. A movement outside church bodies needs the four marks: a beginning, carriers, a name, and recognition as a movement in a study.
2. **Story inside a tradition.** One documented episode whose tradition already has a row. Name the row.
3. **Gap story.** One documented episode that belongs to no single tradition on the map. Mark: "for story we also have gap documented stories that doesn't fit cleanly into a tradition on the map".
4. **Who.** A person who passes the Who test. Name the row they are told within, or "told within no tradition".
5. **Label or search name.** Already told; only the name a visitor would look for is hidden. Give the name and the row that tells it.
6. **Hold.** Real, but no source is held or opened. Name the source wanted.

## Sources

- **Primary texts.** Look first in `cic/texts/` and `cic/corpus-map/` (grep, rg). Public-domain editions online (archive.org and the like) count when opened raw and read. Use curl for the raw text; a fetched summary never counts as read.
- **Studies.** Regional histories, ideally by scholars from or of the region. Studies the repo already cites come first.
- **Non-English sources** where the region calls for them, with a published translation beside the original.
- **Verification states.** V: you opened the item and confirmed the detail. V-s: a study's details only. [S]: snippet, summary or unopened. Only V carries a sentence.
- For every candidate, say what the Library already holds for it (file names), and what it lacks.

## Output (in your scratch folder)

- `candidates.md`: a river-by-river table (river | roster has | gap | candidate). Then one section per candidate:
  - kind (one of the six) and the reason; era or span;
  - dates, region, countries and river;
  - for a tradition: Section A on a dated statement or "not yet assessable", B1 to B5, the tier, and the four marks where they apply;
  - the evidence list with verification states, and the Library's holdings;
  - overlap with existing rows and gap stories;
  - a recommendation;
  - one question for Mark, with options and a recommendation.
  Rank candidates by weight in the era's global story.
- `names.md`: names a general visitor would look for in your era and region (at least 20), each with the row that tells it, or "not told".
- `candidates.json`: the candidates, structured.
- `summary.md`: the river table, the ranked list with kinds and recommendations, how each of Mark's leads was answered, and at most 10 notes.
- `progress.md`: one line as each section is finished, so a stopped pass can be picked up.

Do NOT draft census copy. Return the summary only.
