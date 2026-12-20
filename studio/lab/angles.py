"""Multi-view inspection of assembled release GLBs. Source units are metres.
Each camera's exact orthographic transform is retained for per-part crops.
"""
from pathlib import Path
import bpy,os,sys,json,hashlib,math,time
from mathutils import Vector
site=Path(os.environ['OUT'])/'BuilderV3'
out=site/'angles'
out.mkdir(exist_ok=True)
views={'top':(0,0,1),'front':(0,-1,0),'right':(1,0,0),'rear':(0,1,0),'left':(-1,0,0),'bottom':(0,0,-1),
       'front-left':(-.76,-1,.86),'front-right':(.76,-1,.86),'rear-right':(.76,1,.86),'rear-left':(-.76,1,.86)}
def shoot(src,slug):
    directory=out/slug
    directory.mkdir(exist_ok=True)
    checkpoint=directory/'views.json'
    fingerprint=hashlib.sha256(src.read_bytes()).hexdigest()
    optics=os.getenv('OPTICS')=='1'
    cfg={'sha256':fingerprint,'width':int(os.getenv('WIDTH',2220)),'samples':int(os.getenv('SAMPLES',16 if optics else 4)),'rig':3 if optics else 1}
    known=json.loads(checkpoint.read_text()) if checkpoint.exists() else {}
    ready=known.get('views',{}) if known.get('source')==cfg else {}
    pending=[k for k in views if not (ready.get(k) and (directory/(k+'.jpg')).is_file())]
    if not pending:return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(src))
    scene=bpy.context.scene
    bpy.context.view_layer.update()
    world=bpy.data.worlds.new('Soft white sweep')
    scene.world=world
    world.use_nodes=True
    world.node_tree.nodes['Background'].inputs['Color'].default_value=(.61,.63,.68,1)
    # Put the softboxes outside the strongest platter reflection in the diagonal shots.
    key=(-.52,-.23,1.55) if optics else (-.67,-.52,1.3)
    fill=(.26,1.10,.86) if optics else (.9,.75,.61)
    for pos,size,energy,col in [(key,(.88,.46),12,(1,.96,.91)),(fill,(.27,.78),9,(.77,.85,1)),((-.4,1,.24),(.87,.19),6,(.88,.93,1)),((.3,-.88,.31),(.9,.17),4,(.88,.93,1)),((-.16,-.3,-.9),(.83,.36),8,(1,.98,.98))]:
        l=bpy.data.lights.new('Softbox','AREA')
        if optics:l.specular_factor=.5
        l.energy=energy;l.shape='RECTANGLE';l.color=col;l.size,l.size_y=size
        o=bpy.data.objects.new('Stand',l);scene.collection.objects.link(o)
        o.location=pos;o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
    data=bpy.data.cameras.new('Quantified camera');data.type='ORTHO';data.clip_start=.01;data.clip_end=10
    eye=bpy.data.objects.new('Inspection',data);scene.collection.objects.link(eye);scene.camera=eye
    corners=[o.matrix_world@Vector(q) for o in scene.objects if o.type=='MESH' for q in o.bound_box]
    r=scene.render
    r.engine='CYCLES';r.threads_mode='FIXED';r.threads=int(os.getenv('THREADS',6))
    if os.environ.get("METAL")=="1":
        prefs=bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type="METAL"
        prefs.refresh_devices()
        for gpu in prefs.devices:
            gpu.use=gpu.type=="METAL"
        if any(g.use for g in prefs.devices):
            scene.cycles.device="GPU"
    scene.cycles.samples=cfg['samples'];scene.cycles.max_bounces=2;scene.cycles.use_denoising=True
    if optics:
        scene.cycles.max_bounces=5
        scene.cycles.transmission_bounces=4
    r.use_persistent_data=True
    r.resolution_percentage=100
    r.image_settings.file_format='JPEG';r.image_settings.quality=94
    scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
    for name in pending:
        t=time.monotonic()
        direction=Vector(views[name]).normalized()
        m=(-direction).to_track_quat('-Z','Y')
        if name in ['top','bottom']:
            from mathutils import Quaternion
            m=Quaternion((1,0,0),0 if name=='top' else math.pi)
        eye.rotation_euler=m.to_euler()
        pts=[m.inverted()@p for p in corners]
        lo=Vector([min(p[i] for p in pts) for i in range(3)])
        hi=Vector([max(p[i] for p in pts) for i in range(3)])
        size=hi-lo
        eye.location=m@((lo+hi)*.5+Vector((0,0,3)))
        data.ortho_scale=span=max(size.x,size.y)*1.052
        w=cfg['width']*(1.45 if name=='top' else .67 if name=='bottom' else 1)
        r.resolution_x=max(1,round(w*size.x/max(size.x,size.y)))
        r.resolution_y=max(1,round(w*size.y/max(size.x,size.y)))
        bpy.context.view_layer.update()
        r.filepath=str(directory/(name+'.jpg'))
        bpy.ops.render.render(write_still=True)
        ready[name]={'width':r.resolution_x,'height':r.resolution_y,'span':span,'worldToCamera':[list(row) for row in eye.matrix_world.inverted()]}
        if hashlib.sha256(src.read_bytes()).hexdigest()!=fingerprint:raise RuntimeError('Model changed during render. Repeat '+slug)
        tmp=checkpoint.with_suffix('.tmp')
        tmp.write_text(json.dumps({'source':cfg,'views':ready}))
        tmp.replace(checkpoint)
        print('VIEW',slug,name,round(time.monotonic()-t,2),flush=True)
sources={p.stem:p for folder in ['models','examples'] for p in (site/folder).glob('*.glb') if p.stem!='rig-layers'}
for slug in sys.argv[1:] or sorted(sources):
    shoot(sources[slug],slug)
