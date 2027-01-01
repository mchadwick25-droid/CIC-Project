# The Historical Library, whole

Plain files that any computer can read. Nothing here depends on a database, a search engine or an AI provider.

| File | What it holds |
|---|---|
| `originals/` | every source file, byte for byte |
| `editions.csv` | one row for each file: what it is, its fingerprint (`sha256`), its language, rights and where it came from |
| `passages.csv.gz` | every passage address: edition, start, end and the edition's own heading |
| `catalogue.jsonl` | one machine-written description for each file, with the passages picked out from it |
| `witnesses.jsonl` | passages translated in full, each with its original words and its limits, when the package includes them |
| `documents/` | the research, every test with its questions and grades, and the checks made on the catalogue and translations |
| `collections/` | the lists of research, people, works, pictures, recordings and films, and the links between them, when the package includes them |
| `code/` | the programs that made all of this, including the browsing site |

An address such as `some-edition:1200-1950` means characters 1200 to 1950 of that original, read as UTF-8 with its
line endings untouched. Descriptions and translations are machine-written and not checked by a historian. They help
a reader find a passage. The original is the evidence.

`python3 library.py check` confirms that every file is present and unchanged, and that every quoted passage
still matches its original. `python3 library.py build` makes a searchable `library.db` beside this file.
`python3 library.py find "poor widow gift"` searches it. Python 3 is enough; there is nothing to install.

Most of the Library is not in English, so a question reaches further when it is also asked in the languages of the sources.
Give each way of asking in its own quotation marks, and the answers are put together:
`python3 library.py find "poor widow gift" "vidua pauper minuta" "veuve pauvre offrande"`.
`python3 library.py show ADDRESS` gives one passage with what stands before and after it.
`python3 library.py about perpetua` gathers everything linked to a person, church, story or film. Each link says whether
it was `recorded` in the project's own files or `proposed` by machine and waiting for a person to agree.

The browsing site is made from the catalogue, the witnesses and `documents/catalogue/collections.json` by
`code/catalogue/site.py`. Copy `code/catalogue/site/index.html` beside what it writes, and serve the folder.
