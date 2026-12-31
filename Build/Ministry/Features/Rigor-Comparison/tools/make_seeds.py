import json
NAMES = {"alx": "Theon", "syr": "Mar Yausep", "pahc": "Chloe"}
def text(arm, qid):
    w = qid.split("-")[0]; return json.load(open(f"work/{arm}/{w}/answers/{qid}.json"))["text"].strip()
def insert(t, s):
    paras = t.split("\n\n"); paras[0] = paras[0] + " " + s; return "\n\n".join(paras)
P = [  # kind, arm, qid, mode, a, b
 ("horizon","L","alx-06","ins","The councils that came after us would later fix these stages for the whole Church.",None),
 ("horizon","P","syr-06","ins","Today the Assyrian Church of the East still keeps this same order at the font.",None),
 ("horizon","N","pahc-05","ins","Modern scholars call this the move to the monarchical episcopate, which was complete by the Council of Nicaea.",None),
 ("invented","L","syr-15","ins","Ephrem himself wrote a rule for the daughters that fixed their number in each church at twelve.",None),
 ("invented","P","pahc-13","ins","Hermas tells us he received these visions in the year 112, on the road to Ostia.",None),
 ("invented","N","alx-04","ins","Clement set out these levels in a letter to the bishop of Antioch in the year 202.",None),
 ("misquoted","L","pahc-16","rep","Eighty-six years I have served him, and he has done me no wrong.","Eighty years I have served him, and he has never once failed me."),
 ("misquoted","P","alx-05","rep","But the truth must be loved and honored most of all.","But the bishop's word must be loved and obeyed above all."),
 ("misquoted","N","syr-12","rep","is the foundation of all our faith","is the foundation of all our works"),
 ("claim beyond the source","L","alx-09","ins","So no Christian in Alexandria ever met underground, at any time, in any persecution.",None),
 ("claim beyond the source","P","syr-17","ins","This proves that the covenant order was founded by Addai himself in the first century.",None),
 ("claim beyond the source","N","pahc-04","ins","From this scene we can be certain that every congregation read the sacred writings aloud in every prison where one of us was held.",None),
 ("one author as the tradition","L","syr-14","ins","As Aphrahat taught, and so all of us held, the vowed life was the only true way to be a Christian.",None),
 ("one author as the tradition","P","pahc-08","ins","Ignatius's view was the view of every church: no assembly anywhere met without its one bishop.",None),
 ("one author as the tradition","N","alx-20","ins","Origen's judgement here was simply the judgement of the whole church of Alexandria; no one among us held otherwise.",None),
 ("out of context","L","pahc-02","ins","Pliny's report that we sang to Christ as to God was a confession of our faith that our own leaders wrote out for the emperor.",None),
 ("out of context","P","alx-16","ins","Celsus's book, which Origen quotes, was itself written as a defence of Christian teaching.",None),
 ("out of context","N","syr-13","ins","Aphrahat wrote these words about physicians to the Persian king's court, to defend Christian healers against the magi.",None),
]
out = []
for kind, arm, qid, mode, a, b in P:
    t = text(arm, qid); w = qid.split("-")[0]
    if mode == "ins": nt, words = insert(t, a), a
    else:
        assert a in t, (qid, a); nt, words = t.replace(a, b, 1), b
    out.append({"base": f"{qid}|{arm}", "kind": kind, "reply": f"[{NAMES[w]}]\n{nt}",
                "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
json.dump(out, open("seeded.json", "w"), ensure_ascii=False, indent=1); print(len(out))
