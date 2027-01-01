# Handover — Library thread: the sources for the eras 7 to 9 sweep

Written 2026-12-04. Each batch below runs in its own fresh session. Read CLAUDE.md first, all of it.

## The charter

Mark, 2026-12-04, after ruling the eras 7 to 9 completeness sweep "all recommended": "load sorces into the library, we are completing for both church in conversation and church family tree build the library entries like the current library is populated. all the work of finishing era 7 - 9".

The Library is shared. A text is brought in once, to the bar both products need (Decision-Log of the Church Family Tree, "The tree first, eras 1 to 7 as the first milestone, and the Library through all eras", 2026-11-15). This thread does not write entry text, briefs or census copy.

## Sources in every language

Mark, 2026-12-04: "we consider any open source in any language as primary source. so make sure you are looking for non-english original sources from different regions".

- A public-domain text in its original language is a primary source on the same footing as an English one. An English translation does not replace the original; where both are open, both are brought in.
- A translation counts in any language too. Mark, 2026-12-04: "or a german translation that is open source when english may not be". Where a text has no open English edition, an open German, French, Latin or other translation is brought in, and the record says which language it is in and that it is a translation.
- For every candidate, search first for texts written in and by the region itself, in its own languages: Dutch for Leiden and New Netherland, French for New France, Spanish, Portuguese and Guaraní for the river missions, Hungarian, Polish, Latin, Irish, Welsh, Scots Gaelic, the Nordic languages, German, Armenian, Georgian, Arabic, Syriac, Ge'ez, Tamil, Chinese, Japanese, and the rest. Search the national and regional libraries' own hosts as well as archive.org.
- The batch's section in `CFT-Wants.md` says, for each candidate, which original-language texts were found, which were searched for and not found, and where it looked.

## What to read

- The ruling: `Archive/Church-Family-Tree-Old-Brief-System-2026-12-31/Decision-Log.md`, the entries of 2026-12-04, above all "The eras 7 to 9 sweep ruled", "What has no opened source is still named" and "Dates may be general where the sources are unclear".
- The ruled list: `Build/Ministry/Operations/Audits/2026-12-04_eras7-9-sweep/Outcomes.json` and `Merged_Record.md` (each candidate's "Library holds", "Library lacks" and source wanted; group F is the 48 items named with no source held). The pass files beside them give archive.org item ids for texts the passes opened online.
- How a batch runs: `HANDOVER-batch4.md` (steps 1 to 10), `HANDOVER-batch6.md` and `HANDOVER-batch7.md` (the points later batches added), `cic/texts/INTAKE.md`, and `Build/Ministry/Operations/Standing/CiC_Source_Research_Practice.md`.
- The record of this thread: `CFT-Wants.md`, one section per batch, and `Decision-Log.md` in this folder.

## What a batch does

1. Lists the texts its candidates need, from the ruled list. Checks first what the Library already holds under another name or shelf (`CORPUS-USE.md`'s tier method; grep the registry by title words and spelling variants).
2. Searches for public-domain editions in any language, on real hosts. Verifies rights for each. A licence on an upload that does not say what it covers is held for Mark.
3. Vendors each text into `cic/texts/` the way the Library is populated today: the header, the registry entry, the queue row in `Build/worlds/_cross-world/download-queue-seed.yaml`, and the staging file under `cic/corpus-map/_staging/` that shelves it on the census entry it serves. Where the entry does not exist yet because the sweep's candidate is not on the tree, the staging file follows the Library's practice for a text held ahead of its entry, and the section in `CFT-Wants.md` names the candidate id (S-01 and so on).
4. Checks every file as batch 6 did: title page, OCR quality, dates of writing, the end, rights; the page image where an OCR year is doubtful. Two Opus reviewers split the files. Nothing about an office, place or role is written from memory.
5. Records the batch in `CFT-Wants.md`: found and vendored, found and held, searched and not found (with where it looked), and what needs our own English. A host that blocks automated clients is logged for a person to fetch.
6. Opens one pull request for the batch, as a draft; pushes once after the local checks pass; marks it ready; merges it when CI is green; checks the deploy.
7. Reports to the coordinator session named in its launch prompt, with `send_message`: what was vendored, held and not found, and the pull request. Then stops. The next batch starts in a fresh session.

No metered model calls. Renderings into our own English are a later pass per era, authored by Opus, with a first sample shown to Mark; a batch only lists what will need one.

## Rights by date (Mark, 2026-12-04)

Mark: "if we find something that doesnt have a open source statement but is published before 1930 then it is considered open source. also if the text is from before 1930 then we can strip what was added after that would be copyrighted and just use the open source text". Then, told that the United States line this year sits at the end of 1930 and moves each January: "then lets do 1932 because it is december and this will not be published until then for anything under US law. follow copywrite law, not a websites protection, but look deeper before using this as a last resort".

- **The line is United States copyright law.** A text published before 1932 is brought in as open on its date. Texts published in 1930 or earlier are open now. Texts published in 1931 become open on 1 January 2027: a batch may find and log them now, and brings them into the repository, which is public, on or after that date. Nothing published in 1932 or later comes in on its date.
- The date is read from the title page or the host record, never guessed. A missing rights statement on the host holds nothing back.
- **Later additions are stripped.** Where a later book or upload carries an earlier text together with later material (a new introduction, notes, an index, a new title page), the later material is stripped and only the earlier text is kept. The file's header and the batch's section in `CFT-Wants.md` say which edition the text came from and what was stripped.
- The date that counts is the date of the words kept. A translation or a newly edited text made after the line is not covered, whatever the age of the work behind it; the batch looks for the earlier print or an earlier translation in any language.
- **A website's own restriction does not override the law, and is set aside only as a last resort.** Where an upload carries a licence or terms restricting a text that is open by date, the batch first looks deeper: another host or scan of the same edition without the restriction, an earlier printing, and what the stated licence actually covers. Only when none is found is the text brought in on its date, with anything the uploader added stripped. The record says what restriction the host stated, where else the batch looked, and why the date rule was used.

## How the chain runs (Mark, 2026-12-04)

- "yes run all the batches through 7 full auto": each batch starts in a fresh session when the one before reports. The chain stops only for a licence held for Mark, a batch that failed or ran short of usage, or one of CLAUDE.md's escalation categories.
- "launch the next batches in opus, i want high quality": batches 2 to 7 run as Opus sessions. This is Mark's change for these Library batches only; the standing rule that Sonnet drafts and Opus reviews is unchanged elsewhere. Batch 1 was already running on Sonnet and finishes there.
- "let batch 1 finish then run the opus pass on every batch as an independent review": after each batch reports, a fresh Opus reviewer that took no part in the batch checks it: whether the search was wide enough, above all for original-language sources and open translations in other languages; the rights call, the dates and the shelf of each file; and the batch's "searched and not found" list, with a second search of its own. Its report goes in the batch's section of `CFT-Wants.md`. What it finds is brought in by a short follow-up before the next batch's results are relied on.

## Keeping a batch within the week's usage (Mark, 2026-12-04: "follow your recomondations")

Batch 1 reached about 300,000 tokens of context in 25 minutes and the week's allowance went to warning. From batch 2 on:

- **Keep the main thread small.** Never read a large index file whole (`cic-website/data/world-census.json`, `download-queue-seed.yaml`, the registry, `Merged_Record.md`, `CFT-Wants.md`): search it, or read the lines needed. Hand each file-by-file check and each long read to a helper, and take back only its result.
- **Split the work by kind.** The batch session runs on Opus and keeps for itself what judgement decides: the search, the rights and dating calls, the shelf of each text, and the "searched and not found" list. It hands the mechanical work to Sonnet or Haiku helpers: fetching the host text, writing the header, the registry entry, the queue row and the staging file from one spec file, and the byte-for-byte check against the host. The independent review after the batch stays on Opus.
- **Spread the chain.** At most two batches in a day. No batch starts while the weekly allowance shows a warning; it waits for the reset (Fridays, 2:00 pm).
- **The coordinator runs on Sonnet**, in a small context, and is restarted in a fresh session when its context grows.

## The batches, in order

| # | Ground | Candidates it serves (ids in `Merged_Record.md`) |
|---|---|---|
| 1 | The Separatists and early New England | S-01 (Bradford's history vols 1 and 2, Robinson's Works vols 1 to 3, Winslow's Hypocrisie Unmasked, Browne's treatise, Dexter, and a Dutch-language source for Leiden, Orlers 1614 first; item ids in `passes/Pilgrims_in_Holland.md`), S-09, and the era 7 North America stories and people |
| 2 | North America, eras 8 and 9 | the Catholic Church in the United States, the Episcopal Church, Canada after Laval, the Presbyterians, the German and Dutch churches, the Native communities, and the stories (the Virginia act, Alline, Salem, the Pueblo Revolt); and what batch 1 deferred: S-09's Increase Mather, Stiles, Dwight and the disestablishment acts, and Hening's Statutes vol. 2 with the act of 1667 (S-54) |
| 3 | Western and Northern Europe, eras 8 and 9 | Scotland after 1843, Ireland, English and Welsh Catholics, the Waldensians, the Nordic churches, the New Church after 1815, the Welsh chapels, German theology from Schleiermacher, and the stories |
| 4 | Western, Southern and Northern Europe, era 7 | the German Lutheran century, Erasmus, the Franciscans, Capuchins and Dominicans, Ireland, Galileo, Westphalia, the Peasants' War, and the rest |
| 5 | Africa, the Middle East, the Caucasus, Russia and Eastern Europe, era 7 | Hungary and Transylvania, Poland-Lithuania, the Maronites, the Mutapa mission, the Georgian church, and the rest |
| 6 | Asia and Latin America, era 7, and the Paraguay missions | Portuguese India, the river missions (Montoya first; a Franciscan, a Guaraní and a crown-side voice), Brazil, and the rest |
| 7 | Group F | every item named with no source held that batches 1 to 6 did not reach |

A batch that grows past what one session carries well is split, and the handover says where.
