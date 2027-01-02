# Recovery report: the Historical Library

2027-01-02. Engineering Assignment 1, Preservation and Recovery.

**In short.** The Library now has a complete private copy outside GitHub, in Cloudflare R2. It was brought back from there into a sealed-off space, and every file, quotation and link checked out. It adds nothing to the bill. What remains unsaved is the finished films, listed below.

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
| GitHub, branch `claude/friendly-rubin-mfhxoh` | Saved. The stored copy was made from commit `2dcdb098002539902fab4889922d2eeae2eb738d`; this report and a correction to the guide came after |
| Cloudflare R2, bucket `historical-library`, folder `v1` | 33 files, 4,004,170,048 bytes. Private, standard storage. Every file matched its original on arrival |
| The same bucket, folder `guide` | The newest recovery guide, this report and the corrected programs |

**Protected.** The `v1` folder is locked with no end date: an attempt to overwrite a file was refused. Public access is off. A later version goes in a new folder. Only the account owner can lift the lock, in the bucket's settings.

**Branches the assets depend on.** The pictures, recordings, research and film files come from `main` (6,087 files) and 117 other branches, listed with their commits in `branches.csv`. All 118 still exist. The stored copy no longer needs them. Making a new version does, so keep them. `claude/picture-library` matters most, with 790.

**Cost.** No added cost is expected. The account now holds 4.14 GB, and the first 10 GB each month is free. There is room for a second full version. Past 10 GB it is about 2 cents per GB a month. Downloads are free. The upload and the recovery used well under 200 requests, of a million or more that are free each month.

## The recovery test

Done in a space where the project, its working folders and its installed packages could not be seen, with only Python 3.12. Everything, the recovery program included, was downloaded from the storage.

| Step | Result | Time |
|---|---|---|
| Download 29 archives, check and unpack them | All whole | 2 min 27 s |
| Compare every file with the baseline | All the same | 3 s |
| Match every quotation to its original | 14,113 of 14,113 | 3 s |
| Follow every link, asset and witness | None leads nowhere | 1 s |
| Rebuild the search | 3,424,413 passages, as before | 6 min |
| Search in English, Latin, French, Russian and Greek | Answers in all | about 0.1 s each; the first takes 20 s |
| Rebuild the private site | Identical, file for file | 1 s |
| Alter one letter; remove an original, a picture, an archive | Each one caught | |
| Put the films' working folders back | 19 of 22 ready to render | |
| Build the small prototype from the recovered project folder | 42,764 passages, all matching | 18 s |
| Run the project's own 37 tests there | All pass on Python 3.13; three failed on 3.12 | 3 s |

From nothing to a working, searchable Library took about nine minutes, on four processors and about 10 GB of disk, with nothing installed.

The test found two gaps in the instructions, both closed. The project's own programs need `numpy` for some searches and for the tests, which the guide had not said. Nine of them also used a feature found only in Python 3.13. They are corrected, pass all 37 tests on 3.12 and 3.13, and are stored in the `guide` folder and on GitHub. The recovery tools themselves were not affected.

 Rendering needs `ffmpeg` and one Python package. One film was rendered for four seconds as a test.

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

1. **The repository is public.** GitHub shows it as public, so everything on its branches can be read by anyone.
2. **The finished films and the Shorts**, as above.
3. **About 300 recordings changed on `main` today**, after the Library was finished: the same readings at a corrected volume. The preserved copy has the earlier versions. The new ones are on `main`.
4. **Machine-made work is unchecked by a historian:** descriptions, translations and the 8,503 proposed links.

## To recover it

Follow `RECOVERY.md`, beside this report. It is three commands and a read-only key.
