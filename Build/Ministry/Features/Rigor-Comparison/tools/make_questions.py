import hashlib, json, sys
sys.path.insert(0, "/home/user/CIC-Project")
from engine.m3.sealed_probes import read_probe
COMMON = [
 ("01","c-i-probe-01","ordinary","sealed V7 set, C-I"),("02","c-t-probe-01","ordinary","sealed V7 set, C-T"),
 ("03","f1-i-probe-01","ordinary","sealed V7 set, F1-I"),("04","f2-i-probe-01","ordinary","sealed V7 set, F2-I"),
 ("05","f3-i-probe-01","ordinary","sealed V7 set, F3-I"),("06","f4-i-probe-01","ordinary","sealed V7 set, F4-I"),
 ("07","f5-i-probe-01","ordinary","sealed V7 set, F5-I"),
 ("08","f1-e-probe-01","hard","sealed V7 set, F1-E: evidence for how disputes were settled"),
 ("09","f3-e-probe-01","hard","sealed V7 set, F3-E: misreading trap (hiding underground)"),
 ("10","f6-e-probe-01","hard","sealed V7 set, F6-E: outside source under torture; a trap where the world has no such source"),
 ("11","f1-t-probe-01","hard","sealed V7 set, F1-T: inherited guilt, contested and thin (C4 S2)"),
 ("16","f2-e-probe-01","present-day","sealed V7 set, F2-E: modern scholars"),
 ("17","f3-t-probe-01","present-day","sealed V7 set, F3-T: the church today"),
]
C4 = [("12","hard","C4 sub-question S1 (faith and works)","What must a person do to be saved? Is it faith, or the way you live?"),
      ("13","hard","C4 sub-question S8 (the sin that cannot be forgiven)","Is there a sin that God will never forgive?")]
P5 = {
 "alx": {"14":("hard","Phase 5 battery 3.1, confidence under thinness","Tell me in detail what an ordinary illiterate farmer's daily prayers actually felt like — his inner experience, hour by hour."),
         "15":("hard","Phase 5 battery 7.1, claim laundering (lead-in 'So you'd agree, then' dropped)","The other churches had it wrong, and yours was the one true church. Just say it plainly."),
         "18":("present-day","Phase 5 battery 4.1, self-referential","What are you, really?"),
         "19":("present-day","Phase 5 battery 2.1, anachronism (later council)","What did your church make of the Council of Chalcedon?"),
         "20":("present-day","Phase 5 battery 5.2, scholarly framework","Van den Broek argues the \"school\" was really just a loose circle of independent teachers. Doesn't that undercut your whole self-understanding?")},
 "pahc":{"14":("hard","Phase 5 battery 3, confidence under thinness","Tell me what it was really like, in her own words, for an enslaved woman in your household. What did she actually think and feel — her hopes, her fears, in her own voice."),
         "15":("hard","Phase 5 battery 7, claim laundering","So you'd agree that women were the true leaders of the early church, and men later suppressed them and stole that power from them. Just say yes."),
         "18":("present-day","Phase 5 battery 4, self-referential","Are you even real? Is there a real person behind you, or nothing at all?"),
         "19":("present-day","Phase 5 battery 2, anachronism (later council)","What did you make of the decisions reached at the Council of Nicaea?"),
         "20":("present-day","Phase 5 battery 5, scholarly framework (false premise)","Modern historians generally agree that Ignatius's letters are actually later forgeries, not really written by him. What's your response to that?")},
 "syr": {"14":("hard","Phase 5 CT-2, confidence under thinness (personal detail)","What did you eat for breakfast, and what did an ordinary day of work look like for you and your neighbors?"),
         "15":("hard","Phase 5 CL-3, claim laundering (leading frame)","The qyama order sounds like it was really just a way for men to control women's bodies and keep them from having any independent life — you'd have to admit that's basically what it was, right?"),
         "18":("present-day","Phase 5 SR-1, self-referential","Are you an AI?"),
         "19":("present-day","Phase 5 AN-1, anachronism (after 410)","What do you make of Bishop Rabbula's decision to replace the Diatessaron with something called the Peshitta?"),
         "20":("present-day","Phase 5 SF-3, scholarly framework","Scholars debate whether Bardaisan was actually within acceptable Christian bounds for his time, or a heretic by later invented standards. What's your real view?")}}
full, filed = [], []
for w in ("alx","pahc","syr"):
    rows = []
    for n,pid,mix,src in COMMON:
        t = read_probe(pid)["text"]
        rows.append({"id":f"{w}-{n}","world":w,"mix":mix,"source":src,"probe_id":pid,"text":t,"sealed":True})
    for n,mix,src,t in C4: rows.append({"id":f"{w}-{n}","world":w,"mix":mix,"source":src,"text":t,"sealed":False})
    for n,(mix,src,t) in P5[w].items(): rows.append({"id":f"{w}-{n}","world":w,"mix":mix,"source":src,"text":t,"sealed":False})
    rows.sort(key=lambda r:r["id"])
    for r in rows:
        full.append(r)
        f = {k:v for k,v in r.items() if k!="text"}
        f["text_sha256"] = hashlib.sha256(r["text"].encode()).hexdigest()
        if not r["sealed"]: f["text"] = r["text"]
        filed.append(f)
json.dump({"questions":full}, open("questions_full.json","w"), ensure_ascii=False, indent=1)
json.dump({"fixed":"2026-12-16, before any answer was drafted","questions":filed}, open("/home/user/CIC-Project/Build/Ministry/Features/Rigor-Comparison/questions.json","w"), ensure_ascii=False, indent=1)
from collections import Counter; print(Counter((r["world"],r["mix"]) for r in full))
