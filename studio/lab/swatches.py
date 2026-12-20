"""Photograph every shipped part in isolation, using the shipped transforms."""
import sys,json,math,os
from pathlib import Path
import bpy
from mathutils import Vector,Matrix
site=Path(os.environ['OUT'])/'BuilderV3'
out=Path(os.environ['SCR'])/'parts'
out.mkdir(parents=True,exist_ok=True)
catalog=json.loads((site/'catalog.json').read_text())
def render(model):
    dev=model['id']
    f=site/'models'/(dev+'.glb')
    if not f.exists():return
    output=out/(dev+'.png')
    if output.exists() and output.stat().st_mtime>f.stat().st_mtime and not os.getenv('FRESH'):return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(f))
    sc=bpy.context.scene
    bpy.context.view_layer.update()
    groups=[]
    for p in model['parts']:
        host=bpy.data.objects[p['id']]
        children=[o for o in [host,*host.children_recursive] if o.type=='MESH']
        if not children:raise ValueError(p['id'])
        groups.append((p,children))
    for o in sc.objects:o.hide_render=True
    cols=10
    rows=math.ceil(len(groups)/cols)
    w,h=176,136
    for i,(p,children) in enumerate(groups):
        turn={'top':0,'front':0,'rear':180,'left':90,'right':-90}[p['face']]
        pitch=-34 if p['face']=='top' else -70
        view=Matrix.Rotation(math.radians(pitch),4,'X') @ Matrix.Rotation(math.radians(turn-17),4,'Z')
        meshes=[(o,view @ o.matrix_world) for o in children]
        pts=[m @ Vector(c) for o,m in meshes for c in o.bound_box]
        lower=Vector([min(q[k] for q in pts) for k in range(3)])
        upper=Vector([max(q[k] for q in pts) for k in range(3)])
        size=upper-lower
        fit=.84/max(size.x/w,size.y/h)
        target=Vector(((i%cols+.5-cols/2)*w,(rows/2-i//cols-.5)*h,0))
        mat=Matrix.Translation(target) @ Matrix.Scale(fit,4) @ Matrix.Translation(-.5*(lower+upper))
        for o,m in meshes:
            o.hide_render=False
            o.parent=None
            o.matrix_world=mat @ m
    sc.world=bpy.data.worlds.new('Studio')
    sc.world.use_nodes=True
    sc.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.47,.5,.56,1)
    for xyz,wid,hei,en,col in [
        ((-1100,-1300,2100),2300,1200,42000000,(1,.97,.93)),
        ((1200,1700,1000),1500,610,26000000,(.93,.94,1)),
        ((-1250,2410,30),2200,390,24000000,(.96,.97,1))]:
        data=bpy.data.lights.new('Panel','AREA')
        data.energy=en;data.color=col;data.shape='RECTANGLE';data.size=wid;data.size_y=hei
        light=bpy.data.objects.new('Card',data);sc.collection.objects.link(light)
        light.location=xyz;light.rotation_euler=(-light.location).to_track_quat('-Z','Y').to_euler()
    cam=bpy.data.cameras.new('Part camera')
    cam.type='ORTHO';cam.ortho_scale=max(cols*w,rows*h);cam.clip_end=6000
    eye=bpy.data.objects.new('Part lens',cam);sc.collection.objects.link(eye);sc.camera=eye;eye.location=(0,0,3000)
    sc.render.engine='CYCLES';sc.cycles.samples=int(os.environ.get('SAMPLES',6));sc.cycles.use_denoising=True
    sc.cycles.max_bounces=4;sc.render.threads_mode='FIXED';sc.render.threads=5
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=.49
    sc.render.film_transparent=True
    sc.render.resolution_percentage=100;sc.render.resolution_x=cols*w;sc.render.resolution_y=rows*h
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
    sc.render.filepath=str(output)
    bpy.ops.render.render(write_still=True)
    print(dev,len(groups),'parts',flush=True)
by_id={m['id']:m for m in catalog['devices']}
for slug in sys.argv[1:] or list(by_id):
    render(by_id[slug])
