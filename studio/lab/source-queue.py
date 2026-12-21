"""Locate possible scale drawings and photos. An operator must verify the product and pose."""
import sys, json, hashlib, collections, concurrent.futures
from pathlib import Path
from PIL import Image
import pymupdf as pdf

pdf.TOOLS.mupdf_display_errors(False)
pdf.TOOLS.mupdf_display_warnings(False)
base,work=map(Path,sys.argv[1:3])
def scan(task):
    slug=task['id']
    folder=base/(task['folder'] or '')/'raw'
    manifest=folder/'sources.json'
    rows=[]; docs=[]; seen=set(); rejected=0
    if task['folder'] and manifest.is_file():
        for row in json.loads(manifest.read_text()):
            kind=row.get('kind')
            if kind not in ('photo','manual','diagram') or not row.get('file'):continue
            path=(folder/row['file']).resolve()
            if not path.is_relative_to(folder.resolve()) or not path.is_file():
                rejected+=1
                continue
            try:
                digest=hashlib.sha256(path.read_bytes()).hexdigest()
                if digest in seen:continue
                seen.add(digest)
                rec=dict(file=str(path.relative_to(folder.resolve())),sha256=digest,kind=kind,view=row.get('view'))
                if path.suffix.lower()=='.pdf':
                    with pdf.open(path) as doc:
                        if doc.needs_pass or not len(doc):
                            rejected+=1
                            continue
                        docs.append(dict(rec,pages=len(doc)))
                elif path.suffix.lower()!='.svg':
                    with Image.open(path) as im:
                        w,h=im.size
                        im.verify()
                    if min(w,h)>=300:
                        rows.append(dict(rec,width=w,height=h))
            except (OSError,ValueError,RuntimeError,SyntaxError,Image.DecompressionBombError):
                rejected+=1
    drawings=[]
    if task['batch']==9:
        # Look for pages containing many independent strokes. Dense tables and
        # outlined typography can also score well. Keep all results private.
        for docref in docs:
            with pdf.open(folder/docref['file']) as doc:
                for i,page in enumerate(doc):
                    if i>=70:break
                    try:
                        paths=page.get_cdrawings()
                        if len(paths)<80:continue
                        boxes=sum(p['items'][0][0]=='re' for p in paths if p.get('items'))
                        rings=sum(len(p['items'])==4 and all(v[0]=='c' for v in p['items']) for p in paths if p.get('items'))
                        drawings.append(dict(file=docref['file'],page=i+1,paths=len(paths),boxes=boxes,rings=rings))
                    except (ValueError,RuntimeError):continue
    drawings.sort(key=lambda r:(r['rings'],r['boxes'],r['paths']),reverse=True)
    rows.sort(key=lambda r:r['width']*r['height'],reverse=True)
    private=dict(task=task,images=rows,documents=docs,pages=drawings,rejected=rejected)
    (work/(slug+'.json')).write_text(json.dumps(private,indent=2))
    poses=collections.Counter(r['view'] for r in rows if r['kind']=='photo')
    return dict(batch=task['batch'],indexed=bool(rows or docs),manuals=sum(d['kind']=='manual' for d in docs),
                top=poses['top'],angle=poses['angle'],front=poses['front'],rear=poses['rear'],
                diagrams=sum(r['kind']=='diagram' for r in rows),vectorCandidates=len(drawings) if task['batch']==9 else None)

if __name__=='__main__':
    tasks=json.loads((work/'tasks.json').read_text())
    with concurrent.futures.ProcessPoolExecutor(max_workers=3) as pool:
        data={t['id']:result for t,result in zip(tasks,pool.map(scan,tasks))}
    totals=dict(remaining=len(data),indexed=sum(v['indexed'] for v in data.values()),
                manuals=sum(bool(v['manuals']) for v in data.values()),
                topAndAngle=sum(bool(v['top'] and v['angle']) for v in data.values()))
    (work/'summary.json').write_text(json.dumps(dict(totals=totals,entries=data)))
