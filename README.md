# Picture library for the Brief Videos

Every picture used in our films so far, once each, with its caption, credit and source. It was gathered on 2026-12-31 from the picture folders of thirteen episodes.

- `library.json`: one record a picture, with the films that used it.
- `pictures/`: the largest copy we have of each.
- `find.py`: searches the records, and copies a picture with its record into an episode.

## Using it

Mark, 2026-12-31: "i want to prioritise new pictures so we are not just using the same pictures over and over again, but some are needed in multiple videos."

- Look for fresh pictures first. Repeat one only when the story needs it.
- Before asking Mark to download a picture, search here. If it is here, copy it.
- He is happy to download new pictures that a thread needs and cannot get itself.

    git fetch --depth=1 origin claude/picture-library
    git worktree add --detach /tmp/picture-library FETCH_HEAD
    python3 /tmp/picture-library/find.py carthage mosaic
    python3 /tmp/picture-library/find.py --copy <id> Sandbox/Brief-Videos/episodes/<slug>

- The branch shares no history with the others. Copy from it, and do not merge it.
- A caption or note was written for the film that used the picture. Check that it is true in the new one.
- A credit comes from the film's record. Keep it with the picture.
- `used_in` shows where viewers have already seen a picture.

## Adding pictures

When a film is approved, the coordinating thread adds its new pictures.
