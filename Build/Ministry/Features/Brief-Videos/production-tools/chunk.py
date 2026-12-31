# re-transcribe in short overlapping windows, compare with text
import sys,re,json,subprocess,difflib,numpy as np
from concurrent.futures import ThreadPoolExecutor
from faster_whisper import WhisperModel
S=__import__('os').environ['SCRATCH']+'/'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',S+f'run-{sys.argv[1]}/cft-website/audio/tree/{sys.argv[1]}.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
e=np.sqrt((x[:len(x)//320*320].reshape(-1,320)**2).mean(1)); cuts=[0]
while cuts[-1]+24*50<len(e):
    a=cuts[-1]+16*50; k=np.convolve(e[a:a+8*50],np.ones(20),'same'); cuts.append(a+int(k[10:-10].argmin())+10)
cuts.append(len(e)); seg=[x[a*320:b*320] for a,b in zip(cuts,cuts[1:])]
m=WhisperModel('base.en',compute_type='int8',cpu_threads=1,num_workers=4)
f=lambda s:' '.join(q.text.strip() for q in m.transcribe(s,beam_size=1,condition_on_previous_text=False)[0])
T=list(ThreadPoolExecutor(4).map(f,seg))
t=re.sub(r'\*([^*]+)\*',r'\1',' '.join(re.split(r'\n\s*\n',open(S+f'final/{sys.argv[1]}/narrative.md').read().strip())[2:]))
n=lambda s:re.findall(r"[a-z0-9']+",s.lower().replace('’',"'")); a=n(t); b=n(' '.join(T))
for o,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if o!='equal': print(' '.join(a[max(0,i-2):i]),'[',' '.join(a[i:j]),'->',' '.join(b[k:l]),']')
