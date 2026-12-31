"""links.py <page url> <regex>   the links of a page whose address or text matches (one polite request with the kit's own curl call)"""

import sys, re, html, urllib.parse, os

sys.path.insert(0, "/home/user/measure-kit")
from fetch import curl

u, want = sys.argv[1], re.compile(sys.argv[2], re.I)
tmp = f"/tmp/.links-akai-fire-{os.getpid()}"
why = curl(u, tmp, tmp + ".h")
if why:
    print("BLOCKED", why, u)
else:
    t = open(tmp, errors="ignore").read()
    seen = set()
    print(len(t), "bytes")
    if len(sys.argv) > 3:
        open(sys.argv[3], "w").write(t)
    for link, inner in re.findall(r"""<a\b[^>]*?href=["']([^"'#]+)["'][^>]*>(.*?)</a>""", t, re.S | re.I):
        said = " ".join(re.findall(r"""(?:alt|title)=["']([^"']+)""", inner) + [re.sub(r"<[^>]+>", " ", inner)])
        said = re.sub(r"\s+", " ", html.unescape(said)).strip()
        link = urllib.parse.urljoin(u, html.unescape(link))
        if want.search(link + " " + said) and (link, said) not in seen:
            seen.add((link, said))
            print(link[:200], " # ", said[:140])
for f in (tmp, tmp + ".h"):
    if os.path.exists(f):
        os.remove(f)
