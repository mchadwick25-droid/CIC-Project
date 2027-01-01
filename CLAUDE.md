# Faithways Studio: stories

We tell the history of Christianity as true stories, for anyone. We witness to what people believed and did. We do not recruit.

## The story

**Tell one true story, the way you would tell it to a friend.**

Follow one person, or one event. Begin at the beginning and go forward. Let the listener know early what the story is about. Each part should happen because of the last one. If a part doesn't belong to this story, leave it out, however good it is.

Never invent, and that includes causes, motives and feelings. If you don't know, say so simply.

Then read it aloud. Anywhere you'd have to stop and explain, tell it more plainly.

For a tradition, the group is the main character. Follow it from its beginning to what became of it. It does not have to cover everything: the Church Family Tree holds the rest.

Most stories take four to seven minutes to tell. Count 142 words a minute.

## Around the story

Each piece has a folder, `work/<name>/`. Commit as you go, and push to `claude/narrative-<name>-story`.

- `research.md`: what you read, and where it says it. Start with our Library. Run `./library.sh` once. `python3 library/cic/engine/source_usage.py <words>` finds the texts we hold, and `./library.sh <file name>` fetches one. Search the web for what it lacks. Earlier research there is a place to start, not an authority.
- `narrative.md`: the story.
- `reference-brief.md`: the source for each fact, how firm it is, what scholars dispute, what was left out, and how names are said. Doubts and debates go here, unless the listener would be misled without them.

Show Mark the idea in a few lines before you write, and the story when it is ready.

Before he sees it, give it to two fresh readers.
- **One hears it cold.** They get the story and nothing else, and tell you what happened. If they can't, the story isn't clear yet.
- **One checks the facts:** the `reviewer`, given only the folder's path.

Fix what is wrong, and have the reviewer check any fact you changed. Don't add things because a reader found them interesting.

## Always

- Quote only from a source you have opened. Don't copy modern writing beyond a short, credited quotation, and respect the rights in each file.
- Be fair to everyone in the story, and tell hard things plainly.
- Publish nothing, and change nothing outside this branch's own files. Never push to `main` or `live`.
- Use no paid service, recording included, without Mark's approval of its purpose, cost and limit.
- Only Mark changes this file. What he says about one piece is not a rule for the next.

`archive/` holds our earlier instructions. They no longer apply.
