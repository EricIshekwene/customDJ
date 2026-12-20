"""Replaceable control assemblies. Panel datum Z=0, dimensions in millimetres.
See CONTROLS.md for reference views and the distinction between outlines and estimates.
"""
import mechanics as M


def _stock(name,rgb,rough,metal=0):
    """Tileable grain at macro range. Derive normals from a seeded height field."""
    from PIL import Image
    import numpy as np
    import bpy
    mat=M._mat(name,rgb,rough,metal)
    tree=mat.node_tree
    if tree.nodes.get('Surface grain'):
        return mat
    label='Cast satin' if metal else 'Injection tool stipple'
    image=bpy.data.images.get(label)
    if not image:
        z=np.random.default_rng(8218).standard_normal((192,192))
        if metal:
            # Draw out the grain along the extrusion axis.
            z=sum(np.roll(z,n,axis=1) for n in range(9))/3
        dx=(np.roll(z,1,axis=1)-np.roll(z,-1,axis=1))*.066
        dy=(np.roll(z,-1,axis=0)-np.roll(z,1,axis=0))*.066
        norm=1/np.sqrt(1+dx*dx+dy*dy)
        rgb=(np.stack([dx*norm,dy*norm,norm],axis=2)+1)*127.5
        image=M._pack(label,Image.fromarray(np.rint(rgb).astype('uint8')),True)
    tex=tree.nodes.new('ShaderNodeTexImage')
    tex.image=image
    tex.name='Surface grain'
    tex.location=(-760,-130)
    normal=tree.nodes.new('ShaderNodeNormalMap')
    normal.inputs['Strength'].default_value=.55 if metal else .85
    normal.location=(-425,-130)
    tree.links.new(tex.outputs['Color'],normal.inputs['Color'])
    tree.links.new(normal.outputs['Normal'],tree.nodes.get('Principled BSDF').inputs['Normal'])
    return mat


def _rubber(): return _stock('Thermoplastic grip • overmould','17171C',.47)
def _steel(): return _stock('Brushed nickel • lever','D1D3D8',.285,.90)


def _finished(p,name):
    mesh=p.mesh(name)
    # Blender needs triangle or quad faces to export tangent-space normals.
    import bmesh
    shell=bmesh.new()
    shell.from_mesh(mesh)
    bmesh.ops.triangulate(shell,faces=[f for f in shell.faces if len(f.verts)>4])
    shell.to_mesh(mesh)
    shell.free()
    mesh.update()
    uv=mesh.uv_layers.new(name='Tooling')
    # Project on the dominant plane of each facet to preserve scale down the sides.
    for poly in mesh.polygons:
        axis=max(range(3),key=lambda n:abs(poly.normal[n]))
        x,y=((1,2),(0,2),(0,1))[axis]
        for j in poly.loop_indices:
            v=mesh.vertices[mesh.loops[j].vertex_index].co
            uv.data[j].uv=(v[x]/10.,v[y]/10.)
    mesh.update()
    return mesh


def _stem(p, radius):
    p.turn([(radius-.07,-.7),(radius,-.6),(radius,3.3),(radius-.2,3.5)],
           M._mat('Control spindle','71727A',.32,.78),n=24,seal=True)


def _selector(p,r,h):
    # Source switch has broad smooth cheeks and a short pointer on the crown.
    p.turn([(3,.35),(r*.96,.35),(r,.55),(r,.95),(r*.91,1.5),
            (r*.89,3.65),(r*.83,4.4),(r*.66,5.0),(3,5.)],M._abs(),ring=True)
    p.mould([(1.18*r,1.69*r,3.55),(1.25*r,1.74*r,4.8),
             (1.14*r,1.69*r,h-2.1),(1.12*r,1.67*r,h-1.25),
             (1.09*r,1.64*r,h-.71),(1.06*r,1.52*r,h-.32),
             (.98*r,1.35*r,h-.10),(.91*r,1.03*r,h)],
            _rubber(),2.35,6)
    p.mould([(1.45,r*.76,h-.84),(1.36,r*.73,h-.06),(1.29,r*.69,h+.048)],
            M._white(),.44,offset=(0,r*.41,0))


def _grip(p,k,r,h):
    cup=k in ('encoder','browse')
    front=k=='small' and h<=12
    blue=k in ('fx','depth','micfx')
    col=(M._blue() if blue else M._white() if k=='eq' else
         M._mat('Pearl grey marker','9CA0A7',.42))
    dark=_stock('Anthracite ABS • cup','151619',.36) if cup else _rubber()
    foot=(dark if cup or k=='small' else M._mat('Cobalt skirt','325FBE',.42) if blue else col)
    # Raised channel FX skirts stand above a separate black shadow ring.
    z=4.4 if k=='fx' else 1.48 if cup or k=='small' else 2.14
    b=r*(.94 if cup else .811 if k=='fx' else .857)
    if front: b=r*.69
    a=b*.90
    p.turn([(2.72,.09),(r*.925,.09),(r*.944,.26),(r*.944,.59),
            (r*.86,1.),(2.72,1.0)],M._mat('Spindle gasket','0B0B0D',.66),ring=True)
    p.turn([(2.75,.59),(r-.2,.59),(r,.76),(r,z*.57+.45),
            (b+.29,z-.04),(b+.14,z+.07),(2.75,z+.07)],foot,n=64,ring=True)
    p.turn([(2.75,z),(b-.2,z),(b-.03,z+.06),(b,z+.16),(b,z+.30),
            (b-.2,z+.39),(2.75,z+.39)],dark,ring=True)

    # Broad lands between rounded longitudinal recesses. Skip one flute for the index.
    count=16 if k=='browse' else 12 if cup else 14
    pitch=8
    stations=[(b-.12,z+.27,0),(b,z+.44,0),(b,z+.79,.14),
              (b-.03,z+1.23,.82),(b-.07,z+1.56,1),
              (a+.09,h-1.8,1),(a+.05,h-1.32,.88),(a,h-.91,.37),
              (a-.09,h-.68,.06),(a-.19,h-.49,0),(a-.45,h-.23,0),
              (a-.75,h-.09,0),(a-1.02,h-.058,0)]
    amplitude=(-1,-.91,-.18,-.01,0,-.01,-.18,-.91)
    def flute(i,j):
        if not (cup or front) and abs(i-count*2)<4:
            return 0
        return amplitude[i%pitch]*stations[j][2]*a*.107
    if front:
        stations.append((a*.65,h-.05,0))
    elif cup:
        stations.extend([(a-1.25,h-.095,0),(a-1.39,h-.21,0),
                         (a*.60,h-.78,0),(a*.42,h-1.21,0),
                         (a*.23,h-1.5,0),(a*.08,h-1.59,0)])
    else:
        stations.extend([(a*.71,h-.09,0),(a*.68,h-.32,0)])
    p.turn([(d,t) for d,t,_ in stations],dark,n=count*pitch,seal=True,warp=flute)
    if cup:
        return
    if front:
        # The front row has black end faces and a single short white index.
        p.mould([(1.51,a*.72,h-.25),(1.46,a*.70,h-.032),(1.34,a*.66,h+.016)],
                M._white(),.66,6,offset=(0,a*.47,0))
        return
    # Separate insert and flush spine. The black island on the FX control is recessed.
    if k=='fx':
        p.turn([(a*.75,h-.36),(a*.74,h-.09),(a*.71,h),(a*.586,h),
                (a*.55,h-.055),(a*.55,h-.36)],col,ring=True)
        p.turn([(a*.56,h-.34),(a*.55,h-.093),(a*.49,h-.069)],dark,seal=True)
    else:
        p.turn([(a*.735,h-.35),(a*.727,h-.081),(a*.689,h-.01),
                (a*.61,h+.025),(a*.41,h+.045)],col,seal=True)
    # Follow the quarter-round. The index meets the skirt and stops at the inlay.
    rings=[]
    for y,t,_ in stations[:12]:
        rings.append(p.loop([(x,y+offset,t) for x,offset in
                            ((-.68,-.98),(.68,-.98),(.68,.008),(.60,.082),
                             (-.60,.082),(-.68,.008))]))
        if len(rings)>1:
            p.wall(rings[-2],rings[-1],col)
    p.face(rings[0][::-1],col)
    p.face(rings[-1],col)
    p.mould([(1.38,a*.337,h-.24),(1.34,a*.336,h-.058),(1.22,a*.317,h+.005)],
            col,.16,offset=(0,a*.808,0))


def knob(parent,kind,diameter,height):
    def build(name):
        p=M._Part()
        _stem(p,2.68)
        if kind=='selector':
            _selector(p,diameter*.5,height)
        else:
            _grip(p,kind,diameter*.5,height)
        return _finished(p,name)
    M._shared(parent,'Grip '+kind,f'rotary {kind} {diameter:g} {height:g}',build)


def _pitch(p):
    silver=_steel()
    # Rolled return at each end of a curved finger saddle. Half-section in Y/Z.
    edge=[(0,1.33),(8.85,1.33),(9.55,1.40),(9.91,1.59),(10.033,1.9),
          (10.033,3.44),(9.975,3.7),(9.805,3.9),(9.50,4.01),(8.25,4.01),
          (7.46,4.08),(6.56,4.34),(5.74,4.85),(5.18,5.38),(4.73,6.03),
          (4.38,6.78),(4.16,7.66),(3.91,10.94),(3.77,11.45),
          (3.49,11.91),(3.04,12.2),(2.46,12.3),(0,12.3)]
    outline=edge+[(-y,z) for y,z in reversed(edge[1:-1])]
    layers=[]
    for x,s in [(-8.2275,.955),(-8.19,.977),(-8.10,.993),(-7.95,1),
                (7.95,1),(8.1,.993),(8.19,.977),(8.2275,.955)]:
        layers.append(p.loop((x,y*s,6.8+(z-6.8)*s) for y,z in outline))
        if len(layers)>1:
            p.wall(layers[-2],layers[-1],silver)
    p.face(layers[0][::-1],silver)
    p.face(layers[-1],silver)
    p.mould([(14.43,1.38,12.2),(14.37,1.32,12.32),(14.24,1.2,12.35)],
            M._mat('Pitch index','26262B',.4),.65,6)


def _fin(p,cross):
    w,d,h=(20.165,11.851,15.5) if cross else (20.059,11.789,14.5)
    w-=.042  # End indexes add 21 microns on each face.
    plastic=_stock('Fader mould','222327',.425,.07)
    p.mould([(w-.93,d-.93,1.08),(w-.42,d-.42,1.13),(w-.11,d-.11,1.31),
             (w,d,1.54),(w,d-.07,1.97),(w,8.38,h-1.65),(w-.04,8.25,h-1.23),
             (w-.16,8.01,h-.82),(w-.46,7.49,h-.42),(w-1.0,6.81,h-.14),
             (w-1.64,6.19,h-.022),(w-2.05,5.68,h)],plastic,.77,6)
    # Rounded white line stops short of the shoulders. Side indexes widen at the toe.
    p.mould([(w-1.95,1.49,h-.15),(w-2.0,1.44,h+.016),(w-2.12,1.32,h+.04)],
            M._white(),.67,7)
    for sign in (-1,1):
        rows=[]
        for z,half in ((1.31,.64),(1.62,.7),(h*.664,.535),
                       (h*.677,.486),(h*.687,.32),(h*.691,.15)):
            rows.append(p.loop([(sign*(w/2+dx),sign*y,z) for dx,y in
                                ((-.12,-half),(.021,-half),(.021,half),(-.12,half))]))
            if len(rows)>1:
                p.wall(rows[-2],rows[-1],M._white(),False)
        p.face(rows[-1],M._white())
        p.face(rows[0][::-1],M._white())


def fader(parent,kind):
    def build(name):
        p=M._Part()
        p.mould([(1.39,5.45,-2.55),(1.39,5.45,2.2)],
                M._mat('Hardened tab','85848A',.28,.82),.10)
        p.mould([(3.1,7.2,.78),(3.5,7.5,.89),(3.5,7.5,1.48)],M._abs(),.5)
        if kind=='pitch':
            _pitch(p)
        else:
            _fin(p,kind=='cross')
        if kind=='cross':
            p.v=[(-y,x,z) for x,y,z in p.v]
        return _finished(p,name)
    M._shared(parent,'Fader '+kind,'v2 slider '+kind,build)


def paddle(parent):
    """Fixed pocket with separate rocker for X rotation about the panel aperture."""
    def well(name):
        p=M._Part()
        p.mould([(33.52,33.52,-3.54),(33.52,33.52,-3.09)],
                M._mat('Pocket liner','09090B',.67),1.36)
        for sign in (-1,1):
            p.mould([(4.54,32,-3.19),(4.51,31.86,-2.78),(1.98,29.7,-.82),
                     (1.54,29.69,-.75)],M._abs(),.55,offset=(sign*14.24,0,0))
            p.turn([(1.72,-.5),(1.85,-.36),(1.85,2.2)],M._abs(),24,seal=True,
                   axis=(sign,0,0),origin=(11.87*sign,0,-1.85))
        return _finished(p,name)
    def rocker(name):
        p=M._Part()
        p.mould([(23.86,16.37,-3.02),(24.12,16.4,-2.64),(24.12,15.6,-1.6),
                 (24.12,13.65,-.57),(24.03,10.9,.21),(23.44,8.3,.61)],
                M._abs(),1.04)
        p.mould([(23.39,9.99,-1.69),(23.18,9.6,1.25),
                 (22.54,8.36,9.33),(22.51,8.29,9.52)],_rubber(),1.38,7)
        p.mould([(22.4,8.26,9.49),(22.4,8.26,9.72),(21.94,7.8,10.09),
                 (20.48,6.34,10.88),(20.16,6.02,11.0)],_steel(),1.24,7)
        p.mould([(16.8,1.88,10.91),(16.74,1.82,11.031)],M._abs(),.91,7)
        p.mould([(16.51,1.59,11.01),(16.45,1.53,11.08)],
                M._mat('Paddle diffuser','6CAFFA',.31,0,.5),.76,7)
        return _finished(p,name)
    M._shared(parent,'FX pocket','FX pocket',well)
    M._shared(parent,'FX rocker','FX rocker',rocker)
