"""CadQuery STEP generator. Read a validated opening plan on stdin.

Top and wall openings follow the requested donor arrangement. The concept shell
uses the Studio modular chassis proportions. Its separated components avoid
material overlap, and the STEP is re-opened and checked before release.
"""
from pathlib import Path
from itertools import combinations
import json
import math
import sys

import cadquery as cq


def require(valid, message):
    if not valid:
        raise ValueError(message)


def contour(x, y, w, d, r):
    """Round rectangle in XY. Exact arcs also handle capsules and discs."""
    require(min(w, d) > 0, "Invalid aperture size")
    plane = cq.Workplane("XY").center(x, y)
    if r >= min(w, d)/2 - 1.e-6:
        if abs(w-d) < 1.e-6:
            return plane.circle(d/2).val()
        return plane.slot2D(max(w,d), min(w,d), 90 if d > w else 0).val()
    wire = plane.rect(w,d).val()
    return wire.fillet2D(r, wire.Vertices()) if r else wire


def hole_profile(hole):
    w, d = hole["w"], hole["d"]
    r = min(hole["r"], w/2, d/2)
    if hole["shape"] == "round":
        w = d = r*2
    return w, d, r


def aperture_area(w, d, r):
    return w*d - (4-math.pi)*r*r


def pierced_plate(plan,t,h):
    w,d=plan["width"],plan["depth"]
    apertures=[]
    boundary = contour(0,0,w,d,3.4)
    area = aperture_area(w,d,3.4)
    cuts = []
    for hole in plan["holes"]:
        x, y = hole["x"]-w/2, d/2-hole["y"]
        a, b, radius = hole_profile(hole)
        if "arc" in hole:
            arc=hole["arc"]
            outer,inner=arc["outer"],arc["inner"]
            lo,hi=(math.radians(arc[k]) for k in ("start","end"))
            mid=(lo+hi)*.5
            def at(r,t):
                return (x+arc["cx"]+r*math.cos(t),y-arc["cy"]-r*math.sin(t))
            path=(cq.Workplane("XY").moveTo(*at(outer,lo))
                  .threePointArc(at(outer,mid),at(outer,hi)).lineTo(*at(inner,hi))
                  .threePointArc(at(inner,mid),at(inner,lo)).close().val())
            cuts.append(path)
            area-=(outer**2-inner**2)*(hi-lo)/2
        else:
            cuts.append(contour(x,y,a,b,radius))
            area -= aperture_area(a,b,radius)
        apertures.append((x,y,a,b))
    # Extruding a single face with through-apertures avoids hundreds of
    # serial Boolean cuts on the same thin plate.
    plate = cq.Solid.extrudeLinear(boundary,cuts,(0,0,t)).translate((0,0,h-t))
    require(math.isclose(plate.Volume(),area*t,abs_tol=.002), "Unexpected plate volume")
    return plate,apertures


def create_auxiliary(plan,output):
    t,spacing=1.6,10.
    panels=plan['auxiliary']
    w=sum(a['width'] for a in panels)+(len(panels)-1)*spacing
    shell={'width':w,'depth':max(a['depth'] for a in panels),'height':t}
    x=-w/2
    assembly=cq.Assembly(name='DetachedPlates')
    volumes={}
    cuts=[]
    for i,panel in enumerate(panels,1):
        body,apertures=pierced_plate(panel,t,t)
        require(body.isValid() and body.Volume()>0,'Invalid detached plate')
        label='Display'+str(i)
        center=x+panel['width']/2
        assembly.add(body.translate((center,0,0)),name=label,color=cq.Color(.24,.25,.28))
        volumes[label]=body.Volume()
        cuts.extend((u+center,v,a,b) for u,v,a,b in apertures)
        x+=panel['width']+spacing
    assembly.export(str(output))
    return inspect(shell,output,volumes,cuts)


def wall_name(face):
    return face.title()+("Rail" if face in ("left","right") else "Wall")


def flat_wall(panel):
    """Build one wall in its outside view. Material occupies z=0..thickness."""
    w,h,t=panel["width"],panel["depth"],panel["thickness"]
    r=2.1 if panel["side"] else .45
    solid=(cq.Workplane("XY").box(w,h,t,centered=(True,True,False))
           .edges("|Y").fillet(r).val())
    volume=solid.Volume()
    cutters=[]
    apertures=[]
    for hole in panel["holes"]:
        u,v=hole["x"]-w/2,h/2-hole["y"]
        a,b,radius=hole_profile(hole)
        path=contour(u,v,a,b,radius)
        cutters.append(cq.Solid.extrudeLinear(path,[],(0,0,t+2)).translate((0,0,-1)))
        volume-=aperture_area(a,b,radius)*t
        apertures.append((u,v,a,b))
    if cutters:
        solid=solid.cut(*cutters)
    require(len(solid.Solids())==1 and solid.isValid(),"Invalid wall cut")
    require(math.isclose(solid.Volume(),volume,abs_tol=.002),"Unexpected wall volume")
    return solid,apertures


def outside_pose(solid,panel,plan):
    """Convert the local face frame to world coordinates for the chassis."""
    face=panel["face"]
    rotation={"front":0,"rear":180,"left":-90,"right":90}[face]
    half=plan["width" if panel["side"] else "depth"]/2
    body=solid.translate((0,0,half-panel["thickness"])).rotate((0,0,0),(1,0,0),90)
    if rotation:
        body=body.rotate((0,0,0),(0,0,1),rotation)
    return body.translate((0,0,10+panel["depth"]/2))


def create_walls(plan,output):
    populated=[p for p in plan["vertical"] if p["holes"]]
    spacing=10.
    width=sum(p["width"] for p in populated)+(len(populated)-1)*spacing
    shell={"width":width,"depth":max(p["depth"] for p in populated),
           "height":max(p["thickness"] for p in populated)}
    assembly=cq.Assembly(name="DetachedWalls")
    volumes={}
    cuts=[]
    left=-width/2
    for p in populated:
        solid,apertures=flat_wall(p)
        center=left+p["width"]/2
        name=wall_name(p["face"])
        assembly.add(solid.translate((center,0,0)),name=name,color=cq.Color(.16,.17,.19))
        volumes[name]=solid.Volume()
        cuts.extend((u+center,v,a,b) for u,v,a,b in apertures)
        left+=p["width"]+spacing
    assembly.export(str(output))
    return inspect(shell,output,volumes,cuts)


def compare_cuts(actual,expected):
    require(len(actual)==len(expected),"Opening count mismatch")
    for target in expected:
        closest=min(actual,key=lambda q:math.dist(target,q))
        require(math.dist(target,closest)<.001,"Opening changed during STEP export")
        actual.remove(closest)


def inspect_walls(plan,shapes):
    """Read both the internal and external cut loops from each imported body."""
    count=0
    for p in plan.get("vertical",[]):
        face=p["face"]
        wall=shapes[wall_name(face)]
        # In the rear and left views screen-right reverses the world axis.
        sign=-1 if face in ("rear","left") else 1
        normal="x" if p["side"] else "y"
        expected=[]
        for h in p["holes"]:
            w,d,_=hole_profile(h)
            expected.append((h["x"]-p["width"]/2,p["depth"]/2-h["y"],w,d))
        for selector in (min,max):
            edge=selector(wall.Faces(),key=lambda f:getattr(f.Center(),normal))
            actual=[]
            for wire in edge.innerWires():
                b=wire.BoundingBox()
                x=(b.ymin+b.ymax)/2 if p["side"] else (b.xmin+b.xmax)/2
                y=(b.zmin+b.zmax)/2-(10+p["depth"]/2)
                actual.append((sign*x,y,b.ylen if p["side"] else b.xlen,b.zlen))
            compare_cuts(actual,expected)
        count+=len(expected)
    return count


def create(plan, output):
    w,d,h = (plan[k] for k in ("width","depth","height"))
    t, rail, skin, foot, seam = 1.6, 4.5, 2., 10., .2
    require(w>112 and d>=86 and h>foot+t+skin, "Shell too small")
    # Match the compact feet in lab/plate.js. Keep clearance under shallow pans.
    radius, inset = (15,22) if d<108 else (21,32)
    require(d-2*inset>2*radius, "Foot interference")
    assembly = cq.Assembly(name="CustomDJStudy")
    volumes = {}
    def put(label, solid, color):
        require(solid.isValid() and solid.Volume()>0, label+" failed initial inspection")
        assembly.add(solid,name=label,color=cq.Color(*color))
        volumes[label] = solid.Volume()

    plate,apertures=pierced_plate(plan,t,h)
    put("Faceplate",plate,(.24,.25,.28))
    def box(x,y,z,width,depth,height,radius):
        return (cq.Workplane("XY").box(width,depth,height).edges("|Z").fillet(radius)
                .translate((x,y,z+height/2)).val())
    width = w - 2*(rail+seam)
    walls = h-t-foot-seam
    put("BottomPan",box(0,0,foot,width,d-2*(skin+seam),skin,1.5),(.12,.13,.15))
    plans={p["face"]:p for p in plan.get("vertical",[])}
    for a, side, end in ((-1,"Left","Front"),(1,"Right","Rear")):
        for key in (side.lower(),end.lower()):
            is_rail=key==side.lower()
            panel=plans.get(key,{"width":d if is_rail else width,"depth":walls,"face":key,
                                 "holes":[],"side":is_rail,"thickness":rail if is_rail else skin})
            solid,_=flat_wall(panel)
            put(wall_name(key),outside_pose(solid,panel,plan),
                (.19,.20,.22) if is_rail else (.16,.17,.19))
        for b, direction in ((-1,"Front"), (1,"Rear")):
            x,y = a*(w/2-35),b*(d/2-inset)
            # Recess the washer underneath the tapered rubber foot.
            body = cq.Solid.makeCone(radius-2,radius,foot,(x,y,0))
            recess = cq.Solid.makeCylinder(7.25,3.2,(x,y,-1))
            put(direction+side+"Foot",body.cut(recess),(.09,.09,.10))
            put(direction+side+"Washer",cq.Solid.makeCylinder(7,2,(x,y,.2)),(.53,.54,.55))
    assembly.export(str(output))
    return volumes,apertures


def inspect(plan, output, volumes, apertures):
    shapes = {}
    for shape,path,loc,_ in cq.Assembly.importStep(str(output)):
        name = path.rsplit("/",1)[-1]
        solids = shape.moved(loc).Solids()
        require(len(solids)==1 and name not in shapes, "Invalid STEP body count")
        solid = solids[0]
        require(solid.isValid() and solid.Volume()>0, name+" failed STEP import")
        require(math.isclose(volumes[name],solid.Volume(),abs_tol=.001), name+" changed volume")
        shapes[name]=solid
    require(shapes.keys()==volumes.keys(), "Incomplete STEP")
    boxes = {k:s.BoundingBox() for k,s in shapes.items()}
    extents=[]
    for axis, key in zip("xyz",("width","depth","height")):
        lo=min(getattr(b,axis+"min") for b in boxes.values())
        hi=max(getattr(b,axis+"max") for b in boxes.values())
        require(abs((hi-lo)-plan[key])<.001,"Wrong STEP "+key)
        extents.append(round(hi-lo,4))
    # Verify center and cut extents for each aperture in the top face.
    actual=[]
    plates=['Faceplate'] if 'Faceplate' in shapes else list(shapes)
    for name in plates:
        top=max(shapes[name].Faces(),key=lambda f:f.Center().z)
        for wire in top.innerWires():
            b=wire.BoundingBox()
            actual.append(((b.xmin+b.xmax)/2,(b.ymin+b.ymax)/2,b.xlen,b.ylen))
    compare_cuts(actual,apertures)
    wall_count=inspect_walls(plan,shapes)
    pairs = checks = 0
    for left,right in combinations(boxes,2):
        a,b=boxes[left],boxes[right]
        pairs+=1
        if any(min(getattr(a,k+"max"),getattr(b,k+"max"))-
               max(getattr(a,k+"min"),getattr(b,k+"min")) < 1.e-5 for k in "xyz"):
            continue
        checks+=1
        overlap=sum(s.Volume() for s in shapes[left].intersect(shapes[right]).Solids())
        require(overlap < .001,left+" interferes with "+right)
    return {"passed":True,"dimensions":extents,"solids":len(shapes),"pairs":pairs,
            "wallOpeningsChecked":wall_count,"booleanChecks":checks,"throughOpeningsChecked":len(apertures),
            "faceplateVolumeMm3":round(sum(volumes[name] for name in plates),4)}


if __name__=="__main__":
    out=Path(sys.argv[1])
    path=out/"enclosure.step"
    source=json.load(sys.stdin)
    stats=inspect(source,path,*create(source,path))
    if source.get("auxiliary"):
        stats["auxiliary"]=create_auxiliary(source,out/"auxiliary.step")
    if any(p["holes"] for p in source.get("vertical",[])):
        stats["walls"]=create_walls(source,out/"walls.step")
    (out/"verification.json").write_text(json.dumps(stats),encoding="utf-8")
