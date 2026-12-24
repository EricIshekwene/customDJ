"""Download references politely and keep a source record.

  fetch.py get   <raw_dir> <kind> <url> [<url> ...] [--page <page url>] [--view V] [--real yes|no] [--shows "text"]
  fetch.py pics  <raw_dir> <page url> [--match text]     list every picture link on a page (does not download them)
  fetch.py label <raw_dir> <part of the file name> --view V --real yes|no --shows "text"      after you have looked at it
  fetch.py found <raw_dir> <picture url> --page <page url> --view V --real yes|no --shows "text" [--why "..."]
                                                         a picture you found but could not open from here
kind: manual | service | drawing | photo | page.   V: top front rear left right bottom angle detail inside.
Files go to <raw_dir>/<kind>/, one record per file in sources.json. A host the network refuses, or a site that answers with a
bot check, is written to blocked.json and skipped: never work around it."""

import sys, os, re, json, time, hashlib, subprocess, urllib.parse, datetime, fcntl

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
    """the shop's own full picture instead of its thumbnail (same file, on a host that is open)"""
    return re.sub(r"^https://thumbs\.static-thomann\.de/thumb/[^/]+/pics/", "https://images.static-thomann.de/pics/", u)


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
    urls = [best(u) for i, u in enumerate(a) if re.match(r"https?://", u) and a[i - 1] != "--page"]
    os.makedirs(f"{raw}/{kind}", exist_ok=True)
    S = load(f"{raw}/sources.json", [])
    have = {s["url"] for s in S}
    for u in urls:
        if u in have:
            print("have", u)
            continue
        tmp = f"{raw}/{kind}/.part{os.getpid()}"
        meta = dict(page=page, view=opt(a, "--view"), real=opt(a, "--real"), shows=opt(a, "--shows"))
        why = curl(u, tmp, tmp + ".h")
        if why:
            note(f"{raw}/blocked.json", lambda B: [b for b in B if b["url"] != u] + [dict(url=u, kind=kind, why=why, **meta)])
            print("BLOCKED", why, u)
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
            note(f"{raw}/blocked.json", lambda B: B + [wrong])
            print("NOT A FILE", u)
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
    for t in (f".part{os.getpid()}", f".part{os.getpid()}.h"):
        if os.path.exists(f"{raw}/{kind}/{t}"):
            os.remove(f"{raw}/{kind}/{t}")


def pics(raw, u, match):
    os.makedirs(raw, exist_ok=True)
    tmp = f"{raw}/.page"
    why = curl(u, tmp, tmp + ".h")
    if why:
        print("BLOCKED", why, u)
    else:
        t = open(tmp, errors="ignore").read().replace("\\/", "/").replace("&amp;", "&")
        L = []
        for m in re.findall(
            r"""(?:https?:)?//[^\s"'<>()\\]+?\.(?:jpe?g|png|webp|avif|pdf|zip)(?:\?[^\s"'<>()\\,]*)?|(?<=["'(])/[^\s"'<>()\\]+?\.(?:jpe?g|png|webp|avif|pdf|zip)(?:\?[^\s"'<>()\\,]*)?""",
            t,
            re.I,
        ):
            q = urllib.parse.urljoin(u, m)
            if q not in L and (not match or match.lower() in q.lower()):
                L.append(q)
        print("\n".join(L) or "no picture links (the page may build them with a script: try WebFetch)")
    for t in ("", ".h"):
        if os.path.exists(tmp + t):
            os.remove(tmp + t)


def main():
    a = sys.argv[1:]
    if len(a) < 3:
        raise SystemExit(__doc__)
    c, raw = a[0], a[1].rstrip("/")
    if c == "get":
        get(raw, a[2], a[3:])
    elif c == "pics":
        pics(raw, a[2], opt(a, "--match"))
    elif c == "label":
        S = load(f"{raw}/sources.json", [])
        hit = [s for s in S if a[2] in s["file"] or a[2] in s["url"]]
        for s in hit:
            s.update({k: opt(a, f"--{k}") for k in ("view", "real", "shows") if f"--{k}" in a})
        save(f"{raw}/sources.json", S)
        print(len(hit), "labelled")
    elif c == "found":
        L = load(f"{raw}/images-found.json", [])
        L = [r for r in L if r["url"] != a[2]] + [
            dict(
                url=a[2],
                kind="photo",
                page=opt(a, "--page"),
                view=opt(a, "--view"),
                real=opt(a, "--real"),
                shows=opt(a, "--shows"),
                why=opt(a, "--why", "not reachable from here"),
            )
        ]
        save(f"{raw}/images-found.json", L)
        print(len(L), "links kept")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
