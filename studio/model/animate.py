"""Keyframe the master after web export. The browser uses equivalent local transforms."""
import sys,os,bpy
sys.path.insert(0,os.path.dirname(__file__))
from common import *
from math import tau
from mathutils import Vector
path=str(out/'Twin.blend')
bpy.ops.wm.open_mainfile(filepath=path)
s=bpy.context.scene
s.frame_start=1;s.frame_end=240;s.render.fps=30
objects=bpy.data.objects
layers={}
for c in top:
    role=c['type']
    layers[c['id']]=86 if role=='jog_wheel' else 102 if role in ('encoder','knob') or 'fader' in role else 76
for key in ('PanelMixer','PanelFaders','PanelRight','PanelLeft'):layers[key]=46
for obj in objects['mixer'].children:
    if obj.name.startswith('Cross recess screw'):layers[obj.name]=67
for side in ('L','R'):
    for k,z in [('Acrylic disc',93),('Grooved surface',93),('Cue sticker',109),('Slip ring',52),('Fixed bezel',9),('Platter bed',0),('LCD',21),('Aperture',37),('Lens',61)]:
        layers[k+'.'+side]=z
for k,z in layers.items():
    o=objects[k];base=o.location.z
    for f,t in [(1,0),(12,0),(78,1),(108,1),(168,0),(240,0)]:
        o.location.z=base+t*z;o.keyframe_insert(data_path='location',index=2,frame=f)
for side in ('L','R'):
    o=objects['Rotor.'+side]
    for f,a in [(1,0),(168,0),(180,-.11),(222,-.88),(240,-1)]:
        o.rotation_euler.z=a*tau;o.keyframe_insert(data_path='rotation_euler',index=2,frame=f)
cam=s.camera
for f,xyz,at in [(1,(-632,-1240,1090),30),(78,(-535,-1600,858),153),(108,(-335,-1650,840),153),(168,(470,-1290,1080),30),(240,(-632,-1240,1090),30)]:
    cam.location=xyz
    cam.rotation_euler=(Vector((0,0,at))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert(data_path='location',frame=f)
    cam.keyframe_insert(data_path='rotation_euler',frame=f)
for f,t in [(1,'Complete'),(78,'Layers'),(168,'Reseat'),(180,'Rotation')]:s.timeline_markers.new(t,frame=f)
s.frame_set(90)
assert objects['PanelLeft'].location.z==46
s.frame_set(1)
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        v=area.spaces.active
        v.region_3d.view_perspective='CAMERA';v.clip_start=1;v.clip_end=50000
        v.overlay.show_overlays=False;v.shading.color_type='TEXTURE'
bpy.ops.wm.save_as_mainfile(filepath=path,compress=True)
