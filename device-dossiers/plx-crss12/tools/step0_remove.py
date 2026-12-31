"""Step 0 (brief v3): remove files fetched past a block. Usage: python3 -I step0_remove.py <raw dir> [--apply]
Prints the removal table (markdown) and, with --apply, deletes the files and drops their sources.json entries."""
import sys, json, os
from urllib.parse import urlparse
raw = sys.argv[1]; apply = '--apply' in sys.argv
src = json.load(open(os.path.join(raw, 'sources.json')))
# host (of page_url, or url when no page) -> reason
R = {
 'www.zzounds.com': 'zZounds refused plain requests (curl 403) in the cdj-2000nxs2, cdj-3000, ddj-flx4 and inpulse-500 runs; this page was a headless load and the image URLs came from it',
 'reverb.com': 'Reverb refused plain requests (403) in this project\'s other runs (ableton-push-3, ddj-flx4, inpulse-500 and more); listing pages here were headless loads and the photo URLs came from them',
 'www.guitarcenter.com': 'Guitar Center answered this run with 403 (used listing); the new-listing page was a headless load, so a refusal cannot be ruled out',
 'www.musiciansfriend.com': 'Musician\'s Friend refused plain requests (403) in the akai-apc40-mkii, ddj-flx4 and xone-k2 runs; headless load here',
 'www.musicarts.com': 'Guitar Center group site (same wall as GC and Musician\'s Friend); headless load, cannot tell',
 'www.woodbrass.com': 'Woodbrass answered 429 to curl in the alphatheta-euphonia, ddj-flx4 and inpulse-500 runs; headless load here',
 'woodbrass.shop': 'Woodbrass answered 429 to curl in other runs; image URLs came from the headless page load',
 'www.perfectcircuit.com': 'Perfect Circuit refused plain requests (403) in the ableton-push-3, ddj-grv6 and djm-250mk2 runs; headless load here',
 'vintageking.com': 'Vintage King answered 429 to curl in the traktor-s4-mk3 and djs-1000 runs; headless load here',
 'www.sweelee.com.sg': 'Swee Lee answered 429 in the ddj-grv6 run (loaded headless after 429); headless load here',
 'www.turramusic.com.au': 'Turramusic answered 429 to curl in the djm-v10, djm-450 and xdj-az runs; headless load here',
 'turramusic.com.au': 'Turramusic answered 429 to curl in other runs; headless load here',
 'leisuretec.co.uk': 'Leisuretec answered 429 to curl in the djm-450, djm-v10 and xdj-az runs; headless load here',
 'www.leisuretec.co.uk': 'Leisuretec answered 429 to curl in other runs; headless load here',
 'pioneerdjstore.com': 'Pioneer DJ Store (Shopify) answered 429 to curl in the ddj-flx4, ddj-grv6 and djm-a9 runs; headless load here',
 'equipboard.com': 'Equipboard refused plain requests (403) in the xdj-az, traktor-kontrol-s2-mk3 and other runs; headless load here',
 'www.long-mcquade.com': 'retailer page loaded headless; a refusal cannot be ruled out (removed the same way in the ddj-flx6 run)',
 'www.thedjshop.co.uk': 'retailer page loaded headless; a refusal cannot be ruled out',
 'djcity.com.au': 'DJ City answered 403/404/429 in the hercules-djcontrol-starlight run; headless load here, cannot tell',
 'www.musoscorner.com.au': 'Shopify retailer, headless load; Shopify stores answered 429 to plain requests in other runs, cannot tell',
 'audio46.com': 'Audio46 answered 429 to curl in the djs-1000 run (then loaded headless); headless load here',
 'support.alphatheta.com': 'AlphaTheta help centre gave CloudFront 403 refusals in the djm-a9, djm-s11, opus-quad and cdj-3000 runs; these article texts were headless loads (PDF downloads from downloads.support.alphatheta.com are direct files and are kept)',
 'support.pioneerdj.com': 'help-centre product page (redirects to the AlphaTheta help centre, CloudFront 403s in other runs); image URLs came from a headless load, cannot tell',
 'www.cgtrader.com': 'CGTrader answered 403 in this run (raw/NOT-FOUND.md item 9); the search text was saved by a headless load',
 'grabcad.com': '3D marketplace search page loaded headless; a refusal cannot be ruled out',
 'fccid.io': 'fccid.io search returned 403 in the allen-heath-xone-px5 run; headless load here',
 'thedjhookup.com': 'thedjhookup.com answered 429 to curl in the reloop-rp-8000-mk2, djm-a9 and djm-450 runs; this page text was a headless load (the blog image host blog.thedjhookup.com has no refusal recorded and is kept)',
 'www.bonedo.de': 'bonedo answered 403 to plain requests for review pages in the traktor-mx2 and djcontrol-inpulse-200-mk3 runs and for photos in the djm-s7 run; this page was a headless load and the photo URLs came from it, so a refusal cannot be ruled out',
}
keep, gone = [], []
for e in src:
    pu = e.get('page_url') or ''
    host = urlparse(pu).netloc if pu.startswith('http') else urlparse(e.get('url') or '').netloc
    if host in R and urlparse(e.get('url') or '').netloc != 'downloads.support.alphatheta.com': gone.append((e, host))
    else: keep.append(e)
rows = []
for e, host in gone:
    f = e.get('file')
    rows.append(f"| {('`' + f + '`') if f else '(link entry only: ' + (e.get('url') or '') + ')'} | {host} | {R[host]} |")
    if apply and f and os.path.exists(os.path.join(raw, f)): os.remove(os.path.join(raw, f))
print('\n'.join(rows))
print('files removed:', sum(1 for e, h in gone if e.get('file')), 'link entries removed:', sum(1 for e, h in gone if not e.get('file')), file=sys.stderr)
if apply:
    json.dump(keep, open(os.path.join(raw, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
