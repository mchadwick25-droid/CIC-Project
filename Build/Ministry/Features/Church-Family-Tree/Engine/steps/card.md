# Step: the card

Two hands. The card writer (Sonnet) builds the card after the brief has passed. The card checker (a fresh Opus hand) checks it.

## The layout, the same for every kind

1. **On screen first:** a short description of one or two sentences, written fresh at this step; the direct line, one step each way; then the player.
2. **Below:** the brief's text for reading along, and under it a short list of the old sources the brief draws on.
3. **The menu, in this order:** Timeline; People and stories; the kind's own sections (Key works for a person, What happened for a council); Connections; Legacy and today; Open questions; Sources, with the Modern works list kept apart.

## The card writer

**Reads** this page, the three standard pages, the brief, `Plan.md`, `Research.md`, `Card-Handover.md` and the existing card. **Makes** `<slug>.card.json` and `Card_Edits.md`.

- Start from the existing card. Keep what still holds. List each change with its old words, new words and evidence.
- Add what the brief brings: each quote with its rendering as the brief has it and its printed wording as printed, and the sources the brief stands on.
- Correct a statement only where a held source or the brief contradicts it. A claim you cannot find support for stays, listed as not found.
- A modern view, date or identification comes out of the card's own text. A modern work goes in `modernWorks`, with one line on what it covers, never what it argues.
- Work in what the plan sent to the card, each item at its cited line.
- The standard governs every text on the card and the entry's short texts. None repeats a claim the brief no longer makes.
- The card must pass `tools/validate-census.mjs`. Put quotation marks only around a source's own words. Name no audit file, review or ruling. Use American spelling.
- Do not edit the census. List each change an entry field needs under Entry fields in `Card_Edits.md`.

## The timeline

- It holds every part of the subject in time order: a map of events, not a story. It is made after the brief, from all the research.
- A line is dated as `../standard/rigor.md` dates it. Otherwise it says "date unknown" or gives the record's own phrase, and sits where it falls.
- Every line carries its reference. Lines are grouped in periods, each with a date and a one-line headline. Where one witness carries a period, name it once at the head.

## The card checker

**Reads** this page, `../Bar.md`, the standard pages, the brief, the card, `Card_Edits.md`, the starting card and the sources at the lines cited. **Makes** `Final_Check.md`.

1. Each edit and field is held by its evidence (bar 29), and the card's text meets bar 1 to 9.
2. Nothing moved that `Card_Edits.md` does not list.
3. Each item the plan sent to the card is on it.
4. Each quote's rendering equals the brief's, and its printed wording is as printed at its file and lines. Set each quote's second reading from the source checker's own rendering: same, minor, or changes meaning.
5. Each timeline line and headline against its source.

Give PASS, or FIX with each change exact: the file, the old text, the new text.
