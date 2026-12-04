# Kind kit: a tradition

**Purpose.** Let a listener meet one community of Christians in its own time and place: who they were and how they lived their faith, so they come away having met something they had not met before. Every tradition on the tree, built world or not, uses this kit.

**The test, for a tradition.** Who these people were, what happened to them, what their faith was about, and why the connection matters.

## The heart

- **The essence:** who they were, when and where, and what they gave themselves to.
- **Who they were:** the community, by a name a narrator can say aloud.
- **When and where:** their time and place, and what brought them into being where the old sources show it.
- **What they believed:** what they held, told as they held it, in their own words where the record gives them, and why it mattered to them.
- **How they lived it out:** worship, prayer, daily life, how they formed their people, what they gave and whom they cared for. How they followed Jesus as they understood it, with the reasons they gave.
- **What they faced and endured:** what pressed on them and how they bore it, told from their side where the record holds their account, and why they held on.
- **What held them together:** the one or two things everything else turned on. For a built world, its gravities, in plain words.
- **What came of them:** who carries it on, or what was handed down.

## The form: a story

The heart is what the story carries, never a list of sections. Open on one moment from the record of their shared life: a gathering, a hymn sung, a gift carried, a letter sent. Say who they were, when and where. Then follow one line of thought: what they believed, how that belief was lived, what that life met and endured, and what came of them. Show each part through moments from the record, each placed in its own time and city in a clause. Their own reasons, in their own words, carry the listener from one part to the next. A "because" between two parts stands on a source line like any other. People appear as voices of the community: a person is named for what they show of it, their own story belongs to their own brief, and ordinary members come first where the record shows them. End on the community itself.

## Sources

A built world's records (`cic-website/data/worlds/<id>.json`, with its forces, gravities, terms, stories and honest limits) are read first, and each claim taken from them is traced to its source lines. For every tradition, the census entry is a starting list, never a source: each claim stands on the old sources in the Library.

## Length

At least about two minutes, unless the record is too thin to carry it. Length is a pressure, not a cap. Aim at about three minutes (about 450 words) and take what the story needs; about four and a half (675) is where the content has called for it. Never cut to reach a number.

Where the story cannot be told in about four and a half minutes without cutting a link in its line of thought, the heart goes to Mark before writing (Kit, Part 3, step 1), and he may rule it told in parts: two or three parts, each about 2:00 to 3:30 (300 to 525 words), three parts up to about 10:30 (1,575 words) in all. A part takes what its sources tell and no more: where the record gives a part two minutes, it is two minutes. Its outline may run to about 2,400 words. A story is told in parts only on that ruling.

## A story told in parts

One story, in the order of the line of thought. Each part is its own recording, which the listener starts.

- **Part one** holds the opening moment, the essence within its first minute, what they believed and how they lived it. It stands alone: a listener who hears nothing else has met the community truly.
- **Part two** holds what that life met and endured, from outside and from within.
- **Part three,** where the record calls for it, holds what came of them. Where that is short, it closes part two.
- **The break falls at a turn in the story.** Where belief was formed in what they faced, the break moves to that turn, and the order of the line of thought still holds.
- **Each part has a story's shape.** It opens on a moment from the record and ends on the community. No sentence only promises what comes next. The last part may end on the opening image.
- **A later part opens with one sentence that says the essence again,** with who, where and when, and then goes on. Apart from that sentence, an event is told in one part only.
- **Each part has a title from the tradition's own story:** a place, a time or an act, never the name of a field of the heart. It is shown and said before the part, and is not in the part's text.
- **The outline plans each part:** its title, opening, beats and ending. Each part past the first says, in one line, what the listener would lose without it. The plan is made in parts from the start; a story is never written long and then divided.
- **The tradition's story is always told.** No link in its line of thought is cut for length: what they believed, how they lived it, what that life met and endured, and what came of them.
- **When the parts are full, people and happenings move first.** A person's own story goes to their person brief, and a happening that stands alone goes to a story brief. The tradition keeps one clause that names them. The outline lists each under Leave out with the brief that tells it; where that brief does not exist yet, it is named there as a brief to be written, and a new entry on the tree goes to Mark as a census change (Kit, Part 3).
- **If a link is still out after that,** the outline goes to Mark with the heart, and he rules a further part or names what moves to the card.
- **The files.** The writer writes each part as `{SLUG}.part1.txt`, `{SLUG}.part2.txt` and so on. `{SLUG}.brief.txt` is those parts in order, made from them again after any change, so every tool and later hand reads the whole story. The part titles go in `{SLUG}.titles.txt`, one a line, in order. The readability and craft tools are run on each part and on the whole.
- **Every review judges each part as heard once by itself,** and then the whole. The bar holds for each part; bar 11 is judged on part one.
- **At the brief review each part is also heard by itself.** `checks/build_set.py` gives the readers the parts in order, each under its title, and writes one packet for each part alone (`packets/P01.md` and on). A fresh listener (`checks/listener.md`) hears each of those packets and nothing else, and writes its read to `listener/parts/` in the grade folder, under the packet's name. The editor reads those reads with the others. Each fault in them that the bar upholds is a blocking finding of the review, listed in `Review.md`; the grade scores the read of the whole.

## Traps

An encyclopedia entry; a founder's biography; a list of beliefs with no people in it; only the leaders and none of the ordinary believers; a run of documents or witnesses, one to a paragraph; one quarrel told as the whole tradition; settling what the record leaves open.

## References

None of its kind yet. Read the person references for voice. The finished Lutheran Wittenberg narration (`Build/Ministry/Features/Church-Family-Tree/World-Narration/lutheran-wittenberg-and-its-congregations/story.txt`) shows the story form until a tradition meets this kit and is frozen here.
