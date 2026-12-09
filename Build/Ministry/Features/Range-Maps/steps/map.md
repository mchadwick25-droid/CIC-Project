# Step: map

**Run by** a fresh Opus hand, one cluster at a time. **Makes** `maps/<world code>/<cluster id>.md` from `templates/Range-Map.md`.

**Read first:**
- the cluster's sub-questions and the world's row in `../Question-Coverage/Coverage-Maps/<cluster id>-coverage.md` and its JSON, and the cluster's wordings in `../Question-Coverage/Repository/`;
- every record in `records/<world code>/`: world_core (the window and scope), contested_claim, honest_limit, doctrinal_witness, quote, story, figure, term, force, gravity;
- the world's construction documents in `Build/worlds/<world code>/`, chiefly Doc_01, Doc_02, Doc_04 and Doc_07;
- the Tree's research for the same tradition, where it exists (`../Church-Family-Tree/Tradition-Briefs/<census id>/Research.md` and its `people/`): one input, never the boundary;
- `../Church-Family-Tree/Engine/standard/rigor.md` (the size of a claim, a modern work is a tool, the four faults).

**Do:**

1. **Sweep.** Open every work `cic/corpus-map/<census id>.yaml` lists that bears on the cluster. Search `cic/texts/` by the cluster's own words and names. Run `python cic/engine/shelf_leads.py <census id>` and open the leads that bear on it. Keep to the world's window and its network: the core regions in Doc_01 and the in-window churches its own letters reach (Decision-Log, entry 11). A witness outside the network counts only for what they report about a network church (entry 12). A writer after the window counts only where they quote or closely report an in-window document (entry 14). Any other source outside them is listed in the sweep and set aside, never mapped.
2. **One row for each thing a witness says.** Copy the source's own lines word for word, with the file and lines, and render them into modern English where they are not. Name who says it, where and when. Give one of the five confidence levels (Documented, Widely Accepted, Dominant Modern Reconstruction, Contested, Inferential-Thin). Mark whether the voice is the world's own or an outsider's, an opponent's or a later writer's.
3. **The range is the point.** Map every position, not the strongest one. Where witnesses pull apart, say so under Where they differed. Where one witness is the only voice, say so: one source in one city is that city at that time, never the whole world.
4. **Say what must not be stretched.** For each row, the claim it must not be made to carry: wider than its place, earlier or later than its time, a modern doctrine read back, a wonder told as fact.
5. **State silences as silences.** A sub-question the sources do not answer gets its silence stated, with the honest_limit record where one exists. Never fill a gap.
6. **Cite the world's records.** Give each row's record id where a record carries it; mark "new" where only the Library does. List records that bear on the cluster and were left out, and why.
7. **Weigh the record** for each sub-question: whose voices survive and whose do not.

Write no answers and no voice. A map is material for an answer, not an answer.

**Before handing over,** run `python Build/Ministry/Features/Range-Maps/tools/check_map.py maps/<world code>/<cluster id>.md` and mend every line it prints. A `look` line is mended or explained in the sweep.
