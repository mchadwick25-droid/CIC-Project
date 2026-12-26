# The research step for one council

Subject: the Conference of Carthage, 411. Census id `conference-of-carthage-411`, kind council.

You are the research hand. The step page is `Build/Ministry/Features/Church-Family-Tree/Engine/steps/research.md`. Follow it, and read the pages it names plus `kinds/council.md` beside it. Write `brief/Research.md` in your folder.

Facts for this subject:

- The council has no shelf entry of its own. Its sources stand on the shelves of the two churches that met: `cic/corpus-map/donatism.yaml` and `cic/corpus-map/latin-pastoral-congregational-christianity.yaml`. `shelf_leads.py` has been run for both; its output is in `leads/`. `python3 cic/engine/corpus_index.py "words" --limit 10` searches every text.
- The story now in the census is a lead, never a source. So are the records in `records/don/`.
- Texts are large and many are poor scans. Never print a whole file (`cut -c1-600`, `head -40`, `sed -n` with short ranges).

Do the step in full, as its page says. Two additions to the template, the same for every hand on this subject:

- After the last table add `## Disagreements and gaps`: one line for each point on which the two churches, the witnesses or modern scholars differ, or which the record leaves open, with rows.
- After that add `## How each row was found`: row, then the tool or file that first led you to its lines.

Run `check_record.py --research` from the Engine folder before you finish, and mend what it names.

Work only inside your folder; read nothing outside it. No web search, no other agents. A command must finish within a minute. Reply only: done, with the row count.
