# Recovery report: the Historical Library

2027-01-01. Engineering Assignment 1, Preservation and Recovery.

**In short.** The Library is packed, and it was recovered whole from its packages in a sealed-off space. Everything in git is on GitHub. The copy in private storage outside GitHub **is not made yet**: the bucket is ready and empty, and the storage key in this workspace is not allowed to write to it. One change by the account owner opens it (see "Open").

## The packing fault

The fault was real. `collections/carry.py` reported a missing file, ended as if it had succeeded, and wrote an empty list of fingerprints. It is corrected at the root:

- Every package is now made beside its final place, checked, and only then given its name.
- A missing file, a changed file, an unlisted file or an empty list stops the program with a failing exit status.
- A finished package is never replaced, and the saved list of assets is not touched by a failed run.
- The Library's own package (`hl/package.py`) had the same weakness and has the same correction. So does the recovered copy's own check, which now notices files nobody listed.

Twenty-three new tests cover this. All 37 tests pass.

## What is preserved

Counted from the project itself, not from any package (`baseline.json`). Every figure equals the closeout report.

| | Count | Size |
|---|---|---|
| Original texts | 3,376 (3,375 works and one index) | 4,218 MB |
| Catalogue entries, with 12,174 chosen passages | 3,375 | |
| Translated witnesses, from 936 books | 1,939 | |
| Links between things (27,692 recorded, 8,503 proposed) | 36,195 | |
| Research briefs and findings | 5,019 | 43 MB |
| Historical pictures (912), with film copies | 977 files | 521 MB |
| Recordings | 1,308 | 1,295 MB |
| Website pictures | 211 | 97 MB |
| Film working files, 22 films | 103 | 2 MB |

Also inside: the search programs, every test with its questions and results, the source checks, the research records, the map of traditions, our own translations, the film renderer and the recovery guide.

Two differences from the closeout, both small. One document still gave an older count of quoted passages (13,043); it is 14,113, and is corrected. The packed size is 4.0 GB, not 6.3 GB, because it is compressed.

**Saved today because it existed only in temporary folders or on private pages:** the answers behind the "Ask the Historical Library" page, two planning pages, the tradition list the links were built from, and 0.8 GB of working papers. Those are what each reader, translator and judge was given and wrote. The papers are in the package, not on GitHub.

## Where it is

| Place | State |
|---|---|
| GitHub, branch `claude/friendly-rubin-mfhxoh` | Saved. The exact commit is in each package's `index.json` |
| Cloudflare R2, bucket `historical-library` | Private, standard storage, **empty** |

**Branches the assets depend on.** The pictures, recordings, research and film files come from `main` (6,087 files) and 117 other branches, listed with their commits in `branches.csv`. All 118 still exist. Until the outside copy is made, deleting one of those branches could lose files. `claude/picture-library` matters most, with 790.

**Cost.** Nothing so far. The account holds 0.14 GB. With this copy it would hold about 4.1 GB of the 10 GB that is free each month, and there is room for a second full version. Downloads are free.

## The recovery test

Done in a space where the project, its working folders and its installed packages could not be seen, with only Python 3.12 and the archives. **The archives came from this computer, not yet from the storage.**

| Step | Result | Time |
|---|---|---|
| Unpack 29 archives and check them | All whole | 53 s |
| Compare every file with the baseline | All the same | 7 s |
| Match every quotation to its original | 14,113 of 14,113 | 4 s |
| Follow every link, asset and witness | None leads nowhere | 1 s |
| Rebuild the search | 3,424,413 passages, as before | 6 min |
| Search in English, Latin, French, Russian and Greek | Answers in all | about 0.1 s each; the first takes 20 s |
| Rebuild the private site | Identical, file for file | 1 s |
| Alter one letter; remove an original, a picture, an archive | Each one caught | |
| Put the films' working folders back | 19 of 22 ready to render | |

It needed four processors, about 10 GB of disk for the finished copy, and nothing installed. Rendering needs `ffmpeg` and one Python package. One film was rendered for four seconds as a test.

**What the copy alone cannot do:** search by meaning, which needs models from outside; the 1,939 translations and the descriptions are kept as results, and making them again would give different words.

## Finished films

**No full-quality finished film is in the project.** The repository leaves them out on purpose: each is about 240 MB.

| | Where |
|---|---|
| 15 long films | On YouTube. Mark uploaded them, so the full files may be on Mark's own computer |
| 19 long films, those 15 among them | Everything needed to render them again is preserved |
| *Perpetua* | Its picture script names 11 pictures that were never saved to its branch |
| *Cædmon's Song*, *Outside in the Snow* | Recording and word timings only; no pictures yet |
| 16 Shorts | Found today. The only copies I found are on a private review page (35 MB in all) and, for some, on YouTube. They have no branch and no working files |
| Small viewing copies | *Called by One Name* and *Psalms at the Ninth Hour*, on private pages |

To close this: collect the full files from Mark's computer or YouTube Studio, or render the 19 again. Nineteen films would be about 4.5 GB, which still fits the free storage beside one copy of the Library. None of this was started; it needs approval.

## Open

1. **The outside copy.** In Cloudflare, under R2, then Manage API tokens, the existing token for `cic-audio` needs `historical-library` added to its buckets, with Object Read & Write. The upload, the lock on the stored version and the recovery from storage then run without further help.
2. **The repository is public.** GitHub shows it as public, so everything on its branches can be read by anyone.
3. **The finished films and the Shorts**, as above.
4. **About 300 recordings changed on `main` today**, after the Library was finished: the same readings at a corrected volume. The preserved copy has the earlier versions. The new ones are on `main`.
5. **Machine-made work is unchecked by a historian:** descriptions, translations and the 8,503 proposed links.

## To recover it

Follow `RECOVERY.md`, beside this report. It is three commands and a read-only key.
