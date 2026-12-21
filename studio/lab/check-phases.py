"""Verify the reviewed CustomDJ V3 release against the exact packaged assets."""
from pathlib import Path
import os,hashlib,json

site=Path(os.environ['OUT'])/'BuilderV3'
def read(path):
    return json.loads((site/path).read_text())
def sha(path):
    return hashlib.sha256((site/path).read_bytes()).hexdigest()
def check(condition, label):
    if not condition:
        raise ValueError(label)
picker=read('checks/picker.json')
ins=read('checks/inscriptions.json')
models=read('angles/index.json')
native=read('checks/native-files.json')
grades=read('checks/index.json')
stock={r['summary']['id']:r for r in read('checks/interactions.json')}
inventory=json.loads((Path(__file__).resolve().parents[1]/'catalog/inventory.json').read_text())
hybrids={'highline','afterhours','studio-mix','ivory','rig-io','vinyl-pair','split-decks','motor-four','four-decks'}
check(set(stock)==set(picker['devices'])==set(inventory)==set(ins)==set(native)==set(grades),'preset catalog')
check(len(models)==len(stock)+len(hybrids) and {m['id'] for m in models}==set(stock)|hybrids,'assembly list')
check(all(stock[k]['summary']['total']==v[1] for k,v in inventory.items()),'preset parts')
donors={d['id']+'/'+p['id'] for d in read('catalog.json')['devices'] for p in d['parts']}
check(len(donors)==picker['totals']['parts'],'picker source count')
studies={s['id']:s for s in read('archive/index.json')}
swept={s['id']:s for s in read('checks/studies.json')}
editable={k for k,s in studies.items() if s.get('parts')}
check(set(swept)==editable and len(studies)+len(stock)==368,'roadmap coverage')
for k in editable:
    check(swept[k]['components']==studies[k]['parts'] and swept[k]['layout'],k+' study check')
starts=json.loads((Path(__file__).resolve().parents[1]/'inspection/deck-starts.json').read_text())
for k in editable & starts.keys():
    r=read('archive/'+k+'.json')['recipe']
    w,d=starts[k]['size']
    check(studies[k].get('start')==starts[k] and r['size'][:2]==[w,d],k+' study case')
    for side,(x,y) in zip(('left','right'),starts[k]['jogs']):
        jogs=[p for p in r['extra'] if p['role']=='deck_'+side+'.jog']
        check(len(jogs)==1 and abs(jogs[0]['x']-x)<0.01 and
              abs(jogs[0]['y']-y)<0.01,k+' jog centers')
report={}
for m in models:
    k=m['id']
    h=sha(m['model'])
    check(m['hash']==h and len(m['views'])==10,k+' model')
    folder=m.get('folder') or 'angles/'+k
    check(read(folder+'/views.json')['source']['sha256']==h,k+' image source')
    visibility=read(folder+'/visibility.json')
    check(visibility['sha256']==h and not visibility['hidden'],k+' visibility')
    if m.get('alternate'):
        second=m['alternate']['folder']
        other=read(second+'/visibility.json')
        check(other['sha256']==h==read(second+'/views.json')['source']['sha256'],k+' alternate hash')
        check(set(other['parts'])==set(visibility['parts']) and not other['hidden'],k+' alternate identities')
        check(set(other['views'])==set(m['views']) and all((site/second/(v+'.jpg')).stat().st_size>1000 for v in m['views']),k+' alternate angles')
    if m['stock']:
        for preview in [f'thumbs/{k}-top.webp', f'thumbs/{k}-hero.webp', f'parts/{k}.webp']:
            with (site/preview).open('rb') as image:
                header=image.read(12)
            check(header[:4]==b'RIFF' and header[8:]==b'WEBP' and
                  int.from_bytes(header[4:8],'little')+8==(site/preview).stat().st_size,preview)
        picks=picker['devices'][k]
        check(picks['hash']==h and picks['views']==9 and picks['parts']==m['parts'],k+' visual picker')
        check(h==ins[k]['sha256']==grades[k]['modelSha256'],k+' grades')
        check(sha('blender/'+k+'.blend')==native[k]['sha256'],k+' blender source')
        check(m['flagged']==0 and not ins[k]['errors'],k+' artwork')
        check(m['ports']['pages'] and all((site/p['url']).is_file() and h[:12] in p['url']
            for p in m['ports']['pages']), k+' ports')
        result=stock[k]
    else:
        result=read('checks/'+k+'.interaction.json')[0]
    check(all(r['source'] in donors for r in visibility['parts'].values()),k+' inspection links')
    summary=result['summary']
    check(summary['errors']==summary['blockedRouted']==0 and summary['layout'],k+' controls')
    check(m['sheets']['count']==m['parts']==summary['total'],k+' coverage')
    entries=[]
    for p in m['sheets']['pages']:
        check(sha(p['file'])==p['sha'] and p.get('notes'),k+' sheet')
        entries.extend(p['parts'])
    check(len(entries)==len(set(entries))==m['parts'] and
          set(entries)==set(visibility['parts'])=={r['id'] for r in result['rows']},k+' part identities')
    check(all((site/folder/(v+'.jpg')).stat().st_size>1000 for v in m['views']),k+' views')
    report[k]=dict(sha256=h,parts=m['parts'],sheets=len(m['sheets']['pages']),angles=len(m['views']),
                   routed=summary['routed'],blockedRouted=summary['blockedRouted'],
                   unpicked=[r['id'] for r in result['rows'] if not r['pickable']],
                   referenceViews=grades[k]['viewsPassed'] if m['stock'] else None)
for k in ['rane-four','rane-performer','reloop-ready']:
    check(report[k]['referenceViews']==3,k+' benchmark views')
check(report['studio-mix']['parts']==227 and report['studio-mix']['routed']>=131,'mixed build')
files={ext:sha('examples/studio-mix.'+ext) for ext in ('glb','json','blend','step','wall.step','display.step')}
totals={key:sum(d[key] or 0 for d in report.values()) for key in ('parts','sheets','angles','routed','blockedRouted','referenceViews')}
totals.update(selectable=picker['totals']['parts'],dualCameras=sum(1 for m in models if m.get('alternate')),assemblies=len(models),presets=len(stock),artwork=sum(d['required'] for d in ins.values()))
check(totals['referenceViews']>=175+3*(len(stock)-62),'reference checks')
# Only these legacy calibrations lacked three successful views at the last release.
legacy={'audio-technica-at-lp140xp':1,'djm-900nxs2':2,'plx-1000':2,'plx-crss12':1,
        'reloop-rp-8000-mk2':2,'sl-1200mk7':2,'technics-sl-1200gr2':2,'xdj-az':2,'xdj-xz':2}
for key in inventory:
    check(report[key]['referenceViews']>=legacy.get(key,3),key+' reference regression')
check(report['afterhours']['parts']==120 and report['afterhours']['routed']>=62,'Afterhours')
check(report['highline']['parts']==254 and report['highline']['routed']>=103,'Highline')
check((site/'examples/highline.display.step').stat().st_size>1000,'Highline screen mounts')
for key in ['studio-mix','afterhours','highline']:
    for ext in ['html','step','wall.step','blend','glb','json']:
        check((site/'examples'/(key+'.'+ext)).stat().st_size>1000,key+' '+ext)
data=dict(totals=totals,models=report,studioMixFiles=files)
(site/'checks/phase-review.json').write_text(json.dumps(data,indent=2)+'\n')
print(totals)
