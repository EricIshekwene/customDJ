"""Print the text of PDF pages.  usage: python3 -I tools/pdftext.py <pdf> <page> [<page> ...]"""
import sys, pymupdf as fitz
doc = fitz.open(sys.argv[1])
for p in sys.argv[2:]:
    print(f'===== page {p}'); print(doc[int(p) - 1].get_text('text'))
