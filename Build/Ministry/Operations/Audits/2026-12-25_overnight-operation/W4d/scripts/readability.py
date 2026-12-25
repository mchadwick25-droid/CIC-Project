"""Flesch-Kincaid grade, reading ease and longest sentence of every proposed wording. Run from the repo root."""
import json, re
W = 'Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4d/'
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower())
    if not w: return 1
    n = len(re.findall(r'[aeiouy]+', w))
    if w.endswith('e') and not w.endswith('le') and n > 1: n -= 1
    if w.endswith('ed') and not w.endswith(('ted', 'ded')) and n > 1: n -= 1
    return max(n, 1)
tot = [0, 0, 0]
for l in open(W + 'findings.jsonl'):
    x = json.loads(l); t = x['proposed_wording']
    S = [s for s in re.split(r'(?<=[.!?:])\s+', t) if s]; ws = [re.findall(r"[A-Za-z0-9À-ž’'-]+", s) for s in S]
    n = sum(map(len, ws)); y = sum(syl(w) for s in ws for w in s); L = max(map(len, ws))
    tot[0] += n; tot[1] += len(S); tot[2] += y
    g = .39*n/len(S) + 11.8*y/n - 15.59; e = 206.835 - 1.015*n/len(S) - 84.6*y/n
    if L > 25 or g > 11: print(x['id'], x['item'][:40], 'grade', round(g, 1), 'ease', round(e), 'longest', L)
n, s, y = tot; print('all', 'grade', round(.39*n/s + 11.8*y/n - 15.59, 1), 'ease', round(206.835 - 1.015*n/s - 84.6*y/n))
