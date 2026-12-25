"""Screen claim records of lpc, don, gallic for risk signals. Output: candidates for reading, not findings."""
import csv, glob, re, sys, yaml
TYPES = ['doctrinal_witness','contested_claim','story','figure','force','gravity','term','honest_limit','world_core','demonstration']
SPOKEN = ['text','positions','tensions','claim','held_against','concedes','telling','telling_short','telling_medium','telling_long',
          'tellable_as','absent_detail','modern_contrast','heart','events','statement','why_sources_cannot_answer','nearest_material',
          'description','manifestations','plain_meaning','quick_meaning','senses','false_friend','prior_sense','bridge_line','exchange',
          'horizon','formation_logic','thinness','thin_topics','cautions']
BOUNDS = {'lpc':(246,430),'don':(303,439),'gallic':(316,450)}
def flat(v):
    if isinstance(v, dict): return ' '.join(flat(x) for x in v.values())
    if isinstance(v, list): return ' '.join(flat(x) for x in v)
    return '' if v is None else str(v)
SIG = {
 'collective': r"\b(we (?:all|never|always)|all of us|none of us|every one of us|everyone|nobody|no one|never|always|none)\b",
 'causal': r"\b(because|therefore|so that|led to|caused|which is why|that is why|the reason)\b",
 'absence': r"\b(no (?:text|writing|source|record|account|word) |does not survive|do not survive|not one|nothing (?:we|that)|is silent|says nothing)\b",
 'superlative': r"\b(only|first|greatest|most|whole|entire(?:ly)?|exactly)\b",
 'sensitive': r"\b(jew\w*|synagogue\w*|women|woman|wife|slave\w*|coerc\w*|violen\w*|beat\w*|kill\w*|suicid\w*|rich|poor|damn\w*|hell|punish\w*|heretic\w*|pagan\w*)\b",
}
rows=[]
for w in ['lpc','don','gallic']:
    for t in TYPES:
        for f in sorted(glob.glob(f'records/{w}/{t}/*.md')):
            d = yaml.safe_load(open(f, encoding='utf-8').read().split('\n---',1)[0].lstrip('-'))
            s = flat({k:d.get(k) for k in SPOKEN if k in d})
            r = {k: len(re.findall(p, s, re.I)) for k,p in SIG.items()}
            yrs = [int(y) for y in re.findall(r'\b([2-9]\d\d|1\d{3}|20\d\d)\b', s)]
            lo,hi = BOUNDS[w]; r['dates_outside'] = ' '.join(str(y) for y in yrs if not lo<=y<=hi)
            src = d.get('sources') or []; c = d.get('confidence') or {}
            loci = [str(x.get('locus') or '') for x in src if isinstance(x,dict)]
            r['n_sources']=len(src); r['sources_no_line']=sum(not re.search(r'line|:\d{2,}',l) for l in loci)
            r['formation_confidence']=c.get('formation_confidence'); r['verification_state']=c.get('verification_state')
            r['strong_thin']=int(c.get('formation_confidence') in('Documented','Widely Accepted') and (len(src)<2 or r['sources_no_line']==len(src)))
            r['score'] = min(r['collective'],4)+min(r['causal'],3)+2*min(r['absence'],3)+min(r['superlative'],3)+min(r['sensitive'],4)+2*r['strong_thin']+2*bool(r['dates_outside'])+min(r['sources_no_line'],3)+3*('authority' in str(r['verification_state']))
            rows.append(dict(world=w,type=t,record_id=d['id'],path=f,chars=len(s),**r))
rows.sort(key=lambda x:-x['score'])
out=sys.argv[1]
with open(out,'w',newline='') as h:
    k=csv.DictWriter(h,fieldnames=['world','type','record_id','score']+[x for x in rows[0] if x not in('world','type','record_id','score')]); k.writeheader(); k.writerows(rows)
print(len(rows)); [print(r['score'],r['record_id'],r['dates_outside'][:40]) for r in rows[:45]]
