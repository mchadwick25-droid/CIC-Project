# Brief Videos

Videos of the Church Family Tree audio briefs, for a YouTube channel of their own. Each episode is one brief: its recorded narration, with real pictures, maps and text cards timed to the spoken words.

**Status, 2026-12-14:** the pilot episode, Scattered Households (`post-apostolic-house-church`, 13:10), is approved to proceed. Mark uploads it to the Faithways Studio channel himself. Its tree page plays it with a YouTube player that loads only when clicked, once its YouTube id is entered. No other episode has been started.

## Where things are

- Code, pictures and each episode's shot list: `Sandbox/Brief-Videos/`.
  - `briefvideo.py` is the renderer.
  - `render.py` renders an episode or part of one, and adds the brief's audio.
  - `align.py` makes word timings from the recording, locally, with no metered spend.
  - `contact_sheet.py` puts frames at chosen times on one sheet, for checking.
  - `episodes/<slug>/` holds an episode's files:
    - `shots.py`, the picture script: every shot, its start time and its caption;
    - `framings.json`, the camera moves;
    - `words.json`, the word timings;
    - `audio/`, any take that replaces part of the recording in the video's sound, placed by `AUDIO_PATCHES` in `shots.py`;
    - `pictures/` and `pictures.json`, the pictures with their source, credit and licence, and any change made to them;
    - `description.txt`, the YouTube description.
- On the tree: `cft-website/video/manifest.json` and each video's still beside it. `Build/tools/generate_tree_pages.mjs` adds the player to the page.
- A film's sources page: `Build/tools/video_sources/<slug>.md`. The same generator turns it into `www.churchfamilytree.com/video/<slug>`.
- Shorts: the standard is `Shorts-Standard.md`, the sources are in `Shorts-Source-Notes.md`, and the scripts and renderer are in `Sandbox/Brief-Videos/shorts/`.
- Decisions: `Decision-Log.md`.
- Open gaps: `Open-Gaps.md`.
- Reviews: `Reviews/`.

The finished video files are not kept in the repository, because the 1080p file is about 240 MB. Rendering an episode again from `Sandbox/Brief-Videos/` gives the same video.

## Making an episode

1. Run `python align.py <recording>.mp3 episodes/<slug>/words.json`.
2. Choose pictures. Use real objects only, captioned with what each is and when it was made. Prefer free licences.
   - Wikimedia Commons often refuses downloads from the cloud container, so Mark downloads in a browser and drops the files into the chat.
   - Record every picture in `pictures.json`.
3. Write `shots.py`. Start each shot on a spoken word from `words.json`.
4. Check frames with `contact_sheet.py`.
5. Render in parts side by side:
   - `python render.py episodes/<slug> part1.mp4 0 200`, and so on for each part;
   - join the parts with `ffmpeg -f concat -c copy`;
   - add the audio with `python render.py episodes/<slug> --mux joined.mp4 final.mp4`.
6. Run a review from the user seats. Then Mark decides.
