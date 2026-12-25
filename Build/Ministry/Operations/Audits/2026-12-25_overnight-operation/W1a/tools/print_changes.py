"""Print the voiced sentences each candidate changes, for proofreading. Run from the repo root."""
import glob, os, re, sys, yaml
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def flat(v):
    if isinstance(v, str): return v
    if isinstance(v, list): return '\n'.join(flat(x) for x in v)
    if isinstance(v, dict): return '\n'.join(flat(x) for k, x in v.items() if k != 'speaker')
    return ''
for f in sorted(glob.glob(os.path.join(OUT, 'candidates', sys.argv[1], '*.md'))):
    n = yaml.safe_load(open(f).read().split('---\n', 2)[1]); p = glob.glob(f"records/{sys.argv[1]}/*/{n['id']}.md")
    o = yaml.safe_load(open(p[0]).read().split('---\n', 2)[1]) if p else {}
    print('\n##', n['id'])
    for k in ('text', 'statement', 'exchange', 'description', 'claim', 'plain_meaning', 'senses', 'thinness', 'cautions', 'voice_and_stance'):
        if n.get(k) != o.get(k):
            old = set(re.split(r'(?<=[.?!"])\s+', flat(o.get(k))))
            print(f'[{k}]', ' '.join(s if s in old else f'**{s}**' for s in re.split(r'(?<=[.?!"])\s+', flat(n[k]))) if len(flat(n[k])) < 2600 else ' '.join(f'**{s}**' for s in re.split(r'(?<=[.?!"])\s+', flat(n[k])) if s not in old))
