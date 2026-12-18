"""Step 0: remove files fetched past a block (headless after a 403/429/challenge, or a site that refused)."""
import json, os, sys
raw = sys.argv[1]
remove = {
 # file: (site, why)
 "photos-retailer/zzounds_APT_DDJGRV6_Angle.jpg": ("zzounds.com", "zZounds page only loaded headless after curl 403; image URLs came from that load"),
 "photos-retailer/zzounds_APT_DDJGRV6_Back.jpg": ("zzounds.com", "same zZounds headless-after-403 load"),
 "photos-retailer/zzounds_APT_DDJGRV6_Front.jpg": ("zzounds.com", "same zZounds headless-after-403 load"),
 "photos-retailer/zzounds_APT_DDJGRV6_Stems_Overlay.jpg": ("zzounds.com", "same zZounds headless-after-403 load"),
 "photos-retailer/zzounds_APT_DDJGRV6_Top.jpg": ("zzounds.com", "same zZounds headless-after-403 load"),
 "pages/retailer_zzounds.txt": ("zzounds.com", "page text from headless load after curl 403"),
 "photos-retailer/perfectcircuit_1.jpg": ("perfectcircuit.com", "Perfect Circuit page loaded headless after 403"),
 "photos-retailer/perfectcircuit_2.jpg": ("perfectcircuit.com", "same headless-after-403 load"),
 "photos-retailer/perfectcircuit_3.jpg": ("perfectcircuit.com", "same headless-after-403 load"),
 "photos-retailer/perfectcircuit_4.jpg": ("perfectcircuit.com", "same headless-after-403 load"),
 "photos-retailer/perfectcircuit_5.jpg": ("perfectcircuit.com", "same headless-after-403 load"),
 "pages/retailer_perfectcircuit.txt": ("perfectcircuit.com", "page text from headless load after 403"),
 "photos-retailer/turntablelab_1.jpg": ("turntablelab.com", "Turntable Lab page loaded headless after 429"),
 "pages/retailer_turntablelab.txt": ("turntablelab.com", "page text from headless load after 429"),
 "photos-retailer/sweelee_1.jpg": ("sweelee.com.sg", "Swee Lee page loaded headless after 429"),
 "photos-retailer/sweelee_2.jpg": ("sweelee.com.sg", "same headless-after-429 load"),
 "photos-retailer/sweelee_3.jpg": ("sweelee.com.sg", "same headless-after-429 load"),
 "pages/retailer_sweelee.txt": ("sweelee.com.sg", "page text from headless load after 429"),
 "pages/retailer_jbhifi.txt": ("jbhifi.com.au", "page text from headless load after 429"),
 "pages/retailer_selfridges.txt": ("selfridges.com", "page text from headless load after 403"),
 "photos-retailer/djkit_cgi_top_serato.jpg": ("djkit.com", "DJ Kit page loaded headless after 429; image URL came from that load"),
 "pages/retailer_djkit.txt": ("djkit.com", "page text from headless load after 429"),
 "photos-retailer/pioneerdjstore_DDJ-GRV61.png": ("Pioneer DJ Store (Shopify)", "store page loaded headless after 429; image URL came from that load"),
 "pages/retailer_pioneerdjstore.txt": ("Pioneer DJ Store", "page text from headless load after 429"),
 "pages/parts_avlgear.txt": ("avlgear.com", "listing text from headless load after curl 429"),
 "photos-retailer/reverb_catalog_1.jpg": ("reverb.com", "Reverb refused plain requests (403); how the catalog page was loaded is not recorded, so removed"),
 "photos-retailer/reverb_catalog_2.jpg": ("reverb.com", "as above"),
 "photos-retailer/reverb_catalog_3.jpg": ("reverb.com", "as above"),
 "pages/retailer_reverb1.txt": ("reverb.com", "as above (cannot tell how it was fetched)"),
 "pages/retailer_baxnews.txt": ("bax-shop", "site refused (406/challenge); the saved text is only the challenge page"),
}
url_only_remove = ["https://avlgear.com/collections/parts/products/alphatheta-pdj-dwx5074-ddjgrv6-grv2-assy"]
src = json.load(open(os.path.join(raw, "sources.json")))
keep, gone = [], []
for e in src:
    if e.get("file") in remove or (e.get("file") is None and e.get("url") in url_only_remove):
        gone.append(e)
    else:
        keep.append(e)
for f in remove:
    p = os.path.join(raw, f)
    if os.path.exists(p):
        os.remove(p); print("deleted", f)
    else:
        print("missing", f)
json.dump(keep, open(os.path.join(raw, "sources.json"), "w"), indent=1, ensure_ascii=False)
print("entries removed", len(gone), "kept", len(keep))
lines = ["", "## Removed: fetched past a block", "Step 0 of brief v3 (2026-12-18). These files came from a site that refused a plain request (403, 429, challenge) and were then loaded headless, or from a site that refused and where the fetch method is not recorded. Deleted from raw/, entries removed from sources.json, never used.", "", "| file | site | why |", "|---|---|---|"]
for f, (s, w) in remove.items():
    lines.append(f"| {f} | {s} | {w} |")
lines.append(f"| (record only) {url_only_remove[0]} | avlgear.com | URL record of the same headless-after-429 load |")
lines.append("")
lines.append(f"Total: {len(remove)} files removed (zZounds 6, Perfect Circuit 6, Turntable Lab 2, Swee Lee 4, JB Hi-Fi 1, Selfridges 1, DJ Kit 2, Pioneer DJ Store 2, AVLGEAR 1, Reverb 4, Bax 1). Consequence: the third-party jog figure '8.1 in / 206 mm' from Turntable Lab is no longer usable; the maker's 206 mm stands on its own.")
open(os.path.join(raw, "NOT-FOUND.md"), "a").write("\n".join(lines) + "\n")
