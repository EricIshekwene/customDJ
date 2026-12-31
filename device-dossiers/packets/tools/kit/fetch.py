"""Download references politely and keep a source record.

  fetch.py get   <raw_dir> <kind> <url> [<url> ...] [--page <page url>] [--view V] [--real yes|no] [--shows "text"]
  fetch.py pics  <raw_dir> <page url> [--match text]     list every picture link on a page with its caption (no download)
  fetch.py label <raw_dir> <part of the file name> --view V --real yes|no --shows "text"      after you have looked at it
  fetch.py found <raw_dir> <picture url> --page <page url> --view V --real yes|no --shows "text" [--why "..."]
                                                         a picture you found but could not open from here
  fetch.py search <words of the name>                    asks 20 shops, magazines, used gear sites and archives with their own search page and lists the
                                                         pages about this device; then run `pics` on them. Costs no WebSearch call
  fetch.py used <raw_dir> <words of the model | listing address> [--max 1]
                                                         photos of a used unit from second-hand shops, usually every side, 1,000 to 1,600 px: takes the listing
                                                         with the most photos (--max 2: two of them) and names the others; then look and label
  fetch.py diagram <raw_dir> <model>                     Pioneer DJ and AlphaTheta: the maker's straight-on picture of the top (often the rear too) out of its
                                                         "Hardware Diagram", up to 5,500 px, without the labels; 47 units, with no name: the list
  fetch.py spares <device id or part of it>              the maker's exploded view and every single spare that is on sale, with its picture
  fetch.py bigger <raw_dir>                              every Thomann photo saved at 800 px once more at 3,000 px, labels kept
  fetch.py retry <raw_dir> [--match text]                every picture and manual link you kept while its site was closed: fetched now, labels kept
kind: manual | service | drawing | photo | page.   V: top front rear left right bottom angle detail inside.
Files go to <raw_dir>/<kind>/, one record per file in sources.json. A host the network refuses, or a site that answers with a
bot check or a refusal, is written to blocked.json and skipped: never work around it, also not with another tool."""

import sys, os, re, json, time, html, hashlib, subprocess, urllib.parse, datetime, fcntl, threading, collections
from concurrent.futures import ThreadPoolExecutor

MAGIC = {
    b"%PDF": ".pdf",
    b"\x89PNG": ".png",
    b"\xff\xd8\xff\xe0": ".jpg",
    b"\xff\xd8\xff\xe1": ".jpg",
    b"\xff\xd8\xff\xdb": ".jpg",
    b"GIF8": ".gif",
    b"RIFF": ".webp",
    b"PK\x03\x04": ".zip",
}


SECRET = re.compile(r"[?&](token|access_token|secret|signature|sig|key|X-Amz-[A-Za-z]+)=", re.I)


def joined(page, link):
    """the whole address of a link on a page; nothing for one that is no address (a page with a stray "[" in it)"""
    try:
        urllib.parse.urlsplit(whole := urllib.parse.urljoin(page, link))
        return whole
    except ValueError:
        return ""


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def load(p, d):
    try:
        return json.load(open(p))
    except FileNotFoundError:
        return d


def save(p, v):
    json.dump(v, open(p + ".tmp", "w"), indent=1, ensure_ascii=False)
    os.replace(p + ".tmp", p)


def note(p, change):
    """read a record file, change it and write it back while nobody else does: several downloads may run at once"""
    with open(p + ".lock", "w") as door:
        fcntl.flock(door, fcntl.LOCK_EX)
        L = change(load(p, []))
        save(p, L)
    return L


def size(p):
    try:
        from PIL import Image

        with Image.open(p) as im:
            return list(im.size)
    except Exception:
        return None


def best(u):
    """Thomann's own photos: [the 3,000 px original, the 800 px copy]. The number in the name is the same for every size"""
    u = re.sub(r"^http://", "https://", u)
    m = re.match(r"https://(?:thumbs|images)\.static-thomann\.de/(?:thumb/[^/]+/)?(pics/bdb/.*?/(\d{6,})(?:_\d+)?\.jpe?g)$", u)
    if m:
        return [f"https://bdbo1.thomann.de/thumb/bdb3000/pics/bdbo/{m[2]}.jpg", f"https://images.static-thomann.de/{m[1]}"]
    return [re.sub(r"^https://thumbs\.static-thomann\.de/thumb/[^/]+/pics/", "https://images.static-thomann.de/pics/", u)]


def curl(u, out, hdr):
    for attempt in range(3):
        r = subprocess.run(
            ["curl", "-sSL", "--compressed", "--max-time", "240", "-D", hdr, "-o", out, "-w", "%{http_code}|%{content_type}", u],
            capture_output=True,
            text=True,
        )
        code = r.stdout.split("|")[0]
        if code in ("429", "503") and attempt < 2:
            time.sleep(8 * (attempt + 1))
            continue
        break
    head = open(hdr, errors="ignore").read().lower() if os.path.exists(hdr) else ""
    if code == "200" and not r.returncode:
        return None
    if "CONNECT tunnel failed" in r.stderr:
        return "network does not allow this host"
    return "site shows a bot check" if "cf-mitigated" in head else f"http {code}"


def get(raw, kind, a):
    page = opt(a, "--page")
    urls = [u for i, u in enumerate(a) if re.match(r"https?://", u) and a[i - 1] != "--page"]
    os.makedirs(f"{raw}/{kind}", exist_ok=True)
    S, says = load(f"{raw}/sources.json", []), {}
    have, part = {s["url"] for s in S}, f"{raw}/{kind}/.part{os.getpid()}-{threading.get_ident()}"
    for given in urls:
        sizes, says[given] = best(given), None
        if sizes[0] in have:
            print("have", sizes[0])
            continue
        if SECRET.search(given):
            says[given] = "left alone: an address with a token in it"
            print(says[given], given[:90])
            continue
        tmp = part
        meta = dict(page=page, view=opt(a, "--view"), real=opt(a, "--real"), shows=opt(a, "--shows"))
        for u in sizes:
            why = curl(u, tmp, tmp + ".h")
            if not why:
                break
        if why:
            note(f"{raw}/blocked.json", lambda B: [b for b in B if b["url"] != u] + [dict(url=u, kind=kind, why=why, **meta)])
            print("BLOCKED", why, u)
            says[given] = why
            continue
        blob = open(tmp, "rb").read()
        sha = hashlib.sha256(blob).hexdigest()
        dup = next((s for s in S if s.get("sha256") == sha), None)
        ext = MAGIC.get(blob[:4]) or (
            ".jpg"
            if blob[:3] == b"\xff\xd8\xff"
            else (
                ".avif"
                if blob[4:12] in (b"ftypavif", b"ftypavis")
                else ".svg" if b"<svg" in blob[:600] else ".html" if b"<" in blob[:300] else ".bin"
            )
        )
        if kind != "page" and ext == ".html":
            wrong = dict(url=u, kind=kind, why="answered with a web page, not a file", **meta)
            note(f"{raw}/blocked.json", lambda B: [b for b in B if b["url"] != u] + [wrong])
            print("NOT A FILE", u)
            says[given] = wrong["why"]
            continue
        base = (
            re.sub(r"[^A-Za-z0-9._-]+", "_", urllib.parse.unquote(urllib.parse.urlsplit(u).path.rstrip("/").split("/")[-1]))[:80]
            or "index"
        )
        base = re.sub(r"\.(jpe?g|png|webp|gif|pdf|svg|avif|html?)$", "", base, flags=re.I)
        host = urllib.parse.urlsplit(u).netloc.split(":")[0].split(".")
        host = host[-2] if len(host) > 1 else host[0]
        name = (base if kind in ("manual", "service") else f"{host}_{base}") + ext
        if os.path.exists(f"{raw}/{kind}/{name}") and not dup:
            name = f"{name[:-len(ext)]}_{sha[:6]}{ext}"
        rec = dict(url=u, kind=kind, **meta, sha256=sha, bytes=len(blob), px=None, date=datetime.date.today().isoformat())
        if dup:
            rec.update(file=dup["file"], same_as=dup["url"])
            os.remove(tmp)
        else:
            os.replace(tmp, f"{raw}/{kind}/{name}")
            rec["file"] = f"{kind}/{name}"
        rec["px"] = size(f"{raw}/{rec['file']}")
        S = note(f"{raw}/sources.json", lambda S: S + [rec])
        have.add(u)
        print("ok", rec["file"], rec["px"] or f"{len(blob)} bytes", "(same picture as before)" if dup else "")
        time.sleep(0.3)
    for t in (part, part + ".h"):
        if os.path.exists(t):
            os.remove(t)
    return says


def spares(word):
    D = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spares.json"), {})
    for id in sorted(set(D.get("exploded", {})) | set(D.get("pieces", {}))):
        if word in id:
            print(id)
            for u in D["exploded"].get(id, []):
                print("  exploded view and parts list:", u)
            for p in D["pieces"].get(id, []):
                print(f"  {p['number'] or '-':18s} {p['name'][:60]:60s} {p['picture']}")


PLAYERS = "cdjtour1 cdj2000nxs2 cdj2000nxs cdj900nxs xdj1000mk2 xdj1000 xdj700 cdj2000 cdj900 cdj850 cdj400 cdj350".split()


def diagram(raw, words):
    """rekordbox's "Hardware Diagram" PDFs carry a large picture of the unit from straight above under their numbers"""
    shelf, tmp = "https://rekordbox.com/en/support/diagram/", f"/tmp/diagram-{os.getpid()}"
    why = curl(shelf, tmp, tmp + ".h")
    if why:
        raise SystemExit(f"{shelf}: {why}")
    links = sorted(set(re.findall(r"https?://cdn\.rekordbox\.com/files/[^\"'<> ]+\.pdf", open(tmp, errors="ignore").read())))
    name = lambda u: re.sub(r"_?(Hardware_?Diagram.*|)$", "", urllib.parse.unquote(u.split("/")[-1])[:-4], flags=re.I)
    bare = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
    want = bare("".join(words))
    same = [u for u in links if bare(name(u).split("_en_")[-1]) == want] if want else []
    if want in PLAYERS:  # the older players share one file, one or two pages each
        same = [u for u in links if name(u).endswith("Control_Mapping_en")]
    if not same:
        print("no diagram for this name; there are:", ", ".join(map(name, links)), "and", ", ".join(PLAYERS))
        return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import vec, pymupdf

    for u in same:
        get(raw, "manual", [u, "--page", shelf, "--shows", "hardware diagram: numbered picture of the top, table of functions"])
        rec = next(r for r in load(f"{raw}/sources.json", []) if r["url"] == u)
        for page, sheet in enumerate(pymupdf.open(f"{raw}/{rec['file']}"), 1):
            about = [bare(t) for t in re.findall("\u25a0 *(\\S+)", sheet.get_text())]
            if want in PLAYERS and want not in about:
                continue
            areas = [(b[2] - b[0]) * (b[3] - b[1]) for b in (i["bbox"] for i in sheet.get_image_info())]
            if max(areas, default=0) < 6000 and len(areas) < 20:
                continue
            os.makedirs(f"{raw}/photo", exist_ok=True)
            file = f"photo/diagram_{'-'.join(words)}_p{page}.jpg"
            if not vec.pictures(f"{raw}/{rec['file']}", page, f"{raw}/{file}"):
                continue
            blob = open(f"{raw}/{file}", "rb").read()
            first = page == 1 or want in PLAYERS
            new = dict(url=f"{u}#page={page}", kind="photo", page=shelf, view="top" if first else "detail", real="no")
            new["shows"] = (
                "the maker's straight-on picture out of the hardware diagram, labels left out" if first else "look and label"
            )
            new.update(sha256=hashlib.sha256(blob).hexdigest(), bytes=len(blob), px=size(f"{raw}/{file}"), file=file)
            new["date"] = datetime.date.today().isoformat()
            note(f"{raw}/sources.json", lambda S: [r for r in S if r["url"] != new["url"]] + [new])


def bigger(raw):
    """the 800 px photos of Thomann once more as the 3,000 px originals; what you wrote about the small one is kept"""
    S = load(f"{raw}/sources.json", [])
    have = {s["url"] for s in S}
    for s in S:
        if best(s["url"])[0] != s["url"] and best(s["url"])[0] not in have and max(s.get("px") or [0]) <= 1000:
            words = [q for k in ("page", "view", "real", "shows") if s.get(k) for q in (f"--{k}", s[k])]
            get(raw, "photo", [s["url"], *words])


def retry(raw, match):
    """what was kept in blocked.json and images-found.json only because the site was closed. A site that refuses three times is left alone"""
    closed = re.compile(r"network does not|clos|not reachable|not open|open list|could not be opened", re.I)
    lists, by, pages = ("blocked.json", "images-found.json"), collections.defaultdict(dict), []
    for name in lists:
        for r in load(f"{raw}/{name}", []):
            if closed.search(str(r.get("why"))) and (not match or match.lower() in r["url"].lower()):
                if re.search(r"\.(jpe?g|png|webp|avif|gif|svg|pdf|zip)\b", r["url"], re.I):
                    by[urllib.parse.urlsplit(r["url"]).netloc][r["url"]] = r
                elif r["url"] not in pages:
                    pages.append(r["url"])

    def site(rows):
        good, bad = 0, 0
        for u, r in rows.items():
            if bad >= 3:
                break
            kind = r.get("kind") if r.get("kind") in ("manual", "service", "drawing", "photo") else "photo"
            words = [q for k in ("page", "view", "real", "shows") if r.get(k) for q in (f"--{k}", str(r[k]))]
            why = get(raw, kind, [u, *words])[u]
            if why:
                bad += why.startswith(("http 4", "site shows"))
                note(f"{raw}/images-found.json", lambda L: [{**q, "why": why} if q["url"] == u else q for q in L])
            else:
                good += 1
                for name in lists:
                    note(f"{raw}/{name}", lambda L: [q for q in L if q["url"] != u])
        return good, len(rows), bad >= 3

    with ThreadPoolExecutor(4) as pool:
        for host, (good, n, stop) in zip(by, pool.map(site, by.values())):
            print(
                f"-- {host}: {good} of {n} fetched" + (", the site refuses our tool: links kept, leave it alone" if stop else "")
            )
    if pages:
        print(f"-- {len(pages)} pages you never opened, look for pictures there with `pics`:\n" + "\n".join(pages[:40]))


SITES = dict(
    shop="""https://www.thomann.co.uk/search_dir.html?sw={q} https://www.recordcase.de/en/search?q={q}
        https://westenddj.co.uk/search?q={q} https://www.bopdj.com/catalogsearch/result/?q={q} https://woodbrass.shop/search?q={q}
        https://www.djkit.com/search?q={q} https://www.energyson.fr/recherche?s={q} https://www.jrrshop.com/catalogsearch/result/?q={q}
        https://www.ikebe-gakki.com/Form/Product/ProductList.aspx?swrd={q}""",
    used="""https://netmall.hardoff.co.jp/search/?q={q} https://www.hifishark.com/search?q={q} https://www.marktplaats.nl/q/{q}/
        https://en.audiofanzine.com/search/{q}.html""",
    test="""https://www.digitaldjtips.com/?s={q} https://djtechtools.com/?s={q} https://djworx.com/?s={q}""",
    archive="""https://commons.wikimedia.org/w/index.php?search={q}&ns6=1&limit=60 https://www.ifixit.com/Search?query={q}
        https://www.flickr.com/search/?text={q}
        https://archive.org/advancedsearch.php?q={q}&fl%5B%5D=identifier&fl%5B%5D=title&rows=50&output=json""",
)


SKIP = re.compile(
    r"[?&/](s|q|sw|search|such|swrd|text|query|sort|page)[=/]|log-?(in|out)|/goto/|Special:|action=|wikiwix|CAPLUS|^https?://[^/]+/?$",
    re.I,
)


def search(words, only=None, quiet=False):
    """every open site's own search page, all at the same time: links whose address or text has the model in it"""
    flat = lambda t: re.sub(r"[^a-z0-9]+", "", html.unescape(t).lower())
    must = [flat(w) for w in words if flat(w)]
    q = urllib.parse.quote_plus(" ".join(words))

    def ask(job):
        kind, u = job
        tmp = f"/tmp/.search{os.getpid()}-{threading.get_ident()}"
        why, found = curl(u, tmp, tmp + ".h"), {}
        t = open(tmp, errors="ignore").read() if not why else ""
        for f in (tmp, tmp + ".h"):
            if os.path.exists(f):
                os.remove(f)
        if u.startswith("https://archive.org"):
            for d in json.loads(t or "{}").get("response", {}).get("docs", []):
                if all(w in flat(str(d.get("title"))) for w in must) and not re.match(
                    "cia-|manual(s|z)?(lib|z)|thingi", d["identifier"]
                ):
                    found[f"https://archive.org/details/{d['identifier']}"] = str(d.get("title"))
        for link, inner in re.findall(r"""<a\b[^>]*?href=["']([^"'#]+)["'][^>]*>(.*?)</a>""", t, re.S | re.I):
            said = " ".join(re.findall(r"""(?:alt|title)=["']([^"']+)""", inner) + [re.sub(r"<[^>]+>", " ", inner)])
            link = re.split(r"[?&](?:utm|_pos=)", joined(u, html.unescape(link)))[0]
            if link and all(w in flat(link + " " + said) for w in must) and not SKIP.search(link):
                said = re.sub(r"\s+", " ", html.unescape(said)).strip()[:90]
                found[link] = max(found.get(link, ""), said, key=len)
        return kind, u, why, found

    jobs = [(k, u.replace("{q}", q)) for k, v in SITES.items() for u in v.split() if not only or re.search(only, u)]
    everything = {}
    with ThreadPoolExecutor(8) as pool:
        for kind, u, why, found in pool.map(ask, jobs):
            everything.update(found)
            if quiet:
                continue
            why = None if why == "http 404" else why  # some shops say "not found" for an empty list
            print(f"-- {kind}: {urllib.parse.urlsplit(u).netloc}: " + (f"{len(found)} pages" if not why else why))
            for link, said in list(found.items())[:14]:
                print(f"   {link}" + (f"   # {said}" if said else ""))
    return everything


EXTRA = re.compile(
    r"case|koffer|flight|decksaver|[ -]tas[ -]|[ -]bag|hoes|stand|knop|naald|stylus|handleiding|skin|overlay|ケース|カバー|針|説明書",
    re.I,
)


def listing(u):
    """the big photos of one second-hand listing"""
    tmp = f"/tmp/.listing{os.getpid()}-{threading.get_ident()}"
    why = curl(u, tmp, tmp + ".h")
    t = open(tmp, errors="ignore").read() if not why else ""
    for f in (tmp, tmp + ".h"):
        if os.path.exists(f):
            os.remove(f)
    if "marktplaats" in u:
        t = "".join(re.findall(r'"imageUrls":\[(.*?)\]', t)[:1]).replace("\\u002F", "/")
        return ["https:" + p.replace("$_#", "$_87") for p in re.findall(r'"(//[^"]+)"', t)]
    return list(dict.fromkeys(re.findall(r"""https://p1-[\w.-]+/c!/w=1280[^"'<>\s]+?\.jpe?g""", t)))


def used(raw, words, most):
    have = {s.get("page") for s in load(f"{raw}/sources.json", [])}
    if words[0].startswith("http"):
        rows = [(len(L), u, "", L) for u in words for L in [listing(u)]]
    else:
        flat = lambda t: re.sub(r"[^a-z0-9]+", "", t.lower())
        found = search(words, only="hardoff|marktplaats", quiet=True)
        found = {u: t for u, t in found.items() if all(flat(w) in flat(u + t) for w in words) and not EXTRA.search(u + t)}
        look = [u for u in found if "hardoff" in u][:6] + [u for u in found if "marktplaats" in u][:5]
        with ThreadPoolExecutor(3) as pool:
            rows = [(len(L), u, found[u], L) for u, L in zip(look, pool.map(listing, look))]
        rows.sort(key=lambda r: -r[0])
    print(f"{len(rows)} listings with photos" if rows else "no used unit found: try another spelling of the model")
    taken = 0
    for n, u, said, L in rows:
        new = n and u not in have and taken < most
        print(f"{'TAKE' if new else 'have' if u in have else '    '} {n:3d} photos  {u}  # {said[:80]}")
        if new:
            taken += 1
            get(raw, "photo", [*L, "--page", u, "--real", "yes"])


def pics(raw, u, match):
    os.makedirs(raw, exist_ok=True)
    tmp = f"{raw}/.page{os.getpid()}"
    why = curl(u, tmp, tmp + ".h")
    if why:
        print("BLOCKED", why, u)
    else:
        t = open(tmp, errors="ignore").read().replace("\\/", "/").replace("&amp;", "&")
        L, names = [], {}
        for tag in re.findall(r"<img\b[^>]*>", t):  # the shop's own words for the picture
            said = re.search(r"""\b(?:alt|title)=(["'])(.+?)\1""", tag)
            for q in re.findall(r"""=["']([^"'\s,]+)""", tag) if said else []:
                names.setdefault(joined(u, q), html.unescape(said[2]).strip()[:90])
        for m in re.findall(
            r"""(?:https?:)?//[^\s"'<>()\\]+?\.(?:jpe?g|png|webp|avif|pdf|zip)(?:\?[^\s"'<>()\\,]*)?|(?<=["'(])/[^\s"'<>()\\]+?\.(?:jpe?g|png|webp|avif|pdf|zip)(?:\?[^\s"'<>()\\,]*)?""",
            t,
            re.I,
        ):
            q = joined(u, m)
            if q and q not in L and (not match or match.lower() in (q + names.get(q, "")).lower()):
                L.append(q)
        print(
            "\n".join(q + (f"   # {names[q]}" if names.get(q) else "") for q in L)
            or "no picture links (the page may build them with a script; an open site can be read with one WebFetch call)"
        )
    for t in ("", ".h"):
        if os.path.exists(tmp + t):
            os.remove(tmp + t)


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "bigger":
        return bigger(a[1].rstrip("/"))
    if len(a) >= 2 and a[0] == "retry":
        return retry(a[1].rstrip("/"), opt(a, "--match"))
    if len(a) >= 2 and a[0] == "search":
        return search(a[1:])
    if len(a) == 2 and a[0] == "spares":
        return spares(a[1])
    if len(a) >= 2 and a[0] == "diagram":
        return diagram(a[1].rstrip("/"), a[2:])
    if len(a) < 3:
        raise SystemExit(__doc__)
    c, raw = a[0], a[1].rstrip("/")
    if c == "used":
        return used(raw, [w for i, w in enumerate(a) if i > 1 and w != "--max" and a[i - 1] != "--max"], int(opt(a, "--max", 1)))
    if c == "get":
        get(raw, a[2], a[3:])
    elif c == "pics":
        pics(raw, a[2], opt(a, "--match"))
    elif c == "label":
        hit = lambda s: a[2] in s["file"] or a[2] in s["url"]
        new = {k: opt(a, f"--{k}") for k in ("view", "real", "shows") if f"--{k}" in a}
        S = note(f"{raw}/sources.json", lambda S: [{**s, **new} if hit(s) else s for s in S])
        print(sum(map(hit, S)), "labelled")
    elif c == "found":
        os.makedirs(raw, exist_ok=True)
        rec = dict(
            url=a[2], kind="photo", page=opt(a, "--page"), view=opt(a, "--view"), real=opt(a, "--real"), shows=opt(a, "--shows")
        )
        rec["why"] = opt(a, "--why", "not reachable from here")
        L = note(f"{raw}/images-found.json", lambda L: [r for r in L if r["url"] != a[2]] + [rec])
        print(len(L), "links kept")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
