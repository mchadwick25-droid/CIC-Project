# G. Migration pathway

Nothing has been moved, and nothing here starts a move. The existing Library, records and applications stay exactly as they are until stage 6, which is a separate decision for Mark.

Everything here is **Proposed** unless marked. Costs are in `research/F_Infrastructure_and_Costs.md`.

## The idea in one paragraph

Copy, never cut over. The new Library is built beside the old one from the same original files. Each stage leaves something useful behind even if the next one never happens, and each has a test it must pass. The source files are never edited: they are fingerprinted, and every passage is an address into an unchanged file. That makes the whole path reversible until the last stage.

## The eight stages

| Stage | What happens | It is done when | How to undo it |
|---|---|---|---|
| 1. Preparation | Fingerprint every file. Cut all files into addressed passages. Mark scans with lost script. Put an author date and a speaker on each work that gets used first | Every passage can be cut from its original and matches. **Already shown** for 42 files; the full collection was cut without an error | Delete the copy |
| 2. Prototype | A working search over a small, varied sample | **Done.** `Sandbox/historical-library/` | Delete the folder |
| 3. Candidate evaluation | Compare the leading setups on the same questions | **Done for free, local methods.** Paid models were not tried | Nothing to undo |
| 4. Limited pilot | Search over the whole collection, used by Mark and a few researchers on real questions. No visitor sees it | At least 50 real questions logged, each marked as helped or not | Turn it off |
| 5. Validation | A historian checks a sample of the judgments, and the real questions join the test collection | The chosen setup still leads on new questions; the historian's verdicts agree well with ours | Return to 3 |
| 6. Transfer | The originals' main home becomes object storage. A small text list of fingerprints stays in git | Two copies at two providers, one restore rehearsed | Keep the folder in git until the restore has been rehearsed twice |
| 7. Application integration | One application asks the Library through a small read-only interface. It cites passage addresses | It works with the Library switched off: it says "not available" and nothing breaks | Turn the connection off |
| 8. Retire old dependencies | Line-number references, folder names and rebuild triggers stop being needed, one at a time | Nothing reads the old path for a month | This is the stage that is hard to undo. Do it last, or not at all |

## Do before any migration

1. **Give evidence an address that survives.** Records cite line numbers today. **A first conversion is done for all 2,644 records** (`inventory/record_addresses.csv`); no record was changed. See below for what it covers. What remains is to check the addresses that carry no quotation, then decide where they live. This is still the blocking item.
2. **Make a second copy of the originals outside GitHub.** Done on 2027-01-01, with everything else in the Library: see `preservation/Recovery_Report.md`.
3. **Mark the 48 files that list a script they barely contain.** Otherwise a search there returns nothing and looks like an honest "nothing found".

## Wait for evidence from the pilot

- Vectors for the whole collection, and which model makes them.
- A paid search service of any kind.
- Written descriptions of passages across the collection.
- Chapter-level clean-up of plain-text scans. Do it for the books people actually reach.

## May never be needed

- Converting the collection to TEI, or a formal museum-style data model.
- A graph database. A table of related editions does the work.
- Permanent public identifiers (DOIs), unless scholars begin to cite the Library.
- Moving the compiled world packages or the conversation engine. They are products of the research and can stay where they are.
- Shelving all 332 unshelved files. Search already reaches them.

## What a portable package holds

The prototype writes one. It is a folder of ordinary files: the originals byte for byte, lists of editions and sections, passage addresses, shelf assignments, links between editions of one work, records tied to the passages they cite, and any machine-written descriptions kept in a file of their own. `portable/FORMAT.md` describes it in a page.

**Demonstrated:** a package of seven editions was copied to an empty folder and rebuilt with one Python file and nothing installed. All 5,211 passages and 374 record links checked out, and the rebuilt copy could be searched. To repeat it, follow `D_Running_the_Experiments.md`.

**Limits of the demonstration.** It covered seven editions. Vectors are not in the package; they can be recomputed, and would be added as a separate file. The links between editions were set by hand for these seven.

**Since then, the whole Library.** `hl.package` now writes all 3,376 files as one package, with the catalogue, the witnesses, these documents and the code. What was checked is in [the whole Library](I_The_Whole_Library.md), section 8.

## From line numbers to addresses

**Demonstrated** on every record, except the test world. Each citation was turned into a range of characters in a fingerprinted file.

| Records | Count |
|---|---:|
| Have at least one address of their own | 1,280 |
| Rest on another record that has one | 35 |
| Describe a source rather than cite a passage | 741 |
| Name no passage a machine can find (a chapter, a whole book, or the project's own reasoning) | 588 |

That gives 3,440 addressed citations. 74 more could not be placed: 50 point to a heading, note or blank line, 12 name only a file, and in 12 the numbers ran past the end of the file.

**The quotations held up.** Of 481 quotation records with an address, 449 stand in the cited passage word for word and 29 nearly so (verse numbers, footnote marks, scanning errors). We looked at the last three by eye. One is in a footnote, one is in a badly scanned Latin page, and one mixes Latin with its translation. **None is missing from its source.**

**One caution.** Citations are written as sentences, and some name a second book and then return to the first. The tool can then pick the wrong book. We looked at most of the 12 that ran past the end, and the records were right and the tool was wrong. Others may be hidden, so an address without a matching quotation is a proposal to check.

To follow one record all the way back, use `hl.trace` in `D_Running_the_Experiments.md`.

## What could go wrong

| Risk | Guard |
|---|---|
| An original is edited after passages are cut | The fingerprint no longer matches and the check names the file. Publish a corrected file as a new edition; never overwrite |
| Two libraries drift apart during the overlap | The old folder stays the only place texts are added until stage 6. The new copy is rebuilt from it |
| The new Library becomes a second thing to maintain | Stages 1 to 5 run as one command and need no server |
| History is rewritten to shrink the repository | This breaks references to past commits. It is not needed for any stage here, and it is Mark's decision |
