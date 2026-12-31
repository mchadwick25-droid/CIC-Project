import subprocess,numpy as np
S=__import__('os').environ['SCRATCH']+'/'; R=44100
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def lufs(x):
    e=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float([l for l in e.split('\n') if ' I:' in l][-1].split()[1])
def f0(x):
    y=x[::4]; r=R/4; o=[]
    for i in range(0,len(y)-900,900):
        f=y[i:i+900]*np.hanning(900)
        if np.sqrt((f**2).mean())<.01: continue
        a=np.correlate(f,f,'full')[899:]; lo,hi=int(r/220),int(r/75); k=lo+a[lo:hi].argmax()
        if a[k]>.4*a[0]: o.append(r/k)
    return round(float(np.median(o)),1)
def sil(x,a,b):  # longest silence inside [a,b] seconds
    y=x[int(a*R):int(b*R)]; q=[np.sqrt((y[i:i+441]**2).mean())<.006 for i in range(0,len(y)-441,441)]
    best=(0,0);s=None
    for i,v in enumerate(q+[False]):
        if v and s is None: s=i
        if not v and s is not None: best=max(best,(i-s,s)); s=None
    return a+best[1]*.01,a+(best[1]+best[0])*.01

import sys,json
slug,orig,out=sys.argv[1:4]; X=json.loads(sys.argv[4]); x=dec(S+orig); parts=[];pos=0;joins=[]
for k,a,b in X:
    g1=sil(x,*a); g2=sil(x,*b); p=dec(S+f'fx-{slug}-{k}.mp3'); e=np.where(np.abs(p)>.012)[0]; p=p[max(0,e[0]-int(.04*R)):e[-1]+int(.12*R)].copy(); old=x[int(g1[1]*R):int(g2[0]*R)]
    print(k,'gaps',[round(q,2) for q in g1+g2],'len',round(len(p)/R,1),round(len(old)/R,1),'LUFS',lufs(p),lufs(old),'F0',f0(p),f0(old)); p*=10**((lufs(old)-lufs(p))/20)
    w=np.linspace(0,1,int(.015*R)); p[:len(w)]*=w; p[-len(w):]*=w[::-1]
    parts+=[x[pos:int((g1[1]-.04)*R)],p]; pos=int((g2[0]+.12)*R)
parts.append(x[pos:]); z=np.concatenate(parts); z=z*10**((-23.5-lufs(z))/20)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','64k',S+out],input=z.astype(np.float32).tobytes())
print('final',round(len(z)/R,1),'LUFS',lufs(z),'peak',round(20*np.log10(np.abs(z).max()),1),'joins',[round(sum(len(q) for q in parts[:i])/R,1) for i in range(1,len(parts))])
