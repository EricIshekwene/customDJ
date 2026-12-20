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
