"""Step 0: remove files fetched past a block (DJ Mag, Reverb, zZounds) from raw/ and sources.json."""
import json, os, sys
raw = sys.argv[1]
src = os.path.join(raw, 'sources.json')
d = json.load(open(src))
def blocked(e):
    f = e.get('file') or ''
    u = (e.get('url') or '') + ' ' + (e.get('page_url') or '')
    if not f: return False
    return ('reverb.com' in u) or ('zzounds.com' in u) or ('djmag.com' in u) or ('api.reverb' in u)
removed = [e for e in d if blocked(e)]
keep = [e for e in d if not blocked(e)]
for e in removed:
    p = os.path.join(raw, e['file'])
    if os.path.exists(p): os.remove(p)
    print('removed', e['file'], e.get('page_url'))
json.dump(keep, open(src, 'w'), indent=1, ensure_ascii=False)
print(len(removed), 'removed;', len(keep), 'entries kept')
