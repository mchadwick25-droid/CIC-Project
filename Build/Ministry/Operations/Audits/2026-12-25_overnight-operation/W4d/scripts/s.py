"""Usage: s.py [-c CTX] [-m MAX] 'fileglob[,glob]' 'pattern' ['pattern' ...]
Whitespace-tolerant search (spaces match any whitespace incl. line breaks and end-of-line hyphens)."""
import sys,re,glob,bisect
a=sys.argv[1:];ctx=300;mx=6
while a[0] in('-c','-m'):
    if a[0]=='-c':ctx=int(a[1])
    else:mx=int(a[1])
    a=a[2:]
fs=[]
for g in a[0].split(','):fs+=sorted(glob.glob('cic/texts/**/'+g+'*',recursive=True))
fs=[f for f in dict.fromkeys(fs) if f.endswith(('.txt','.md','.xml'))]
if len(fs)<12:print('FILES',[f[10:] for f in fs])
for p in a[1:]:
    rx=re.compile(re.sub(r' ',r'(?:\\s|-\\n)+',p),re.I);n=0
    for f in fs:
        t=open(f,errors='replace').read()
        if f.endswith('.xml'):t=re.sub(r'<[^>]*>',lambda m:'\n'*m.group().count('\n') or ' ',t)
        ms=list(rx.finditer(t))
        if not ms:continue
        nl=[i for i,ch in enumerate(t) if ch=='\n'] if len(ms) else []
        print(f'== /{p}/ {f[10:]}: {len(ms)}')
        last=-10**9
        k=0
        for m in ms:
            if m.start()-last<ctx:continue
            last=m.end();k+=1
            if k>mx:break
            ln=bisect.bisect_left(nl,m.start())+1
            print(f'  L{ln}:',re.sub(r'\s+',' ',t[max(0,m.start()-ctx):m.end()+ctx]))
        n+=1
        if n>=12:print('...more files');break
    if not n:print(f'== /{p}/ NONE')
