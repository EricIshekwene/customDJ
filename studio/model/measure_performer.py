"""Independent Rane Performer control centers, in mm. PyMuPDF 1.28.2, Python 3.11+.
Usage: python measure_performer.py path/to/performer-user-guide-v1.5.pdf --out . [--compare dossier.json]
No previous layout is required. Path selectors are manually assigned from the vector diagrams.
"""
from pathlib import Path
import argparse,hashlib,json,math,statistics
import pymupdf

cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('manual',type=Path)
cli.add_argument('--out',type=Path,default=Path('.'))
cli.add_argument('--compare',type=Path,help='Optional ID and delta check, read only after generating coordinates.')
args=cli.parse_args()
if hashlib.sha256(args.manual.read_bytes()).hexdigest()!='13b9c3ff4dffe95d0fd0460a28af40d8d2115f91cbc513b784e7e8b8651cf97f':
    raise SystemExit('This path map requires the original v1.5 guide.')
pdf=pymupdf.open(args.manual)
paths={p:[entry['rect'] for entry in pdf[p-1].get_drawings()] for p in (6,19,22,23)}
assert list(map(len,paths.values()))==[5842,8677,2283,2527]
# Each selector identifies the perimeter, a symmetric pair of opposite edges,
# or the first and last light in a column. The midpoint is the datum.
def outline(p,sel):
    if isinstance(sel,int): sel=[sel]
    rr=[paths[p][i] for i in sel]
    return pymupdf.Rect(min(r.x0 for r in rr),min(r.y0 for r in rr),max(r.x1 for r in rr),max(r.y1 for r in rr))

def eight(n): return list(range(n,n+8))
def cx(p,sel):
    r=outline(p,sel)
    return (r.x0+r.x1)/2
def cy(p,sel):
    r=outline(p,sel)
    return (r.y0+r.y1)/2

# The DJ sees the same deck orientation twice. Keep both drawings isotropic.
W,D=783.3,376.9
L=outline(6,[3485,3486,3488,3490])
A=D/L.height
MW=cy(19,2714)-cy(19,1403)
B=D/MW
MC=cx(19,1403)
# Side views have no feet in the user manual. Height is the average of the two
# visible silhouette measurements (image counts in pixels, inclusive of foot).
H=statistics.mean([W*(261-62+1)/(1733-5+1),W*(715-533+1)/(1684-112+1)])
front=paths[22][230]
back=paths[23][270]
def to_mm(p,x,y):
    if p==6: return (x-L.x0)*A,(y-L.y0)*A
    if p==19: return W/2+(x-MC)*B,(y-cy(19,1403))*B
    f=front if p==22 else back
    return (x-f.x0 if p==22 else f.x1-x)*W/f.width,H-(y-f.y0)*W/f.width

out={}
widths={}
def assign(p,label,sel):
    r=outline(p,sel)
    a=to_mm(p,r.x0,r.y0);b=to_mm(p,r.x1,r.y1)
    for group in {6:['deck_left','deck_right'],19:['mixer'],22:['front'],23:['rear']}[p]:
        widths[group+'.'+label]=[round(abs(i-j),3) for i,j in zip(a,b)]
    x,y=to_mm(p,cx(p,sel),cy(p,sel))
    if p==6:
        out['deck_left.'+label]=dict(x=round(x,3),y=round(y,3))
        out['deck_right.'+label]=dict(x=round(x+W-L.width*A,3),y=round(y,3))
    elif p==19:
        out['mixer.'+label]=dict(x=round(x,3),y=round(y,3))
    else:
        out[('front.' if p==22 else 'rear.')+label]=dict(x=round(x,3),z=round(y,3))
# p.6 deck, using each key's path segments, knob circles, and outer jog circle
for label,i in zip('beat_jump_back beat_jump_fwd slip censor back stem_split deck_layer_a deck_layer_b range shift sync cue start_stop pad_mode_2 pad_mode_3 pad_mode_4 param_left param_right key_down key_up loop_on loop_half loop_double acapella instrumental pad_1 pad_2 pad_3 pad_4 pad_5 pad_6 pad_7 pad_8 pad_display'.split(),[1040,1072,1032,1080,1056,1104,1088,1112,1096,1024,1120,1016,999,3555,3547,3539,1136,1144,1225,943,1128,1048,1064,951,1008,1200,1208,1192,1184,983,975,967,959,3468],strict=True):
    assign(6,label,eight(i))
for label,sel in dict(beat_jump_length=2496,scroll_load=3338,stop_time=788,pad_mode_1=[1154,1158],pitch_bend_minus=279,pitch_bend_plus=280,pitch_fader=[3741,3742],platter=4694).items():
    assign(6,label,sel)
# p.19 mixer. Each fader cap is measured where it appears in this drawing.
for label,i in zip('mic1_on quantize sampler_to_ch4 chfx_sel_1 chfx_sel_2 chfx_sel_3 chfx_sel_4 main_fx_1 main_fx_2 main_fx_3 main_fx_4 main_fx_5 main_fx_6 fx_assign_ch1 fx_assign_ch2 fx_assign_ch3 fx_assign_ch4 hw_sw_fx tap fx_paddle_left fx_paddle_right cue_ch3 cue_ch1 cue_ch2 cue_ch4'.split(),[1538,1498,1546,1522,1506,1530,1514,1366,1350,1321,1374,1342,1358,1430,1414,1422,1406,1565,1557,1390,1382,2669,2677,2685,2693],strict=True):
    assign(19,label,eight(i))
for label,sel in dict(source_left=1556,source_right=1555,usb_line_3=range(1329,1333),usb_line_4=range(1573,1577),mic1_level=1443,mic1_high=1442,mic1_low=1441,mic1_fx=1449,mic1_fx_on=[5640,8048],main_level=1438,main_meter=[1496,1475],booth_level=1439,sampler_level=1440,fx_display=range(6344,6348),fx_parameter=1554,fx_beat=1131,fx_depth=2919,crossfader=[7002,7003]).items():
    assign(19,label,sel)
for channel,selectors in [
        (3,[5638,5478,5318,5158,2547,[1492,1481],[8575,8576]]),
        (1,[4998,4838,4678,4518,2426,[1460,1493],[8493,8494]]),
        (2,[4358,4198,4038,3876,2305,[1452,1459],[8327,8328]]),
        (4,[3715,3555,3395,3235,2182,[1476,1451],[8233,8234]])]:
    for suffix,sel in zip('level high mid low fx meter fader'.split(),selectors,strict=True):
        assign(19,f'fader_ch{channel}' if suffix=='fader' else f'ch{channel}_{suffix}',sel)
# p.22 front and p.23 rear, with rear x converted to player coordinates.
for label,sel in dict(mic2_on=858,mic2_level=[2090,2091],mic2_high=2236,mic2_low=[1832,1833],xf_tension=[632,633],xf_assign_ch3=[664,668],xf_assign_ch1=[660,662],xf_contour=694,xf_assign_ch2=[671,687],xf_assign_ch4=[653,686],cue_mix=[1574,1575],cue_level=[1441,1442],split_cue=eight(825),phones_quarter=2156,phones_mini=2264).items():
    assign(22,label,sel)
for label,sel in dict(power=816,ac_in=eight(1687),fan=[597,665],usb_b=[531,533],usb_a=[2182,2183],main_xlr_l=[2141,2142],main_xlr_r=[2154,2155],stereo_mono=eight(2391),main_rca_l=1029,main_rca_r=1030,booth_l=1642,booth_r=1641,line_phono_4=eight(2431),ch4_rca_l=1020,ch4_rca_r=1021,ch3_rca_l=1019,ch3_rca_r=1022,ground=range(2365,2382),line_phono_3=eight(2439),mic2_in=969,mic1_in=970).items():
    assign(23,label,sel)
assert len(out)==191
args.out.mkdir(parents=True,exist_ok=True)
def save(name,o):
    (args.out/name).write_text(json.dumps(o,indent=2,sort_keys=True)+'\n')
save('measurements.json',out)
print('H',H,'deck width',L.width*A,'mixer width',(cx(19,1405)-cx(19,1401))*B, 'jog dia',paths[6][4694].width*A)
if args.compare:
    d=json.loads(args.compare.read_text())
    old={c['id']:c for p in ['top','front','rear'] for c in d[p+'_panel']['controls']}
    assert old.keys()==out.keys(),set(old)^set(out)
    delta={k:round(math.hypot(*(v-old[k][axis] for axis,v in loc.items())),3) for k,loc in out.items()}
    for name in ('deck_left','deck_right','mixer','front','rear'):
        rows={k:v for k,v in delta.items() if k.startswith(name+'.') and not k.startswith('mixer.fader_ch')}
        print(name,len(rows), 'mean', round(statistics.mean(rows.values()),3),'median', round(statistics.median(rows.values()),3),'max',max(rows.values()))
    for k in sorted(delta,key=delta.get,reverse=True)[:15]:print(k,delta[k],out[k],{axis:old[k][axis] for axis in out[k]})
# Slot extents are not fader travel. Keep the visible channel slot interval and
# the marked ranges separate. The hidden upper channel stop is not extrapolated.
def depth(p,path): return round(to_mm(p,0,cy(p,path))[1],3)
def xpos(p,path): return round(to_mm(p,cx(p,path),0)[0],3)
other={
  'platter_diameter': round(paths[6][4694].width*A,3),
  'pad_display_bezel': [round(v*A,3) for v in [outline(6,eight(3468)).width,outline(6,eight(3468)).height]],
  'deck_width': round(L.width*A,3),
  'mixer_seam_y': depth(19,1399),
  'mixer_lip_y': depth(19,2717),
  'deck_pitch_ink_y': [depth(6,i) for i in [316,290]],
  'deck_pitch_slot_y': [depth(6,i) for i in [3758,3749]],
  'channel_ink_y': [depth(19,i) for i in [8387,8385]],
  'channel_visible_slot_y': [round(to_mm(19,0,v)[1],3) for v in (paths[19][8611].y0,paths[19][8611].y1)],
  'crossfader_ink_x': [xpos(19,i) for i in [819,839]],
  'crossfader_visible_slot_x': [round(to_mm(19,u,0)[0],3) for u in (paths[19][2701].x0,paths[19][2702].x1)],
}
save('measured_details.json',other)

# Widths describe the selected outlines. Some are bezels or switches with
# adjacent features. Only vetted profile classes are used by common.py.
save('outlines.json',widths)
save('record.json',dict(outer=other['platter_diameter']/2,
    crown=round(A*paths[6][4049].width/2,3),
    shoulder=round(A*paths[6][4084].width/2,3),
    tracks=[round(A*paths[6][i].width/2,3) for i in range(4051,4078)]))
