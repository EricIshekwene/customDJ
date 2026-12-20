from pathlib import Path
import os,json
here=Path(__file__).resolve().parent
out=Path(os.environ.get('BUILD',here.parent/'dist'))
out.mkdir(exist_ok=True,parents=True)
W,D,H=783.3,376.9,90.5
def layout():
    d=json.loads((here/'reference.json').read_text())
    path=here/'measurements.json'
    survey=json.loads(path.read_text()) if path.exists() else {}
    for key in ('top','rear','front'):
        for c in d[key+'_panel']['controls']:
            if c['id'] in survey:
                if c["id"].endswith(".pad_display"):c.update(w=132.44,d=15.05)
                for k,v in survey[c['id']].items():
                    if k in ('x','y','z') and k in c: c[k]=v
    return d
data=layout()
top=data['top_panel']['controls']
screws=next(p['screw_positions'] for p in data['top_panel']['panels_and_prints'] if 'screw_positions' in p)
details=json.loads((here/'measured_details.json').read_text())
for q in top:
    if q['type']=='pitch_fader':
        q['slot'].update(x=q['x'],y0=details['deck_pitch_slot_y'][0],y1=details['deck_pitch_slot_y'][1])
    if q['type']=='channel_fader':
        q['slot'].update(x=q['x'],y0=264.5,y1=318.172)
    if q['type']=='crossfader':
        q['slot'].update(y=q['y'])
# V2. Distinguish a plan-view footprint from usable travel or grip diameter.
outlines=json.loads((here/'outlines.json').read_text())
record=json.loads((here/'record.json').read_text())
for q in top:
    key=q['id']
    x,y=outlines[key]
    t=q['type']
    if t in ('button','performance_pad','display'):
        if key.endswith('pad_mode_1'):
            x,y=outlines[key[:-1]+'2']  # First drawing shows a shorter inner edge.
        q.update(w=x,d=y)
    if t in ('knob','encoder','rotary_switch','joystick','jog_wheel'):
        q.update(dia=x)
        if t in ('knob','encoder'): q.update(h=16.5)
    if t=='jog_wheel':
        q.update(vinyl_dia=2*record['crown'],top_dia=2*record['crown'],h=17.44)
    if t in ('pitch_fader','crossfader','channel_fader'):
        q['cap'].update(w=x,d=y)
        q['h']={'pitch_fader':12.3,'crossfader':15.5,'channel_fader':14.5}[t]
    if t=='led_meter':
        q.update(w=x,d=y)
for q in data['front_panel']['controls']:
    if q['type']=='knob':q['dia']=outlines[q['id']][0]
for q in data['rear_panel']['controls']:
    w,h=outlines[q['id']]
    if 'w' in q:q.update(w=w,hgt=h)
    elif 'dia' in q and 'rca' not in q['id']:q['dia']=w
