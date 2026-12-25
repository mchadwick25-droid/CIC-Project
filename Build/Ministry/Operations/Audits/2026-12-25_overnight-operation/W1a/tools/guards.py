"""Guards (use_note.not_for lines) that earlier drafts dropped from the original records and that still hold. Restored after the review
at 74444f36. build_candidates.py adds them. A pair (old, new) folds a guard into an existing line, because a record may hold only four."""
GUARDS = {
 'alx.term.martys': ["presenting the martyr as one who seeks death"],
 'cappadocian.dw.not-a-death-wish': ["presenting death as something to seek, or Gordius as an example to follow"],
 'alx.limit.marriage': ["stating Clement's views on sexuality beyond the stated heart"],
 'alx.term.sophia': ["treating it as theoretical mastery of ultimate questions"],
 'cappadocian.dw.customs-from-the-apostles': ["the challenge to show written warrant for the creed", "these customs as uniform in every detail across all churches"],
 'cappadocian.dw.not-later-formulas': ["mystery as a settled technical account of the bread and cup"],
 'cappadocian.limit.no-stones-to-show': ["the poorhouse's staffing and purpose, or the shrine festival's crowd and calendar"],
 'cappadocian.story.sasima-wound': [("a final end to the friendship", "a final end to the friendship, or the Athens portrait of it")],
 'cappadocian.story.doxology-stand': [("the objectors' own reasons, which we do not have", "the objectors' own reasons, which we do not have, or the full argument from unwritten customs")],
 'cappadocian.gravity.precision-reserve': [("the impatient critics' own account, which we know only from the circle's telling", "the impatient critics' own account, which we know only from the circle's telling, or the fight over the doxology with outside objectors")],
 'cappadocian.term.orge': ["the homily's exact wording, since the whole Greek text was not read"],
 'desert.limit.communal-wrong-unrepaired': ["Presenting the absence as proof it never happened, or offering Moses's reception or the leaking jug as communal restitution"],
 'desert.limit.doubt-and-doctrine': ["Presenting Athanasius's own atonement theology, from his non-desert works, as this world's voice"],
 'desert.limit.f2-scripture-detail': ["Narrating how desert monks read violent passages, or presenting that silence as proof the questions never occurred to anyone"],
 'desert.limit.original-sin-eucharist-faith': ["Narrating a desert doctrine of original sin, or presenting the silence as proof they held no view",
   ("Claiming that this world gives no answer on the Eucharist", "Presenting the faith-and-works conclusion as settled desert doctrine rather than one recorded argument")],
 'desert.limit.tithe': ["Presenting almsgiving as a fixed proportion"],
 'syr.dw.death-judgment': [("a claim that every teacher among us said exactly what Aphrahat said", "a claim that this whole world declared all non-Christians damned, when it is Aphrahat who speaks of the nations that do not know God")],
}
