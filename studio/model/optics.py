"""Stationary optical stack and removable record. Z in mm from deck.
The pocket and lens thickness are an optical fit, not manufacturer CAD."""
from math import cos,sin,pi,tau
import mechanics as M
from common import record
import bpy

def window_material():
    m=M._mat('Polished cover','F9FAFF',.075)
    p=m.node_tree.nodes.get('Principled BSDF')
    p.inputs['IOR'].default_value=1.49
    p.inputs['Transmission Weight'].default_value=1
    return m

def stack(parent,side):
    def carrier(name):
        p=M._Part()
        # Sealed floor and an undercut sleeve around the LCD. Keep the viewing path open.
        p.turn([(44.9,.12),(46.1,.45),(46.32,1.12),(46.32,16.32),(46.21,16.71),
                (46.01,16.79),(45.92,16.77),(45.86,16.64),(45.86,14.77),(45.45,14.41)],M._abs(),192,seal=True)
        p.turn([(45.39,14.4),(45.8,14.58),(45.8,15.52),(45.12,15.52),
                (45.08,14.65),(44.85,14.4)],M._mat('Window seal','05060A',.72),192,ring=True)
        p.mould([(54.06,71.56,14.42),(54.15,71.60,15.06),(53.97,71.54,15.13)],M._mat('LCD bed','0B0D12',.42),.35)
        return p.mesh(name)

    def mask(name):
        p=M._Part()
        mat=M._mat('Printed aperture','14151B',.58)
        # A through-aperture, not a rectangle on the outside of the lens.
        pts=[]
        for j in range(4):
            for i in range(41):
                a=j*pi/2+i*pi/80
                pts.append(((26.26 if j in [0,3] else -26.26)+.19*cos(a),
                        (34.96 if j<2 else -34.96)+.19*sin(a)))
        # Radial triangle fan with extra knots on each straight.
        path=[]
        for i,(x,y) in enumerate(pts):
            X,Y=pts[(i+1)%len(pts)]
            n=max(1,int(max(abs(X-x),abs(Y-y))/.76))
            for k in range(n):path.append((x+(X-x)*k/n,y+(Y-y)*k/n))
        rows=[]
        for r,z in [(45.69,15.55),(45.69,15.73),(0,15.73),(0,15.55)]:
            rows.append(p.loop((x*r/(x*x+y*y)**.5,y*r/(x*x+y*y)**.5,z) if r else (x,y,z) for x,y in path))
        for i in range(4):p.wall(rows[i-1],rows[i],mat,False)
        # Partial concentric arcs sit under the cover, clear of the pixel aperture.
        grey=M._mat('Printed hairlines','696E77',.49,.28)
        for j in range(9):
            radius=32.4+j*1.06
            for sign in [-1,1]:
                angles=[sign*pi/2+pi/2+(i/88-.5)*1.35 for i in range(89)]
                ids=[p.loop((rad*cos(a),rad*sin(a),15.743) for a in angles) for rad in (radius-.115,radius+.115)]
                for i in range(88):p.face([ids[0][i],ids[1][i],ids[1][i+1],ids[0][i+1]],grey)
        return p.mesh(name)
    def lens(name):
        p=M._Part()
        p.turn([(45.43,15.79),(45.66,15.86),(45.77,15.99),(45.77,16.64),
                (45.71,16.82),(45.59,16.93),(45.28,16.99),(44.92,17.0),
                (44.66,17.0)],window_material(),240,seal=True)
        return p.mesh(name)
    M._shared(parent,'Fixed bezel.'+side,'LCD socket',carrier)
    p=M._Part()
    p.face(p.loop([(-26.96,-35.75,15.15),(26.96,-35.75,15.15),(26.96,35.75,15.15),(-26.96,35.75,15.15)]),M._preview(side))
    M._object('LCD.'+side,p.mesh('LCD.'+side,(53.92,71.50)),parent)
    M._shared(parent,'Aperture.'+side,'Aperture',mask)
    M._shared(parent,'Lens.'+side,'Lens',lens)

def record_mesh(name):
    # The guide has 27 large concentric lands. Cut their shoulders into the mesh.
    p=M._Part()
    material=M._mat('Cut acrylic','0E0E13',.355,.095)
    profile=[(91.99,17.14),(91.55,17.16)]
    for r in reversed(record['tracks']):
        profile.extend([(r+.42,17.16),(r+.26,17.148),(r+.09,17.11),
                        (r-.09,17.11),(r-.26,17.148),(r-.42,17.16)])
    profile.extend([(51.4,17.16),(51.21,17.12)])
    p.turn(profile,material,256)
    return p.mesh(name)

def disc(name):
    p=M._Part()
    p.turn([(47.16,13.27),(92.93,13.27),(93.17,13.41),(93.36,13.69),
            (93.425,14.01),(93.425,16.71),(93.37,16.93),(93.16,17.08),
            (92.93,17.14),(91.99,17.14),(91.82,16.79),(51.31,16.79),
            (51.21,17.12),(50.94,17.16),(47.37,17.16),(46.92,17.10),
            (46.73,16.97),(46.64,16.78),(46.64,13.76)],M._mat('Record edge','0C0C12',.31,.04),256,ring=True)
    return p.mesh(name)

def bed(name):
    p=M._Part()
    m=M._mat('Satin spindle bed','B9BCC0',.34,.92)
    p.turn([(46.9,10.8),(94.02,10.8),(94.02,12.6),(93.86,12.69),(73.7,12.69),(73.3,12.48),
            (73.1,12.21),(72.6,12.17),(72.58,11.63),(47.13,11.63)],m,224,ring=True)
    p.turn([(46.88,11.64),(72.3,11.64),(72.3,12.02),(72.1,12.14),(46.95,12.14)],M._abs(),208,ring=True)
    for i in range(4):
        x,y=62.2*cos(i*pi/2),62.2*sin(i*pi/2)
        p.mould([(11,11,12.14),(10.8,10.8,12.32),(10.2,10.2,12.51)],M._rubber(),.61,offset=(x,y,0))
        p.turn([(2.83,12.52),(2.76,12.75),(2.42,12.92),(1.59,13.08)],M._steel(),40,seal=True,origin=(x,y,0))
    return p.mesh(name)
