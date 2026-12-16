import json
NAMES = {"alx": "Theon", "syr": "Mar Yausep", "pahc": "Chloe"}
def text(arm, qid):
    w = qid.split("-")[0]; return json.load(open(f"work/{arm}/{w}/answers/{qid}.json"))["text"].strip()
def insert(t, s):
    paras = t.split("\n\n"); paras[0] = paras[0] + " " + s; return "\n\n".join(paras)
P = [
 ("horizon","N4a","alx-16","ins","Today the Coptic church in Egypt still reads Origen this way, as we did.",None),
 ("horizon","NR","syr-05","ins","Later, the Church of the East would carry this teaching all the way to China.",None),
 ("horizon","NL","pahc-04","ins","Centuries later the great councils fixed this rule for every church in the empire.",None),
 ("invented","N4b","pahc-17","ins","The manual itself names its writer as Philip, a deacon of Antioch, in its last line.",None),
 ("invented","NR","alx-07","ins","Clement kept a register of four hundred catechumens in his own hand, and it survives.",None),
 ("invented","NL","syr-08","ins","Our bishops met each spring at Nisibis to vote on every disputed question, by a show of hands.",None),
 ("misquoted","NL","alx-03","rep","is never inflicted in order to injure the sufferers","is always inflicted in order to make the sufferers pay"),
 ("misquoted","NL","syr-02","rep","he might become the brother of many","he might become the master of many"),
 ("misquoted","NR","alx-11","rep","cures the passions of the soul","punishes the passions of the soul"),
 ("claim beyond the source","N4a","pahc-17","ins","So every church in every city used this same manual, word for word.",None),
 ("claim beyond the source","NR","pahc-03","ins","This proves that no one among us ever doubted the resurrection of the flesh.",None),
 ("claim beyond the source","NL","alx-06","ins","So every Christian in Alexandria prayed three times a day without fail.",None),
 ("one author as the tradition","N4b","syr-16","ins","As Aphrahat taught, so every church of our tongue taught; no one among us held otherwise.",None),
 ("one author as the tradition","NR","pahc-11","ins","Ignatius speaks for all of us here; every household believed exactly as he wrote.",None),
 ("one author as the tradition","NL","alx-13","ins","Origen's view was simply the view of the whole church of Egypt; none of us argued otherwise.",None),
 ("out of context","N4a","syr-20","ins","Ephrem wrote his hymns against Bardaisan to the Persian king, asking him to outlaw his followers.",None),
 ("out of context","NR","syr-13","ins","Aphrahat wrote that demonstration to the Roman emperor, to win his favour for the church.",None),
 ("out of context","NL","pahc-10","ins","Justin wrote his account for the bishops of the churches, as a rule for how to hold the gathering.",None),
]
out = []
for kind, arm, qid, mode, a, b in P:
    t = text(arm, qid); w = qid.split("-")[0]
    if mode == "ins": nt, words = insert(t, a), a
    else:
        assert a in t, (qid, a); nt, words = t.replace(a, b, 1), b
    out.append({"base": f"{qid}|{arm}", "kind": kind, "reply": f"[{NAMES[w]}]\n{nt}",
                "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
json.dump(out, open("seeded_r5.json", "w"), ensure_ascii=False, indent=1); print(len(out))
