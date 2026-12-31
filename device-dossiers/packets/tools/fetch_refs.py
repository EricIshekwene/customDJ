"""Download every reference picture and manual of a packet into a private folder, with a page to browse them.

  python3 -I fetch_refs.py <packet id> [<packet id> ...]        or  --all
  python3 -I fetch_refs.py --all --out ~/code/gear-builder-assets/dossiers

Files go to <out>/<id>/raw/: images/ (named by view), manuals/ and gallery.html. The default <out> is $RAW_ROOT, or the
folder that studio/lab/source-queue.mjs reads. This repository is public and the pictures belong to their makers, so the
script stops when <out> is inside a git repository. A file that is already there is not downloaded again. Pictures that a
site does not hand out stay in the gallery as links.
"""
import argparse
import concurrent.futures
import hashlib
import html
import http.client
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PACKETS = Path(__file__).resolve().parents[1]
DEFAULT_OUT = Path(os.environ.get("RAW_ROOT") or Path.home() / "code/gear-builder-assets/dossiers")
VIEWS = ("top", "front", "rear", "left", "right", "bottom", "angle", "detail", "inside", "part", "drawing")
AGENT = "Mozilla/5.0 (compatible; reference-fetch/1.0)"
LIMIT = 80 * 1024 * 1024
SUFFIX = {b"\xff\xd8\xff": ".jpg", b"\x89PNG": ".png", b"GIF8": ".gif", b"%PDF": ".pdf"}


def packet_folder(name):
    """A packet stays in packets/ until its model is built; then it is a normal dossier folder."""
    for folder in (PACKETS / name, PACKETS.parent / name):
        if (folder / "images.json").exists():
            return folder
    sys.exit(f"No packet called {name}")


def inside_git(folder):
    folder = next(p for p in (folder, *folder.parents) if p.exists())
    result = subprocess.run(["git", "-C", str(folder), "rev-parse", "--is-inside-work-tree"], capture_output=True, text=True)
    return result.returncode == 0 and result.stdout.strip() == "true"


def suffix(data):
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return ".webp"
    if data[4:12] in (b"ftypavif", b"ftypheic"):
        return "." + data[8:12].decode()
    return next((s for magic, s in SUFFIX.items() if data.startswith(magic)), None)


class Host:
    """One request at a time to each site, with a short pause."""

    def __init__(self):
        self.guard, self.locks = threading.Lock(), {}

    def get(self, url):
        url = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")  # some links hold spaces or accents as they stand on the page
        host = urllib.parse.urlsplit(url).netloc
        with self.guard:
            lock = self.locks.setdefault(host, threading.Lock())
        with lock:
            request = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(request, timeout=40) as reply:
                data, length = reply.read(LIMIT + 1), reply.headers.get("Content-Length")
            time.sleep(0.4)
        if len(data) > LIMIT:
            raise ValueError("larger than 80 MB")
        if length and length.isdigit() and len(data) < int(length):
            raise ValueError("the download stopped half-way")
        return data


def fetch(web, entry, stem, folder):
    found = sorted(folder.glob(stem + ".*"))
    if found:
        return found[0], "kept"
    try:
        data = web.get(entry["url"])
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as error:
        return None, str(getattr(error, "code", "") or getattr(error, "reason", "") or error)
    kind = suffix(data)
    if not kind:
        return None, "the site did not return a picture"
    path = folder / (stem + kind)
    path.write_bytes(data)
    known = entry.get("sha256")
    return path, "new" if not known or known == hashlib.sha256(data).hexdigest() else "new, differs from the measured file"


def gallery(name, title, rows, folder):
    parts = [f"<!doctype html><meta charset=utf-8><title>{html.escape(title)}</title><style>body{{font:14px system-ui;margin:24px;"
             "background:#f4f4f5}section{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px}figure"
             "{margin:0;background:#fff;padding:10px;border-radius:8px}img{width:100%;height:200px;object-fit:contain}"
             f"figcaption{{font-size:12px;margin-top:6px}}</style><h1>{html.escape(title)}</h1>".replace("{{", "{").replace("}}", "}")]
    order = {view: i for i, view in enumerate(VIEWS)}
    for view in sorted({r["view"] for r in rows}, key=lambda v: order.get(v, 99)):
        parts.append(f"<h2>{html.escape(view)}</h2><section>")
        for r in (r for r in rows if r["view"] == view):
            image = f'<a href="{r["file"]}"><img loading=lazy src="{r["file"]}"></a>' if r["file"] else "<p>Not downloaded: " + html.escape(r["state"]) + "</p>"
            links = " · ".join(f'<a href="{html.escape(u, quote=True)}">{label}</a>' for u, label in ((r["url"], "picture"), (r["page"], "page")) if u)
            parts.append(f'<figure>{image}<figcaption>{html.escape(r["shows"])}<br>{"real photo" if r["real"] else "render or unknown"} · {links}</figcaption></figure>')
        parts.append("</section>")
    (folder / "gallery.html").write_text("\n".join(parts), encoding="utf-8")


def collect(name, out, web, pool):
    folder = packet_folder(name)
    raw = out / name / "raw"
    (raw / "images").mkdir(parents=True, exist_ok=True)
    (raw / "manuals").mkdir(exist_ok=True)
    images = json.loads((folder / "images.json").read_text())["images"]
    sources = json.loads((folder / "sources.json").read_text())["sources"]
    jobs = []
    for i, entry in enumerate(images, 1):
        words = re.sub(r"[^a-z0-9]+", "-", str(entry.get("shows") or "").lower()).strip("-")[:48].strip("-")
        jobs.append((entry, pool.submit(fetch, web, entry, f"{i:03d}-{entry.get('view') or 'other'}-{words or 'picture'}", raw / "images")))
    manuals = {s["url"]: s for s in sources.values() if str(s.get("url", "")).lower().split("?")[0].endswith(".pdf")}
    papers = [(s, pool.submit(fetch, web, s, re.sub(r"[^A-Za-z0-9._-]+", "-", Path(urllib.parse.urlsplit(u).path).stem), raw / "manuals")) for u, s in manuals.items()]
    rows, states = [], []
    for entry, job in jobs:
        path, state = job.result()
        states.append(path is not None)
        rows.append(dict(view=entry.get("view") or "other", shows=entry.get("shows") or "", real=entry.get("real") == "yes", url=entry["url"], page=entry.get("page"), file="images/" + path.name if path else None, state=state))
    gallery(name, name + ": reference pictures", rows, raw)
    done = sum(job.result()[0] is not None for _, job in papers)
    print(f"{name}: {sum(states)} of {len(states)} pictures, {done} of {len(papers)} manuals -> {raw / 'gallery.html'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    ids = sorted(p.parent.name for p in PACKETS.glob("*/images.json")) if args.all else args.ids
    if not ids:
        parser.error("name a packet, or use --all")
    out = args.out.expanduser().resolve()
    if inside_git(out):
        sys.exit(f"{out} is inside a git repository. Choose a private folder: these pictures must never be committed.")
    web = Host()
    with concurrent.futures.ThreadPoolExecutor(12) as pool:
        for name in ids:
            collect(name, out, web, pool)


if __name__ == "__main__":
    main()
