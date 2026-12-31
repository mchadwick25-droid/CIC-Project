# pubrec.py <slug> <file> <commit> <respellings json> <seconds>: recording + manifest onto an orphan-history recording branch
import json,hashlib,sys,subprocess,re
S=__import__('os').environ['SCRATCH']+'/'; slug,fn,c,seconds,sp=sys.argv[1:6]
log=open(S+f'log-{slug}.txt').read(); m=re.search(r'attempt (\d)/3: .*pass credits=(\d+) chars=\d+ request-id=(\S+)',log)
b=open('recordings/'+fn,'rb').read(); t=re.sub(r'\*([^*]+)\*',r'\1','\n\n'.join([x.strip() for x in re.split(r'\n\s*\n',open(S+f'final/{slug}/narrative.md').read().strip())][2:]))
json.dump({slug:dict(file=fn,bytes=len(b),chars=len(t),text_sha256=hashlib.sha256(t.encode()).hexdigest(),voiceId="onwK4e9ZLuTAKqWW03F9",model="eleven_multilingual_v2",outputFormat="mp3_44100_64",voiceSettings=dict(stability=.95,similarity_boost=.68,style=0,use_speaker_boost=True),requestId=m[3],attempts=int(m[1]),credits=int(m[2]),targetLufs=-23.5,seconds=float(seconds),narrative=f"work/{slug}/narrative.md",narrativeBranch=f"claude/narrative-{slug}-story",textCommit=c,respellings=json.loads(sp),fileSha256=hashlib.sha256(b).hexdigest())},open('recordings/manifest.json','w'),indent=1)
