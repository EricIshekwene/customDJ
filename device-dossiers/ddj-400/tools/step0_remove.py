"""Step 0: remove raw files fetched from sites that refused requests during the download run."""
import json, os, sys
raw = sys.argv[1]
src = os.path.join(raw, 'sources.json')
d = json.load(open(src))
def site_of(e):
    u = (e.get('url') or '') + ' ' + (e.get('page_url') or '')
    if 'reverb.com' in u: return 'reverb.com'
    if 'guitarcenter.com' in u: return 'guitarcenter.com'
    if 'djmag.com' in u: return 'djmag.com'
    return None
why = {
 'reverb.com': 'Reverb answered this run with Cloudflare challenges (6 of 7 listings walled, per NOT-FOUND); fetch method of this file not recorded (run was headless only), so it cannot be shown it came without a challenge',
 'guitarcenter.com': 'Guitar Center answered this run with "Access Denied" (used listing); same site, fetch method not recorded (headless only), cannot tell it came without a block',
 'djmag.com': 'DJ Mag answered this run with a Cloudflare challenge (best-controllers page); same site, fetch method not recorded (headless only), cannot tell it came without a block',
}
keep, removed = [], []
for e in d:
    s = site_of(e)
    if s and e.get('file'):
        p = os.path.join(raw, e['file'])
        if os.path.exists(p): os.remove(p)
        removed.append((e['file'], s, why[s]))
    else:
        keep.append(e)
json.dump(keep, open(src, 'w'), indent=1, ensure_ascii=False)
for r in removed: print('\t'.join(r))
print(len(removed), 'removed;', len(keep), 'entries kept', file=sys.stderr)
