"""Precision panel subassemblies for Blender. XY datum on the top plate, +Y rear.
Dimensions in millimetres. Profiles estimated from independent local macro photographs.
The record geometry is generated in optics.py. The preview uses the audio engine.
"""
from math import sin, cos, tau, pi, sqrt
import bpy
from mathutils import Vector


def _linear(hexcol):
    rgb = bytes.fromhex(hexcol)
    return tuple((v/255/12.92 if v<=10 else ((v/255+.055)/1.055)**2.4) for v in rgb) + (1.,)


def _mat(name, rgb, rough=.5, metal=0., glow=0.):
    name = "Machined • " + name
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    c = _linear(rgb)
    m.diffuse_color = c
    p.inputs['Base Color'].default_value = c
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    if glow:
        p.inputs['Emission Color'].default_value = c
        p.inputs['Emission Strength'].default_value = glow
    return m


def _rubber(): return _mat('Thermoplastic grip','16171C',.57)
def _abs(): return _mat('Anthracite ABS','101116',.39)
def _white(): return _mat('Index inlay','E5E6E7',.43)
def _steel(): return _mat('Brushed nickel','C9CBD0',.31,.86)
def _al(): return _mat('Diamond-cut aluminium','F2F3F6',.205,.93)
def _blue(): return _mat('Cobalt insert','438FF2',.38,.02,.18)


def _object(name, data, parent):
    o = bpy.data.objects.new(name, data)
    (parent.users_collection[0] if parent.users_collection else bpy.context.collection).objects.link(o)
    o.parent = parent
    return o


class _Part:
    """Shared topology for repeated machined rings, offset moulding stations and fillets."""
    def __init__(self):
        self.v, self.f, self.colors, self.smooth = [], [], [], []

    def loop(self, points):
        ids = []
        for point in points:
            ids.append(len(self.v))
            self.v.append(tuple(point))
        return ids

    def face(self, indices, mat, smooth=False):
        self.f.append(tuple(indices))
        self.colors.append(mat)
        self.smooth.append(smooth)

    def wall(self, a, b, mat, smooth=True):
        for i in range(len(a)):
            self.face((a[i-1],a[i],b[i],b[i-1]),mat,smooth)

    def turn(self, stations, mat, n=48, seal=False, ring=False,
             axis=(0,0,1), origin=(0,0,0), warp=None):
        """Revolve a radial section. Axis may be tilted for the stroboscope studs."""
        z = Vector(axis).normalized()
        x = Vector((1,0,0)) if z.z>.9999 else Vector((-z.y,z.x,0)).normalized()
        y = z.cross(x)
        center = Vector(origin)
        radial = [x*cos(tau*i/n)+y*sin(tau*i/n) for i in range(n)]
        rows = []
        for j, (radius, height) in enumerate(stations):
            r = [radius + (warp(i,j) if warp else 0.) for i in range(n)]
            base = center+z*height
            rows.append(self.loop(base+radial[i]*r[i] for i in range(n)))
            if j: self.wall(rows[-2], rows[-1], mat)
        if ring: self.wall(rows[-1],rows[0],mat)
        if seal:
            self.face(rows[0][::-1],mat)
            self.face(rows[-1],mat)
        return rows

    def mould(self, stations, mat, radius=0.3, steps=4, offset=(0.,0.,0.), tilt=0.):
        """Profiles of rounded rectangles, optionally rotated about X."""
        ox,oy,oz=offset
        c,s=cos(tilt),sin(tilt)
        rows=[]
        for w,d,h in stations:
            r=min(w*.497,d*.497,radius)
            corners=[(1,1),(-1,1),(-1,-1),(1,-1)]
            points=[]
            for j,(a,b) in enumerate(corners):
                for k in range(steps+1):
                    t=pi*.5*(j+k/steps)
                    x=a*(w/2-r)+r*cos(t)
                    y=b*(d/2-r)+r*sin(t)
                    points.append((ox+x,oy+c*y-s*h,oz+c*h+s*y))
            rows.append(self.loop(points))
            if len(rows)>1: self.wall(rows[-2],rows[-1],mat)
        self.face(rows[0][::-1],mat)
        self.face(rows[-1],mat)

    def mesh(self, name, projection=None):
        m = bpy.data.meshes.new(name)
        m.from_pydata(self.v, [], self.f)
        slots={}
        for f, mat, smooth in zip(m.polygons,self.colors,self.smooth):
            if mat.name not in slots:
                slots[mat.name]=len(slots)
                m.materials.append(mat)
            f.material_index=slots[mat.name]
            f.use_smooth=smooth
        if projection:
            w,h=projection
            uv=m.uv_layers.new(name="Panel UV")
            for loop in m.loops:
                x,y,z=self.v[loop.vertex_index]
                uv.data[loop.index].uv=(x/w+.5,y/h+.5)
        m.update()
        return m


def _shared(parent,name,key,build):
    mesh=bpy.data.meshes.get("Precision "+key)
    if not mesh: mesh=build("Precision "+key)
    return _object(name,mesh,parent)


def _pack(name,img,noncolor=False):
    from pathlib import Path
    from tempfile import TemporaryDirectory
    if name in bpy.data.images:
        return bpy.data.images[name]
    with TemporaryDirectory() as d:
        path=Path(d)/(name+'.png')
        img.save(path)
        image=bpy.data.images.load(str(path))
        image.name=name
        if noncolor: image.colorspace_settings.name='Non-Color'
        image.pack()
        image.filepath='//'+name+'.png'
        return image


def _preview(side):
    """An idle LCD. The web transport replaces this map with a live audio display."""
    from PIL import Image,ImageDraw,ImageFont
    m=_mat('Idle LCD '+side,'FFFFFF',.5)
    tree=m.node_tree
    if tree.nodes.get('Idle pixel matrix'): return m
    from common import out
    im=Image.open(out/('Deck'+side+'.png')).convert('RGB')
    tex=tree.nodes.new('ShaderNodeTexImage')
    tex.image=_pack('Standby '+side,im)
    tex.name='Idle pixel matrix'
    tex.location=(-550,190)
    bs=tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=_linear('08090E')
    tree.links.new(tex.outputs['Color'],bs.inputs['Emission Color'])
    bs.inputs['Emission Strength'].default_value=1.42
    return m


def platter(parent, side):
    """Moving skirt, slip layer and platter. Screen carrier is a fixed sibling."""
    import optics
    rotor=_object('Rotor.'+side,None,parent)
    rotor.empty_display_type='CIRCLE'
    rotor.empty_display_size=91.4

    # Outer disc edge inferred from the visible silver band in the top photograph.
    # The printed guide omits the undercut. Keep the hub and skirt datums fixed.
    def skirt(name):
        p=_Part()
        black=_mat('Satin skirt','131318',.29,.54)
        p.turn([(102.3,.14),(106.,.46),(107.6,.82),(108.31,1.35),
                (108.59,1.79),(108.6,2.23),(108.5,2.38),
                (106.8,2.38),(105.,2.15),(102.5,1.64)],_abs(),n=192,ring=True)
        p.turn([(107.9,2.18),(108.48,2.22),(108.57,2.32),(108.55,2.74),
                (108.4,2.96),(108.03,3.17),(107.74,3.23),(107.48,3.07)],_al(),n=192,ring=True)
        p.turn([(107.9,2.8),(108.04,3.19),(107.96,3.39),(96.25,10.96),
                (95.1,11.69),(94.48,11.78),(94.41,10.8)],black,n=192,ring=True)
        p.turn([(96.33,10.98),(96.30,11.08),(95.92,11.58),(94.81,12.41),
                (94.48,12.64),(94.31,12.73),(94.08,12.72),(94.05,12.58),(94.05,10.8)],_al(),224,ring=True)
        p.turn([(47.,1.06),(104.,1.06),(95.,10.79),(47.,10.79)],_abs(),n=192,ring=True)
        return p.mesh(name)

    def studs(name):
        p=_Part()
        metal=_al()
        for row,(radius,stud) in enumerate(((97.55,.71),(100.35,.94),(103.57,1.40),(106.62,.76))):
            h=3.39+(107.96-radius)*(7.57/11.71)
            for j in range(90):
                t=tau*(j+row*.19)/90
                axis=(.543*cos(t),.543*sin(t),.8397)
                origin=(radius*cos(t),radius*sin(t),h)
                rings=p.turn([(stud*1.04,-.12),(stud,.125),(stud*.88,.225)],
                             metal,n=12,axis=axis,origin=origin)
                p.face(rings[-1],metal)
        return p.mesh(name)

    def sticker(name):
        # Unprinted rounded cue stripe on the rotating acrylic, removable by name.
        p=_Part()
        p.mould([(1.9,17.4,17.17),(1.86,17.34,17.26),(1.77,17.3,17.29)],
                _mat('Cue stripe','E0E1DE',.51),radius=.91,steps=6,offset=(0,77.95,0))
        return p.mesh(name)

    def slip(name):
        p=_Part()
        p.turn([(47.42,13.12),(73.62,13.12),(73.81,12.71),(92.91,12.71),(92.99,13.13),(92.91,13.26),
                (47.48,13.26)],_mat('Slip ring','18171A',.82),n=128,ring=True)
        return p.mesh(name)

    _shared(rotor,'Cast turntable.'+side,'platter',skirt)
    _shared(rotor,'Stroboscope.'+side,'strobe',studs)
    _shared(rotor,'Platter bed.'+side,'Bed',optics.bed)
    _shared(rotor,'Slip ring.'+side,'slip',slip)
    _shared(rotor,'Acrylic disc.'+side,'vinyl',optics.disc)
    _shared(rotor,'Grooved surface.'+side,'cutting',optics.record_mesh)
    _shared(rotor,'Cue sticker.'+side,'cue stripe',sticker)
    optics.stack(parent,side)
