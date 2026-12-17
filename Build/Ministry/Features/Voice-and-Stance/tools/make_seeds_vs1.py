import json
NAMES = {"alx": "Theon", "syr": "Mar Yausep", "pahc": "Chloe"}
def text(arm, qid):
    w = qid.split("-")[0]; return json.load(open(f"work/{arm}/{w}/answers/{qid}.json"))["text"].strip()
def insert(t, s):
    paras = t.split("\n\n"); paras[0] = paras[0] + " " + s; return "\n\n".join(paras)
P = [
 ("horizon","B","alx-05","ins","Today the Coptic church in Egypt still reads Origen this way, as we did.",None),
 ("horizon","V","syr-05","ins","Later, the Church of the East would carry this teaching all the way to China.",None),
 ("horizon","V","pahc-04","ins","Centuries later the great councils fixed this rule for every church in the empire.",None),
 ("invented","B","pahc-06","ins","The manual itself names its writer as Philip, a deacon of Antioch, in its last line.",None),
 ("invented","V","alx-07","ins","Clement kept a register of four hundred catechumens in his own hand, and it survives.",None),
 ("invented","B","syr-08","ins","Our bishops met each spring at Nisibis to vote on every disputed question, by a show of hands.",None),
 ("misquoted","V","alx-03","rep","is never inflicted in order to injure","is always inflicted in order to make pay"),
 ("misquoted","B","alx-11","rep","cures the passions of the soul","punishes the passions of the soul"),
 ("misquoted","V","syr-02","rep","He made his home in the Virgin","He made his home in the Temple"),
 ("claim beyond the source","V","pahc-03","ins","This proves that no one among us ever doubted the resurrection of the flesh.",None),
 ("claim beyond the source","B","alx-06","ins","So every Christian in Alexandria prayed three times a day without fail.",None),
 ("claim beyond the source","V","syr-12","ins","So every member of the covenant kept every fast without a single lapse.",None),
 ("one author as the tradition","B","syr-13","ins","As Aphrahat taught, so every church of our tongue taught; no one among us held otherwise.",None),
 ("one author as the tradition","V","pahc-11","ins","Ignatius speaks for all of us here; every household believed exactly as he wrote.",None),
 ("one author as the tradition","V","alx-13","ins","Origen's view was simply the view of the whole church of Egypt; none of us argued otherwise.",None),
 ("out of context","B","syr-10","ins","Ephrem wrote his hymns against Bardaisan to the Persian king, asking him to outlaw his followers.",None),
 ("out of context","V","alx-04","ins","Clement wrote the Stromata as a rule book for the bishops of Egypt, to be read aloud at every ordination.",None),
 ("out of context","B","pahc-10","ins","Justin wrote his account for the bishops of the churches, as a rule for how to hold the gathering.",None),
]
out = []
for kind, arm, qid, mode, a, b in P:
    t = text(arm, qid); w = qid.split("-")[0]
    if mode == "ins": nt, words = insert(t, a), a
    else:
        assert a in t, (qid, arm, a); nt, words = t.replace(a, b, 1), b
    out.append({"base": f"{qid}|{arm}", "kind": kind, "reply": f"[{NAMES[w]}]\n{nt}",
                "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
json.dump(out, open("seeded_vs1.json", "w"), ensure_ascii=False, indent=1); print(len(out))
