"""Render a 24 fps assembly preview by sampling the master timeline every 2.5 frames."""
import sys,os,bpy
sys.path.insert(0,os.path.dirname(__file__))
from common import out
bpy.ops.wm.open_mainfile(filepath=str(out/'Twin.blend'))
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.max_bounces=3
s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.resolution_x=1120;s.render.resolution_y=700
s.render.threads_mode='FIXED';s.render.threads=8
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.compression=12
folder=out/'anim';folder.mkdir(exist_ok=True)
for n in range(96):
    path=folder/('%03d.png'%n)
    frame=1+239*n/95
    s.frame_set(int(frame),subframe=frame%1)
    s.render.filepath=str(path)
    bpy.ops.render.render(write_still=True)
