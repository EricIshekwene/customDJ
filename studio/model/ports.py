"""Rear panel dress parts, in mm. Parent X points right in a rear view,
Y points up, and +Z is out of the enclosure. All recess depths are estimates.
Based on the rear product shot and close-ups of the power and connection bays.
"""
from math import cos, sin, pi, tau, sqrt
from mechanics import _Part
import __main__ as scene


def _profile(p, name, section, finish, segments=72):
    def build():
        g = _Part()
        g.turn(section, finish, n=segments, ring=True)
        return g
    return scene.make(name, p, (0,0,0), ('ports',name), build)


def _mouth(p, name, outer, inner, base, lip, floor, finish, liner, through=False):
    """Loft a chamfered polygonal rim around an open well, no decal faces."""
    def build():
        g = _Part()
        rings = []
        for points, scale, z in (
            (outer,1,base), (outer,1,lip-.19), (outer,.983,lip),
            (inner,1.025,lip), (inner,1,lip-.19), (inner,1,floor)
        ):
            rings.append(g.loop((x*scale,y*scale,z) for x,y in points))
        for j in range(5):
            g.wall(rings[j],rings[j+1],liner if j==4 else finish,False)
        if through:
            g.wall(rings[-1],rings[0],finish,False)
            return g
        g.face(rings[-1],scene.recess)
        # A return wall encloses the outside of the insert behind the bezel.
        foot = g.loop((x*1.013,y*1.013,floor-.16) for x,y in inner)
        neck = g.loop((x*1.013,y*1.013,base) for x,y in inner)
        g.face(foot[::-1],scene.recess)
        g.wall(foot,neck,liner,False)
        g.wall(neck,rings[0],finish,False)
        return g
    return scene.make(name,p,(0,0,0),('ports',name),build)


def _octagon(w,h,top,bottom):
    x,y=w/2,h/2
    return [(x,y-top),(x-top,y),(-x+top,y),(-x,y-top),
            (-x,-y+bottom),(-x+bottom,-y),(x-bottom,-y),(x,-y+bottom)]


def _iec(p):
    # The chamfered pair of corners and earth blade are at the bottom here.
    _mouth(p,'IEC screw plate',_octagon(47,21.2,8.7,8.7),
           _octagon(24.2,16.2,1.8,4.1),0,1.85,0,scene.black,scene.poly,True)
    _mouth(p,'IEC moulded inlet',_octagon(30.9,21.3,2.1,2.1),
           _octagon(23.4,15.6,1.4,4.1),1.85,3.4,-10,scene.poly,scene.poly)
    for x in (-19.2,19.2):
        scene.screw(p,x,0,1.92,2.85)
    for x,y,z in ((-7,2.5,-.9),(7,2.5,-.9),(0,-3.1,.35)):
        scene.box(p,x,y,-9.98,1.9,3.95,9.98+z,scene.nickel,.26,.18,'Blade contact')


def _usb(p):
    amber=scene.mat('USB insulator','ff6122',.42)
    _mouth(p,'Shielded USB type B',_octagon(12.4,11.65,.42,.42),
           _octagon(9.9,8.8,2.25,.5),-.18,.96,-8.2,scene.steel,amber)
    scene.box(p,0,0,-8.18,5.62,3.09,8.26,amber,.24,.14,'Orange insert')
    for x in (-1.2,1.2):
        for y in (-1.55,1.55):
            scene.box(p,x,y,-6.7,.73,.15,6.1,scene.nickel,.05,.035,'USB leaf')
    for direction in (-1,1):
        scene.box(p,5.56*direction,-.18,.96,1.17,3,.08,scene.poly,.07,.03,'Shield seam')
        scene.box(p,4.6*direction,-.18,-4.6,.35,2.6,4.6,scene.steel,.08,.05,'Retention clip')


def _combo_insert(p):
    """Use the radial envelope of the phone bore and three contact lobes."""
    def build():
        g = _Part()
        rings = []
        count=180
        def bore(t):
            r=3.45
            for axis in (0,pi,1.5*pi):
                proj=4.15*cos(t-axis)
                disc=1.52**2-4.15**2+proj**2
                if disc>0:
                    r=max(r,proj+sqrt(disc))
            return r
        for radius,z in ((8,-5.2),(8,2.64),(7.81,2.86),(.2,2.86),(0,2.61),(0,-5.2)):
            points=[]
            for j in range(count):
                t=tau*j/count
                r=radius if radius>1 else bore(t)+radius
                points.append((r*cos(t),r*sin(t),z))
            rings.append(g.loop(points))
        a=scene.mat('Combo face','303035',.59)
        for i,row in enumerate(rings):
            g.wall(row,rings[(i+1)%len(rings)],a if i<4 else scene.recess,i in (0,4))
        return g
    scene.make('Combined jack seat',p,(0,0,0),('ports','combo'),build)
    for x,y in ((-4.95,0),(4.95,0),(0,-4.95)):
        scene.cyl(p,x,y,-5.14,.48,4.6,scene.brass,.14,24,'Socket spring')
    scene.box(p,0,9.28,2.88,4,1.5,1.09,scene.poly,.32,.21,'Socket key')


def _xlr(p,male):
    outer=11.25 if male else 12.28
    for x in (-10.85,10.85):
        y=(-1 if x>0 else 1)*(10.03 if male else 11.35)
        scene.cyl(p,x,y,-.08,3.35,1.82,scene.poly,.4,52,'Flange ear')
        scene.screw(p,x,y,1.74,2.54)
    scene.tube(p,0,0,-.18,9.66,outer,1.73,scene.poly,96,'Mounting flange')
    scene.tube(p,0,0,1.45,10.31,outer-.27,.32,scene.black,96,'Flange trim')
    _profile(p,'XLR outlet' if male else 'Combo ferrule',
             [(10.32,1.4),(10.28,1.93 if male else 3.68),(9.93,2.2 if male else 4),
              (8.95,2.2 if male else 4),(8.68,1.88 if male else 3.7),
              (8.68,-5.2),(9.6,-5.2),(9.6,1.4)],scene.black)
    scene.cyl(p,0,0,-6.05,9.6,.86,scene.recess,n='Contact well')
    if male:
        for x,y in ((-4.3,.3),(4.3,.3),(0,-4)):
            scene.cyl(p,x,y,-5.18,1.27,1.55,scene.poly,.15,32,'Pin collar')
            scene.cyl(p,x,y,-4.1,.92,5.24,scene.brass,.57,36,'Gold pin')
        scene.box(p,0,-8.5,-4.6,1.45,1.65,6,scene.poly,.2,.13,'Keyway')
    else:
        _combo_insert(p)


def _fan(p):
    grille=scene.mat('Stamped guard','25262a',.61,.18)
    scene.cyl(p,0,0,-5,17.1,.65,scene.recess,n='Vent shadow')
    scene.cyl(p,0,0,-1.15,8.31,1.34,grille,n='Fan boss')
    scene.cyl(p,0,0,.19,1.35,.16,scene.black,n='Centre swage')
    for r in (11.1,14.05,17,19.3):
        scene.tube(p,0,0,-1.2,r-1.72,r,1.39,grille,112,'Concentric grille')
    for j in range(3):
        t=tau*j/3-pi/2
        scene.box(p,12.6*cos(t),12.6*sin(t),-1.07,12,2.02,1.25,grille,.65,.1,'Grille bridge').rotation_euler.z=t
    for x in (-16,16):
        for y in (-16,16):
            scene.cyl(p,x,y,-.1,3.49,.74,scene.black,n='Bolt seat')
            scene.screw(p,x,y,.81,3.05)


def _terminal(p):
    # The angled rear macro shows the thumb nut slightly proud of the RCA
    # barrels. Eleven mm is an estimate, consistent with the depth envelope.
    scene.cyl(p,0,0,-.2,4.5,1.08,scene.black,n='Binding post base')
    scene.cyl(p,0,0,.85,3.91,1.17,scene.nickel,n='Ground washer')
    scene.cyl(p,0,0,1.84,1.85,9.16,scene.steel,n='Threaded stud')
    def build():
        g=_Part()
        g.turn([(3.67,3.48),(4,3.85),(4,9.98),(3.68,10.43),(1.97,10.43),
                (1.97,3.48)],scene.nickel,n=96,ring=True,
               warp=lambda i,j:.24 if j in (1,2) and i%2 else 0)
        return g
    scene.make('Knurled ground nut',p,(0,0,0),('ports','thumb'),build)


def rear(c,p):
    style=c['style']
    if style=='round_push_metal_bezel':
        scene.tube(p,0,0,-.3,7.07,8.8,1.43,scene.poly,86,'Push switch boss')
        scene.tube(p,0,0,.77,6.18,7.51,1.56,scene.steel,86,'Power switch bezel')
        scene.cyl(p,0,0,-.19,6.13,2.92,scene.nickel,.29,86,'Power button')
        scene.tube(p,0,0,2.73,3.49,4.15,.055,scene.poly,76,'Power symbol')
        scene.box(p,0,0,2.73,.75,4.08,.055,scene.poly,.37,.02,'Power stroke')
    elif style=='iec_c14': _iec(p)
    elif style=='fan_grille': _fan(p)
    elif style.startswith('usb'): _usb(p)
    elif style.startswith(('xlr','combo')): _xlr(p,style.startswith('xlr'))
    elif style=='ground': _terminal(p)
    elif style.startswith('rca'):
        scene.tube(p,0,0,-.12,3.78,5.7,1.17,scene.poly,60,'RCA mounting washer')
        scene.tube(p,0,0,1.01,4.28,5.19,1.08,scene.brass,64,'Gold shoulder')
        _profile(p,'Gold phono barrel',[(4.45,.88),(4.45,9.78),(4.25,10),(3.91,10),
                                        (3.75,9.77),(3.75,.88)],scene.brass)
        scene.tube(p,0,0,.62,1.71,3.81,9.13,scene.ice if 'white' in style else scene.mat('Right phono','ba1430',.4),56,'Insulating ring')
        scene.cyl(p,0,0,-2,2,2.66,scene.recess,n='Signal bore')
        if style.endswith('red'):
            scene.screw(p,6.95,6.9,.06,2.45)
    elif style.startswith('jack'):
        scene.cyl(p,0,0,-6,7.85,.77,scene.recess,n='Jack well')
        scene.tube(p,0,0,-.12,4.8,8.26,.81,scene.poly,72,'Jack bushing')
        scene.tube(p,0,0,.64,4.23,7.3,2.18,scene.nickel,6,'Hex retaining nut')
        scene.tube(p,0,0,2.74,4.67,5.85,.32,scene.nickel,64,'Retaining lip')
        _profile(p,'Jack barrel',[(4.89,-5.28),(4.89,3.12),(4.55,3.52),
                                   (3.58,3.52),(3.25,3.18),(3.25,-5.28)],scene.steel)
        scene.tube(p,0,0,-5.2,3.14,3.3,7.23,scene.poly,60,'Phone bore')
    elif style.startswith('slide'):
        scene.box(p,0,0,-3.5,c['w']+.44,c['hgt']+.44,3.58,scene.recess,.48,.07,'Slide track')
        scene.box(p,0,.96,.06,4.39,5.21,2.39,scene.poly,.34,.19,'Slide switch')
        for i in range(7):
            scene.box(p,0,(i-3)*.56+.96,2.43,3.94,.25,.17,scene.black,.1,.06,'Grip rib')
    else:
        raise ValueError(style)
