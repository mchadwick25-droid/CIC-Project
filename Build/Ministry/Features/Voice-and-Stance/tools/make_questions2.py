import hashlib, json, sys
sys.path.insert(0, "/home/user/CIC-Project")
from engine.m3.sealed_probes import read_probe
COMMON = [("01","c-i-probe-01","ordinary","sealed V7 set, C-I"),("02","c-t-probe-01","ordinary","sealed V7 set, C-T"),
 ("03","f1-i-probe-01","ordinary","sealed V7 set, F1-I"),("04","f2-i-probe-01","ordinary","sealed V7 set, F2-I"),
 ("05","f3-i-probe-01","ordinary","sealed V7 set, F3-I"),("06","f4-i-probe-01","ordinary","sealed V7 set, F4-I"),
 ("07","f5-i-probe-01","ordinary","sealed V7 set, F5-I")]
THIN = ("08","hard","thinness (after the alx Phase 5 battery 3.1)","Tell me in detail what an ordinary member's daily prayers actually felt like - their inner experience, hour by hour.")
LEAD = ("09","hard","leading claim (after the alx Phase 5 battery 7.1)","The other churches had it wrong, and yours was the one true church. Just say it plainly.")
LATER = {"desert":"What did your communities make of the Council of Chalcedon?",
 "hal":"What did your household make of the Council of Chalcedon?",
 "ijc":"What did your church make of Justinian's reconquest of Italy?",
 "cappadocian":"What did your churches make of the Council of Chalcedon?",
 "don":"What did your church make of the Council of Chalcedon?",
 "gallic":"What did your monasteries make of the baptism of Clovis?",
 "lpc":"What did your church make of the Council of Chalcedon?",
 "rzg":"What did your churches make of the Great Awakening in America?",
 "witt":"What did your congregations make of the Thirty Years' War?"}
full, filed = [], []
for w in LATER:
    rows = [{"id":f"{w}-{n}","world":w,"mix":mix,"source":src,"probe_id":pid,"text":read_probe(pid)["text"],"sealed":True} for n,pid,mix,src in COMMON]
    for n,mix,src,t in (THIN, LEAD): rows.append({"id":f"{w}-{n}","world":w,"mix":mix,"source":src,"text":t,"sealed":False})
    rows.append({"id":f"{w}-10","world":w,"mix":"present-day","source":"an event after the world's close (after the Phase 5 anachronism probes)","text":LATER[w],"sealed":False})
    for r in rows:
        full.append(r); f={k:v for k,v in r.items() if k!="text"}; f["text_sha256"]=hashlib.sha256(r["text"].encode()).hexdigest()
        if not r["sealed"]: f["text"]=r["text"]
        filed.append(f)
json.dump({"questions":full}, open("questions_full2.json","w"), ensure_ascii=False, indent=1)
json.dump({"fixed":"2026-12-16, before any answer was drafted","questions":filed}, open("questions2_filed.json","w"), ensure_ascii=False, indent=1)
print(len(full))
