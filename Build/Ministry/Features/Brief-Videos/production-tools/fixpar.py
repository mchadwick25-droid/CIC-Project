# fixpar.py <slug> <jobs.json>: re-reads named paragraphs in Daniel's settings, joins them at the pauses of the original take
import json,os,re,subprocess,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
S=__import__('os').environ['SCRATCH']+'/'; slug=sys.argv[1]; J=json.load(open(sys.argv[2])); R0=json.load(open(S+'rec/Build/tools/tree-narration-pronunciations.json'))
P=[x.strip() for x in open(S+f'final/{slug}/narrative.md').read().strip().split('\n\n')]; c=lambda t:re.sub(r'\*([^*]+)\*',r'\1',t)
resp={e['written']:e['say'] for e in R0['entries']}
def go(j):
    k,st,sub=j; i=next(q for q,x in enumerate(P) if x.startswith(st)); t=c(P[i])
    for a,b in sub: assert a in t,a; t=t.replace(a,b)
    for a,b in resp.items(): t=re.sub(rf'\b{re.escape(a)}\b',b,t)
    b=dict(text=t,model_id='eleven_multilingual_v2',voice_settings=dict(stability=.95,similarity_boost=.68,style=0,use_speaker_boost=True),previous_text=c(P[i-1]),next_text=c(P[i+1]) if i+1<len(P) else None)
    r=urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/onwK4e9ZLuTAKqWW03F9?output_format=mp3_44100_192',data=json.dumps({a:q for a,q in b.items() if q}).encode(),headers={'xi-api-key':os.environ['ELEVENLABS_API_KEY'],'Content-Type':'application/json'}),timeout=100)
    open(S+f'fx-{slug}-{k}.mp3','wb').write(r.read()); return dict(key=k,paragraph=st,credits=int(r.headers.get('character-cost') or 0),request=r.headers.get('request-id'))
D=list(ThreadPoolExecutor(3).map(go,J)); json.dump(D,open(S+f'fx-{slug}.json','w')); print(D)
