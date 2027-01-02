# Recovering the Historical Library

Use this if the computer or the session that made the Library is gone. You need a computer with 15 GB of free disk, Python 3.12 or later, and permission to read the storage. Nothing has to be installed.

## 1. Get permission

The copy is in a private Cloudflare R2 bucket named `historical-library`, in the project's own Cloudflare account. Its folders are versions, such as `v1`, and `guide`, which holds the newest copy of these instructions. The account owner opens the Cloudflare dashboard, goes to **R2 Object Storage**, then **Manage API tokens**, and makes a token with **Object Read only** permission for that one bucket. Cloudflare then shows an Access Key ID and a Secret Access Key. The owner also gives you the account ID.

Put the two keys in your terminal. Do not write them in a file:

```bash
export R2_ACCESS_KEY_ID=the-id
```

```bash
export R2_SECRET_ACCESS_KEY=the-secret
```

Without keys, the owner can download the archives and `index.json` from the dashboard by hand. Then use `--from FOLDER` in place of the account, bucket and version below.

## 2. Bring it back

Download `recover.py` and `baseline.json` from the `v1` folder, or take them from GitHub (`Sandbox/historical-library/portable/recover.py` and this folder). Then run:

```bash
python3 recover.py fetch --to library-back --account ACCOUNT_ID --bucket historical-library --version v1
```

```bash
python3 recover.py check --in library-back --baseline baseline.json
```

The first command stops if an archive is missing or damaged. The second compares every file with the list made from the original project before anything was packed.

You now have four folders:

| Folder | What it holds |
|---|---|
| `library` | every original text, the catalogue, the translated witnesses, the research, the lists and links, all the tests and results, and the programs |
| `assets` | the research briefs, pictures, recordings and film working files. `data/assets.csv` says what each one is |
| `source` | the same programs and documents in their project places, with the research records, the map of traditions, our own translations and the film renderer |
| `working` | the papers behind the results: what each reader, translator and judge was given and wrote, and the slow-to-make meaning numbers for the small prototype. For study only; nothing needs it |

## 3. Use it

From `library-back/library/data`:

```bash
python3 library.py check
```

```bash
python3 library.py build
```

```bash
python3 library.py find "poor widow gift" "vidua pauper minuta" "veuve pauvre offrande"
```

```bash
python3 library.py about perpetua
```

`check` compares every original and every quotation. `build` makes the searchable file again. `LIBRARY.md` explains the rest.

Make the private browsing pages again, from the same folder, and open http://localhost:8000:

```bash
python3 code/catalogue/site.py --entries catalogue.jsonl --witnesses witnesses.jsonl --collections documents/catalogue/collections.json --out ../../site
```

```bash
python3 -m http.server 8000 --directory ../../site
```

Put one film's working folder back together, from the folder that holds `library-back`:

```bash
python3 recover.py film --in library-back --film film:the-wells --to film-back
```

Rendering it needs `ffmpeg` and the Python package `pillow`. The steps are in the `README.md` of `Build/Ministry/Features/Brief-Videos` on GitHub.

## 4. Go on working

The branch `claude/friendly-rubin-mfhxoh` on GitHub holds the same programs and documents, with their history. Without GitHub, `source/data` is the project folder. Copy `library/data/originals` into its `cic/texts`, and every program runs as `D_Running_the_Experiments.md` says. Those need the package `PyYAML`. The prototype's search and the tests also need `numpy`, and the tests need `pytest`. The programs inside `v1` need Python 3.13. The corrected ones, in `guide/programs.tar.gz` and on GitHub, also run on 3.12.

Searching by meaning also needs packages and models from outside. They are not in this copy: `model2vec`, `torch`, `transformers` and `sentence-transformers`, and the models named in `hl/embed.py` and `hl/meaning.py`. Word search needs none of them.

## Making the next version

Never change a stored version. Fetch every branch in `branches.csv`, then run these from `Sandbox/historical-library`, with `D` as the documents folder, `W` as a working folder and `C` as the commit. Each one fails if anything is missing.

```bash
python inventory/baseline.py --lists $D --git ../.. --out $D/preservation
```

```bash
python -m hl.package --db $W/full.db --inventory $D/inventory/files.csv --entries $D/catalogue/entries.jsonl --witnesses $D/catalogue/witnesses.jsonl --also documents=$D collections=$D/collections code=. --out $W/library
```

```bash
python collections/carry.py --collections $D/collections --git ../.. --to $W/assets
```

```bash
python -m hl.archive source --git ../.. --commit $C --to $W/source Sandbox/historical-library Sandbox/Brief-Videos/*.py Sandbox/Brief-Videos/assets Build/Ministry/Features/Historical-Library Build/Ministry/Features/Brief-Videos records cic/corpus-map cic/renderings cic/texts/*.md cic/texts/*.yaml
```

```bash
python -m hl.archive pack --to $W/v2 --version v2 --commit $C library=$W/library assets=$W/assets source=$W/source
```

```bash
python -m hl.archive send --from $W/v2 --account ACCOUNT_ID --bucket historical-library --version v2
```

Then recover it once, as above, before trusting it. The free storage is 10 GB a month for the whole account, so look at the account's use first.
