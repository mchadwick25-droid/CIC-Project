# syr.dw.doubt

Sentences read: 25 | supported+fair: 24 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 1 | held: 0

## Changes

1. Field `text`. OLD: "A private inner crisis of doubt is not something we wrote about." NEW: "We prayed that we would not perish among doubts. But a private inner crisis of doubt is not a story our writers tell." Class: false limit, in part (as worded, the voice denied writing about doubt at all, while a homily in the world's own corpus prays against perishing among doubts). Passage: Ephrem, Homily On Admonition and Repentance 7, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 23929-23940: "Plant Thou truth in our minds, that we perish not among doubts!" Source entry added (syr.source.ephrem-three-homilies). The narrower limit was tested: I searched the Aphrahat Demonstrations and Ephrem sections of the npnf213 file (lines 13699-28630), the Hallock Aphrahat, the Odes of Solomon (Harris), the Doctrine of Addai and Mitchell's Prose Refutations for "doubt"; no hit tells a writer's own inner crisis of doubt. (Line 15739 "I stand between doubts" is Satan's speech in Nisibene Hymn XXXV; Aphrahat XXI.1 "darkness more exceedingly has thickened upon me" is distress at a taunt, not a crisis of faith.)

`use_note.status` set from reviewed to provisional because a spoken field changed.

## Checked and left as it is

- Faith as a building on one foundation stone, rising piece by piece, with fasting, prayer and love added: Aphrahat, Demonstration I.2 and I.4, npnf213 file, lines 24605-24668 ("it is like a building that is built up of many pieces of workmanship"; "the true Stone, our Lord Jesus Christ, is the foundation"; "required pure fasting ... pure prayer ... love").
- "A building is not finished in a day." Fair synthesis of I.2 "rises until it is perfected".
- "Our word for the life of belief was not certainty but faith." Fair framing; Demonstration I is titled Of Faith.
- The prying scrutinizer who would take the Godhead apart: Pearl Hymn I, lines 21838-21857 ("searching on into the depths of the Godhead"; "Prayer and prying [come] from one mouth"; "ye are obstinate at your scrutiny of Him").
- "Our own poet sang against that scrutiny while asking questions of his own, hymn after hymn." Pearl Hymn I.1, lines 21796-21800 ("I put it ... upon the palm of my hand, that I might examine it"), seven hymns.
- The debater's taunt and the sage being troubled and answering from Scripture: Aphrahat XXI.1-2, lines 27416-27460 ("I have heard a reproach, which has greatly vexed me"; "who asks of God that your persecutors should cease from you"; "my mind was disturbed").
- `positions` and `tensions`: fair; the tension says the inner experience is not directly told, which matches the search above.
- `not_for` line "an account of private inner crises of doubt, which our writings do not describe": true of the texts searched.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Faith-as-building teaching: Dem I. Anti-scrutiny strand: the Pearl. No account of private inner doubt survives.
```

## Not settled

- Dates: `years` (337-373) rests on standard chronology; left as it is.

## Round 1 review fixes

Review part 2, finding 2 (blocking), and review part 11, finding 2 (blocking, same fault). Applied in other words. Passage confirmed: Aphrahat, Demonstration I (Of Faith; heading at line 24584), cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 24960-24972: "If ye believe and doubt not, there is nothing ye shall not be able to do"; "when in respect of his faith he doubted, and began to sink, our Lord called him, thou of little faith"; "Doubt ye not, lest ye sink down in the midst of the world, even as Simon when he doubted began to sink in the midst of the sea". The "only prying scrutiny" limit was false. Now agrees with syr.demo.room-for-doubt, exchange[1] ("They did warn against doubt. The same teacher tells how Simon began to sink when he doubted.").
- `text`: OLD "What we distrusted was not the struggling believer. It was the prying scrutinizer, the one who would take the Godhead apart like a problem to be solved." NEW "Our sage did warn against doubt. He tells how Simon began to sink when he doubted. We also distrusted the prying scrutinizer, the one who would take the Godhead apart like a problem to be solved." (Part 11's alternative "We also distrusted" used, to avoid a ranking.)
- `positions[2]`: OLD "what is warned against is prying dissection of God, not the struggling questioner" NEW "prying dissection of God was warned against, and so was doubt" (part 2 wording; part 11's "the believer still being built is not cast off" not used, as it adds a claim).
- `use_note.means`: OLD "We say faith was a building rising over a lifetime, that hard outside questions were answered openly, and that only prying scrutiny of the Godhead was warned against." NEW "We say faith grew like a building, hard questions were met in the open, and our teachers warned against doubt and against prying into God." The reviewers' wording scored FK 15.2; shortened to pass (FK 9.7, FRE 69.8). "Our teachers" is plural because two teachers give the two warnings (Aphrahat on doubt, Ephrem on prying).
- `sources`: Dem I locus now "I (faith as a building that rises; Simon, when in respect of his faith he doubted, began to sink; doubt ye not, lest ye sink; cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 24960-24972)".

Review part 2, "For the build thread" note on `tensions` (unspoken field). Applied: OLD "the modern inner experience of doubt is not directly attested - the record's questioners are mostly outsiders or opponents, ..." NEW "the inner experience of doubt as later readers know it is not a story our writers tell; the questioners we hear of are mostly outsiders or opponents, ..." Removes "modern", "attested", "record's". The limit matches the text's existing "a private inner crisis of doubt is not a story our writers tell", which the part 2 reviewer confirmed by searching "doubt" across npnf213.

Gate fix: `positions[0]` failed readability (FRE 53.6). OLD "faith is a structure that grows over a life - incompleteness is its normal condition" NEW "faith is a building that grows over a life; being unfinished is its normal state". Same meaning.

No body text. `use_note.status` already provisional.
