# Step: research

**Run by** a fresh Opus hand. **Reads** this page, `Focus.md`, `Length.md`, `standard/rigor.md`, `templates/Research.md` and the census entry in `cic-website/data/world-census.json`. **Makes** `Research.md`, the author's only material.

1. **Sweep.** Open every work the Library's map lists (`cic/corpus-map/<census id>.yaml`; for a person, the entry it is told within). Then search the Library (`cic/texts/`) by each form of the name. Run `python cic/engine/shelf_leads.py <census id>` and open each lead; list each that holds under Shelf rows to add. Census and map give leads, never a source. List each held source the map lacks, each lead the sources do not hold, and each needed source not held. Never fill a gap.
2. **Gather the whole record,** and each of their own sources whole, with its core rows (`Focus.md`). A tradition's beliefs get their own sweep (`kinds/tradition.md`).
3. **One row for each thing the sources say.** Copy the source's own lines word for word, with the file and lines. Add a rendering where they are not in modern English. Give the place and time it speaks of, and its confidence level. A Contested row says how they differ.
4. **Say who tells each source,** in the columns of Sources held.
5. **Old sources only.** List apart, not for the brief: what only a modern work claims, and each row rated Dominant Modern Reconstruction or Inferential-Thin.
6. **Word each date** as the brief may say it (`standard/rigor.md`, Dates).
7. **Offer the quotes the telling needs,** in the template's columns. Render each from its original in the Library where held (`standard/rigor.md`, Quotes).
8. **Weigh their own record.** Count the rows from their own sources, theme by theme. Say where it is lopsided, and why.
9. **Give every row its one home** (`Length.md`). Search the census by its names, and note each other entry or story that already tells it.
10. **List the connections:** what passed between this subject and another entry, with rows.
11. **List the words to explain,** each with the plain word to say first.
12. **List what not to say:** each wording easily got wrong, with the right one, such as a wonder told as fact, a dropped qualifier, or a motive or outcome the record does not give.

Write no prose for the brief, and no center. Run `python checks/check_record.py --research <folder>` before you hand over, and mend each line but `look`.

## An era or a river

Work from the research files of its traditions. Add what their records point to outside the church. List what a historian's survey supplied.
