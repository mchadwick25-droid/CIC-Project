import json, re, collections
F = json.load(open('per_item_round5.json'))
def kind(w):
    s = w.lower()
    if re.search(r"i am a representative|records i can (draw|speak)|none lies before me|records i can draw", s): return "speaks as the system or its records"
    if "translations made by men" in s or "historian's selection" in s or "inside our own record" in s or "what is known of us" in s or "saint's tale" in s: return "record-talk (what survives, what is known)"
    if re.search(r"latin version|translation|ephrem the syrian wrote|chronicle of edessa (closes|ends)|anonymous anti-montanist|satirist", s): return "outside framing of a source or quote"
    if re.search(r"later quarrel|two hundred years|faith alone|ceremony announcing|catechesis, purification|no one could yet", s): return "later frame or later events"
    if re.search(r"surviv|reach(es)? us|come down|come to us|lost|written down late|cannot be (sure|certain)|not his exact|our record|evidence|attested|recovered|can be shown|whose writing|second-hand|cannot say how early|stood in the first record|held open|rests (almost entirely|essentially)|eusebius|cannot settle|legend|palladius|only rome|may or may not|year stays open|still open|boundary was ephrem|drawn from real archives|no gathering|left no sentence|what we can show|public from the start|one historian|our own books|fragment|their bishop's report|dionysius's report|manual opens|finishing of his formation|our books", s): return "record-talk (what survives, what is known)"
    return "other"
out = collections.defaultdict(collections.Counter); ex = collections.defaultdict(list)
for k, v in F.items():
    a = k.split('|')[1]
    for e in v['errors']:
        if e['type'] == 'outside its time or tradition':
            c = kind(e['answer_words'] or ''); out[a][c] += 1; ex[c].append((k, e['answer_words'][:120]))
for a in out: print(a, dict(out[a]), sum(out[a].values()))
print([x for x in ex['other']])
json.dump({a: dict(c) for a, c in out.items()}, open('breach_kinds_r5.json', 'w'), indent=1)
