import subprocess,html,re,sys
S=__import__('os').environ['SCRATCH']+'/'
P=[('new-prophecy','Tradition profile','10:09','41ba474d','claude/narrative-new-prophecy','new-prophecy')]
inl=lambda t:re.sub(r'\*(.+?)\*',r'<em>\1</em>',html.escape(t,quote=False))
nav=body='';src=[]
for i,k,d,c,b,f in P:
    t=subprocess.check_output(['git','show',f'{c}:work/{f}/narrative.md'],text=True).strip(); src.append(t)
    bl=[x.strip() for x in re.split(r'\n\s*\n',t)]
    assert bl[0].startswith('# ') and not any(x.startswith(('#','-','>','|')) for x in bl[1:])
    h=bl[0][2:]; nav+=f'<li><a href="#{i}">{inl(h)}</a><span>{k}, {d}</span></li>'
    u=f'https://github.com/mchadwick25-droid/CIC-Project/blob/{b}/work/{f}/'
    body+=f'<article id="{i}"><p class=k>{k}, {d}</p><h1>{inl(h)}</h1><audio controls preload=metadata src="'+f+'.mp3"></audio>'+''.join(f'<p>{inl(x)}</p>' for x in bl[1:])+f'<p class=k><a href="{u}reference-brief.md">Reference Brief</a> · <a href="{u}review.md">Independent review</a></p></article>'
page=f'''<!DOCTYPE html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Like a Lyre, recorded</title>
<meta name="claude:search" content="Listening page with the recording and full text of Like a Lyre, a tradition profile of the Christians of the New Prophecy, later called Montanists, with links to its Reference Brief and review.">
<style>:root{{color-scheme:light dark;--bg:light-dark(#fff,#151515);--ink:light-dark(#141414,#e9e9e6);--soft:light-dark(#5a5a5a,#aaa);--line:light-dark(#ccc,#444)}}:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:var(--bg);color:var(--ink);font:19px/1.65 Georgia,"Times New Roman",serif}}main{{max-width:660px;margin:auto;padding:44px 20px 90px}}h1{{font-size:38px;line-height:1.1;margin:0 0 24px}}h2{{font-size:34px;line-height:1.12;margin:0 0 20px}}audio{{width:100%;margin:0 0 24px}}p{{margin:0 0 1.05em}}a{{color:inherit;text-underline-offset:3px}}ul{{list-style:none;padding:0;margin:0}}li{{padding:12px 0;border-top:1px solid var(--line)}}li span{{display:block}}li span,.k{{font-size:16px;color:var(--soft)}}article{{margin:0}}article h2{{font-size:38px}}</style></head><body><main id=top>{body}</main></body></html>'''
open(S+'lyre/index.html','w').write(page)
# every paragraph present, in order, word for word
txt=html.unescape(re.sub(r'<[^>]+>',' ',body)); w=lambda s:re.sub(r'[\s#*]+','',s); T=w(txt); pos=0
for t in src:
    for x in re.split(r'\n\s*\n',t): pos=T.index(w(x),pos)
print('text verified',[len(t.split()) for t in src])
