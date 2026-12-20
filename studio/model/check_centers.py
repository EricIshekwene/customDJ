"""Check projected pad and key centers against a second, independent Rane top image.
Usage: python check_centers.py raw/photos-official/rane-top-b760c8.jpg --input measurements.json
Requires opencv-python-headless and numpy. No measured data from the old layout is used.
"""
import argparse,json,math
from pathlib import Path
import numpy as np,cv2
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('image',type=Path)
ap.add_argument('--input',type=Path,default=Path('measurements.json'))
args=ap.parse_args()
im=cv2.imread(str(args.image))
gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
assert gray.shape==(803,1648)
# Use median shell edges. Do not optimize a pose against the controls.
row_edges=[np.where(gray[y]<100)[0][[0,-1]] for y in range(40,720)]
col_edges=[np.where(gray[:,x]<100)[0][[0,-1]] for x in range(330,590)]
left,right=np.median(row_edges,axis=0)+[-.5,.5]
back,front=np.median(col_edges,axis=0)+[-.5,.5]
sx=(right-left)/783.3
sy=(front-back)/376.9
print('Shell bounds:',left,back,right,front)
mx=im.max(axis=-1)
mask=((mx>177)&((im.min(axis=-1)>145)|((mx-im.min(axis=-1))>53))).astype(np.uint8)
mask=cv2.morphologyEx(mask,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
_,_,stats,centers=cv2.connectedComponentsWithStats(mask)
pred=[]
deck='beat_jump_back beat_jump_fwd slip censor back stem_split deck_layer_a deck_layer_b range shift pad_mode_1 pad_mode_2 pad_mode_3 pad_mode_4 param_left param_right pitch_bend_minus pitch_bend_plus key_down key_up loop_on loop_half loop_double acapella instrumental pad_1 pad_2 pad_3 pad_4 pad_5 pad_6 pad_7 pad_8'
mixer='mic1_on quantize sampler_to_ch4 chfx_sel_1 chfx_sel_2 chfx_sel_3 chfx_sel_4 main_fx_1 main_fx_2 main_fx_3 main_fx_4 main_fx_5 main_fx_6 fx_assign_ch1 fx_assign_ch2 fx_assign_ch3 fx_assign_ch4 hw_sw_fx tap cue_ch3 cue_ch1 cue_ch2 cue_ch4'
layout=json.loads(args.input.read_text())
seen=set()
for group,names in [('deck_left',deck),('deck_right',deck),('mixer',mixer)]:
    for name in names.split():
        id=group+'.'+name
        loc=layout[id]
        pt=[left+loc['x']*sx,back+loc['y']*sy]
        viable=[i for i,(_,_,w,h,area) in enumerate(stats) if 15<=w<=70 and 9<=h<=48 and area>=.42*w*h and area>=140]
        idx=min(viable,key=lambda j:math.dist(centers[j],pt))
        dx,dy=centers[idx]-pt
        if math.hypot(dx,dy)>8 or idx in seen:
            print('No unique bright key within 8px:',id)
            continue
        seen.add(idx)
        pred.append(dict(name=id,dx=round(float(dx),3),dy=round(float(dy),3),error_px=round(math.hypot(dx,dy),3)))
for group in ('deck_left','deck_right','mixer',''):
    vals=[e for e in pred if e['name'].startswith(group)]
    errors=np.array([e['error_px'] for e in vals])
    print(group or 'all',len(vals),'mean, median, p95, maximum px',np.round([errors.mean(),np.median(errors),np.quantile(errors,.95),errors.max()],3),'mean mm',round(np.mean([math.hypot(e['dx']/sx,e['dy']/sy) for e in vals]),3))
print('largest discrepancies',sorted(pred,key=lambda e:-e['error_px'])[:4])
