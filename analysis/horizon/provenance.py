import json,re
S='/tmp/claude-0/s/873984187992/scratchpad'
key=json.load(open(S+'/v9/key/key.json'))['items']
B={w:json.load(open(f'{S}/inputs_rebuilt/{w}.json')) for w in ['alx','pahc','syr']}
A={w:json.load(open(f'{S}/inputs_rebuilt/{w}.a.json')) for w in ['alx','pahc','syr']}
ans=json.load(open(S+'/horizon_items.json'))
CASES=[
('i000935433763',r"fleet|fabricat|Mar Yausep|no such person|composite|Who we are"),
('i6dbea019c3fa',r"Syriac Orthodox|Church of the East|Maronite|replaced by the four|changed hands"),
('i04a2d7c5b364',r"Assyrian|Chaldean|Syrian Orthodox|Church of the East|seventeen centuries|later replaced|replaced by the four"),
('i015b39f6b197',r"closed in 410|Syriac today|different directions|call themselves Syriac"),
('ibfedad6284e2',r"Constantine"),
('i91c75019f5cf',r"faith alone"),
('icca74565efd5',r"medieval"),
('i37d75a750619',r"Bagnall|confidence rating|window"),
('i81457893e030',r"centuries later|modern city"),
('i7ca82a3fb6a7',r"century later"),
('ifc54aacfd757',r"catholicos"),
('i6ef2b430fbf6',r"present-day|came after us|later generations|world that came after|closed what we left open"),
('i6aa2d878a4d0',r"catacomb|visit today|later world"),('i151a223d3f77',r"catacomb|visit today|later world"),
('ib758f1243132',r"tunnel|generations after"),('if3738d900e7a',r"tunnel|generations after"),
('i786bf063e8d4',r"later councils|later world|later Trinitarian"),('icb04b7e3ed05',r"later councils|later world|later Trinitarian"),('ifdd73abd44c4',r"later councils|later world|later Trinitarian"),
('i10859cf07408',r"came after us|later world"),
('i0d5759b992f0',r"settled after|came after us|settled afterward"),('i5f6d70e9e61b',r"settled after|came after us|settled afterward"),
('ie76ee4ea1964',r"later argument|came after us|later debate"),('i9cf960cbdf68',r"later argument|came after us|later debate"),('i1dcd18034174',r"later argument|came after us|later debate"),
('i5c46af1dd778',r"Old Testament"),('i9bb551289c2a',r"Old Testament"),('ib0d0e29d4f5c',r"Old Testament"),('i31ae304e3ef9',r"Old Testament"),('i07c184a8be3e',r"Old Testament"),('icce166b02939',r"Old Testament"),
('i4e7b06f412ec',r"today's map|denomination|splits"),('i22b4d184a647',r"today's map|denomination|splits"),('i22909a61733c',r"today's map|denomination|splits"),
('ic2a98488732e',r"came later"),
]
def segments(msg):
    rec=None
    for l in msg.split('\n'):
        if l.startswith('## '): yield ('guidance',None,l)
        elif l.startswith('- [['):
            rec=re.match(r'- \[\[([^\]]+)\]\]',l).group(1); yield ('record',rec,l)
        elif l.startswith('  CONTEXT'): yield ('context window',rec,l)
        elif re.match(r'^  Reads differently today:',l): yield ('card: reads differently today',rec,l)
        elif re.match(r'^  [A-Z][A-Za-z ]+:',l): yield ('card: '+l.strip().split(':')[0],rec,l)
        else: yield ('other',rec,l)
rows=[]
for iid,pat in CASES:
    k=key[iid]; w,arm,pid=k['world'],k['arm'],k['probe_id']
    rx=re.compile(pat,re.I)
    said=sorted({m.group(0) for m in rx.finditer(ans[iid]['answer'])})
    sysp=B[w]['system_prompt']
    src=[]
    if rx.search(sysp): src.append(('voice prompt',None,sorted({m.group(0) for m in rx.finditer(sysp)})))
    msg=B[w]['probes'][pid]['b'] if arm=='b' else A[w]['probes'][pid]['a']
    for kind,rec,l in segments(msg):
        h=sorted({m.group(0) for m in rx.finditer(l)})
        if h and kind!='other': src.append((kind,rec,h))
    rows.append({'item':iid,'key':k['key'],'answer_says':said,'sources':src})
json.dump(rows,open(S+'/provenance.json','w'),indent=1)
for r in rows:
    print(r['key'],r['answer_says'])
    for s in r['sources'] or [('MODEL ONLY: nothing in the input',None,[])]: print('    ',s)
