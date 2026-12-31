# phones with time, loudness (dB) and pitch for each vowel: file@label@start@end lines on stdin
import sys,json,subprocess,numpy as np,torch
from transformers import Wav2Vec2ForCTC,Wav2Vec2FeatureExtractor
from huggingface_hub import hf_hub_download as h
torch.set_num_threads(4); r='facebook/wav2vec2-lv-60-espeak-cv-ft'
V={v:k for k,v in json.load(open(h(r,'vocab.json'))).items()}; fe=Wav2Vec2FeatureExtractor.from_pretrained(r); m=Wav2Vec2ForCTC.from_pretrained(r).eval()
C={}
for l in sys.stdin:
    f,lab,a,b=l.strip().split('@'); a=float(a);b=float(b)
    if f not in C: C[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    x=C[f][int(a*16000):int(b*16000)]
    with torch.no_grad(): ids=m(fe(x,sampling_rate=16000,return_tensors='pt').input_values).logits[0].argmax(-1).tolist()
    out=[];prev=None
    for i,k in enumerate(ids):
        if k!=prev and V[k][0]!='<': out.append((V[k],i*.02))
        prev=k
    s=''
    for k,t in out:
        s+=k
        if any(c in k for c in 'aeiouɛɪʌəɐɑɔʊuæᵻɚ'):
            w=x[int(max(0,t-.02)*16000):int((t+.08)*16000)]; db=20*np.log10(np.sqrt((w**2).mean())+1e-9)
            z=x[int(max(0,t-.02)*16000):int((t+.06)*16000)]; z=z-z.mean(); ac=np.correlate(z,z,'full')[len(z)-1:]; L=60+int(ac[60:230].argmax()) if len(ac)>230 else 0
            s+=f'({db:.0f}dB,{16000/L if L else 0:.0f}Hz)'
    print(f'{lab:22}',s)
