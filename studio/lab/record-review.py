"""Record a human/agent visual inspection against a specific set of captures.
Invoked only after opening and reading that range of contact sheets.
Never treat producing sheets as equivalent to inspecting them.
"""
import sys,json,hashlib,os
from pathlib import Path
slug,span,observation=sys.argv[1:]
root=Path(os.environ['SCR'])/('browser' if os.getenv('WEBGL') else 'catalog')/'visual'/slug
index=json.loads((root/'index.json').read_text())
path=Path(__file__).with_name('reviewed')/(slug+'.json')
path.parent.mkdir(exist_ok=True)
doc=json.loads(path.read_text()) if path.exists() else {'assembly':slug,'inspections':[]}
lo,hi=[int(a) for a in span.split('-')]
assert 1<=lo<=hi<=index['pages']
sheets={str(i):hashlib.sha256((root/f'{i:02}.jpg').read_bytes()).hexdigest() for i in range(lo,hi+1)}
rows=index['rows'][(lo-1)*12:hi*12]
assert len(rows)>0 and observation.strip()
doc['inspections'].append(dict(renderer='WebGL' if os.getenv('WEBGL') else 'Cycles',model=index['model'],sheets=sheets,parts=[r['id'] for r in rows],observation=observation))
path.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n')
print(slug,len(rows),index['model'][:12],span)
