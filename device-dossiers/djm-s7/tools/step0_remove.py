"""Step 0: remove files fetched past a block (brief v3). Run once with python3 -I."""
import json, os, sys
RAW = sys.argv[1]
REMOVE = {
    "pages/bonedo.txt": ("bonedo.de", "bonedo answered 403 to our requests for its review photos (hotlink wall, recorded in sources.json); the page text was then saved by a headless load. The record cannot show that a plain request for the page was not refused first, so removed."),
    "pages/fccid.txt": ("fccid.io", "fccid.io answered 403 challenges for the exhibit pages (recorded in sources.json); the main page text came from a headless load. Same site refused, cannot tell the order, so removed."),
    "pages/reverb.txt": ("reverb.com", "reverb.com is documented as having blocked plain requests (batch 3, DOWNLOAD-BRIEF-ALL.md); this item page was saved by a headless load and the record does not show a plain request succeeding. Cannot tell, so removed."),
    "photos-retailer/reverb-catalog_vmzcg0tec3gmy5immpaj.jpg": ("reverb.com (rvb-img.reverb.com)", "image URL taken from the removed reverb.com item page (headless load of a site documented as walled). Removed with it."),
    "photos-retailer/reverb-catalog_aih7pzm2h4saknaxwcmz.jpg": ("reverb.com (rvb-img.reverb.com)", "as above"),
    "photos-retailer/reverb-catalog_bprh0w53ljmxvlfzrqmt.jpg": ("reverb.com (rvb-img.reverb.com)", "as above"),
}
src = json.load(open(os.path.join(RAW, "sources.json")))
keep = [e for e in src if e.get("file") not in REMOVE]
print("entries", len(src), "->", len(keep))
for f in REMOVE:
    p = os.path.join(RAW, f)
    if os.path.exists(p):
        os.remove(p); print("deleted", f)
    else:
        print("missing", f)
json.dump(keep, open(os.path.join(RAW, "sources.json"), "w"), indent=1)
lines = ["", "## Removed: fetched past a block", "",
         "Step 0 of AGENT-BRIEF-v3 (2026-12-18). Every page text in this folder was saved by a headless load (the run's",
         "standard way to save text). Files are removed where the same site is recorded as refusing us (403, challenge,",
         "hotlink wall) or is documented as walled, because the record cannot show the page came without a refusal first.",
         "Sites with no refusal recorded anywhere (pioneerdj.com, alphatheta, virtualdj, serato, retailers that served",
         "plain images) are kept. No file here came through a marketplace API.", "",
         "| file | site | why |", "|---|---|---|"]
for f, (site, why) in REMOVE.items():
    lines.append(f"| {f} | {site} | {why} |")
with open(os.path.join(RAW, "NOT-FOUND.md"), "a") as fh:
    fh.write("\n".join(lines) + "\n")
