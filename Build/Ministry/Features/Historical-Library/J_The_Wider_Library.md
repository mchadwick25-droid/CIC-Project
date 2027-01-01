# J. The wider Library

1 January 2027. The sources were already catalogued. This step adds everything Faithways has made from them: research, people, pictures, recordings and films, with the links between them.

Every figure comes from the lists in [`collections/`](collections/) and can be counted again with one command (last section). The full count is in [`counts.txt`](collections/counts.txt). Nothing was deleted, moved, rewritten or spent.

## 1. What is here

| Collection | Different items | Extra copies of the same file | Size |
|---|---|---|---|
| Source files | 3,376 (3,375 works of text, one index file) | none | 4.2 GB |
| Research papers and findings | 5,019 (6.1 million words) | 322 | 43 MB |
| Historical pictures | 912 | 65 trimmed or resized film copies; 8 pairs show the same thing | 521 MB |
| Recordings | 1,308 (41.3 hours) | 30 | 1.3 GB |
| Films | 22 sets of working files, 15 on YouTube | | 2 MB |
| Website pictures, icons and screenshots | 211 | 36 | 97 MB |
| People, traditions, councils and stories on the Church Family Tree | 692 | | |
| Authors of the sources | 1,765 | | |
| Separate works | 2,500, of which 459 are held in more than one file | | |

**Research.** 3,190 items are current. 1,110 belong to the retired brief system and 214 were replaced by a later version. The rest are story texts and the research behind them. Each item says whether it is historical evidence (482), modern research (3,945), interpretation (124) or story writing (468).

**Pictures.** 489 come from the time they show. 294 show the place today, 83 are modern copies or reconstructions, and 46 are later art. None of the historical pictures is made by AI. The 38 Representative portraits are, and they are marked.

**Recordings.** All are Faithways narration. 1,239 name the synthetic voice that made them; no historical recording was found.

**Films.** All 22 have the time of every spoken word (32,582 words). 20 have the time of every picture (1,361 showings). No Shorts files were found.

## 2. How it connects

There are 36,195 links.

| | Links | Examples |
|---|---|---|
| **Recorded**: already in our own files | 27,692 | research to the sources it names (10,734); records to the exact passage they quote or cite (3,402); pictures to the moment they appear in a film (1,024) |
| **Proposed**: matched by machine, for a person to agree | 8,503 | files that are copies of one work (3,375); an author to their works (2,360); a name found in a description (2,040) |

`python3 library.py about perpetua` gathers her account, its source edition, the research, 31 pictures from her film, two recordings, the film, and the neighbouring traditions.

**Finding words.** 1,562 passages, traditions, people and stories now carry themes, a human experience, a question and a comparison, such as "slavery and freedom" or "childhood". All are proposed, and they only help people find things.

## 3. What can be read in English

| | Files | Words |
|---|---|---|
| In English | 1,551 | 230.3 million |
| English beside the original | 107 | 13.8 million |
| English in another file here | 258 | 55.0 million |
| Perhaps partly in English here | 25 | 7.8 million |
| **No English here** | **1,434** | **298.9 million** |

About half of the Library's words can be read in English here. The largest groups with no English are Latin (127.8 million words), French (47.9), Greek (27.6), German (23.2), Spanish (14.2), Russian (10.1) and Italian (8.3).

Those files hold 1,096 works. I know of no published English for 484 of them. For 167 I can name an older translation that should be free to use, and a search of the Internet Archive found a likely copy for 84. A second reader compared titles and years and kept 82 translations, for 77 works ([`free_translations.jsonl`](collections/free_translations.jsonl), with links). The books themselves were not opened. What has or has not been translated is the model's own knowledge, so check it before acting on it.

**Best candidates for a first English translation.** 53 works are of high value with no English known, about 11.4 million words. They include:

- Letters of Isho'yahb III, a patriarch writing as the Arab conquests arrive (165,000 words)
- Timothy Aelurus against the Council of Chalcedon (121,000)
- The Pomorian Answers, the classic statement of Old Believer faith (148,000)
- The synods of the outlawed French Protestants, the Church of the Desert (445,000)
- The sermons of Nicolás Yapuguay, a Guaraní leader (77,000)
- A surviving sister's history of the Carmelites of Compiègne (48,000)

**A start on them.** 1,070 passages from 454 of the books with no known English are now translated in full, about 448,000 words of English. They touch 51 of the 53 works above. A second reader checked each one: 806 were sound and 266 were corrected. Two of those were repeats and were removed. Another 20 were left out, mostly because the page or the story could not be trusted. Eleven of the 1,070 are from books that turned out to have some English elsewhere. Ten passages in the first round had been set beside the wrong originals. They were put right, and every passage was then tested for the same fault. No historian has checked them. They are in `catalogue/witnesses.jsonl`, and on the private site under "From works with no known English".

**Scans to repair.** 427 files have poor text and 2 cannot be read, 87 million words in all. 290 of them have no English here.

Each translation is listed under the original work, with its own language. Translations into other languages can be added later in the same way.

## 4. What is missing or unsure

- **Finished films.** The video files are not in the project. I have not watched the YouTube copies.
- **Seven films** have no YouTube number on file. Two of them have no pictures yet: *Caedmon's Song* and *Outside in the Snow*.
- **Picture rights.** Every picture has a credit and a source page. Three credits need a closer look. Two are Library of Congress maps marked "free to use", and one is a photograph by Giovanni Dall'Orto with no licence named. 229 pictures need the same licence kept on any adapted version (CC BY-SA).
- **Museum records.** 318 pictures now have the record of the Metropolitan Museum or the Internet Archive beside ours ([`picture_records.jsonl`](collections/picture_records.jsonl)). It gives the museum number or the library that holds the book. 265 of the records name a licence, and all of those say public domain or not in copyright. Wikimedia Commons turned away our automated questions, so its pictures still need this.
- **Picture details.** 453 name no museum or holder, 219 have no date and 159 have no place. 22 have a note or caption that does not match what the picture shows. In several, a photographer's mark or modern building said to be cropped out is still visible.
- **Website pictures.** 23 site pictures have no rights record with them. The six photographs of historic places do.
- **Research with no subject.** 442 items are not tied to a person, tradition or story.
- **Unchecked by a historian.** The machine-written descriptions and proposed links all need a person's eye.
- **Not opened.** The sealed test questions and the folder that holds the question research. Other working branches, about 1,660 of them, were checked by name only.

## 5. Moving it

Two checked folders hold the whole collection:

1. **The Library package**, 4.3 GB: sources, catalogue, translations, these lists and the programs.
2. **The assets**, 2.0 GB: 7,618 research papers, pictures, recordings and film files, each with a fingerprint. All matched when read back.

The new package replaces the one verified earlier and passed the same checks: every file unchanged, all 14,113 quotations match. Both folders are made by the commands below, and everything in them is also held in GitHub. Storage for both comes to about 6.3 GB.

**Free vector search in Python** was tried on the first 60 test questions, with no outside service. It re-ordered the first 200 results of the word search. A right passage reached the first ten for 23 questions, against 21 without it, and the first fifty for 39 against 35. It took about ten seconds a question on this computer. That is a small gain on a part-finished test, so it is left as an option and the package does not need it.

## 6. What is left to do

1. Put the two folders in private storage.
2. Look at the proposed links. A second machine reader agreed with every author matched to a person on the tree (122) and with 68 of the 72 folders matched to a subject ([`link_check.jsonl`](collections/link_check.jsonl)). Four folders need your eye: `council-carthage`, `gaul-martin`, `greek-apologists` and `greek-apologists-clean`.
3. Fix the 22 picture notes and the three credits.
4. Open and add the 82 free English translations.
5. Repair the 429 poor scans, starting with the 290 that have no English here.
6. Save the finished films beside their working files.

## 7. Where everything is

All on the branch `claude/friendly-rubin-mfhxoh`, in `Build/Ministry/Features/Historical-Library/collections/`.

| File | What it lists |
|---|---|
| `research.jsonl` | research, with status, kind, sources and subject |
| `pictures.jsonl`, `picture_pairs.jsonl`, `site_images.jsonl` | pictures, likely duplicates, website pictures |
| `recordings.jsonl`, `films.jsonl` | sound and film |
| `tree.jsonl`, `people.jsonl`, `works.jsonl`, `held_inside.jsonl` | the tree, authors, works, and works found inside collections |
| `english.csv`, `translation_wants.jsonl` | what can be read in English, and what cannot |
| `relationships.jsonl`, `discovery.jsonl` | links, and finding words |
| `free_translations.jsonl`, `link_check.jsonl`, `picture_records.jsonl` | free English copies found, the second look at links, museum records |
| `assets.csv` | every file carried, with its size and fingerprint |

The programs are in `Sandbox/historical-library/collections/` and `catalogue/`. To count again, from the top of the project:

```bash
python3 Sandbox/historical-library/collections/count.py Build/Ministry/Features/Historical-Library/collections
```
