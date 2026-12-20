"""Blender renders from the browser exporter. Models must use glTF metres."""
import sys,os,math
from pathlib import Path
import bpy
from mathutils import Vector
site=Path(os.environ['OUT'])/'BuilderV3'
def look(o,point):
    o.rotation_euler=(Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
def proof(slug,phase):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    file=site/'examples'/(slug+'.glb')
    bpy.ops.import_scene.gltf(filepath=str(file))
    scene=bpy.context.scene
    bpy.context.view_layer.update()
    unbuilt=phase in ('shell','surface')
    for o in scene.objects:
        if unbuilt:
            if o.get('slot'):o.hide_render=True
            if phase=='shell' and (o.name=='Machined panel' or o.name.startswith('Display mount')):o.hide_render=True
    if unbuilt:
        for o in scene.objects:
            if any(a.hide_render for a in parents(o)):o.hide_render=True
    scene.world=bpy.data.worlds.new('Warm room')
    scene.world.use_nodes=True
    scene.world.node_tree.nodes.get('Background').inputs['Color'].default_value=(.34,.37,.46,1)
    for pos,size,energy,col in [((-.67,-.52,1.3),(.94,.46),11,(1,.96,.91)),((.9,.75,.61),(.27,.78),7,(.77,.85,1)),((-.4,1,.24),(.87,.19),4,(.98,.98,1)),((.3,-.88,.31),(.9,.17),3,(.88,.93,1))]:
        l=bpy.data.lights.new('Softbox','AREA')
        l.energy=energy;l.shape='RECTANGLE';l.color=col;l.size,l.size_y=size
        o=bpy.data.objects.new('Stand',l);scene.collection.objects.link(o)
        o.location=pos;look(o,(0,0,0))
    data=bpy.data.cameras.new('Lens');data.type='ORTHO';data.clip_start=.005;data.clip_end=30
    eye=bpy.data.objects.new('Camera',data);scene.collection.objects.link(eye);scene.camera=eye
    pos={'back':(.6,1.9,.48),'front':(0,-2.1,.31),'top':(0,0,2),'layers':(-.85,-1.9,1.23)}.get(phase,(-.88,-1.85,1.83))
    eye.location=pos;look(eye,(0,0,.053))
    bpy.context.view_layer.update()
    view=eye.matrix_world.inverted()
    pts=[view @ o.matrix_world @ Vector(q) for o in scene.objects if o.type=='MESH' and not o.hide_render for q in o.bound_box]
    lo=Vector([min(p[i] for p in pts) for i in range(3)])
    hi=Vector([max(p[i] for p in pts) for i in range(3)])
    size=hi-lo
    aspect=2.3 if phase in ('front','back') else 1.67
    data.ortho_scale=max(size.x,size.y*aspect)*1.13
    mid=(lo+hi)/2
    eye.location+=eye.rotation_euler.to_matrix() @ Vector((mid.x,mid.y,0))
    bpy.ops.mesh.primitive_plane_add(size=100,location=(0,0,-.0003))
    ground=bpy.context.object
    base=bpy.data.materials.new('Ceramic surface')
    base.diffuse_color=(.64,.69,.76,1)
    ground.data.materials.append(base)
    scene.render.engine='CYCLES';scene.cycles.samples=int(os.getenv('SAMPLES','14'));scene.cycles.max_bounces=6
    scene.cycles.use_denoising=True
    scene.render.threads_mode='FIXED';scene.render.threads=5
    scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast';scene.view_settings.exposure=.55
    scene.render.resolution_percentage=100;scene.render.resolution_x=int(os.getenv('PIXELS','1680'))
    scene.render.resolution_y=round(scene.render.resolution_x/aspect)
    scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=95
    scene.render.filepath=str(site/'progress'/(slug+'-'+phase+'.jpg'))
    if phase=='hero':
        bpy.ops.file.pack_all()
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(site/'examples'/(slug+'.blend')),compress=True)
    bpy.ops.render.render(write_still=True)
def parents(o):
    while o.parent:
        yield o.parent
        o=o.parent
for name in sys.argv[1:] or ['vinyl-pair:hero','ivory:hero','four-decks:hero','rig-io:hero','rig-io:shell','rig-io:surface','rig-layers:layers','rig-io:top','rig-io:back','rig-io:front','split-decks:hero','motor-four:hero']:
    proof(*name.split(':'))
