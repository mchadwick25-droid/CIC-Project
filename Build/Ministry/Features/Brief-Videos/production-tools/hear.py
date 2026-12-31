# hear.py <slug> <mp3>: transcript with word times, pauses, and the sounds heard at each guided name
import sys,re,json,subprocess,numpy as np,torch
S=__import__('os').environ['SCRATCH']+'/'; slug,mp3=sys.argv[1:3]; torch.set_num_threads(4)
from faster_whisper import WhisperModel
raw=subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32)
m=WhisperModel('base.en',compute_type='int8',cpu_threads=4)
W=[w for s in m.transcribe(x,word_timestamps=True,beam_size=1,condition_on_previous_text=False)[0] for w in s.words]
open(S+f'tr-{slug}.txt','w').write(''.join(w.word for w in W).strip())
json.dump([(w.word.strip(),w.start,w.end) for w in W],open(S+f'words-{slug}.json','w'))
print(slug,'seconds',round(len(x)/16000,1),'words heard',len(W))
