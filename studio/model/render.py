import sys,os,bpy,math
sys.path.insert(0,os.path.dirname(__file__))
from common import *
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=str(out/'Twin.blend'))
s=bpy.context.scene;c=s.camera
def shoot(name,pos,look,mm,w,h,ortho=None):
    if c.animation_data:c.animation_data.action=None
    c.location=pos;c.rotation_euler=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    c.data.lens=mm;c.data.type='ORTHO' if ortho else 'PERSP'
    if ortho:c.data.ortho_scale=ortho
    s.render.resolution_x=w;s.render.resolution_y=h
    s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
    s.render.filepath=str(out/(name+'.jpg'));bpy.ops.render.render(write_still=True)
s.cycles.samples=int(os.environ.get('SAMPLES','12'))
s.render.threads_mode='FIXED';s.render.threads=9
for mode in sys.argv[1:]:
    if mode=='proof':shoot(mode,(590,-1200,1070),(0,0,29),62,1280,800)
    if mode=='front':shoot(mode,(0,-1320,84),(0,0,56),49,2160,570)
    if mode=='side':shoot(mode,(-1470,-110,265),(0,0,33),66,1640,835)
    if mode=='faders':shoot(mode,(87,-388,233),(0,-123,99),48,1520,915)
    if mode=='lens':shoot(mode,(-297,-78,277),(-268,42,105),58,1440,1100)
    if mode=='test':shoot(mode,(-377,-239,340),(-268,42,92),51,980,680)
    if mode=='dial':shoot(mode,(-269,42,400),(-269,42,100),84,1190,1190,118)
    if mode=='hero':shoot(mode,(-630,-1200,1180),(0,0,23),66,2400,1560)
    if mode=='overhead':shoot(mode,(0,0,900),(0,0,0),70,2400,1280,836)
    if mode=='mixer':shoot(mode,(124,-199,328),(0,89,94),67,1520,1000)
    if mode=='jog':shoot(mode,(-380,-255,326),(-266,41,98),54,1600,1060)
    if mode=='pads':shoot(mode,(-194,-322,243),(-266,-131,90),48,1440,840)
    if mode=='back':shoot(mode,(0,1490,106),(0,0,60),54,2160,580)
    if mode=='exploded':
        s.frame_set(90)
        s.render.resolution_x=2080;s.render.resolution_y=1320
        s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
        s.render.filepath=str(out/'exploded.jpg');bpy.ops.render.render(write_still=True)
        s.frame_set(1)
