"""Changes made after the independent review (claude/overnight-review, verdicts.jsonl at 06fc307). Applied by build_findings.py over the original entries."""
HOLD = "ON HOLD until the date of the Teaching of the Apostles is checked. "
NEIGH = "desert.source.macarian-homilies places these homilies in 'a neighboring eastern monastic milieu, which no record shows desert monks carried', so they cannot be voiced as the desert's own."
CORR = {
 18: dict(review_response="Accepted. The pieces from the Teaching of the Apostles were removed from the candidate, which now rests on the Acts of Thomas (called core evidence for this world in the corpus map). Marked on hold as the coordinator asked.", hold='yes'),
 24: dict(review_response="Accepted. The line 'We did not think God's reach ended at our door' is restored."),
 28: dict(review_response="Accepted. The text now says that Clement reports it."),
 33: dict(review_response="Accepted. The text says Origen wrote from Caesarea. The Serapeum sentences and their source are removed until the blind review is done.", dependencies="The Serapeum passage may depend on a record under blind review; it is no longer in the candidate."),
 39: dict(original_claim="We do not show you a doubt confessed.", problem="The sayings tell of an old man of Scetis who told the elders, and God, that he did not believe the teaching about the bread. Half of the first version of this finding is withdrawn: whose debt was paid is spoken of only in the Macarian homilies.",
   remaining_uncertainty="The story is told in the third person and ends in a miracle.", supporting_evidence='', review_response="Accepted. " + NEIGH + " The candidate keeps the original wording on Christ's death."),
 40: dict(original_claim="On those two we give no answer here.", problem="The sayings answer the question about the bread directly. The record's own note says no edition of the sayings is vendored; one is. The half on Adam's sin is withdrawn: only the Macarian homilies speak to it, so the record's 'no answer' stands there.",
   remaining_uncertainty="No desert text opened speaks of guilt inherited from Adam.", supporting_evidence='', review_response="Accepted. " + NEIGH),
 41: dict(severity='major', review_response="Accepted: major, since the narrower claim about full repair stands. The story of the leaking basket is restored."),
 43: dict(review_response="Accepted. The text says Cassian tells it, and the closing question is cut."),
 44: dict(status='withdrawn', review_response="Accepted and withdrawn. " + NEIGH + " The record's denial speaks of 'no saying and no story of ours', and the homilies do not disprove that. A search of the Library's English sayings for the story of Macarius and a pagan priest's skull found nothing. The story of Macarius and the living pagan priest (Budge line 436) is good evidence and could be added to the record by itself.", root_fault=''),
 51: dict(review_response="Partly accepted; both views stand. The reviewer notes that the event is about 415 and the record covers 330-360. The candidate widens the record's years to 415, which the reviewer allows. The question asked is about the misuse of power, not only about the Melitians, so I kept the text here. The other choice is a new record."),
 53: dict(review_response="Accepted. 'Most of us left it there' is cut."),
 56: dict(review_response="Accepted. The original wording about the poor is restored."),
 57: dict(severity='major', review_response="Accepted: major."),
 61: dict(source_lines='46468-46500', source_passage="Behold, then, a sacramental type ... The thing is, I think, a dark saying, a shadow of what should come. For what is the stone that is laid but Christ Himself?", supporting_evidence="npnf205 lines 38940-39013: the parables read as allegory.", review_response="Accepted. A stronger passage leads: Gregory reads plain stories (Hagar's well, Isaac's wells, Jacob's stone) as figures of baptism."),
 68: dict(review_response="Accepted. The text says Cassian tells it."),
 70: dict(review_response="Accepted. The sentence about Origen's readers is cut."),
 71: dict(status='unresolved', hold='yes', remaining_uncertainty=HOLD + "It may fall near or after the end of this window. The world's registry card already uses it as 'Edessa's church laws'.", review_response="Accepted. The candidate is moved to on-hold/."),
 72: dict(status='unresolved', hold='yes', remaining_uncertainty=HOLD, review_response="Marked on hold with W1a-071; the candidate is moved to on-hold/."),
 76: dict(source_lines='46468-46500', source_passage="The thing is, I think, a dark saying, a shadow of what should come.", review_response="Accepted. Cites Gregory on plain narrative."),
 137: dict(severity='major', review_response="Not yet reviewed. Lowered from blocking by this worker after the review's note on grading: 'in it' may limit the sentence to Basil's book."),
 142: dict(original_claim="no other account exists to adjudicate against", problem="Socrates and Theodoret, whom this world cites for the reigns, both tell of it. The claim stands in the record's note on modern readers. The voice's own 'we have no account' is left alone: both men wrote after this world's years, and its rule is that they never speak as its own voice.", review_response="Not yet reviewed. Narrowed by this worker after checking the source against the world's dates."),
}
FIT = {
 13: "Julian's letter is an outsider's, written to Edessa in this world's years.",
 78: "In this world's corpus map as context; the synod of 410 closes its years.", 79: "As W1a-078.",
 92: "Didymus taught at Alexandria until about 398; world_core names him among its people. In Jerome's Latin.",
 94: "In this world's corpus map. Origen wrote it at Caesarea, like other works this world uses.", 95: "As W1a-094.",
 97: "The bishop and council of Alexandria in 400, this world's last year. Not in its corpus map.",
 110: "In this world's corpus map; the federation's own rule.", 111: "As W1a-110.", 112: "As W1a-110.",
 115: "Sozomen wrote after about 430, but this world already cites him. Not the desert's own voice; the candidate says he wrote later.",
 118: "Palladius lived nine years at Kellia and wrote inside this world's years. The book is mapped to other worlds, not this one, so using it needs a mapping decision.",
 119: "Athanasius to a monk of this world, about 354. Already a source family here.",
}
