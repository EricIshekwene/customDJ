"""Attach measured bounds and mounted views to local WebGL captures."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
work=Path(os.environ['SCR'])/'browser'
site=work/'BuilderV3'
root=site/'angles'
root.mkdir(exist_ok=True,parents=True)
os.environ.update(OUT=str(work),SCR=str(work))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'/'visual'))
import visibility
import sheets
parts={d['id']+'/'+p['id']:p for d in sheets.read(site/'catalog.json')['devices'] for p in d['parts']}
def run():
    total=0
    for folder in sorted(root.iterdir()):
        slug=folder.name
        if not (folder/'views.json').exists():continue
        meta=sheets.read(folder/'views.json')
        if len(meta['views'])!=10:continue
        model=site/('models' if slug in visibility.catalog else 'examples')/(slug+'.glb')
        if hashlib.sha256(model.read_bytes()).hexdigest()!=meta['source']['sha256']:continue
        out=work/'visual'
        visibility.run(slug)
        if sheets.run(site,out,slug,parts):
            total+=1
    print(total,'completed',flush=True)
    return total
while True:
    count=run()
    if '--watch' not in sys.argv or count==len(visibility.catalog)+len(list((site/'examples').glob('*.glb')))-1:break
    time.sleep(6)
