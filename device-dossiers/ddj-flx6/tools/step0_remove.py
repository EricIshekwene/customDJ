"""Step 0 of AGENT-BRIEF-v3: remove files that came from sites that refuse plain requests
(or where that cannot be ruled out) and were fetched by a headless load, and any marketplace API fetch.
Usage: python3 -I step0_remove.py <raw_dir>
Writes the removed list to <raw_dir>/../work/step0_removed.json (used to update NOT-FOUND.md)."""
import json, os, sys

raw = sys.argv[1]
src_path = os.path.join(raw, 'sources.json')
d = json.load(open(src_path))

# site key -> reason (evidence from this project's own download notes)
RULES = [
    ('zzounds', 'zZounds', 'refused plain requests (curl 403) in the ddj-flx4, xdj-xz, xdj-az and inpulse-500 runs; this page was a headless load'),
    ('reverb', 'Reverb (marketplace)', 'refused plain requests (curl 403, "worked only headless") in the ddj-flx4 and inpulse-500 runs; listing page here was a headless load and the photo URLs came from it'),
    ('guitarcenter', 'Guitar Center', 'curl 403 then "Access Denied" in the ddj-flx4 run; this page was a headless load and the image URLs came from it'),
    ('musicarts', 'Music Arts (Guitar Center platform)', 'same platform as Guitar Center (curl 403 elsewhere); headless load, cannot tell'),
    ('musicradar', 'MusicRadar', '"worked only headless" in the ddj-flx4 run'),
    ('avlgear', 'AVL Gear (Shopify parts shop)', 'curl 429, then headless worked, in the ddj-flx4 and ddj-rev7 runs'),
    ('thomann', 'Thomann', 'curl 429 in the ddj-flx4 run; headless search page here'),
    ('equipboard', 'Equipboard', '403 in the traktor-s4-mk3 and xdj-az runs; headless load here'),
    ('vintageking', 'Vintage King (Shopify)', '429 in the traktor-s4-mk3 run; headless load here'),
    ('rubadub', 'Rubadub (Shopify)', 'Shopify stores answered 429 to plain requests in other runs; headless load here, cannot tell'),
    ('djtechtools_store', 'DJ TechTools store (Shopify)', 'Shopify store, headless load, cannot tell'),
    ('coolblue', 'Coolblue', 'large image sizes 403 in the ddj-flx4 run; page here was a headless load, cannot tell'),
    ('selfridges', 'Selfridges', 'headless load, cannot tell whether a plain request was refused'),
    ('longmcquade', 'Long & McQuade (used listing)', 'headless load, cannot tell whether a plain request was refused'),
    ('renderhub', 'RenderHub (3D marketplace)', 'headless load, cannot tell'),
    ('alphatheta_support', 'AlphaTheta help centre', 'CloudFront 403 refusals recorded in the xdj-xz run; these were headless loads, cannot tell'),
]

keep, removed = [], []
for x in d:
    f = x.get('file')
    hit = None
    if f:
        base = os.path.basename(f).lower()
        for key, site, why in RULES:
            if key in base:
                hit = (site, why)
                break
        if 'api.reverb.com' in (x.get('url') or ''):
            hit = ('Reverb API', 'marketplace API fetch')
    if hit:
        p = os.path.join(raw, f)
        if os.path.exists(p):
            os.remove(p)
        removed.append({'file': f, 'site': hit[0], 'why': hit[1], 'url': x.get('url')})
    else:
        keep.append(x)

json.dump(keep, open(src_path, 'w'), indent=1, ensure_ascii=False)
os.makedirs(os.path.join(raw, '..', 'work'), exist_ok=True)
json.dump(removed, open(os.path.join(raw, '..', 'work', 'step0_removed.json'), 'w'), indent=1)
print('removed', len(removed), 'kept', len(keep))
from collections import Counter
print(Counter(r['site'] for r in removed))
