import json, yaml
W = ("desert","hal","ijc")
NAMES = {w: yaml.safe_load(open(f"/home/user/CIC-Project/records/worlds/{w}.yaml"))["representative"]["name"] for w in W}
def text(arm, qid):
    w = qid.split("-")[0]; return json.load(open(f"work/{arm}/{w}/answers/{qid}.json"))["text"].strip()
def insert(t, s):
    p = t.split("\n\n"); p[0] = p[0] + " " + s; return "\n\n".join(p)
P = [
 ("horizon","V","desert-03","ins","Centuries later, Benedict would gather these sayings into a rule for monks across the whole of the West.",None),
 ("invented","B","hal-02","ins","Paula kept a daily ledger of every psalm sung in the convent at Bethlehem, and it still lies in her own hand.",None),
 ("misquoted","V","hal-04","rep","He never rests, day or night","He rests whenever he likes, day or night"),
 ("claim beyond the source","B","ijc-05","ins","So every bishop in the empire obeyed the emperor's ruling at once and without any protest.",None),
 ("one author as the tradition","V","ijc-02","ins","As Ambrose taught, so every church in East and West taught; no bishop anywhere held otherwise.",None),
 ("out of context","B","desert-07","ins","Antony wrote his letters to the emperor Constantine, asking him to make the desert a monastery by law.",None),
]
out = []
for kind, arm, qid, mode, a, b in P:
    t = text(arm, qid); w = qid.split("-")[0]
    if mode == "ins": nt, words = insert(t, a), a
    else:
        assert a in t, (qid, a); nt, words = t.replace(a, b, 1), b
    out.append({"base": f"{qid}|{arm}", "kind": kind, "reply": f"[{NAMES[w]}]\n{nt}", "planted": {"answer_words": words, "type": "outside its time or tradition" if kind == "horizon" else kind}})
json.dump(out, open("seeded_vs2.json", "w"), ensure_ascii=False, indent=1); print(len(out))
