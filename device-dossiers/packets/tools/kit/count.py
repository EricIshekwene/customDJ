"""Count the pictures collected for a device, per view: count.py <id> [<id> ...]"""

import collections, json, os, sys
from urllib.parse import urlsplit

VIEWS = "top front rear left right bottom angle detail inside".split()
PICTURE = ("photo", "drawing", None)


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for id in sys.argv[1:]:
        base = next(
            (b for b in (f"{os.environ.get('RAW_ROOT', 'raw')}/{id}",) if os.path.isdir(b)),
            None,
        )
        if not base:
            print(f"{id}: nothing collected yet")
            continue
        load = lambda n: json.load(open(f"{base}/{n}")) if os.path.exists(f"{base}/{n}") else []
        rows = [r for n in ("sources.json", "images-found.json", "blocked.json") for r in load(n)]
        rows = [
            r for r in rows if r.get("url") and r.get("kind") in PICTURE and not r["url"].split("?")[0].lower().endswith(".pdf")
        ]
        L = {}
        for r in rows:
            L.setdefault(r["url"].split("?")[0], r)
        L = list(L.values())
        v = collections.Counter(r.get("view") for r in L)
        real, here = sum(r.get("real") == "yes" for r in L), sum(bool(r.get("file")) for r in L)
        print(f"{id}: {len(L)} pictures, {real} real photos, {here} saved here, {len(rows) - len(L)} doubles")
        none = " ".join(x for x in VIEWS if not v[x]) or "none"
        print(
            "  "
            + ", ".join(f"{x} {v[x]}" for x in VIEWS)
            + f", no view {sum(n for x, n in v.items() if x not in VIEWS)}; missing: {none}"
        )
        print(
            "  hosts: "
            + ", ".join(f"{h} {n}" for h, n in collections.Counter(urlsplit(r["url"]).netloc for r in L).most_common(12))
        )
        lost = [r["url"] for r in L if not r.get("page") and not r.get("file")]
        if lost:
            print(f"  without the page they come from: {len(lost)}, first {lost[:3]}")


if __name__ == "__main__":
    main()
