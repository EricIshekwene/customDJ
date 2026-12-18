"""Step 0 (brief v3): delete files fetched past a block and drop their sources.json entries.
Usage: python3 -I step0_remove.py <raw_dir>"""
import json, os, sys
raw = sys.argv[1]
REMOVE_PREFIXES = [
    'photos-retailer/zzounds_', 'pages/zzounds.',
    'photos-retailer/amazon_', 'pages/amazon_',
    'pages/reverb_search_',
    'photos-retailer/musiciansfriend_', 'pages/musiciansfriend.',
]
src = json.load(open(os.path.join(raw, 'sources.json')))
keep, gone = [], []
for e in src:
    f = e.get('file') or ''
    if any(f.startswith(p) for p in REMOVE_PREFIXES):
        gone.append(f)
    else:
        keep.append(e)
for f in gone:
    p = os.path.join(raw, f)
    if os.path.exists(p):
        os.remove(p)
# any stray files with those prefixes not in sources.json
for root, _, files in os.walk(raw):
    for n in files:
        rel = os.path.relpath(os.path.join(root, n), raw)
        if any(rel.startswith(p) for p in REMOVE_PREFIXES):
            os.remove(os.path.join(root, n)); gone.append(rel + ' (not in sources.json)')
json.dump(keep, open(os.path.join(raw, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
print(len(gone), 'removed'); print('\n'.join(sorted(set(gone))))
print(len(keep), 'entries kept')
