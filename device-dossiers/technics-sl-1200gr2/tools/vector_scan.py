"""Count vector paths and images on every page of every PDF in raw/manuals (finds vector drawings worth measuring).
usage: python3 -I tools/vector_scan.py > work/vector-scan.txt  (run from the device folder)"""
import glob, os
import pymupdf as fitz
for f in sorted(glob.glob('raw/manuals/*.pdf')):
    doc = fitz.open(f); rows = []
    for i, pg in enumerate(doc):
        n = len(pg.get_drawings()); im = len(pg.get_images()); t = pg.get_text()
        if n >= 300: rows.append(f'  p{i + 1}: {n} vector paths, {im} images; text starts: {" ".join(t.split())[:70]!r}')
    print(f'{os.path.basename(f)}: {len(doc)} pages; pages with >= 300 vector paths: {len(rows)}')
    print('\n'.join(rows))
