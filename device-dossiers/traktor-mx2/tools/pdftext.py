import sys, pymupdf
doc = pymupdf.open(sys.argv[1])
for i, p in enumerate(doc):
    print(f'===== page {i+1}  images={len(p.get_images())} drawings={len(p.get_drawings())}')
    print(p.get_text())
