# Library navigation map: report

25 December 2026

Code read all 3,376 texts in `cic/texts/` and looked for their printed divisions. **882 maps are kept here: 72 from marked-up files and 810 graded `strong`, with 81,076 sections.** The 1,163 `partial` maps did not pass an independent check and are not kept. 1,331 texts gave nothing reliable. No model is used at run time.

## The independent check

Four fresh Opus readers opened 72 files that no earlier sample had touched, drawn by a fixed seed. Their findings, file by file, are in `independent_check.json`.

| | Strong (30 files, 150 sections) | Partial (30 files, 149 sections) |
|---|---:|---:|
| Not really a division | 0 | 13 |
| Starts at the wrong line | 1 | 3 |
| Title cut short or wrong | 17 | 7 |
| Ends at the wrong line | 15 | 37 |
| Files missing a few main divisions | 18 | 7 |
| Files missing many main divisions | 5 | 23 |

**How to use a strong map.** Trust where a section starts. Do not trust it to be complete, and check where it ends: about 1 in 10 runs on into the next part. Titles are sometimes only a number or half a heading. Of the 12 `none` files read, 10 do have printed divisions that the code could not use.

The numbers under "How accurate it is" below are the builder's own earlier self-check, which counted fewer kinds of fault. Where they differ, the independent check stands.

## What was mapped

| Grade | Texts | Sections | Meaning |
|---|---:|---:|---|
| marked-up | 72 | 28,070 | The file's own markup (38 XML, 34 TEI) |
| strong | 810 | 53,006 | A consistent sequence, or one of 53 hand-curated files |
| partial | 1,163 | 49,077 | Headings with gaps or weaker evidence |
| none | 1,331 | 0 | Nothing reliable |

| Language | Marked-up | Strong | Partial | None |
|---|---:|---:|---:|---:|
| English | 38 | 522 | 477 | 535 |
| Latin | 28 | 85 | 268 | 156 |
| French | 0 | 84 | 153 | 111 |
| German | 0 | 29 | 45 | 107 |
| Greek | 6 | 10 | 51 | 62 |
| Russian | 0 | 0 | 19 | 76 |
| Spanish | 0 | 27 | 29 | 32 |
| Italian | 0 | 13 | 28 | 32 |
| Others | 0 | 40 | 93 | 220 |

The records name 175 files: 39 marked-up, 47 strong, 45 partial, 44 none.

## How accurate it is

**This is a self-check.** The brief asked for fresh readers, but no tool to start them was available. The session that wrote the extractor judged the samples. The final one is in `accuracy_sample.json`.

**XML.** All 21,209 divisions match a separate parse of the 38 files, by id and line. The TEI files match on division counts only.

**Plain text.** The final sample was 64 files not seen before, with no code change afterwards.

| Grade | Files | Right | Precision |
|---|---:|---:|---:|
| strong | 36 | 139 of 144 | 96.5% |
| partial | 26 | 98 of 102 | 96.1% |
| none | 2 | no sections listed | |

Strong by language: English 54 of 56, Latin 12 of 12, German 6 of 8, Spanish 8 of 8, French 4 of 4, others 55 of 56. These counts are too small to rank languages.

Earlier samples were used to fix faults. The last of those gave 94.7% for strong and 91.4% for partial, so read partial as "above 90%". Curated files were not re-checked.

**Recall.** Gaps in the numbering show what was missed:

- Strong: 97% of numbers found (880 missing).
- Partial: 83% found (9,130 missing). Each file lists them under `gaps`.

These are upper estimates, because a level that was never found leaves no gap. In about 14 of the 36 strong files sampled, the book, part or work above the chapters is missing. In 2 of them, the main documents of a collection were missed. Of 8 `none` files looked at, about 7 seem to have printed divisions.

## Limits

- `strong` means the listed headings can be trusted, not that every level is there. In 165 strong and 341 partial files, numbering restarts with no parent found. Repeats are marked `~2`, `~3`.
- Plain-text references may change if the extractor changes. `sha1_12`, a short hash of a section's first 200 letters and digits, helps find it again.
- 2,381 sections are flagged "end uncertain": a later heading was probably missed.
- 3,369 sections have a number worked out from the sequence, because the scan spoiled it.
- Russian and old German scans do worst.

## References

XML and TEI files keep their own division ids, so addresses such as `cic:npnf204_athanasius-select-works-letters.xml:xvi` still work. Curated files keep the answering library's ids. Other files follow the same pattern: `book2/chapter5`.

## Commands

Run from `Sandbox/library-navigation/`:

```
python3 -m library_navigation show FILE [--level 2] [--ref book1]
python3 -m library_navigation find FILE LINE
python3 -m library_navigation stats
python3 -m library_navigation build [--file FILE] [--force]
```

`build` skips unchanged files. A full rebuild took 5 minutes on a quiet machine and 34 on a busy one. It also makes the `partial` maps, for use as leads only. All 34 tests pass.

## Found in passing

- The answering library's markup reader treats styling `<div>` tags in the XML volumes as divisions, which cuts some sections short. Not changed.
