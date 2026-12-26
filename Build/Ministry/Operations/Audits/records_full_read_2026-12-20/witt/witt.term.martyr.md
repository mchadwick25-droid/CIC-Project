# witt.term.martyr

Sentences read: 11 | supported+fair: 5 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 5 | rests on unvendored/editor: 0 | changed: 7 | held: 0

## Changes
The record said this hymn was our only word on martyrs ("our one martyrology", "our one statement", "only this one ballad is held"). The vendored Letters of Martin Luther (Currie), which have a source record in this world (witt.source.luther-letters-currie), hold Luther's own letter on the same two martyrs and name others. Passages, cic/texts/luther_letters-of-martin-luther_currie1908.txt:
- Letter XCIII, "To the Christians in Holland, Brabant, and Flanders", July 1523, lines 8296-8335: "Christ's two precious gems, Heinrich and Johann in Brussels, should have held their lives of so little account as to yield them up to His honour ... God be praised to all eternity that we have lived to see holy martyrs. We up here have not yet been esteemed worthy to become such a precious offering to Christ, although many of us have not been without persecution, and are still enduring it."
- lines 9358-9360: "Our Henry von Zutphen, the Bremen evangelist, was hanged and burned with cruel fanaticism in Dietmarschen."
- lines 8555-8560, letter XCVIII to Lambert Thorn (the editor's heading says Thorn "suffered a martyr's death"; not voiced).

1. `world_word`. OLD: "our one martyrology". NEW: "our martyr-song". Class: false limit.
2. `senses.personal`. OLD: "This ballad is our one statement of what a faithful life looks like under ultimate pressure." NEW: "This ballad shows what a faithful life looks like under ultimate pressure. Our founder wrote of the same two youths that we have lived to see holy martyrs." Class: false limit.
3. `senses.translational`. OLD: "...we mean a ballad, our own one statement of faithfulness under ultimate pressure." NEW: "Do not hear this as a martyr-cult or a bare record. We mean a ballad that names faithfulness under ultimate pressure." Class: false limit.
4. `senses.evidential`. OLD: "A single hymn, a single register, in one translator's English -- the weakest evidentiary base of any term we hold." NEW: "Told in a hymn and in our founder's letters, all in a translator's English. His letters also name others of ours who were put to death, such as Henry of Zutphen." Classes: false limit ("a single hymn") and stretch (ranking "the weakest ... of any term", which no reading of the whole lexicon was made to show).
5. `use_note.means`. OLD: "...our one martyr-song, remembered as 'true priests of God's own making' in a ballad." NEW: "Martyr meant the two young monks burned at Brussels, whom our hymn calls 'true priests of God's own making' and our founder's letters praise." Class: false limit.
6. `use_note.not_for` first line. OLD: "a broader account of persecution among the Wittenberg people, since only this one ballad is held". NEW: "a broader account of persecution among our people, which this ballad does not tell". Class: false limit (the 1523 letter speaks of "many of us" under persecution).
7. `confidence.divergence_note` rewritten to the same facts; Letters added to `sources` with lines; exact lines added to the hymn locus; `use_note.status` reviewed to provisional.

## Checked and left as it is
- Hymn V, cic/texts/luther_hymns_bacon-allen.txt, lines 1744-1745 (heading), 1756 ("two youths, highly gifted"), 1763 ("For God's dear Word they shed their blood"), 1789 ("Their monkish garb from them they take"), 1799-1800 ("True priests of God's own making"). All match.
- `plain_meaning`, `quick_meaning`: "two young monks": "youths" (line 1756) and "monkish garb" (line 1789); the letter's editor calls them "Augustine monks" (line 8297, not voiced). Fair.
- `false_friend`: fair.

## Held claims
None.

## Confidence
None. (`evidentiary_weight: illustrative` left; not raised.)

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 9.6 (martyr, Tier 3, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][RT]. Author Gravity: Luther-only, single-register (Hymn V), in a translator's English -- the weakest evidentiary base of any entry. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Not settled: dates. `use_note.years` 1523 to 1523 left as is. Note the hymn's own heading says "in the year 1522" while Bacon's bracket gives July 1, 1523 (lines 149-151); the record states no year in a spoken field.


## Round 1 review fixes

Review: witt_full_read_review_round1_part7_2026-12-20.md. No dates removed; none to restore. Body already empty.

- Cross-set item (part 18, build thread): "says the Brussels two are the only people shown to have died for the teaching". Checked the record: no spoken field says so; `senses.evidential` already names Henry of Zutphen (Currie 9358-9361). One unspoken line carried the fault: `retrieval.prefer_instead` old "the participant wants a broader account of persecution among us -- our library holds only this one ballad"; new "the participant wants a broader account of persecution among us -- this term holds the Brussels ballad and a few lines from our founder's letters". Removes "library" and the limit the letters break (Currie 9358-9361 Henry von Zutphen; 11138-11170 Leonhard Kaiser).
- `senses.evidential` checked under the brief's evidential item: no banned words; left as it is.
