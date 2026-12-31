# From an approved text to a published film

The scripts the coordinating thread used on 2026-12-29 and 30. They are working scripts, not a product. Set `SCRATCH` to an empty folder outside the repository.

## Set up once
1. In `$SCRATCH/rec`, copy from `main`: `Build/tools/`, `cft-website/audio/tree/manifest.json` and `cic-website/data/world-census.json`, with the folders they sit in.
2. Add `respellings.json` to the entries of `$SCRATCH/rec/Build/tools/tree-narration-pronunciations.json`, and take those names out of its `asWritten` lists. They were tested in Daniel's voice. They are not in the shared table on `main`.
3. The sound checks need `faster_whisper` (base.en) and `transformers` with `facebook/wav2vec2-lv-60-espeak-cv-ft`. Both run here and are free.

## Record
1. Take the text at the commit Mark approved. Put it in `$SCRATCH/final/<slug>/narrative.md`. Check the writing branch: the newest commit is the one he means.
2. Test the names: `pb.sh a "short sentences with each name"`, then `st.sh a` prints the sounds heard, with loudness and pitch. About 90 credits a test. Compare with the pronunciations in the Reference Brief.
3. `make_script.py` (set the slug in `M`) builds the script: body only, no title or date line. Then `check_narration_words.mjs --all` and a `--dry-run`.
4. `record.sh <slug> <cap> "<run>"`. About 0.44 credits a character.
5. `chunk.py <slug>` lists every word that differs from the text. `hear.py` gives word times; `stress.py` the sounds at a spot. Look for words with two sounds (read, lead) and for a name said two ways.
6. To repair, `fixpar.py` re-reads named paragraphs and `splmany.py` joins them at pauses of the original take, fetched from the ElevenLabs history. This costs a tenth of a new take.
7. `pubrec.py` writes the manifest. Push the audio to `claude/recording-<title>`, a branch made from the writing branch. `listen_page.py` builds Mark's private listening page.

## Film
Start a thread from `claude/video-the-potters-songs` with the text in `launch-film.md`.

## When Mark approves the film
1. `thumbnail.js` (1280 by 720, with `mark.svg` and one picture from the film), `subtitles.py` (from the film's `words.json` and the approved text).
2. `srcpage.py` turns the film's `reference-document.md` into `Build/tools/video_sources/<slug>.md`. Then `generate_tree_pages.mjs`.
3. The YouTube text: title, description, chapters, credits, pinned comment. Copy the shape of an earlier film's.
4. The sources page goes live before the upload, because the description links to it. It needs Mark's word. `golive.sh <pr> <sha> <slug>…` merges when the checks are green and waits for the page.
5. Tell Mark its river playlist and its place in the full playlist.
