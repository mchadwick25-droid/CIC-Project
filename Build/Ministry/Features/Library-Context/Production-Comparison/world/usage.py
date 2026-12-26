"""Tokens by worker, kinds apart; and every path a worker named outside its folder."""
import glob,json,re,sys
X='/tmp/claude-0/s/345617649276/scratchpad/exp/'
old=set(open(X+'tasks_before.txt').read().split()); tot=[0]*4; T=0
for f in sorted(glob.glob('/tmp/claude-0/-home-user-CIC-Project/43edf7a7-6790-5e9b-83db-c17dce6a2ccd/tasks/*.output')):
    if f.split('/')[-1] in old: continue
    s={};who='';calls=0;t=[];bad=set()
    for l in open(f,errors='replace'):
        try:d=json.loads(l)
        except: continue
        if not isinstance(d,dict): continue
        if d.get('timestamp'): t.append(d['timestamp'])
        m=d.get('message')
        if not isinstance(m,dict): continue
        if m.get('role')=='user' and not who: who=json.dumps(m.get('content'))
        if m.get('role')=='assistant':
            if m.get('usage'): s[m['id']]=(m['usage'],m.get('model'))
            for b in m.get('content') or []:
                if b.get('type')=='tool_use':
                    calls+=1; a=json.dumps(b['input'])
                    for p in re.findall(r'(?:/home/user|/root|/tmp)[^\s"\'\\;|)]*',a):
                        if 'scratchpad/exp' not in p and p!='/tmp': bad.add(p[:90])
                    if re.search(r'\.\./\.\.|exp/[AB]?\W*\.\.',a): bad.add('..')
    if not s: continue
    u=[sum((x[0].get(k) or 0) for x in s.values()) for k in('input_tokens','cache_creation_input_tokens','output_tokens','cache_read_input_tokens')]
    side=re.search(r'exp/([A-Z]\w*)',who); lst=re.search(r'out/(\S+?\.json)|list\w*',who)
    from datetime import datetime as D
    z=lambda q:D.fromisoformat(q.replace('Z','+00:00')); mins=(z(t[-1])-z(t[0])).total_seconds()/60
    print(f.split('/')[-1][:8],side and side[1],lst and lst[0],'in',u[0],'cw',u[1],'out',u[2],'cr',u[3],'calls',calls,f'{mins:.1f}m',next(iter(s.values()))[1][-12:],sorted(bad)[:4])
    T+=sum(u[:3]); tot=[a+b for a,b in zip(tot,u)]
print('CAP COUNT',T,'in/cw/out/cr',tot)
