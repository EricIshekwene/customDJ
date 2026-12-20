"""Precision panel subassemblies for Blender. XY datum on the top plate, +Y rear.
Dimensions in millimetres. Profiles estimated from independent local macro photographs.
No external assets: the groove texture and offline LCD preview are generated here.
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


def knob(parent, kind, diameter, height):
    """Tapered rotary grip. All index inlays face rear at nominal zero rotation."""
    def build(name):
        p=_Part()
        r,h=diameter*.5,float(height)
        encoder=kind in ('browse','encoder')
        fx=kind in ('fx','depth','micfx')
        pointer=kind not in ('browse','encoder')
        color=(_blue() if fx else _white() if kind=='eq' else
               _mat('Smoked index','92969F',.46) if kind in ('gain','small') else _white())
        rim=1.11*r if kind=='fx' else r
        p.turn([(rim*.84,.02),(rim*.97,.15),(rim,.39),(rim,.77),(rim*.94,.96)],_abs(),seal=True)
        collar=_abs() if kind in ('browse','encoder','small','selector') else color
        p.turn([(rim*.95,.73),(rim,.84),(rim,1.12),(rim*.975,1.34),
                (r*.865,2.38),(r*.79,2.52)],collar,seal=True)
        if kind=='selector':
            p.mould([(r*1.22,r*1.76,1.65),(r*1.30,r*1.82,2.1),
                     (r*1.23,r*1.73,h-1.1),(r*1.18,r*1.63,h-.45),
                     (r*1.06,r*1.48,h-.08),(r*.98,r*1.41,h)],_rubber(),radius=2.0)
            p.mould([(1.32,r*.75,h-.18),(1.16,r*.73,h+.04)],_white(),.32,
                    offset=(0,r*.33,0))
            return p.mesh(name)
        # A two-shot injection mould. Ribs fade into the collar and cap radius.
        n=18 if kind=='browse' else 16
        R=.80*r if not encoder else .83*r
        base=.875*r
        stations=[(base*.95,2.0),(base,2.43),(base,2.87),(base*.995,3.47),
                  (R+.13,h-1.35),(R+.1,h-.78),(R,h-.44),(R-.18,h-.17),(R-.37,h-.08)]
        def warp(i,j):
            if pointer and abs(i-1.5*n)<2: return 0.
            factor=(0.,.14,.66,1.,1.,.63,.17,0.,0.,0.)[j]
            return factor*(.012,.022,.060,.074,.060,.022)[i%6]*r
        if encoder:
            # Hide the substrate below the actual finger cup.
            stations.append((R-.54,h-1.37))
        p.turn(stations,_rubber() if not encoder else _abs(),n*6,seal=True,warp=warp)
        if encoder:
            p.turn([(R-.42,h-1.24),(R-.28,h-.09),(R-.44,h),(R-.73,h-.04),
                    (R-1.05,h-.24),(R*.50,h-.79),(R*.13,h-1.04)],
                    _mat('Finger recess','1B1C20',.32,.12),n=64,seal=True)
        elif kind=='fx':
            p.turn([(R*.79,h-.18),(R*.77,h-.02),(R*.73,h+.01),
                    (R*.64,h+.01),(R*.61,h-.015),(R*.60,h-.18)],color,ring=True)
            p.turn([(R*.619,h-.09),(R*.60,h-.045),(R*.54,h-.025)],_rubber(),seal=True)
        else:
            p.turn([(R*.789,h-.16),(R*.755,h-.01),(R*.69,h+.016)],color,seal=True)
        if pointer:
            p.mould([(1.35,R*.48,h-.29),(1.21,R*.47,h-.02),(1.07,R*.45,h+.03)],
                    color,.14,offset=(0,R*.81,0))
            # Vertical inlay follows the taper, with its outer surface flush to the ribs.
            y0,y1=base+.16,R+.02
            rings=[]
            for z,y in ((2.22,y0),(2.5,y0),(h-.52,y1+.04),(h-.08,y1-.1),(h-.002,y1-.2)):
                rings.append(p.loop([(-.61,y-.48,z),(.61,y-.48,z),(.61,y,z),(-.61,y,z)]))
                if len(rings)>1:p.wall(rings[-2],rings[-1],color,False)
            p.face(rings[-1],color)
        return p.mesh(name)
    _shared(parent,'Grip '+kind, f'grip {kind} {diameter:g} {height:g}',build)


def fader(parent, kind):
    """Fin caps with co-moulded index stripes and scalloped silver pitch sliders."""
    def build(name):
        p=_Part()
        p.mould([(5.6,1.8,.02),(5.6,1.8,4.6)],_steel(),.18)
        if kind=='pitch':
            # CNC-like concave shoulders machined across a 17 mm extrusion.
            half=[(0,3.1),(7.9,3.1),(8.55,3.26),(9.44,4.17),(9.8,4.96),
                  (9.81,6.04),(9.64,6.53),(9.35,6.83),(8.9,6.91),
                  (8.2,6.86),(7.22,6.93),(6.39,7.18),(5.52,7.78),
                  (4.83,8.62),(4.2,9.77),(3.88,11.02),(3.67,13.82),
                  (3.53,14.45),(3.22,14.86),(2.67,15.),(0,15.)]
            path=half+[(-y,z) for y,z in reversed(half[1:-1])]
            sections=[]
            for x,shrink in [(-8.55,.957),(-8.48,.988),(-8.27,1.),(8.27,1.),(8.48,.988),(8.55,.957)]:
                sections.append(p.loop((x,y*shrink,9+(z-9)*shrink) for y,z in path))
                if len(sections)>1:p.wall(sections[-2],sections[-1],_steel())
            p.face(sections[0][::-1],_steel())
            p.face(sections[-1],_steel())
            p.mould([(15.1,1.23,14.9),(14.98,1.11,15.04)],_abs(),.53)
        else:
            w=20.8 if kind=='cross' else 22.1
            d=9.0 if kind=='cross' else 11.7
            p.mould([(w-.9,d-.95,1.4),(w-.3,d-.26,1.63),(w,d,2.14),
                     (w,8.32,12.9),(w-.08,8.12,13.59),(w-.33,7.69,14.03),
                     (w-.71,7.13,14.33),(w-1.47,6.55,14.47),(w-2.1,5.91,14.5)],
                     _mat('Fader mould','202126',.49,.08),radius=.86)
            p.mould([(w-2.,1.54,14.38),(w-2.19,1.38,14.55)],_white(),.66)
            for s in (-1,1):
                # Side indexes moulded into both end faces.
                q=p.loop([(s*w*.5,-.62,2.9),(s*w*.5,.62,2.9),(s*w*.5,.62,12.6),(s*w*.5,-.62,12.6)])
                q2=p.loop([(s*(w*.5+.069),-.57,3.),(s*(w*.5+.069),.57,3.),(s*(w*.5+.069),.57,12.5),(s*(w*.5+.069),-.57,12.5)])
                p.face(q2 if s==1 else q2[::-1],_white())
                p.wall(q if s==1 else q[::-1],q2 if s==1 else q2[::-1],_white())
            if kind=='cross':
                p.v=[(-y,x,z) for x,y,z in p.v]
        return p.mesh(name)
    _shared(parent,'Fader '+kind,'slider '+kind,build)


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


def _record_stock():
    """Narrow polar normal map; full groove density survives close camera work."""
    from PIL import Image
    import numpy as np
    m=_mat('Cut acrylic','0C0C12',.32,.19)
    tree=m.node_tree
    if tree.nodes.get('Groove cutting'):return m
    # 53.0 .. 91.0 mm: 112 shallow circular lands, with a broader land every 14.
    w,h=2048,96
    radius=np.linspace(0.,38.,w)[None,:]
    phase=radius*(112./38.)*tau
    tremor=np.random.default_rng(226).standard_normal((h,w))*.006
    broad=np.cos(phase/14.)**36
    deriv=.142*np.sin(phase)+.047*np.sin(phase*2.)+.068*broad*np.sin(phase*.5)+tremor
    nz=1./np.sqrt(1+deriv*deriv)
    rgb=np.stack([(1.+deriv*nz)*127.5,127.5+tremor*91.,(1.+nz)*127.5],axis=2)
    image=_pack('Precision vinyl tangent',Image.fromarray(np.clip(rgb,0,255).astype('uint8')),True)
    base=tree.nodes.get('Principled BSDF')
    nd=tree.nodes.new('ShaderNodeNormalMap')
    tex=tree.nodes.new('ShaderNodeTexImage')
    tex.image=image
    tex.name="Groove cutting"
    nd.inputs['Strength'].default_value=.78
    tree.links.new(tex.outputs['Color'],nd.inputs['Color'])
    tree.links.new(nd.outputs['Normal'],base.inputs['Normal'])
    nd.location=(-420,-170)
    tex.location=(-740,-170)
    return m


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
    tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    tree.links.new(tex.outputs['Color'],bs.inputs['Emission Color'])
    bs.inputs['Emission Strength'].default_value=.72
    return m


def platter(parent, side):
    """Moving skirt, slip layer and platter. Screen carrier is a fixed sibling."""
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
        p.turn([(95.31,11.5),(95.36,11.65),(95.12,11.81),(94.13,12.1),
                (92.43,12.56),(92.10,12.65),(91.88,12.76),(91.67,12.81),
                (91.13,12.73),(90.99,12.54),(90.88,11.0)],_steel(),n=192,ring=True)
        p.turn([(91.04,12.56),(91.88,12.64),(91.93,12.8),(91.81,12.9),
                (91.06,12.92),(90.83,12.68)],_al(),n=192,ring=True)
        p.turn([(47.3,1.85),(103.,1.85),(95.,10.79),(91.36,12.31),
                (47.1,12.43),(46.9,11.85)],_abs(),n=160,ring=True)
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

    def vinyl(name):
        p=_Part()
        sub=_mat('Record edge','0B0B10',.30,.05)
        p.turn([(47.64,13.12),(90.79,13.13),(91.08,13.25),(91.38,13.49),
                (91.4,13.74),(91.4,16.74),(91.31,16.95),(91.12,17.11),
                (90.95,17.16),(90.86,17.11),(90.71,16.84),(90.67,16.47),
                (53.3,16.48),(53.1,16.76),(52.99,17.155),(52.82,17.15),(47.52,17.15),(47.34,17.15),
                (46.97,17.09),(46.78,16.86),(46.78,13.31)],sub,n=192,ring=True)
        return p.mesh(name)

    def grooves(name):
        p=_Part()
        n=256
        loops=[p.loop((r*cos(i*tau/n),r*sin(i*tau/n),17.167) for i in range(n))
               for r in (90.96,52.985)]
        p.wall(*loops,_record_stock(),False)
        m=p.mesh(name)
        uv=m.uv_layers.new(name="Polar cutting")
        for j,face in enumerate(m.polygons):
            lo=(j-1)/n
            hi=j/n
            for li,st in zip(face.loop_indices,((1.,lo),(1.,hi),(0.,hi),(0.,lo))):
                uv.data[li].uv=st
        return m

    def sticker(name):
        # Unprinted rounded cue stripe on the rotating acrylic, removable by name.
        p=_Part()
        p.mould([(1.9,17.4,17.17),(1.86,17.34,17.26),(1.77,17.3,17.29)],
                _mat('Cue stripe','E0E1DE',.51),radius=.91,steps=6,offset=(0,77.95,0))
        return p.mesh(name)

    def carrier(name):
        p=_Part()
        p.turn([(43.,.01),(46.45,.25),(46.50,16.74),(46.45,17.03),
                (46.28,17.25),(46.,17.32),(45.82,17.32)],
               _mat('Smoked LCD surround','23252B',.22,.28),n=160,seal=True)
        trim=_mat('Engraved bezel','5D626F',.38,.58)
        for i in range(9):
            r=45.45-i*.81
            p.turn([(r+.17,17.33),(r+.09,17.405),(r-.04,17.405),
                    (r-.15,17.33)],trim,n=128)
        p.mould([(54.8,72.16,17.31),(54.08,71.72,17.46),(53.75,71.24,17.49)],
                _mat('Black display border','07080D',.21),radius=1.1)
        return p.mesh(name)

    def slip(name):
        p=_Part()
        p.turn([(47.42,12.37),(88.21,12.37),(88.28,12.93),(88.04,13.15),
                (47.48,13.15)],_mat('Slip ring','18171A',.82),n=128,ring=True)
        return p.mesh(name)

    _shared(rotor,'Cast turntable.'+side,'platter',skirt)
    _shared(rotor,'Stroboscope.'+side,'strobe',studs)
    _shared(rotor,'Slip ring.'+side,'slip',slip)
    _shared(rotor,'Acrylic disc.'+side,'vinyl',vinyl)
    _shared(rotor,'Grooved surface.'+side,'cutting',grooves)
    _shared(rotor,'Cue sticker.'+side,'cue stripe',sticker)
    _shared(parent,'Fixed bezel.'+side,'bezel',carrier)
    p=_Part()
    p.face(p.loop([(-26.35,-35.1,17.52),(26.35,-35.1,17.52),
                   (26.35,35.1,17.52),(-26.35,35.1,17.52)]),_preview(side))
    _object('LCD.'+side,p.mesh('LCD.'+side,(52.7,70.2)),parent)
