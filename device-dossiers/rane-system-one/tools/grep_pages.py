"""Search saved page texts for patterns. usage: python3 -I grep_pages.py <dir> <ctx> <regex> [<regex> ...]"""
import sys, re, glob, os
d, ctx = sys.argv[1], int(sys.argv[2])
for pat in sys.argv[3:]:
    print('###', pat); seen = set()
    for f in sorted(glob.glob(os.path.join(d, '*.txt'))):
        t = open(f, encoding='utf-8', errors='replace').read().replace('\n', ' ')
        for m in re.finditer(pat, t, re.I):
            s = t[max(0, m.start() - ctx):m.end() + ctx]
            k = (os.path.basename(f), s[ctx - 10:ctx + 30])
            if k in seen: continue
            seen.add(k); print(' ', os.path.basename(f)[:34].ljust(34), '|', s)
