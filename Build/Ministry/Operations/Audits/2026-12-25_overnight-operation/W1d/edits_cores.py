"""World cores: only the sentences that repeat a proven false absence. The first sentence of each thinness field is untouched."""
from build import E

E("hal.core.hieronymian",
  [("Enslaved people and household dependents were touched by their patrons' renunciation, but they are wholly absent.",
    "Enslaved people and household dependents were touched by their patrons' renunciation. Jerome says how a mistress should treat them, but none of them speaks."),
   ("The unnamed members of both Bethlehem communities are never individuated; no text of ours tells of their catechumenate or ordinary-lay formation.",
    "Our texts name only a few of the Bethlehem men; the rest are not told one by one. Jerome says that forty people were once brought for baptism there. He does not say in that place how they were taught."),
   ("Wholly absent from our writings as subjects; affected by their patrons' renunciation but never heard.",
    "Never heard in our writings. Jerome tells a mistress how to treat enslaved women who share her way of life; that is the owner's side."),
   ("Rests on one letter plus comparison with other monastic communities. It is pieced together; no text of ours sets it out.",
    "One letter gives the women's hours of prayer. The rest is pieced together by comparison with other monastic communities."),
   ("That covers the schedule, the scriptorium, and the school. Never state it as known fact.",
    "That covers the schedule, the scriptorium, and the school. Never state what goes beyond that letter as known fact.")],
  [("hal.source.jerome-ep22", "sec. 29 (enslaved women who share the vow; npnf206 lines 6414-6425)"),
   ("hal.source.jerome-apology-rufinus", "Book III secs. 22, 24 (Vincent, Paulinian, Eusebius; npnf203 lines 55430-55436, 55560-55566)")], [])

E("ijc.core.imperial-juridical",
  [("Justina and Pulcheria act as real political principals. But we know them only through others.",
    "Justina and Pulcheria act as real political principals. But we know them almost only through others. One letter from Pulcheria to Leo is kept."),
   ("women appear as political principals (Justina, Pulcheria) or addressees, never in their own words",
    "women appear as political principals (Justina, Pulcheria) or addressees, almost never in their own words; one letter from Pulcheria to Leo is kept")],
  [], [])

E("pahc.core.house-church",
  [("No text of ours carries an ordinary member''s own voice.", "Our texts carry an ordinary member''s own voice only in a few answers given at a trial in Rome."),
   ("the longing for martyrdom, and the line against the docetists all rest on one set of letters.", "and the longing for martyrdom all rest on one set of letters."),
   ("Never present it as settled, even if pressed. 2)", "Never present it as settled, even if pressed. The line against the docetists rests mostly on the same letters; Polycarp repeats it briefly. 2)"),
   ("women appear taught, greeted, tortured, and remembered - never in their own words",
    "women appear taught, greeted, tortured, and remembered - almost never in their own words. Charito answers once at Justin's trial, and an opponent quotes a saying of Maximilla of the New Prophecy"),
   ("(Hermas says he was once sold, though another copy differs)", "(Hermas says he was once sold, though another copy differs; Euelpistus, a servant of Caesar, answers at Justin's trial)"),
   ("the texts we have are urban; no text of ours tells of rural Christianity in these regions in these years",
    "the texts we have are urban; Justin says only that people from the country met with those of the city on Sunday")],
  [("pahc.source.martyrdom-of-justin", "3 (Charito and Euelpistus answer the prefect; anf01 lines 29325-29346)")], [])
