# Brief Videos — Open Gaps

Append-only and numbered. Cross-references cite the subject and date.

1. **The pilot's word timings belong to one recording (2026-12-10).** Every shot in `episodes/post-apostolic-house-church/shots.py` starts at a time taken from the current recording, `cft-website/audio/tree/post-apostolic-house-church.mp3`. If the brief is recorded again, the shots will be out of step with the new recording. The fix is to run `align.py` on the new recording and move each start time to the same word.
2. **Two picture dates are not settled (2026-12-10).** The Polycarp-at-the-stake fresco at Dionysiou is captioned "16th century or later", because no source we found dates this scene. The Alexamenos graffito is "usually dated about 200", because its dating is disputed. Both captions say so, and so does the description.
3. **The pilot is not yet on YouTube (2026-12-10).** Mark uploads it himself. When it is up, note its link here.
4. **The second episode is not chosen (2026-12-10).**
5. **The pilot's player waits for its YouTube id (2026-12-14).** The player is built (Decision-Log, "how the video plays on churchfamilytree.com", 2026-12-14) but shows nothing until `cft-website/video/manifest.json` holds the video's YouTube id. When Mark has uploaded the pilot, put the 11-character id from its link into the `youtube` field and regenerate the tree pages with `node Build/tools/generate_tree_pages.mjs`.
6. **The website's recording of Scattered Households still says "teachen" (2026-12-15).** The video's sound is fixed with a new take of the opening sentence (Decision-Log, "the 'teachen' slip, fixed in the video's sound", 2026-12-15). The tree page's audio brief still plays the recording of 2026-12-07, slip included. That recording belongs to the Church Family Tree's recording work; when the brief is next recorded in full, the video's patch comes out, and its word timings and video entry are made again from the new recording.
