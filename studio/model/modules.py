"""CustomDJ modular housings for the Twin surface, in mm, +Z up, +Y rear.

These three enclosures are concept parts for detachable decks and a standalone
mixer. They are not assertions about the internals or I/O of the stock device.
Run in the same CadQuery environment as case.py with BUILD set.
"""
from common import W, D, H, out
from collections import defaultdict
import json
import struct
import numpy as np
import cadquery as cq

# Palette as (base sRGB, roughness, metallic). Translated to linear for glTF.
palette = {
    'Graphite powder coat': ('28292F', .49, .28),
    'Cast side rail': ('1E1F23', .45, .16),
    'Soft overmould': ('141519', .69, .03),
    'Satin insert': ('101116', .39, .14),
    'Recess': ('040405', .90, .0),
    'Gunmetal': ('555860', .36, .74),
    'Nickel sleeve': ('D5D9E1', .24, .86),
    'Brass contact': ('CE9C5A', .29, .76),
    'Signal R': ('B92B36', .4, .04),
    'Signal L': ('E2E4EA', .38, .04),
    'Indicator': ('4C97FF', .33, .01)
}
paint, cast, grip, resin, dark, gun, nickel, brass, red, white, blue = palette.keys()


def block(x, y, z, w, d, h, radius=0., axis='Z', bevel=0.):
    a = cq.Workplane().box(w, d, h)
    if radius:
        a = a.edges('|'+axis).fillet(radius)
    if bevel:
        a = a.edges('#'+axis).fillet(bevel)
    return a.val().translate((x, y, z))


def pin(x, y, z, r, h, axis=(0, 0, 1)):
    return cq.Solid.makeCylinder(r, h, (x, y, z), axis)


def tube(x, y, z, r, ri, h, axis=(0, 0, 1)):
    ox, oy, oz = axis
    return pin(x, y, z, r, h, axis).cut(pin(x-ox, y-oy, z-oz, ri, h+2., axis))


def raw(name, cx, width):
    """Bottom pan, shadow backer, side rails, port hardware and feet as solids."""
    bins = defaultdict(list)
    put = lambda material, solid: bins[material].append(solid)
    mix = name == 'MixTray'
    side = width/2-.23
    face = D/2-.22
    upper = H-2.45
    bottom = 23.3
    seam = 26.9
    middle = (upper+seam)/2
    height = upper-seam
    # Low tray with a recessed perimeter reveal, and a light trap behind the
    # perforated control surface. The inlay does not cover any panel edges.
    put(cast, block(cx, 0, 25.0, 2*side-4, 2*face-3, 3.4, 4., 'Z', .6))
    put(dark, block(cx, 0, 26.8, 2*side-5, 2*face-5, .2, 3.))
    put(dark, block(cx, 0, upper-3.2, 2*side-14, 2*face-7, 4.3, 1.))
    # Each moulded rail has paired finger channels, a louvred middle and
    # cross-head mounting recesses. Fasteners are below the outer side plane.
    for sign in (-1, 1):
        outer = cx + sign*side
        wall = block(outer-sign*3.5, 0, middle, 7, 2*face, height, 3.7, 'X', .95)
        cutters = []
        for j in (-1, 1):
            for z in (42., 54., 66.):
                cutters.append(block(outer, j*115., z, 3.4, 119., 4., 1.94, 'X'))
        for k in range(-7, 8):
            cutters.append(block(outer-sign*3.5, k*6., 55., 11., 3.4, 20., 1.62, 'X'))
        for y in (-171., -49., 49., 171.):
            axis = (-sign, 0, 0)
            cutters.append(pin(outer+sign, y, 77.3, 2.86, 2.6, axis))
            put(gun, pin(outer-sign*.38, y, 77.3, 2.17, 1.22, axis))
            put(dark, block(outer-sign*.34, y, 77.3, .08, 2.6, .52))
            put(dark, block(outer-sign*.34, y, 77.3, .08, .52, 2.6))
        put(cast, wall.cut(*cutters))
        put(dark, block(outer-sign*7.6, 0, 55., 1.2, 96., 25., 1.7, 'X'))
        # Front protection pieces occupy the width of the original plate.
        x = outer-sign*9.
        put(grip, block(x, -face-4.2, middle-.15, 12.7, 8.4, height-2., 2.9, 'Z', 1.45))
        for y in (-D/2+48., D/2-48.):
            x = outer-sign*43.
            put(cast, tube(x, y, 19.65, 29.7, 24.25, bottom-19.65))
            put(resin, pin(x, y, 19.65, 24.25, bottom-19.65))
            # Separate revolved rubber insert with concentric tread cuts.
            path = [(0., 1.6), (11., 1.6), (13., .35), (17., .35),
                    (18., 1.1), (19., 1.1), (20., .1), (22., .1),
                    (23., 1.), (24., 1.), (24.8, 0.), (26., 0.),
                    (27., .65), (27.25, 1.6), (27.9, 17.6),
                    (28.15, 18.2), (28.15, 19.65), (0., 19.65)]
            foot = cq.Workplane('XZ').polyline(path).close().revolve().val()
            put(grip, foot.translate((x, y, 0)))
    for direction in (-1, 1):
        y = direction*face
        front = direction == -1
        axis = (0, direction, 0)
        skin = block(cx, y-direction*1.75, middle, 2*side-14., 3.5, height,
                     1.45, 'Y', .34)
        tools = []
        # Flush opposing attachment screws.
        for sx in (-1, 1):
            for z in (35., 80.5):
                x = cx+sx*(side-22.)
                put(gun, pin(x, y, z, 2.5, .43, axis))
                put(dark, block(x, y+direction*.46, z, 2.65, .06, .56))
                put(dark, block(x, y+direction*.46, z, .56, .06, 2.65))
        if front:
            if mix:
                # Under the keyed projecting mixer plate, 7.4 mm at the nose.
                path = [(-95.7, 0.), (95.7, 0.), (87.45, -7.61), (-87.45, -7.61)]
                lip = (cq.Workplane('XY', origin=(cx, y, 64.1)).polyline(path)
                       .close().extrude(upper-64.1).edges('|Z').fillet(.63))
                put(cast, lip.val())
                for k, r in enumerate((3.175, 1.75)):
                    x = cx+56.+k*19.
                    tools.append(pin(x, y+6., 44.2, r+1., 10., axis))
                    put(dark, pin(x, y+3.5, 44.2, r+1., .75, axis))
                    put(resin, tube(x, y, 44.2, r+4.6, r+1., 1.3, axis))
                    put(nickel, tube(x, y, 44.2, r+1., r, 3.2, axis))
                    put(nickel, tube(x, y-1.3, 44.2, r+3.1, r+1., 1.51, axis))
            else:
                # Inlaid grille, interrupted at the centre by a status pip.
                for k in range(-15, 16):
                    if abs(k)<3:continue
                    x = cx+k*5.6
                    tools.append(block(x, y, 55., 2.8, 10., 12.+6.*(15-abs(k))/12., 1.34, 'Y'))
                put(dark, block(cx, y+4.25, 55., 180., 1.5, 22., 1.4, 'Y'))
                put(gun, pin(cx, y, 55., 2.34, .65, axis))
                put(blue, pin(cx, y-.65, 55., 1.55, .19, axis))
        else:
            # Rear I/O: DC, USB-C, stereo RCA, and two TRS outputs.
            put(resin, block(cx, y+1., 56., 155., 2., 32., 3.5, 'Y', .37))
            y+=2.
            x = cx-60.
            put(gun, tube(x, y, 56., 6.85, 4.4, 1.74, axis))
            put(dark, pin(x, y, 56., 4.39, .18, axis))
            put(nickel, pin(x, y+.18, 56., 1.08, 1.05, axis))
            x = cx-37.
            put(nickel, block(x, y+.46, 56., 10.35, .92, 4.3, 2.1, 'Y'))
            put(dark, block(x, y+.96, 56., 9.34, .08, 3.37, 1.62, 'Y'))
            put(resin, block(x, y+1.19, 56., 7.4, .38, 1.08, .52, 'Y'))
            for i, color in enumerate((white,red)):
                x=cx-11+i*15
                put(grip, tube(x, y, 56., 6.1, 4.46, 1.05, axis))
                put(nickel, tube(x, y, 56., 4.46, 3.93, 8.16, axis))
                put(color, tube(x, y, 56., 3.93, 2.16, 7.7, axis))
                put(brass, tube(x, y, 56., 2.16, 1.66, 7.95, axis))
                x=cx+31.+i*24.
                put(nickel, tube(x, y, 56., 7.58, 3.175, 2.26, axis))
                put(gun, tube(x, y+2.26, 56., 6., 3.175, 1.4, axis))
                put(dark, pin(x, y, 56., 3.175, .18, axis))
        put(paint, skin.cut(*tools) if tools else skin)
    return bins


def linear(color):
    return [(v/255./12.92 if v<=10 else ((v/255.+.055)/1.055)**2.4) for v in bytes.fromhex(color)]


def build(output):
    """Y-up glTF. Material batches per tray preserve independent module pivots."""
    root={'asset':{'version':'2.0','generator':'CustomDJ • CadQuery',
                   'extras':{'physicalUnit':'metre','partCoordinates':'mm'}},
          'scene':0,'scenes':[{'nodes':[0]}],
          'nodes':[{'name':'ModuleKit','scale':[.001]*3,'children':[]}],
          'meshes':[],'materials':[],'bufferViews':[],'accessors':[]}
    blob=bytearray()
    for label,(color,rough,metal) in palette.items():
        p={'name':label,'pbrMetallicRoughness':{
            'baseColorFactor':linear(color)+[1.],'roughnessFactor':rough,
            'metallicFactor':metal}}
        if label==blue: p['emissiveFactor']=[.03,.13,.52]
        root['materials'].append(p)

    def buffer(a,index=False):
        short=index and np.max(a)<65535
        a=np.ascontiguousarray(a,dtype=('<u2' if short else '<u4') if index else '<f4')
        blob.extend(b'\x00' * (-len(blob)%4))
        assert np.isfinite(a).all()
        accessor={'bufferView':len(root['bufferViews']),'count':len(a),
                  'componentType':(5123 if short else 5125) if index else 5126,
                  'type':'SCALAR' if index else 'VEC3'}
        if not index:accessor.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
        root['bufferViews'].append({'buffer':0,'byteOffset':len(blob),
                                    'byteLength':a.nbytes,'target':34963 if index else 34962})
        blob.extend(a.tobytes())
        root['accessors'].append(accessor)
        return len(root['accessors'])-1

    kit=cq.Assembly(name='CustomDJ')
    for name,a,b in [('LeftTray',0,278.25),('MixTray',278.25,504.81),('RightTray',504.81,W)]:
        bins=raw(name,(a+b-W)/2.,b-a)
        group=cq.Assembly(name=name)
        tray={'name':name,'children':[]}
        root['nodes'][0]['children'].append(len(root['nodes']))
        root['nodes'].append(tray)
        ntri=0
        for material,items in bins.items():
            solid=cq.Compound.makeCompound(items)
            assert solid.isValid() and solid.Volume()>0.,(name,material)
            color=linear(palette[material][0])
            group.add(solid,name=material,color=cq.Color(*color))
            v,f=solid.tessellate(.060,.315 if material==grip else .37)
            pos=np.array([(p.x,p.z,-p.y) for p in v],dtype=float)
            faces=np.asarray(f)
            norm=np.zeros_like(pos)
            e1=pos[faces[:,1]]-pos[faces[:,0]]
            e2=pos[faces[:,2]]-pos[faces[:,0]]
            fn=np.cross(e1,e2)
            valid=np.linalg.norm(fn,axis=1)>1e-10
            faces,fn=faces[valid],fn[valid]
            fn/=np.linalg.norm(fn,axis=1)[:,None]
            for column in faces.T:np.add.at(norm,column,fn)
            active, remap=np.unique(faces.ravel(),return_inverse=True)
            pos,norm=pos[active],norm[active]
            mag=np.linalg.norm(norm,axis=1)
            assert mag.min()>1e-7,(material,mag.min())
            norm/=mag[:,None]
            ntri+=len(faces)
            prim={'material':list(palette).index(material),
                  'attributes':{'POSITION':buffer(pos),'NORMAL':buffer(norm)},
                  'indices':buffer(remap.ravel(),True)}
            label=name+' • '+material
            tray['children'].append(len(root['nodes']))
            root['nodes'].append({'name':label,'mesh':len(root['meshes'])})
            root['meshes'].append({'name':label,'primitives':[prim]})
        kit.add(group)
        print(name,ntri,'triangles',flush=True)
    blob.extend(b'\x00' * (-len(blob)%4))
    root['buffers']=[{'byteLength':len(blob)}]
    doc=json.dumps(root,separators=(',',':')).encode()
    doc+=b' '*(-len(doc)%4)
    size=28+len(doc)+len(blob)
    payload=(struct.pack('<4sIII4s',b'glTF',2,size,len(doc),b'JSON')+doc+
             struct.pack('<I4s',len(blob),b'BIN\x00')+blob)
    assert len(payload)==size
    (output/'Modules.glb').write_bytes(payload)
    kit.export(str(output/'Modules.step'))


if __name__=='__main__': build(out)
