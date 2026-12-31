"""English subtitles for each Short, from its word timings: python shorts_subtitles.py UPLOAD.json OUT_FOLDER"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SH = os.path.join(HERE, '../../../../../Sandbox/Brief-Videos/shorts')
sys.path.insert(0, SH)
import scripts, shorts as s
up, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); by = {x['title'].strip('“”'): x for x in scripts.SHORTS}
by.update({x['title']: x for x in scripts.SHORTS})
ts = lambda t: f'{int(t) // 3600:02}:{int(t) // 60 % 60:02}:{int(t) % 60:02},{int(round(t % 1 * 1000)) % 1000:03}'
for i, r in enumerate(json.load(open(up)), 1):
    x = by[r['title']]; f = s.Film(x['slug'], json.load(open(f"{SH}/audio/{x['slug']}.json"))); body = ''; said = []
    for n, (a, b, g) in enumerate(f.cues, 1):
        words = [f.tok[k][0] for k in g]; said += words; half = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:])))) if len(' '.join(words)) > 42 else len(words)
        body += f"{n}\n{ts(max(a, 0))} --> {ts(b)}\n{' '.join(words[:half])}\n" + (' '.join(words[half:]) + '\n' if words[half:] else '') + '\n'
    assert ' '.join(said) == ' '.join(scripts.text(x)); open(f"{out}/{i:02}-{r['slug']}.srt", 'w').write(body)
