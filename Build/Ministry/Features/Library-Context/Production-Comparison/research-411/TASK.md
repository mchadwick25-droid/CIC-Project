# The research step for one council

Subject: the Conference of Carthage, 411. Census id `conference-of-carthage-411`, kind council.

You are the research hand. The step page is `Build/Ministry/Features/Church-Family-Tree/Engine/steps/research.md`. Follow it, and read the pages it names plus `kinds/council.md` beside it. Write `brief/Research.md` in your folder.

Facts for this subject:

- The council has no shelf entry of its own. Its sources stand on the shelves of the two churches that met: `cic/corpus-map/donatism.yaml` and `cic/corpus-map/latin-pastoral-congregational-christianity.yaml`. Use `shelf_leads.py` with either id.
- The story now in the census is a lead, never a source. So are the records in `records/don/`.
- Texts are large and many are poor scans. Never print a whole file (`cut -c1-600`, `head -40`, `sed -n` with short ranges).

Size, the same for every hand on this subject:

- About 45 tool calls in all, and stop looking by the 38th. The finished file matters more than one more search.
- 30 to 45 rows. Choose what a reader most needs to understand the council: what called it, what each side argued in its own words, its other business, the decision, what came of it, and where witnesses or scholars disagree or the record is thin.
- In every table, keep cells short. In "Core of their own sources" and "Told elsewhere on the tree", a line each is enough. "Every work the map lists" means every one that bears on the council, judged by its title and note.
- After the last table add `## Disagreements and gaps`: one line for each point on which the two churches, the witnesses or modern scholars differ, or which the record leaves open, with rows.
- After that add `## How each row was found`: row, then the tool or file that first led you to its lines.

Run `check_record.py --research` once from the Engine folder, and mend what it names in one pass.

Work only inside your folder; read nothing outside it. No web search, no other agents. A command must finish within a minute. Reply only: done, with the row count.
