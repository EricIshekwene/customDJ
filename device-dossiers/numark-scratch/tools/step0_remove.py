"""Step 0 (AGENT-BRIEF-v3): delete files fetched past a block and drop their sources.json entries."""
import json, os, sys
raw = sys.argv[1]
remove = [l.strip() for l in open(sys.argv[2]) if l.strip()]
src = json.load(open(os.path.join(raw, 'sources.json')))
keep = [e for e in src if e.get('file') not in remove]
print('sources entries', len(src), '->', len(keep))
for f in remove:
    p = os.path.join(raw, f)
    if os.path.exists(p):
        os.remove(p); print('deleted', f)
    else:
        print('missing', f)
json.dump(keep, open(os.path.join(raw, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
