"""Parametric machined enclosure. Centre on the desk, +Y away from operator. mm."""
from common import *
import cadquery as cq,numpy as np
from math import pi
asm=cq.Assembly(name='ControlSurface')
arrays={}
def block(x,y,z,w,d,h,r=0,axis='Z'):
    a=cq.Workplane().box(w,d,h)
    if r:a=a.edges('|'+axis).fillet(r)
    return a.translate((x,y,z))
def drill(x,y,r):
    return cq.Solid.makeCylinder(r,9,(x-W/2,D/2-y,H-5))
def pocket(x,y,w,d,r):
    return block(x-W/2,D/2-y,H,w,d,12,min(r,w*.49,d*.49)).val()
def finish(n,a):
    s=a.val() if hasattr(a,'val') else a
    assert s.isValid() and s.Volume()>0,n
    asm.add(s,name=n)
    verts,faces=s.tessellate(.06,.24)
    arrays[n+'_v']=np.array([v.toTuple() for v in verts],dtype='f')
    arrays[n+'_i']=np.array(faces,dtype='i')
    print(n,len(faces),flush=True)
for section,x0,x1,y0,y1 in [('Left',0,278.25,0,D),('Right',504.81,W,0,D),('Mixer',278.25,504.81,0,232.9),('Faders',278.25,504.81,232.9,D)]:
    u,v=x0+.21,x1-.21
    path=[(u,y0+.2),(v,y0+.2),(v,y1-.2)]
    if section=='Faders':path.extend([(487.6,D-.2),(479.01,D+7.4),(304.05,D+7.4),(295.45,D-.2)])
    path.append((u,y1-.2))
    a=cq.Workplane('XY',origin=(0,0,H-2.45)).polyline([(x-W/2,D/2-y) for x,y in path]).close().extrude(2.45)
    a=a.edges('|Z').fillet(.7).edges('>Z').fillet(.24)
    tools=[]
    for c in top:
        x,y,t=c['x'],c['y'],c['type']
        if not (x0<x<x1 and y0<y<y1):continue
        if t=='jog_wheel':tools.append(drill(x,y,110))
        elif 'slot' in c:
            s=c['slot']
            if t=='crossfader':tools.append(pocket(x,y,53.05,3.15,1.57))
            else:tools.append(pocket(x,(s['y0']+s['y1'])/2,3.15,s['y1']-s['y0'],1.57))
        elif t=='led_meter':
            for dx in ([-3,3] if c['w']>6 else [0]):
                for i in range(8):tools.append(drill(x+dx,y+5*(i-3.5),1.38))
        elif t=='paddle_lever':tools.append(pocket(x,y,33.7,33.6,1.4))
        elif 'dia' in c:tools.append(drill(x,y,min(4.3,c['dia']/2)))
        else:tools.append(pocket(x,y,c['w']+.74,c['d']+.74,c.get('corner_r',1)+.32))
    if section=='Faders':
        for x,y in screws:tools.append(drill(x,y,2.98))
    s=a.val().cut(*tools)
    finish('Panel'+section,s)
finish('Pan',block(0,0,25,W-6,D-6,3.4,3).edges('#Z').fillet(.5))
for side,k in [('Left',-1),('Right',1)]:
    x=k*(W/2-3.3)
    rail=block(x,0,55.7,6.6,D-1,64.6,1.3,'X').edges('|Y').fillet(.8)
    for j in [-1,1]:
        for z in [39,52.6,66.2]:
            tool=block(k*W/2,j*118,z,3.6,117,4,1.95,'X')
            rail=rail.cut(tool)
    finish('Rail'+side,rail)
    b=block(k*(W/2-11.4),-D/2-5.65,55.75,15,17.5,64,3.5).edges('>Z').chamfer(1.65).edges('<Z').fillet(1)
    finish('Bumper'+side,b)
for panel,k in [('front',-1),('rear',1)]:
    for i,(u,v) in enumerate([(6.6,278.25),(278.25,504.81),(504.81,W-6.6)]):
        a=block((u+v-W)/2,k*(D/2-1.8),55.75,v-u-.42,3.6,64.5,.66,'Y')
        a=a.edges('|X').fillet(.3)
        for c in data[panel+'_panel']['controls']:
            if not u<c['x']<v:continue
            x=c['x']-W/2
            if c.get('dia'):
                a=a.cut(cq.Solid.makeCylinder(c['dia']*.46,12,(x,k*D/2-6,c['z']),(0,1,0)))
            else:
                a=a.cut(block(x,k*D/2,c['z'],c['w']+.4,14,c['hgt']+.4,.74,'Y'))
        finish(panel.title()+str(i),a)
np.savez_compressed(out/'case.npz',**arrays)
asm.export(str(out/'Enclosure.step'))
(out/'layout.json').write_text(json.dumps(data))
