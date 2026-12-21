import sys,json,os,shutil,hashlib
from pathlib import Path
scr=Path(os.environ['SCR'])
site=Path(os.environ['OUT'])/'BuilderV3'
def cp(p,q):
 q.parent.mkdir(exist_ok=True,parents=True)
 shutil.copyfile(p,q)
def read(f):return json.loads(f.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
if not __debug__:
 raise RuntimeError('The evidence checks require Python assertions.')
for id in sys.argv[1:]:
 if not id or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in id):
  raise ValueError('Supply a device slug')

 w=scr/'p34'/id; fa=w/'factory'
 src=fa/'dist'/(id+'.glb');dig=sha(src)
 angles=w/'BuilderV3/angles'/id; visual=w/'catalog/visual'/id
 assert read(angles/'views.json')['source']['sha256']==dig and read(angles/'visibility.json')['sha256']==dig
 assert not read(angles/'visibility.json')['hidden']
 index=read(visual/'index.json')
 assert index['model']==dig and index['pages']>0
 assert len(read(angles/'views.json')['views'])==10
 assert {r['id'] for r in index['rows']}==set(read(angles/'visibility.json')['parts'])
 data=read(Path('lab/reviewed')/(id+'.json'))
 for n in range(1,index['pages']+1):
  sig=sha(visual/f'{n:02}.jpg')
  assert any(r['model']==dig and r['sheets'].get(str(n))==sig and
             all(item['id'] in r['parts'] for item in index['rows'] if item['page']==n)
             for r in data['inspections']), (id,n,'Inspect the current captures first')
 dest=scr/'factory'
 for pattern in ['dist/'+id+'.*','check/'+id+'-*.jpg','preview/'+id+'.jpg','build/'+id+'/*.npz','build/'+id+'/*.blend','build/'+id+'/*.step']:
  for f in fa.glob(pattern):cp(f,dest/f.relative_to(fa))
 for f in [fa/'build'/id/(id+'.blend'),fa/'build'/id/'mounting-study.step']:cp(f,site/('blender' if f.suffix=='.blend' else 'cad')/(id+f.suffix))
 for p in angles.iterdir():
  if p.suffix in ['.json','.jpg']:cp(p,site/'angles'/id/p.name)
 for p in visual.iterdir():
  if p.suffix in ['.json','.jpg']:cp(p,scr/'catalog/visual'/id/p.name)
 for stage in ['before','after']:
  for p in [w/(stage+'-crop.png'),w/'montage'/(id+'-top-'+stage+'-crop.png')]:
   if p.exists():cp(p,site/'progress'/(id+'-'+stage+'-crop.png'))
 for f in [w/'before'/(id+'-top.jpg'),w/'first'/(id+'-top.jpg')]:
  if f.exists():cp(f,dest/'check/stage1'/f.name);break
 if (w/'io-proof'/id/'index.json').exists() and read(w/'io-proof'/id/'index.json')['sha256']==dig:
  shutil.copytree(w/'io-proof'/id,scr/'io-replay/final'/id,dirs_exist_ok=True)
 if (w/'change-top.jpg').exists():cp(w/'change-top.jpg',site/'progress'/(id+'-change.jpg'))
 web=w/'browser'
 if (web/'BuilderV3/angles'/id/'visibility.json').exists() and read(web/'BuilderV3/angles'/id/'visibility.json')['sha256']==dig:
  for sub in ['BuilderV3/angles','visual']:
   if (web/sub/id).is_dir():shutil.copytree(web/sub/id,scr/'browser'/sub/id,dirs_exist_ok=True)
 print(id,dig,index['pages'])
