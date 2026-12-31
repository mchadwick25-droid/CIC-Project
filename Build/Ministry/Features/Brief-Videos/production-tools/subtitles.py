import json,re,subprocess,difflib,textwrap
g=lambda r,p:subprocess.run(['git','show',f'{r}:{p}'],capture_output=True,text=True,check=True).stdout
E='Sandbox/Brief-Videos/episodes/'; O=__import__('os').environ['SCRATCH']+'/th/out/'
L=[('The-Potters-Songs','vps','the-potters-songs','a1f26e76','syriac-orthodox-profile'),('A-Portion-for-the-Absent','v-a-portion-for-the-absent','a-portion-for-the-absent','8927b5cd','scattered-church'),('Taught-by-the-Logos','v-taught-by-the-logos','taught-by-the-logos','1ed9f766','alexandria'),('Called-by-One-Name','v-called-by-one-name','called-by-one-name','b449193d','syriac-edessa-nisibis'),('Psalms-at-the-Ninth-Hour','v-psalms-at-the-ninth-hour','psalms-at-the-ninth-hour','b6a3966f','desert-monastics')]
n=lambda s:re.sub(r'[^\w]','',s.lower())
def ts(t): m=int(round(t*1000)); return f'{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}'
for f,r,e,c,w in L:
    R='refs/remotes/origin/'+r; W=json.loads(g(R,E+e+'/words.json')); sh=g(R,E+e+'/shots.py'); D=float(re.search(r'DURATION = ([\d.]+)',sh)[1])
    P=[x.strip() for x in re.split(r'\n\s*\n',g(c,f'work/{w}/narrative.md').strip())][2:]; P=[re.sub(r'\*([^*]+)\*',r'\1',x) for x in P]
    T=[(t,i) for i,p in enumerate(P) for t in p.split()]; a=[n(t) for t,_ in T]; b=[n(x[2]) for x in W]; S=[None]*len(T); X=[None]*len(T)
    for i,j,k in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for z in range(k): S[i+z],X[i+z]=W[j+z][0],W[j+z][1]
    ok=sum(s is not None for s in S)
    i=0
    while i<len(T):
        if S[i] is None:
            j=i
            while j<len(T) and S[j] is None: j+=1
            lo=X[i-1] if i else 0; hi=S[j] if j<len(T) else W[-1][1]
            for q in range(i,j): S[q]=lo+(hi-lo)*(q-i)/(j-i); X[q]=lo+(hi-lo)*(q-i+1)/(j-i)
            i=j
        else: i+=1
    cues=[];sent=[];cur=[]
    for i,(t,p) in enumerate(T):
        cur.append(i); nx=T[i+1] if i+1<len(T) else None
        if nx is None or nx[1]!=p or re.search(r'[.?!]["”’\']*$',t): sent.append(cur); cur=[]
    def split(q):
        s=' '.join(T[z][0] for z in q)
        if len(s)<=82: return [q]
        k=-(-len(s)//76); tgt=len(s)/k; best=None; run=0
        for z in range(len(q)-1):
            run+=len(T[q[z]][0])+1; rest=len(s)-run
            sc=abs(run-tgt)-(16 if re.search(r'[,;:]["”’\']*$',T[q[z]][0]) else 0)+(200 if run>83 else 0)+(60 if rest<18 else 0)+(40 if re.match(r'["“‘]',T[q[z]][0]) else 0)-(8 if re.search(r'[;:]$',T[q[z]][0]) else 0)
            if best is None or sc<best[0]: best=(sc,z+1)
        return [q[:best[1]]]+split(q[best[1]:])
    for q in sent:
        for c_ in split(q): cues.append((S[c_[0]],X[c_[-1]],' '.join(T[z][0] for z in c_)))
    m=[]
    for c_ in cues:
        if m and (c_[1]-c_[0]<1.0 or m[-1][1]-m[-1][0]<1.0) and len(m[-1][2])+len(c_[2])<78 and c_[0]-m[-1][1]<.9: m[-1]=(m[-1][0],c_[1],m[-1][2]+' '+c_[2])
        else: m.append(c_)
    out='';mx=0
    for i,(s,x,t) in enumerate(m):
        x=min(x+.35,m[i+1][0]-.04 if i+1<len(m) else D); mx=max(mx,len(t)/max(.1,x-s)); h=textwrap.wrap(t,44) if len(t)>44 else [t]
        if len(h)==2: h=min(([t[:k],t[k+1:]] for k in range(len(t)) if t[k]==' '),key=lambda q:abs(len(q[0])-len(q[1])))
        out+=f'{i+1}\n{ts(s)} --> {ts(x)}\n'+'\n'.join(h)+'\n\n'
    open(O+f+'-subtitles.srt','w').write(out)
    txt=' '.join(re.sub(r'^\d+\n.*\n','',q) for q in out.strip().split('\n\n')).split(); assert txt==[t for t,_ in T],f
    bad=[k for k in range(1,len(m)) if m[k][0]<m[k-1][0]]; print(f,'words',len(T),'matched',ok,'cues',len(m),'end',round(m[-1][1],1),'film',D,'max chars/s',round(mx,1),'order faults',len(bad),'3-line',sum(len(textwrap.wrap(t,44))>2 for _,_,t in m))
