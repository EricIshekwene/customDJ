"""Build the offline master and its articulated browser twin from the same parts."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from common import *
import bpy, numpy as np
from math import pi,sin,cos,tau
from mathutils import Vector
import mechanics as M
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=.001
scene.unit_settings.length_unit='MILLIMETERS'
def holder(n,p=None,xyz=(0,0,0),mesh=None):
    o=bpy.data.objects.new(n,mesh)
    scene.collection.objects.link(o)
    o.location=xyz;o.parent=p
    if mesh is None:o.empty_display_size=2
    return o
def mat(n,color='ffffff',r=.5,m=.0,glow=0,image=None,grain=False):
    if n in bpy.data.materials:return bpy.data.materials[n]
    a=bpy.data.materials.new(n);a.use_nodes=True
    tree=a.node_tree;p=tree.nodes.get('Principled BSDF')
    a.diffuse_color=M._linear(color.strip('#'))
    p.inputs['Base Color'].default_value=a.diffuse_color
    p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
    if image:
        tex=tree.nodes.new('ShaderNodeTexImage')
        tex.image=bpy.data.images.load(str(out/(image+'.png')),check_existing=True)
        tex.extension='EXTEND';tex.location=(-700,370)
        tree.links.new(tex.outputs['Color'],p.inputs['Base Color'])
    if glow:
        if image:tree.links.new(tex.outputs['Color'],p.inputs['Emission Color'])
        else:p.inputs['Emission Color'].default_value=a.diffuse_color
        p.inputs['Emission Strength'].default_value=glow
    if grain:
        noise=tree.nodes.new('ShaderNodeTexNoise');noise.location=(-790,-480)
        q=tree.nodes.new('ShaderNodeTexCoord');q.location=(-1000,-480)
        tree.links.new(q.outputs['Object'],noise.inputs['Vector'])
        noise.inputs['Scale'].default_value=5.4;noise.inputs['Detail'].default_value=3
        bump=tree.nodes.new('ShaderNodeBump');bump.location=(-476,-480)
        bump.inputs['Strength'].default_value=.27;bump.inputs['Distance'].default_value=.041
        tree.links.new(noise.outputs['Fac'],bump.inputs['Height']);tree.links.new(bump.outputs['Normal'],p.inputs['Normal'])
    return a
black=mat('Anodized graphite','191a1e',.48,.31)
recess=mat('Shadow well','06070a',.88)
shell=mat('Cast end rails','212228',.5,.18,grain=True)
rubber=mat('Moulded TPE','131419',.73)
steel=mat('Satin steel','d0d4dc',.26,.87)
nickel=mat('Jack sleeve','bcc1c5',.19,.92)
brass=mat('Gold contact','d1a65c',.25,.8)
poly=mat('Black PBT','111217',.38)
ice=mat('Ivory','eceef3',.4)
led=mat('Cobalt','357efa',.29,.07,.46)
def uvMap(mesh,func):
    uv=mesh.uv_layers.new(name='UVMap')
    pts=[func(v.co) for v in mesh.vertices]
    for l in mesh.loops:uv.data[l.index].uv=pts[l.vertex_index]
def flat(w,d):return lambda p:(p.x/w+.5,p.y/d+.5)
cache={}
def make(n,p,loc,key,fn,uv=None):
    if key not in cache:
        mesh=fn().mesh(n)
        if uv:uvMap(mesh,uv)
        cache[key]=mesh
    return holder(n,p,loc,cache[key])
def box(p,x,y,z,w,d,h,a,r=.55,b=.18,n='Housing',uv=False):
    r=min(w*.498,d*.498,r);b=min(b,h*.42,r*.85)
    def geom():
        g=M._Part()
        g.mould([(w-.12,d-.12,0),(w,d,h-b),(w-b*.48,d-b*.48,h-.32*b),(w-2*b,d-2*b,h)],a,r)
        return g
    return make(n,p,(x,y,z),(w,d,h,a.name,r,b,uv),geom,flat(w-2*b,d-2*b) if uv else None)
def cyl(p,x,y,z,r,h,a,b=.16,N=48,n='Ferrule'):
    b=min(b,h*.44,r*.36)
    def geom():
        g=M._Part()
        g.turn([(r-b,0),(r,b),(r,h-b),(r-.27*b,h-.25*b),(r-b,h)],a,n=N,seal=True)
        return g
    return make(n,p,(x,y,z),('c',r,h,a.name,b,N),geom)
def tube(p,x,y,z,ri,ro,h,a,N=52,n='Sleeve'):
    f=min((ro-ri)*.28,.2,h*.4)
    def geom():
        g=M._Part()
        g.turn([(ro-f,0),(ro,f),(ro,h-f),(ro-f,h),(ri+f,h),(ri,h-f),(ri,0)],a,n=N,ring=True)
        return g
    return make(n,p,(x,y,z),('t',ri,ro,h,a.name,N),geom)
def screw(p,x,y,z,r=2.85):
    g=holder('Cross recess screw',p,(x,y,z))
    cyl(g,0,0,-1,r+.22,1,recess)
    tube(g,0,0,-.2,r-.45,r,.32,black)
    cyl(g,0,0,-.2,r-.52,.43,poly)
    for t in [0,1]:box(g,0,0,.234,r,.64,.035,recess,.13).rotation_euler.z=t*pi/2+.4
def screen(p,name,tex,w,d,z):
    a=mat('Glass '+tex,r=.21,m=.14,glow=.55,image=tex)
    return box(p,0,0,z,w,d,.28,a,.68,.11,name,True)
main=holder('Twin drive')
case=holder('Enclosure',main)
zones={s:holder(s,main) for s in ['deck_left','mixer','deck_right','rear','front']}
cad=np.load(out/'case.npz')
for key in cad.files:
    if not key.endswith('_v'):continue
    n=key[:-2];mesh=bpy.data.meshes.new(n)
    mesh.from_pydata(cad[key].tolist(),[],cad[n+'_i'].tolist());mesh.update()
    zone=case
    a=shell
    if n.startswith('Panel'):
        zone=zones[{'PanelLeft':'deck_left','PanelRight':'deck_right'}.get(n,'mixer')]
        a=mat('Silkscreen • '+n,r=.52,m=.19,image='Surface',grain=True)
        uvMap(mesh,lambda p:(p.x/W+.5,(p.y+D/2+7.5)/(D+7.5)))
    elif n[:4] in ('Rear','Fron'):
        name=n[:-1];a=mat('Silkscreen • '+name,r=.52,m=.19,image=name,grain=True)
        uvMap(mesh,lambda p:((1 if name=='Front' else -1)*p.x/W+.5,(p.z-23.3)/65))
    mesh.materials.append(a)
    holder(n,zone,mesh=mesh)
# The backer is recessed below the machined panels, visible through the slots.
box(case,0,0,83,W-10,D-8,3.9,recess,2)
for x in [-330.15,330.15]:
    for y in [-133.55,135.95]:
        cyl(case,x,y,0,33.5,1.2,rubber)
        cyl(case,x,y,1,34.5,21,rubber,.7,96)
        tube(case,x,y,19,30,34.7,4.4,black)
        for r in [10,16,23,29]:tube(case,x,y,0,r,r+.65,.45,poly)
for s in [-1,1]:
    for y in [-181,-55,55,181]:
        boss=holder('Side fastener',case,(s*W/2,y,78));boss.rotation_euler.y=s*pi/2;screw(boss,0,0,0)
box(case,0,-D/2-3.3,63.4,176,8.0,24.6,black,2.6)
for x,y in screws:screw(zones['mixer'],x-W/2,D/2-y,H)
def create_top(c):
    n,t=c['id'],c['type']
    x,y=c['x'],c['y']
    if 'slot' in c:
        s=c['slot'];y=s.get('y',(s.get('y0',0)+s.get('y1',0))*.5)
    p=holder(n,zones[c['section']],(x-W/2,D/2-y,H))
    p['role']=t
    kind=c['style'];h=c.get('h',2)
    if t=='jog_wheel':
        cyl(p,0,0,-3.55,109.92,3,recess,.25,196)
        if hasattr(M,'platter'):M.platter(p,'L' if x<400 else 'R')
    elif t in ('knob','encoder','rotary_switch'):
        k='eq' if 'white' in kind else 'gain' if 'grey' in kind else 'depth' if 'depth' in n else 'micfx' if 'mic1_fx' in n else 'fx' if 'fx_led' in kind else 'browse' if 'large' in kind else 'selector' if t=='rotary_switch' else 'encoder' if t=='encoder' else 'small'
        M.knob(p,k,c['dia'],h)
        if k=='selector':p.rotation_euler.z=.28
    elif 'slot' in c:
        k='cross' if t=='crossfader' else 'pitch' if t=='pitch_fader' else 'channel'
        M.fader(p,k)
        if k=='channel':p.location.y+=20 if n[-1] in '12' else -20
    elif t in ('button','performance_pad'):
        w,d=c['w'],c['d'];r=c.get('corner_r',1.3)
        ispad=t=='performance_pad'
        col=c['photo_color'] if ispad else c['light']
        a=mat('Diffuser '+col,col,.43,0,.21)
        box(p,0,0,-2.98,w,d,h+2.86,a,r,.45,'Silicone')
        tex='pad'+str(int(n[-1])-1) if ispad else n.split('.')[-1] if c.get('cap_text') or n.endswith(('acapella','instrumental')) else None
        if tex:
            off=3.85 if c.get('cap_text') else .75
            b=mat('Key • '+tex,r=.47,glow=.32 if ispad else .1,image=tex)
            box(p,0,0,h-.16,w-off,d-off,.22,b,1.1,.06,'Inlay',True)
    elif t=='led_meter':
        for j,xx in enumerate([-3.03,3.03] if c['w']>6 else [0]):
            for i in range(8):
                a=mat('Meter '+str(i),'292b32',.32,0,0)
                cyl(p,xx,(i-3.5)*5,-2.9,1.27,3.05,a,.22,24,'LED.'+n+'.'+str(j)+'.'+str(i))
    elif t=='paddle_lever':
        box(p,0,0,-3.7,33.5,33.4,1.3,poly,1.45)
        box(p,0,0,-2.5,26,23,1.2,recess,1.5)
        box(p,0,0,-1.6,25,12,5,poly,2.1,1)
        box(p,0,0,3,23.6,9.1,8,black,1.8,.8)
        box(p,0,0,10.6,22.5,8.3,1.4,steel,1.6,.53)
        box(p,0,0,12,16,1.4,.15,led,.69)
    elif t=='display':
        wide='strip' in kind
        box(p,0,0,-2.8,c['w'],c['d'],3.15,poly,1.2,.3)
        screen(p,('OLED.L' if x<350 else 'OLED.R') if wide else 'OLED.FX','Pads' if wide else 'Effect',c['w']-.9,c['d']-.8,.34)
    elif t=='switch':
        box(p,0,0,-2.7,c['w'],c['d'],3.2,recess)
        cyl(p,0,1,.2,1.8,h,steel)
    elif t=='joystick':
        cyl(p,0,0,-1,5,2,black);cyl(p,0,0,1,1.6,6,steel);cyl(p,0,0,7,3.6,5,poly,.65)
    else:raise ValueError(t)
for c in top:create_top(c)
def facepiece(c,back):
    n,t,s=c['id'],c['type'],c['style']
    p=holder(n,zones[c['surface']],(c['x']-W/2,(1 if back else -1)*D/2,c['z']))
    p.rotation_euler=(pi/2,0,pi if back else 0)
    if t=='knob':
        if 'tension' in n:
            p.location.y-=7.29;cyl(p,0,0,-.1,6.4,1,poly)
            cyl(p,0,0,1,5.4,5,steel)
            for i in range(36):cyl(p,5.35*cos(i*tau/36),5.35*sin(i*tau/36),1,.2,4.8,nickel,.04,8)
        else:
            tube(p,0,0,-.25,5.12,7.63,1.05,poly,72)
            M.knob(p,'small',c['dia'],12)
    elif t=='switch':
        box(p,0,0,-3,c['w']+.4,c['hgt']+.4,3.1,recess)
        if 'bat' in s:
            cyl(p,0,0,0,3.1,1.4,steel,.25,6)
            cyl(p,0,0,1,1.4,8,nickel)
        else:
            box(p,0,0,0,3.9,5.6,3,poly)
            if not back:box(p,0,0,3,1,4,.16,ice)
    elif n=='front.phones_mini':
        cyl(p,0,0,-3,3.65,3,recess)
        tube(p,0,0,-.5,1.79,3.65,.96,black,52)
        tube(p,0,0,-.9,1.68,2.19,1.47,nickel,52)
    elif s.startswith('jack'):
        r=c['dia']/2
        cyl(p,0,0,-4,r,4,recess)
        tube(p,0,0,0,r*.54,r,2.2,nickel,6)
        tube(p,0,0,0,r*.415,r*.69,3.4,steel)
        tube(p,0,0,.25,r*.4,r*.44,1.9,poly)
    elif s.startswith('rca'):
        cyl(p,0,0,-2,5.3,4,black)
        tube(p,0,0,2,3.81,4.45,8,nickel)
        tube(p,0,0,2,1.7,3.9,7.85,ice if 'white' in s else mat('RCA hot','af1e2c'))
        cyl(p,0,0,2,1.7,4,recess)
    elif 'xlr' in s or 'combo' in s:
        male='xlr' in s
        tube(p,0,0,0,10,12.45,2.1,black)
        tube(p,0,0,1,9.65,11.2,2,poly)
        cyl(p,0,0,-4,11.5,1 if male else 5,recess if male else shell)
        if not male:cyl(p,0,0,1,3.7,.14,recess)
        for x,y in [(-4.6,1.5),(4.6,1.5),(0,-4.8)]:
            if male:cyl(p,x,y,-3,.88,6.5,brass)
            else:cyl(p,x,y,1,1.75,.3,recess)
        for a in [-10,10]:screw(p,a,-a,0,2.55)
    elif 'fan' in s:
        cyl(p,0,0,-5,20,2,recess)
        cyl(p,0,0,-2,8.8,2.45,shell)
        for r in [11.1,14.25,17.4,20.5]:tube(p,0,0,-1,r-1.68,r,1.65,shell,72)
        for i in [0,1]:box(p,0,0,-1,40,1.9,1.7,shell).rotation_euler.z=i*pi/2
        for x in [-16,16]:
            for y in [-16,16]:screw(p,x,y,.22,3.2)
    elif 'usb' in s:
        box(p,0,0,-3,12.4,11.4,4,steel)
        box(p,0,0,1,11,10,.14,recess)
        box(p,0,0,1.1,7,5,.62,mat('USB insert','ef783a'))
        for i in [-1,1]:box(p,2*i,0,1.73,.65,5,.08,brass)
    elif 'iec' in s:
        box(p,0,0,0,33,22.1,1.3,black,3.7)
        box(p,0,0,1.34,24,16,.12,recess,2)
        for i in [-1,0,1]:box(p,i*6,4 if not i else -3,1.46,1.8,4,1.05,nickel)
        for x in [-19,19]:screw(p,x,0,0)
    else:
        r=c['dia']/2;cyl(p,0,0,-1,r+.74,2,black)
        tube(p,0,0,.8,r*.72,r,c['protrude'],nickel)
        cyl(p,0,0,.9,r*.65,c['protrude'],steel)
for k in ['front','rear']:
    for c in data[k+'_panel']['controls']:facepiece(c,k=='rear')
for o in bpy.context.scene.objects:
    if o.type=='MESH' and not o.data.polygons:raise RuntimeError(o.name)
bpy.context.view_layer.update()
print('Exporting',len(scene.objects),'objects')
bpy.ops.export_scene.gltf(filepath=str(out/'Twin.glb'),export_format='GLB',export_yup=True,export_extras=True,export_cameras=False,export_lights=False,export_image_format='AUTO')
def aim(o,point):
    o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
world=bpy.data.worlds.new('Soft studio');scene.world=world;world.use_nodes=True
world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.21,.22,.27,1)
for i,(xyz,w,d,energy,color) in enumerate([
    ((-365,-505,960),960,400,6800000,(1,.973,.949)),
    ((250,680,735),1050,160,5600000,(.8,.89,1)),
    ((920,-175,500),495,520,3800000,(1,1,1)),
    ((-900,230,410),103,680,3500000,(.91,.94,1)),
    ((0,-930,215),790,160,1400000,(.88,.94,1))]):
    l=bpy.data.lights.new('Softbox '+str(i),'AREA');l.energy=energy;l.color=color;l.shape='RECTANGLE';l.size=w;l.size_y=d
    aim(holder(l.name,xyz=xyz,mesh=l),(0,0,70))
floor=box(None,0,0,-6,11000,11000,6,mat('Studio seamless','bac0c9',.82),r=2,n='Backdrop')
cam=bpy.data.cameras.new('Studio 65mm');cam.lens=65;cam.clip_start=1;cam.clip_end=50000
obj=holder('Camera',xyz=(640,-1240,1100),mesh=cam);aim(obj,(0,0,34));scene.camera=obj
scene.render.engine='CYCLES';scene.cycles.samples=24
scene.cycles.use_denoising=True;scene.cycles.max_bounces=5
scene.render.resolution_x=2000;scene.render.resolution_y=1240;scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - Medium High Contrast'
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Twin.blend'),compress=True)
