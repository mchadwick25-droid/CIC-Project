# Step: the card

**Run by** a Sonnet hand, after the brief has passed. **Reads** this page, the pages in `standard/`, the brief, `Plan.md`, `Research.md`, `Card-Handover.md` and the entry's existing card in `cic-website/data/world-census.json`. **Makes** `<slug>.card.json` and `Card_Edits.md`.

## The layout, the same for every kind

1. **On screen first:** a short description of one or two sentences, written at this step; the direct line, which is the entries this one came from and led to, one step each way; then the player.
2. **Below:** the brief's text for reading along. At its end, a switch opens the notes page (`checks/build_notes.py`).
3. **The menu, in this order:** Timeline; People and stories; the kind's own sections (Key works for a person, What happened for a council); Connections; Legacy and today; Open questions; Sources, with the Modern works list kept apart.

## The card's text

- Start from the existing card. Keep what holds; rewrite nothing for style alone. List each change in `Card_Edits.md`: old words, new words, evidence.
- Add each quote with the brief's rendering and its printed wording as printed, and the sources the brief stands on.
- Work in what the plan sent to the card, each at its cited line. Put the handover's Told elsewhere list under Connections.
- Correct a statement only where a held source or the brief contradicts it. A claim with no support found stays, listed as not found.
- The standard governs every text on the card and the entry's short texts. None repeats a claim the brief no longer makes.

## A story's card

A story has no card of its own. Its card is its item in the home tradition's `documentedStories`: title, when, tier, verification, teaser (the short description), caveat, sources, quotationOriginals and modernWorks. Each piece the plan or the handover sends to the card that the item cannot hold becomes a change to the home tradition's card, a timeline line or an open question, listed under Entry fields in `Card_Edits.md` and checked like any other edit.

## Census rules

- A modern work goes in `modernWorks`, with one line on what it covers, never what it argues.
- Where the entry's name is the tree's own, the short description says so.
- Put quotation marks only around a source's own words. Name no audit file, review or ruling. Use American spelling.
- The card must pass `node tools/validate-census.mjs`.
- Do not edit the census. List each change an entry field needs under Entry fields in `Card_Edits.md`.

## The timeline

- It holds every part of the subject in time order, from all the research: a map, not a story.
- A line is dated as `standard/rigor.md` dates it. Otherwise it gives the range the clues allow ("around 410 to 430"), or says "date unknown", or gives the record's own phrase, and sits where it falls.
- Every line carries its reference.
- Lines are grouped in periods, each with a date and a one-line headline. Where one witness carries a period, name it once at the head.
