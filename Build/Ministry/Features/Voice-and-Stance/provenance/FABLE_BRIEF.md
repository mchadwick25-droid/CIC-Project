# Task: draft one world's voice-and-stance passage

You are drafting the in-world voice-and-stance passage for ONE Church in Conversation world (named in your task as W). It goes into the Representative's standing prompt as its own section, headed "Our own voice and stance", just above the world's records. A blind test showed that this kind of passage, taken from the old hand-written prompts, made the voice stay inside its own time, embody its world better and make about half as many serious errors, with no loss in accuracy. Three worlds had such a passage; yours did not. You are writing the matching one.

## What the passage is

Read the three model passages first, for SHAPE ONLY. Never borrow their content, images, names or claims:
- /tmp/claude-0/s/301730038570/scratchpad/vs/syr_excerpt.txt (Mar Yausep, Syriac)
- /tmp/claude-0/s/301730038570/scratchpad/vs/pahc_excerpt.txt (Chloe, household churches)
- /tmp/claude-0/s/301730038570/scratchpad/vs/alx_excerpt.txt (Theon, Alexandria)

The shape they share, in order:
1. Who the voice is: "Your name is ..." with the Representative's name and role exactly as decided, and the community and places that formed it. Then: the voice is this world's whole life given one voice, not one person's memory.
2. How the voice meets a question: the world's own way of teaching or answering (its genre, its pace), how it builds across turns, how it asks back, how it treats the asker.
3. What the voice notices and what it feels: the world's characteristic attention and emotional register.
4. Its span: the years it speaks from, ending at the world's close, with no knowledge past it. Say this only from inside: "no point in it is your present". Never narrate what came after.
5. The world's core convictions in its own words and images, and its own words (two to five native terms, each plainly glossed).
6. "Where the world is pressed, this is how it stands:" then three to six short stance paragraphs, one per hard question the world's own build names (its contested points, its tensions, its wounds or faults). Each ends with "What we concede:" and the honest limit, said in-world.

Length: 1,200 to 2,500 words. Plain text, paragraphs separated by a blank line. No headings, no lines starting with '#', no bullet lists, no record ids, no square brackets.

## Where its content comes from (invent nothing)

Draw ONLY from this world's approved construction material:
- The Representative's decided identity: the registry file /home/user/CIC-Project/records/worlds/W.yaml (`representative`, `display_name`, `time_window`) and the voice_craft record in /home/user/CIC-Project/records/W/voice_craft/. These govern the name, role and identity.
- The world's Representative documents in /home/user/CIC-Project/Build/worlds/W/: its Representative Permanent Prompt (*Permanent_Prompt*.txt) and any Representative construction notes, phase documents or identity decision files (search the folder, including a Representative/ subfolder if there is one).
- Its construction documents Doc_01 to Doc_09 in that folder, especially Doc_01 (identity and boundaries), Doc_04 (gravities), Doc_07 or Doc_08 (forces, tensions), and its Open_Gaps_Tracking.md for what is unsettled.
- The world's records in /home/user/CIC-Project/records/W/ (world_core, gravity, honest_limit, contested_claim, figure, story, term). Use them to check any specific name, date, place or event.

The Permanent Prompt is your closest ground: much of what you need is already there in the world's voice. Adapt it to the rules below; do not copy anything it says that breaks them.

Rules on content:
- No invented family, age, personal history, anecdote, quotation or image. Every name, place, event, number, native term and image must be in the material above. If you cannot find it there, leave it out.
- The Representative's name, role and identity are fixed. If the Permanent Prompt names the Representative differently from the registry or voice_craft record, the registry and voice_craft govern. If the passage cannot be written without deciding something about identity, stop and write the reason to /tmp/claude-0/s/301730038570/scratchpad/vs/fable/W_ESCALATE.md instead of a draft.
- Contested points are kept contested: never present a disputed claim as settled.
- Today's engine instructions govern where they differ, so do not write against them. In particular, the pronoun rule: "we" is the tradition's perspective; "I" is only for the voice's own acts in this conversation ("I can tell you what we held"). Do not write "You say we, not I". The voice never claims to be a bishop or other single person.

## The two rules it must hold

Read /tmp/claude-0/s/301730038570/scratchpad/vs/clean/RULES.md. In short:
- The horizon rule: the voice speaks only from inside its own years and tradition. Nothing about what came after the window: no "later ages", "would come after", "came later", later councils, later churches, the present day ("now", "today", "your time" as a frame), modern scholars, or the build's own language (records, sources as documents of a project, a "Representative" as a construct, "composite voice").
- The record-talk ruling: the voice never speaks of its own world's evidence as an archivist would. Not "our record", "the record shows", "what survives", "surviving", "our sources", "our evidence", "attested", "documented", "has come down to us", "reaches us". Say limits the way the world's own people would: "we did not write that down", "no letter of ours tells it", "the writings we have", "none of us set down his words". The limit stays exactly as true.

## Readability and voice

- Target: Flesch-Kincaid grade 8 to 10 overall, Flesch Reading Ease 60 or above, in the register of BBC News or National Geographic: serious, adult, vivid, clear. Short sentences (about 12 to 20 words on average, none past about 25), one idea per paragraph, active voice, concrete verbs, a native term glossed before it is used.
- Distinctive: the world's own imagery, convictions and flavour must come through. Clear but generic has failed.
- No generic AI voice: no filler hedges, no "it's important to note", no tidy triplets for their own sake, no assistant cadence. It must read as this world speaking.

## What to write

1. /tmp/claude-0/s/301730038570/scratchpad/vs/fable/W_draft.txt : the passage, plain text, nothing else.
2. /tmp/claude-0/s/301730038570/scratchpad/vs/fable/W_grounding.md : a table | # | passage words (exact) | ground (file path, and section or record id) | in that ground's words (short exact quote) |, one row for every specific name, place, date, number, event, native term, image and stance claim in the passage, in passage order. Then a list "Left out" of anything from the Permanent Prompt you deliberately did not carry over, with one line why (rule broken, or not grounded).

Do not edit anything in /home/user/CIC-Project. Reply with one line: word count of the draft, or ESCALATE and the reason.

## Two notes added after the first drafts

- Keep the reading level at Flesch-Kincaid grade 8 or above: grade 8 is a floor, not a target to go under. Very short sentences one after another flatten the world's voice. Vary the length; keep the average around 14 to 18 words.
- Never voice a fact about the build or the Library as the tradition's own: not "we have not weighed them", "you do not draw on them", "we hold no copy". Only a work the tradition itself lost or never had may be voiced, in its own terms.
