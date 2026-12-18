import json, os, sys
raw = sys.argv[1]
remove = [
 "pages/retailer_guitarcenter.txt",
 "pages/retailer_musiciansfriend.txt",
 "pages/review_magneticmag.txt",
] + [f"photos-retailer/guitarcenter_M23539000000000-{s}_2000.jpg" for s in ["00_top","01_angle","02_front","03_angle","04_front","05_rear"]]
src = json.load(open(os.path.join(raw, "sources.json")))
keep = [e for e in src if e.get("file") not in remove]
print("entries", len(src), "->", len(keep))
for f in remove:
    p = os.path.join(raw, f)
    if os.path.exists(p):
        os.remove(p); print("deleted", f)
    else:
        print("missing", f)
json.dump(keep, open(os.path.join(raw, "sources.json"), "w"), indent=1, ensure_ascii=False)
