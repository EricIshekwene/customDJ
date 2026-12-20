"""Verify the generated CAD by reimporting the exported STEP geometry."""
import sys,json,os,gc
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'catalog'))
from enclosure import create,inspect,create_auxiliary,create_walls
root=Path(os.environ['SCR'])
adapted='--adapted' in sys.argv
if adapted:sys.argv.remove('--adapted')
out=Path(os.environ['OUT'])/'BuilderV3'/('adapted' if adapted else 'cad')
out.mkdir(exist_ok=True)
rows={}
for item in json.loads((root/('adapted.json' if adapted else 'plans.json')).read_text()):
    id=item['id'];plan=item['plan']
    if sys.argv[1:] and id not in sys.argv[1:]:continue
    if adapted:(out/(id+'-design.json')).write_text(json.dumps(item['recipe'],indent=2)+'\n')
    target=out/(id+'.step')
    checks=inspect(plan,target,*create(plan,target))
    assert checks['passed']
    result={**plan,'verification':checks}
    if plan.get('auxiliary'):
        result['auxiliaryStudy']=create_auxiliary(plan,out/(id+'-display.step'))
    if any(w['holes'] for w in plan['vertical']):
        result['wallStudy']=create_walls(plan,out/(id+'-walls.step'))
    (out/(id+'.json')).write_text(json.dumps(result,indent=2)+'\n')
    rows[id]={'passed':True,'main':len(plan['holes']),'walls':sum(len(a['holes']) for a in plan['vertical']),
              'display':sum(len(a['holes']) for a in plan['auxiliary']),'wallOmissions':len(plan['omittedOffPanel']),
              'topOmissions':len(plan['skippedTop']),'solids':checks['solids'],'pairs':checks['pairs']}
    print(id,rows[id],flush=True)
    gc.collect()
index=out/'index.json'
if sys.argv[1:] and index.exists():rows={**json.loads(index.read_text()),**rows}
index.write_text(json.dumps(rows,indent=2)+'\n')
