# Recording settings

Every paid run passes these on the command, one story per command, and its printed settings are checked against this page before the run is called valid. They change only with Mark's words in the Decision-Log.

Mark approves the credits and the cap before the run. No sample or test recording is made with these settings: the whole text is recorded for production (Mark, 2026-12-08).

Every recording, a person or a tradition, is brought to −23.5 LUFS, Daniel's measured level, by one linear gain before its single encode, with its true peak at or below −1 dBTP. The run prints each item's measured loudness, the gain and the result.

The finished recording is then raised to about −16 LUFS, the level of the Shorts, with `Build/Ministry/Features/Brief-Videos/production-tools/loud.sh` (Mark, 2027-01-01: "make the volume higher, more like the shorts"). This changes no word or timing and uses no credits.

## What the tool does to the text first

Every run, a person or a tradition, in either voice, sends the voice the approved text with these changes and no others (Decision-Log, 2026-12-06 and 2026-12-07):

1. **Names.** A name listed in `Build/tools/tree-narration-pronunciations.json` is replaced by its respelling. The table holds only names a voice said wrongly as written. A respelling is plain letters, with no capitals, hyphens or doubled vowels ("Yoosebius", "Sesarea"); capital-and-hyphen respellings made the voice stress every syllable and are not used. An entry may carry a respelling for one voice only (Gaul is respelled for Alice, not Daniel).
2. **Numbers.** Years, ranges, decades, ordinals, dates and regnal numerals are spelled the way a narrator says them: 328 "three twenty-eight", 1713 "seventeen thirteen", 14 September "the fourteenth of September", Leo I "Leo the first".
3. **Nothing else.** The audio may change how a word is said, never which words are said. The page text, the census and the recording fingerprint stay as written, and the paragraph times are matched to the page text.

The voices follow a light BBC-type English. The page keeps US spelling; the voices say it in their own accent.

The run prints, before the first request: the `respellings` line (live and held counts), each item's respellings with their counts, and the `spoken numbers` line (a count of each kind and any number left as written). These are checked with the settings before the run is called valid.

**A new name.** A name not in the table is sent as written. No name is tested on its own before a run. A respelling is added only when a recording is heard to say a name wrongly, written in plain letters, and the brief is recorded again.

**Before and after a recording.** Before a run, `node Build/tools/check_narration_words.mjs --all` confirms that every audio script says the approved words (US and UK spelling, respelled names and spelled numbers count as the same words); it is free. After a run, read the recording back with speech-to-text and compare it with the approved text: `node Build/tools/check_narration_words.mjs --id <slug> --transcript <file>` lists every ordinary word that differs (names the recogniser spells its own way are listed apart). The read-back runs locally and costs nothing. Its list goes to Mark with the recording; it is not a stop. Then make the paragraph times (`python Build/tools/align_tree_narration.py --only <slug>`), and, because `cft-website/audio/tree/manifest.json` has changed, regenerate the tree pages with `node Build/tools/generate_tree_pages.mjs` and commit them in the same pull request. CI fails when the committed pages differ from the generator's output.

## A person

Alice. A documented story is recorded in Alice, with the command below, only once its new script is written. Until then its existing recording stays in the older voice and is not recorded again: voice `onegjDE2z0mQtp1g0HK7`, model `eleven_v4`, `mp3_44100_64`, voice settings `{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}`. Alice's model, `eleven_multilingual_v2`, reads no audio tags, so a person run sends no `--open-tag` or `--closing-tag`.

`node Build/tools/generate_tree_narration.mjs --people --only <slug> --person-voice-id Xb7hH8MSUJpSbSDYk0k2 --model eleven_multilingual_v2 --output-format mp3_44100_128 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true,"speed":0.95}' --approved-run "<the run, with Mark's words>" --char-cap <cap>`

Each brief is one request, with no joins. Every minute of it is checked against Alice's reference (−22.1 LUFS, 208 Hz). If any minute is more than 4 dB quieter or 10% lower in pitch, the whole brief is recorded again, up to 3 attempts, each counted against `--char-cap`; set the cap to cover them. If none passes, nothing is written.

## A council or a tradition

`node Build/tools/generate_tree_narration.mjs --only <slug> --voice-id onwK4e9ZLuTAKqWW03F9 --model eleven_multilingual_v2 --output-format mp3_44100_64 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}' --approved-run "<the run, with Mark's words>" --char-cap <cap>`

Each run is capped under 25,000 credits.
