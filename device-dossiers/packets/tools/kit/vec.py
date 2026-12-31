"""Read a to-scale vector drawing out of a manual page and turn it into millimetres.

  vec.py views  <pdf> <page>                         list the separate drawings on a page (bbox in pt, paths, aspect)
  vec.py read   <pdf> <page> <out.json> --clip x0,y0,x1,y1 --width-mm W [--depth-mm D] [--body x0,y0,x1,y1] [--mirror]
                [--origin-bottom]                    every shape inside the clip in mm, classified, with an id (F12)
  vec.py show   <read.json> <out.png> [--box x0,y0,x1,y1] [--ppmm 8] [--ids] [--min 1] [--kinds circle,rrect,rect]
                                                     draw the page region with a 10 mm grid and the shape ids on it
  vec.py pictures <pdf> <page> <out.jpg>             the photos on a page at their full size, put together from their strips, without the
                                                     arrows, numbers and coloured labels that are drawn over them
Body: the rectangle of the unit's own outline in pt (default: the clip's largest closed outline). x_mm runs right from the
body's left edge, y_mm runs down from its top edge. --origin-bottom: y_mm is the height up from the bottom edge (front and
rear views); --z0 1.3 adds the foot height when the outline stops at the shell. --mirror: x counted from the right edge (rear
views, so x matches the top view).
--round: guides often squeeze a drawing in one direction when it is placed on the page (seen: 0.5 to 1.9 %). Drawn circles show it:
their width divided by their height is the squeeze. read always prints it; with --round (or --squeeze 1.0048) y is corrected by it.
"""

import sys, json, math, collections
import numpy as np
import pymupdf


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def nums(s):
    return [float(v) for v in s.split(",")]


def flat(item):
    """points along one drawing item"""
    k = item[0]
    if k == "l":
        return [(item[1].x, item[1].y), (item[2].x, item[2].y)]
    if k == "c":
        p = [np.array([q.x, q.y]) for q in item[1:5]]
        return [
            tuple((1 - t) ** 3 * p[0] + 3 * (1 - t) ** 2 * t * p[1] + 3 * (1 - t) * t * t * p[2] + t**3 * p[3])
            for t in np.linspace(0, 1, 13)
        ]
    if k == "re":
        r = item[1]
        return [(r.x0, r.y0), (r.x1, r.y0), (r.x1, r.y1), (r.x0, r.y1), (r.x0, r.y0)]
    if k == "qu":
        q = item[1]
        return [(q.ul.x, q.ul.y), (q.ur.x, q.ur.y), (q.lr.x, q.lr.y), (q.ll.x, q.ll.y), (q.ul.x, q.ul.y)]
    return []


def subpaths(dr):
    """split one drawing into connected runs"""
    runs = []
    cur = []
    kinds = ""
    for it in dr["items"]:
        p = flat(it)
        if not p:
            continue
        if cur and math.dist(cur[-1], p[0]) < 0.02:
            cur += p[1:]
            kinds += it[0]
        else:
            if cur:
                runs.append((cur, kinds))
            cur = list(p)
            kinds = it[0]
    if cur:
        runs.append((cur, kinds))
    return runs


def classify(P, kinds):
    P = np.array(P)
    lo, hi = P.min(0), P.max(0)
    w, h = hi - lo
    closed = math.dist(P[0], P[-1]) < max(0.05, 0.01 * max(w, h, 1e-9))
    c = (lo + hi) / 2
    info = {}
    if min(w, h) < 0.02 * max(w, h, 1e-9) or min(w, h) < 0.02:
        return "line", closed, info
    if closed and len(P) > 8:
        r = np.hypot((P[:, 0] - c[0]) / (w / 2), (P[:, 1] - c[1]) / (h / 2))
        if r.std() < 0.012 and abs(r.mean() - 1) < 0.02:
            return ("circle" if abs(w - h) < 0.02 * max(w, h) else "ellipse"), closed, info
    if closed:
        x, y = P[:, 0], P[:, 1]
        area = abs(np.dot(x[:-1], y[1:]) - np.dot(x[1:], y[:-1])) / 2
        fill = area / (w * h)
        if "c" not in kinds and fill > 0.995:
            return "rect", closed, info
        if fill > 0.80:
            rr = math.sqrt(max(0, (1 - fill) * w * h / (4 - math.pi)))
            # confirm straight sides
            on = (
                (np.abs(x - lo[0]) < 0.02 * w)
                | (np.abs(x - hi[0]) < 0.02 * w)
                | (np.abs(y - lo[1]) < 0.02 * h)
                | (np.abs(y - hi[1]) < 0.02 * h)
            ).mean()
            if rr < 0.52 * min(w, h) and on > 0.25:
                info["r"] = rr
                return "rrect", closed, info
        info["fill"] = round(float(fill), 3)
    return ("shape" if closed else "open"), closed, info


def views(pdf, page, gap=6):
    pg = pymupdf.open(pdf)[page - 1]
    boxes = []
    for d in pg.get_drawings():
        r = d["rect"]
        if r.width > 0.96 * pg.rect.width and r.height > 0.96 * pg.rect.height:
            continue
        boxes.append([r.x0, r.y0, r.x1, r.y1, 1])
    changed = True
    while changed:
        changed = False
        out = []
        for b in boxes:
            for o in out:
                if b[0] < o[2] + gap and b[2] > o[0] - gap and b[1] < o[3] + gap and b[3] > o[1] - gap:
                    o[0] = min(o[0], b[0])
                    o[1] = min(o[1], b[1])
                    o[2] = max(o[2], b[2])
                    o[3] = max(o[3], b[3])
                    o[4] += b[4]
                    changed = True
                    break
            else:
                out.append(list(b))
        boxes = out
    boxes.sort(key=lambda b: -b[4])
    for b in boxes[:14]:
        if b[4] >= 5:
            print(
                f"clip {b[0]:.1f},{b[1]:.1f},{b[2]:.1f},{b[3]:.1f}  {b[2]-b[0]:.1f} x {b[3]-b[1]:.1f} pt  aspect {(b[2]-b[0])/max(b[3]-b[1],.1):.3f}  {b[4]} paths"
            )


def edge_lines(raw, bx):
    """The outer edge is often drawn as loose lines round the largest closed outline. Take those when they are there on three sides."""
    wide, deep = bx[2] - bx[0], bx[3] - bx[1]
    out = list(bx)
    for q in raw:
        (x0, y0), (x1, y1) = q["lo"], q["hi"]
        if x1 - x0 < 0.01 * wide and y1 - y0 > 0.45 * deep and y0 > bx[1] - 0.04 * deep and y1 < bx[3] + 0.04 * deep:
            if bx[0] - 0.04 * wide < x0 < out[0]:
                out[0] = x0
            if bx[2] + 0.04 * wide > x1 > out[2]:
                out[2] = x1
        if y1 - y0 < 0.01 * deep and x1 - x0 > 0.45 * wide and x0 > bx[0] - 0.04 * wide and x1 < bx[2] + 0.04 * wide:
            if bx[1] - 0.04 * deep < y0 < out[1]:
                out[1] = y0
            if bx[3] + 0.04 * deep > y1 > out[3]:
                out[3] = y1
    moved = [abs(a - b) > 0.002 * wide for a, b in zip(out, bx)]
    if not any(moved):
        return bx
    text = ",".join(f"{v:.2f}" for v in out)
    if sum(moved) >= 3:
        print(f"the outer edge lines are the body: {text} pt (the largest closed outline lies inside them)")
        return out
    print(f"NOTE long lines lie outside the largest closed outline; if they are the real edge, give --body {text}")
    return bx


def read(a):
    pdf, page, out = a[0], int(a[1]), a[2]
    clip = nums(opt(a, "--clip"))
    W = float(opt(a, "--width-mm"))
    pg = pymupdf.open(pdf)[page - 1]
    raw = []
    for di, d in enumerate(pg.get_drawings()):
        r = d["rect"]
        if r.x0 < clip[0] - 0.5 or r.y0 < clip[1] - 0.5 or r.x1 > clip[2] + 0.5 or r.y1 > clip[3] + 0.5:
            continue
        for P, kinds in subpaths(d):
            kind, closed, info = classify(P, kinds)
            P = np.array(P)
            lo, hi = P.min(0), P.max(0)
            raw.append(
                dict(
                    path=di,
                    kind=kind,
                    closed=bool(closed),
                    lo=lo,
                    hi=hi,
                    P=P,
                    info=info,
                    fill=d.get("fill"),
                    color=d.get("color"),
                    width=d.get("width"),
                )
            )
    if opt(a, "--body"):
        bx = nums(opt(a, "--body"))
    else:
        big = max((q for q in raw if q["closed"]), key=lambda q: np.prod(q["hi"] - q["lo"]))
        bx = edge_lines(raw, [*big["lo"], *big["hi"]])
    k = W / (bx[2] - bx[0])
    mirror = "--mirror" in a
    bottom = "--origin-bottom" in a
    rr = []  # how round are the drawn circles? weighted by size, only clean ones
    for q in raw:
        w, h = q["hi"] - q["lo"]
        if q["closed"] and min(w, h) > 5 and abs(w / h - 1) < 0.05 and len(q["P"]) > 30:
            c = (q["lo"] + q["hi"]) / 2
            e = np.hypot((q["P"][:, 0] - c[0]) / (w / 2), (q["P"][:, 1] - c[1]) / (h / 2))
            if e.std() < 0.004:
                rr.append((w / h, w))
    rr = np.array(rr) if rr else np.zeros((0, 2))
    sq = float(np.median(np.repeat(rr[:, 0], np.maximum(1, rr[:, 1].astype(int))))) if len(rr) else 1.0
    if len(rr):
        print(
            f"{len(rr)} circles, width / height {sq:.5f} (spread {rr[:, 0].std():.5f})"
            + (
                ""
                if abs(sq - 1) < 0.002
                else (
                    ": the page squeezes this drawing, read it again with --round"
                    if "--round" not in a and "--squeeze" not in a
                    else ""
                )
            )
        )
    ks = float(opt(a, "--squeeze", sq if "--round" in a else 1.0))
    ky = k * ks

    def X(v):
        return (bx[2] - v) * k if mirror else (v - bx[0]) * k

    z0 = float(opt(a, "--z0", 0))

    def Y(v):
        return (bx[3] - v) * ky + z0 if bottom else (v - bx[1]) * ky

    hexc = lambda c: None if c is None else "#%02x%02x%02x" % tuple(round(255 * v) for v in (c if len(c) == 3 else [c[0]] * 3))
    feats = []
    for i, q in enumerate(raw):
        xs = sorted([X(q["lo"][0]), X(q["hi"][0])])
        ys = sorted([Y(q["lo"][1]), Y(q["hi"][1])])
        w, h = xs[1] - xs[0], ys[1] - ys[0]
        f = dict(
            id=f"F{i}",
            kind=q["kind"],
            x=round((xs[0] + xs[1]) / 2, 3),
            y=round((ys[0] + ys[1]) / 2, 3),
            w=round(w, 3),
            h=round(h, 3),
            x0=round(xs[0], 3),
            x1=round(xs[1], 3),
            y0=round(ys[0], 3),
            y1=round(ys[1], 3),
            closed=q["closed"],
            fill=hexc(q["fill"]),
            stroke=hexc(q["color"]),
            path=q["path"],
        )
        if q["kind"] in ("circle", "ellipse"):
            f["dia"] = round((w + h) / 2, 3)
        if "r" in q["info"]:
            f["corner_r"] = round(q["info"]["r"] * k, 2)
        if len(q["P"]) <= 60 or q["kind"] in ("shape", "open"):
            f["pts"] = [
                [round(float(X(p[0])), 2), round(float(Y(p[1])), 2)]
                for p in (q["P"] if len(q["P"]) <= 120 else q["P"][:: max(1, len(q["P"]) // 120)])
            ]
        feats.append(f)
    text = []
    for b in pg.get_text("dict", clip=pymupdf.Rect(clip))["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if s["text"].strip():
                    x0, y0, x1, y1 = s["bbox"]
                    text.append(
                        dict(
                            text=s["text"],
                            x=round((X(x0) + X(x1)) / 2, 2),
                            y=round((Y(y0) + Y(y1)) / 2, 2),
                            w=round(abs(x1 - x0) * k, 2),
                            size_mm=round(s["size"] * k, 2),
                            font=s["font"],
                        )
                    )
    res = dict(
        pdf=pdf,
        page=page,
        clip=clip,
        body_pt=[float(v) for v in bx],
        mm_per_pt=k,
        mm_per_pt_y=ky,
        squeeze=ks,
        mirror=mirror,
        origin_bottom=bottom,
        z0=z0,
        body_mm=[round((bx[2] - bx[0]) * k, 2), round((bx[3] - bx[1]) * ky, 2)],
        features=feats,
        text=text,
    )
    json.dump(res, open(out, "w"))
    D = opt(a, "--depth-mm")
    print(
        f"{len(feats)} shapes {len(text)} text  scale {k:.5f} mm/pt  body {res['body_mm'][0]} x {res['body_mm'][1]} mm"
        + (f"  published {W} x {D}: second size is off by {100 * (res['body_mm'][1] / float(D) - 1):+.2f} %" if D else "")
    )
    print(collections.Counter(f["kind"] for f in feats))


def show(a):
    import cv2

    d = json.load(open(a[0]))
    ppmm = float(opt(a, "--ppmm", 6))
    k = d["mm_per_pt"]
    ky = d.get("mm_per_pt_y", k)
    bx = d["body_pt"]
    Wm, Hm = d["body_mm"]
    box = nums(opt(a, "--box")) if "--box" in a else [-4, -4, Wm + 4, Hm + 4]

    def PX(x):
        return bx[2] - x / k if d["mirror"] else bx[0] + x / k

    def PY(y):
        return bx[3] - (y - d.get("z0", 0)) / ky if d["origin_bottom"] else bx[1] + y / ky

    xs = sorted([PX(box[0]), PX(box[2])])
    ys = sorted([PY(box[1]), PY(box[3])])
    r = pymupdf.Rect(xs[0], ys[0], xs[1], ys[1])
    z = ppmm * k
    pm = pymupdf.open(d["pdf"])[d["page"] - 1].get_pixmap(matrix=pymupdf.Matrix(z, z), clip=r, alpha=False)
    im = np.frombuffer(pm.samples, np.uint8).reshape(pm.h, pm.w, 3)[:, :, ::-1].copy()
    im = cv2.addWeighted(im, 0.55, np.full_like(im, 255), 0.45, 0)

    def U(x, y):
        return int(round((PX(x) - r.x0) * z)), int(round((PY(y) - r.y0) * z))

    step = 10 if (box[2] - box[0]) > 60 else 5
    for v in np.arange(math.ceil(box[0] / step) * step, box[2], step):
        cv2.line(im, U(v, box[1]), U(v, box[3]), (235, 215, 190), 1)
        cv2.putText(
            im, f"{v:g}", (U(v, box[1])[0] + 1, 10 if not d["origin_bottom"] else 10), 0, 0.34, (200, 90, 0), 1, cv2.LINE_AA
        )
    for v in np.arange(math.ceil(box[1] / step) * step, box[3], step):
        cv2.line(im, U(box[0], v), U(box[2], v), (235, 215, 190), 1)
        cv2.putText(im, f"{v:g}", (1, U(box[0], v)[1] - 1), 0, 0.34, (200, 90, 0), 1, cv2.LINE_AA)
    if "--ids" in a:
        mn = float(opt(a, "--min", 2))
        kinds = opt(a, "--kinds", "circle,rrect,rect,ellipse,shape").split(",")
        used = []
        for f in sorted(d["features"], key=lambda f: -f["w"] * f["h"]):
            if (
                f["kind"] not in kinds
                or max(f["w"], f["h"]) < mn
                or not (box[0] <= f["x"] <= box[2] and box[1] <= f["y"] <= box[3])
            ):
                continue
            p0, p1 = U(f["x0"], f["y0"]), U(f["x1"], f["y1"])
            col = {"circle": (0, 0, 220), "rrect": (0, 140, 0), "rect": (170, 0, 170)}.get(f["kind"], (150, 120, 0))
            (
                cv2.rectangle(im, (min(p0[0], p1[0]), min(p0[1], p1[1])), (max(p0[0], p1[0]), max(p0[1], p1[1])), col, 1)
                if f["kind"] != "circle"
                else cv2.circle(im, U(f["x"], f["y"]), int(f["dia"] / 2 * ppmm), col, 1)
            )
            tx, ty = max(p0[0], p1[0]) - 2, min(p0[1], p1[1]) + 8
            while any(abs(tx - u) < 24 and abs(ty - v) < 9 for u, v in used):
                ty += 9
            used.append((tx, ty))
            cv2.putText(im, f["id"][1:], (tx, ty), 0, 0.33, col, 1, cv2.LINE_AA)
    cv2.imwrite(a[1], im)
    print(a[1], im.shape[1], "x", im.shape[0])


def pictures(pdf, page, out):
    """many guides and folders hold a large straight-on photo under their labels: only the picture tiles are drawn here"""
    import cv2

    doc = pymupdf.open(pdf)
    sheet = doc[page - 1]
    turn = sheet.rotation
    sheet.set_rotation(0)
    tiles = [i for i in sheet.get_image_info(xrefs=True) if i["xref"] and i["width"] * i["height"] > 0]
    if not tiles:
        print("no photo on this page")
        return None
    fine = lambda i: max(
        i["width"] / max(1e-6, math.hypot(*i["transform"][0:2])), i["height"] / max(1e-6, math.hypot(*i["transform"][2:4]))
    )
    scale = min(fine(max(tiles, key=lambda i: i["width"] * i["height"])), 9000 / max(sheet.rect.width, sheet.rect.height))
    whole = np.full((round(sheet.rect.height * scale), round(sheet.rect.width * scale), 3), 255, np.uint8)
    done = np.zeros(whole.shape[:2], bool)
    for i in tiles:
        pix, soft = pymupdf.Pixmap(doc, i["xref"]), doc.extract_image(i["xref"]).get("smask")
        if pix.colorspace is None:
            continue
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix) if pix.colorspace.n != 3 else pix
        pix = pymupdf.Pixmap(pix, 0) if pix.alpha else pix
        w, h, t = pix.width, pix.height, i["transform"]
        tile = np.frombuffer(pix.samples, np.uint8).reshape(h, pix.stride)[:, : 3 * w].reshape(h, w, 3)
        clear = np.full((h, w), 255, np.uint8)
        if soft:
            m = pymupdf.Pixmap(doc, soft)
            clear = np.frombuffer(m.samples, np.uint8).reshape(m.height, m.stride)[:, : m.width]
            clear = cv2.resize(clear, (w, h), interpolation=cv2.INTER_AREA) if clear.shape != (h, w) else clear
        M = np.array([[t[0] / w, t[2] / h, t[4]], [t[1] / w, t[3] / h, t[5]]]) * scale
        ends = np.array([[0, 0], [w, 0], [w, h], [0, h]], float) @ M[:, :2].T + M[:, 2]
        x0, y0 = np.maximum(np.floor(ends.min(0)).astype(int) - 1, 0)
        x1, y1 = np.minimum(np.ceil(ends.max(0)).astype(int) + 1, whole.shape[1::-1])
        if x1 <= x0 or y1 <= y0:
            continue
        flat = tile[clear > 100]
        plain = len(flat) and np.median(np.abs(flat - np.median(flat, 0)), 0).max() < 6
        small = (x1 - x0) * (y1 - y0) < 0.01 * whole.shape[0] * whole.shape[1]
        label = plain and small and np.ptp(np.median(flat, 0)) > 30 and done[y0:y1, x0:x1].mean() > 0.7
        if label:  # one bright colour all over, on top of a photo: the ground of a label
            continue
        M[:, 2] += (M[:, 0] + M[:, 1]) / 2 - 0.5 - [x0, y0]
        near = cv2.INTER_AREA if math.hypot(*M[:, 0]) < 0.9 else cv2.INTER_CUBIC
        box = (int(x1 - x0), int(y1 - y0))
        ink = cv2.warpAffine(tile, M, box, flags=near, borderMode=cv2.BORDER_REPLICATE)
        k = cv2.warpAffine(clear, M, box, flags=cv2.INTER_LINEAR if soft else cv2.INTER_NEAREST, borderValue=0)
        k = k[..., None].astype(np.float32) / 255
        under = whole[y0:y1, x0:x1]
        under[:] = np.clip(ink * k + under * (1 - k) + 0.5, 0, 255).astype(np.uint8)
        done[y0:y1, x0:x1] |= k[..., 0] > 0.5
    whole = np.rot90(whole, -(turn // 90)) if turn else whole
    step = max(1, max(whole.shape[:2]) // 700)  # keep the large pictures, leave the maker's name and the bars of the table out
    ink = cv2.dilate((whole[::step, ::step].min(2) < 245).astype(np.uint8), np.ones((9, 9), np.uint8))
    count, _, box, _ = cv2.connectedComponentsWithStats(ink)
    spans = [box[k, 2] * box[k, 3] for k in range(1, count)]
    keep = [box[k + 1] for k, v in enumerate(spans) if v > 0.08 * max(spans) and min(box[k + 1][2:4]) > 40]
    if keep:
        x0, y0 = (min(b[n] for b in keep) * step for n in (0, 1))
        x1, y1 = (max(b[n] + b[n + 2] for b in keep) * step for n in (0, 1))
        whole = whole[y0:y1, x0:x1]
    cv2.imwrite(out, np.ascontiguousarray(whole[..., ::-1]), [cv2.IMWRITE_JPEG_QUALITY, 94])
    print(out, whole.shape[1], "x", whole.shape[0], f"from {len(tiles)} tiles")
    return out


if __name__ == "__main__":
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    c, a = sys.argv[1], sys.argv[2:]
    if c == "views":
        views(a[0], int(a[1]))
    elif c == "read":
        read(a)
    elif c == "show":
        show(a)
    elif c == "pictures":
        pictures(a[0], int(a[1]), a[2])
