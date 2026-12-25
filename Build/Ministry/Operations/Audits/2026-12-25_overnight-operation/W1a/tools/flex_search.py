"""Phrase search tolerant of spacing, line breaks, hyphenation, markup and footnotes. Lines are approximate.
usage: flex_search.py <file glob in cic/texts> <regex with spaces> [first-last]"""
import glob, re, signal, sys
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
for f in sorted(glob.glob('cic/texts/' + sys.argv[1])):
    L = open(f, encoding='utf-8', errors='replace').read().split('\n')
    a, b = map(int, sys.argv[3].split('-')) if len(sys.argv) > 3 else (1, len(L))
    raw = '\n'.join(L[a-1:b])
    blank = lambda m: '\n' * m.group().count('\n')
    raw = re.sub(r'<note.*?</note>', blank, raw, flags=re.S); raw = re.sub(r'<[^>]*>', blank, raw, flags=re.S)
    raw = re.sub(r'(?<=\w)[-¬]\s*\n\s*(?=[a-z])', '', raw)
    pat = re.compile(sys.argv[2].replace(' ', r'[\s\-]+'), re.I); hits = list(pat.finditer(raw))
    print(f'{f[10:50]} | {sys.argv[2][:70]} | {len(hits)}')
    for m in hits[:14]: print('   ~', a + raw.count('\n', 0, m.start()), re.sub(r'\s+', ' ', raw[max(0, m.start()-110):m.end()+150]))
