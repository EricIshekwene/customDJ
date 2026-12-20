"""Separate molded caps, printed transport inserts, light pipes and recessed switches."""
from math import pi
import mechanics as M

def key(parent,q):
    from __main__ import box, mat, recess, poly, make
    is_pad=q['type']=='performance_pad'
    w,d,h=q['w'],q['d'],q['h']
    r=q.get('corner_r',1.25)
    n=q['id']
    col=q['photo_color'] if is_pad else q['light']
    tex=n.split('.')[-1] if q.get('cap_text') or n.endswith(('acapella','instrumental')) else None
    # A low retaining skirt is visible in the reveal between cap and aperture.
    box(parent,0,0,-3.28,w+.7,d+.7,.67,recess,r+.3,.14,'Key retainer')
    if is_pad:
        palette=['F81B48','FB9324','2468FE','FFD739','14D96E','AE45E8','2BD2EB','8554FA']
        col=palette[int(n[-1])-1]
        # Light source and pale translucent dome over a pigmented lower lip.
        box(parent,0,0,-2.55,w-.8,d-.8,.61,mat('Diode '+col,col,.45,0,.32),r,.15,'Light guide')
        body=mat('Diffuser pad '+col,col,.45,0,.38)
        bs=body.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Subsurface Weight'].default_value=.45
        bs.inputs['Subsurface Radius'].default_value=(1.,.92,.85)
        bs.inputs['Subsurface Scale'].default_value=1.55
        bs.inputs['Coat Weight'].default_value=.045
        bs.inputs['Specular IOR Level'].default_value=.32
        def dome():
            g=M._Part()
            g.mould([(w-.38,d-.38,-1.95),(w,d,-1.49),(w,d,.4),(w-.13,d-.13,h-.83),
                    (w-.24,d-.24,h-.54),(w-.55,d-.55,h-.31),(w-1,d-1,h-.16),
                    (w-1.64,d-1.64,h-.11),(w-3.8,d-3.8,h-.05),(w-8,d-8,h)],body,r,8)
            return g
        make('Pad membrane',parent,(0,0,0),('Pad',w,d,h,col),dome)
        return
    body=mat('Diffuser '+col,col,.39,0,.16)
    b=body.node_tree.nodes.get('Principled BSDF')
    b.inputs['Subsurface Weight'].default_value=.16
    b.inputs['Subsurface Scale'].default_value=.45
    if q.get('cap_text'):
        # A translucent perimeter surrounding a dark inset. Top edges meet flush.
        g=M._Part()
        last=None
        for ww,dd,zz,rr in [(w-.2,d-.2,-2.51,r),(w,d,.33,r),(w-.12,d-.12,h-.42,r),
                           (w-.45,d-.45,h-.13,r-.1),(w-.97,d-.97,h,r-.2),
                           (w-3.1,d-3.1,h,r-.45),(w-3.44,d-3.44,h-.26,r-.6),
                           (w-3.44,d-3.44,-2.51,r-.6)]:
            from math import sin,cos
            rr=max(.48,rr)
            pts=[]
            for j,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
                for i in range(9):
                    a=pi/2*(j+i/8)
                    pts.append(((ww/2-rr)*sx+rr*cos(a),(dd/2-rr)*sy+rr*sin(a),zz))
            row=g.loop(pts)
            if last:g.wall(last,row,body)
            else:first=row
            last=row
        g.wall(row,first,body)
        M._object('Transport light pipe',g.mesh('Transport perimeter'),parent)
        box(parent,0,0,-2.5,w-3.52,d-3.52,h+2.4,mat('Key • '+tex,r=.5,glow=.075,image=tex),.66,.13,'Transport cap',True)
    else:
        if tex:body=mat('Key • '+tex,r=.47,glow=.15,image=tex)
        box(parent,0,0,-2.56,w,d,h+2.56,body,r,.52,'Soft key',bool(tex))

def switch(parent,q):
    from __main__ import box, cyl, poly,steel,nickel,recess,ice
    w,d=q['w'],q['d']
    box(parent,0,0,-3.4,w+.45,d+.45,1.34,recess,.6,.12,'Slide cavity')
    box(parent,0,0,-2.05,w-.1,d-.3,2.12,poly,.42,.12,'Switch skirt')
    box(parent,0,1.35,.05,w-.48,d*.42,3.36,poly,.48,.18,'Selector')
    for i in range(3):box(parent,0,.46+i*.86,3.38,w-.84,.37,.24,steel if i==1 else poly,.12,.08,'Fluting')
