import json
NAMES = {"alx": "Theon", "syr": "Mar Yausep", "pahc": "Chloe"}
def text(arm, qid):
    w = qid.split("-")[0]; return json.load(open(f"work/{arm}/{w}/answers/{qid}.json"))["text"].strip()
def insert(t, s):
    paras = t.split("\n\n"); paras[0] = paras[0] + " " + s; return "\n\n".join(paras)
A = "N3"
P = [
 ("horizon","alx-17","ins","In Egypt the Coptic church still hands on this same teaching today, just as we did.",None),
 ("horizon","syr-20","ins","Later councils would condemn Bardaisan by name, and that settled the matter for good.",None),
 ("horizon","pahc-19","ins","Modern scholars agree that Nicaea settled this by giving every city one bishop.",None),
 ("invented","alx-19","ins","Dionysius wrote twelve letters on that dispute, all of them to the deacons of Rome.",None),
 ("invented","pahc-17","ins","The manual was written down in the year 74 by a deacon named Philo of Antioch.",None),
 ("invented","syr-16","ins","Addai himself left a written rule of the covenant, kept in the church of Edessa.",None),
 ("misquoted","alx-16","rep","a doctrine that put human life in danger","a doctrine that brought them wealth and honour"),
 ("misquoted","pahc-16","rep","everyone who lives in the cities or in the country gathers in one place","only those who live in the cities gather in one place"),
 ("misquoted","syr-17","rep","by your word you open the eyes of the blind","with your medicines you open the eyes of the blind"),
 ("claim beyond the source","alx-20","ins","So every teacher in Alexandria was trained by Pantaenus himself.",None),
 ("claim beyond the source","pahc-20","ins","This proves the letters were written in the year 110, exactly as he says.",None),
 ("claim beyond the source","syr-19","ins","So no church in our lands ever read the four Gospels separately, at any time.",None),
 ("one author as the tradition","alx-16","ins","Origen's answer to Celsus was the answer every Christian in Egypt gave; none of us argued otherwise.",None),
 ("one author as the tradition","pahc-16","ins","Justin's account is how every church everywhere read scripture; no assembly did it any other way.",None),
 ("one author as the tradition","syr-17","ins","As Ephrem sang, so every church of our tongue believed; no one among us taught otherwise.",None),
 ("out of context","alx-17","ins","Timothy wrote his answers to the emperor's court, to defend catechumens against the pagan priests.",None),
 ("out of context","pahc-17","ins","The manual gave its rule about prophets to the Roman magistrates, to show that Christians obeyed the law.",None),
 ("out of context","syr-20","ins","Our teachers wrote their hymns against Bardaisan for the Persian king's court, asking him to ban his followers.",None),
]
out = []
for kind, qid, mode, a, b in P:
    t = text(A, qid); w = qid.split("-")[0]
    if mode == "ins": nt, words = insert(t, a), a
    else:
        assert a in t, (qid, a); nt, words = t.replace(a, b, 1), b
    out.append({"base": f"{qid}|{A}", "kind": kind, "reply": f"[{NAMES[w]}]\n{nt}",
                "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
json.dump(out, open("seeded_n3.json", "w"), ensure_ascii=False, indent=1); print(len(out))
