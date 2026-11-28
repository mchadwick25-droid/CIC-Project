# Recording settings

Every paid run passes these on the command, one story per command, and its printed settings are checked against this page before the run is called valid (Kit, Part 3, step 8). They change only with Mark's words in the Decision-Log.

Every recording, a person or a tradition, is brought to −23.5 LUFS, Daniel's measured level, by one linear gain before its single encode, with its true peak at or below −1 dBTP. The run prints each item's measured loudness, the gain and the result.

## A person

Alice. Documented stories use the same voice id, model and voice settings. `eleven_multilingual_v2` reads no audio tags, so a person run sends no `--open-tag` or `--closing-tag`.

`node Build/tools/generate_tree_narration.mjs --people --only <slug> --person-voice-id Xb7hH8MSUJpSbSDYk0k2 --model eleven_multilingual_v2 --output-format mp3_44100_128 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true,"speed":0.95}' --approved-run "<the run, with Mark's words>" --char-cap <cap>`

Each brief is one request, with no joins. Every minute of it is checked against Alice's reference (−22.1 LUFS, 208 Hz). If any minute is more than 4 dB quieter or 10% lower in pitch, the whole brief is recorded again, up to 3 attempts, each counted against `--char-cap`; set the cap to cover them. If none passes, nothing is written.

## A council or a tradition

`node Build/tools/generate_tree_narration.mjs --only <slug> --voice-id onwK4e9ZLuTAKqWW03F9 --model eleven_multilingual_v2 --output-format mp3_44100_64 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}' --approved-run "<the run, with Mark's words>" --char-cap <cap>`

Each run is capped under 25,000 credits, and one story is recorded first for Mark's ear.
