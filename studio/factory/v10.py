"""Six-channel mixers. Special caps share the same shell on both fader variants."""
from math import cos, sin, tau
import __main__ as S


def dots(dev, draw, s):
    # Variable-size graduations run clockwise on the filter, compression and send.
    for control in dev.deck:
        style = control.get('style')
        if style not in ('filter', 'compress', 'send', 'selector'):
            continue
        x, y = control['x'], control['y']
        r = control['dia'] / 2
        if style == 'selector':
            count, sweep = (14, 4.966) if control['id'] == 'mixer.fx_rotary' else (8, 3.43)
            if control['id'].endswith('_source'):
                count, sweep = 8, 3.99
            for j in range(count):
                a = (j / (count - 1) - .5) * sweep
                draw.line([((x+sin(a)*offset)*s,(y-cos(a)*offset)*s)
                           for offset in (r+.21,r+1.8)], '#eeeeee', max(1,round(.44*s)))
        else:
            r += 3.27 if style == 'filter' else 1.56 if style == 'send' else .87
            for j in range(11):
                a = (j - 5) * .51
                xx, yy = x + r*sin(a), y - r*cos(a)
                k = (.33 + 1.11*(j/10)**2) * (.79 if style == 'compress' else 1)
                draw.ellipse([(xx-k)*s, (yy-k)*s, (xx+k)*s, (yy+k)*s], '#eeeeee')


def component(dev, p, c, w, d, h):
    style = c.get('style')
    if c['id'] == 'rear.power_switch':
        # Staggered cooling holes beside the rocker, measured from the rear.
        for j in range(13):
            for i in range(4 if j % 2 == 0 else 3):
                x = 18.2 + 4.69*i + 2.345*(j%2)
                seat = S.holder('Vent bore',p,(x,11.1-j*2.32,0))
                S.io_housing.open_well(seat,1.96,depth=4)
                S.cyl(seat,0,0,-3.75,1.04,.15,S.recess,n='Vent interior')
        S.box(p,0,0,-.08,24,22,.9,S.poly,.85,.16,'Rocker seat')
        S.box(p,0,0,.79,18.7,14.2,.35,S.recess,.75,.08,'Power reveal')
        S.box(p,0,0,1.12,16.1,11.8,h-1.12,S.black,.9,.43,'Power key')
        return True
    if p.get('surface') != 'top':
        return False
    if style.startswith('jack_'):
        S.io_housing.phone(p,c,w,h)
        return True
    if style == 'usb_covered':
        S.box(p,0,0,.01,w,d,.45,S.recess,1.24,.14,'USB recess')
        S.box(p,0,0,.4,w-1.29,d-1.27,.42,S.poly,.87,.14,'USB cover frame')
        S.box(p,0,1.49,.79,w-3.31,d-6.7,h-.79,S.black,.78,.21,'Sliding cover')
        S.box(p,0,-d/2+2.26,.83,w-4.2,1.74,.23,S.gel('#ffdc20'),.37,.07,'Status lens')
        S.box(p,0,5.52-d/2,h-.04,7,1.44,.47,S.poly,.51,.14,'Thumb lip')
        return True
    if style == 'lamp_button':
        S.tube(p,0,0,.01,w/2-.36,w/2,.45,S.recess,64,'Switch reveal')
        S.cyl(p,0,0,.13,w/2-.26,h-.21,S.poly,.55,64,'Actuator')
        if c.get('light'):
            S.cyl(p,0,0,h-.1,1.49,.12,S.gel(c['light']),.046,48,'Button lens')
        return True
    if c['id'] == 'mixer.fx_on':
        S.tube(p,0,0,.01,8.71,11.84,.37,S.black,96,'FX seat')
        S.tube(p,0,0,.35,9.12,10.67,.24,S.poly,96,'Shoulder')
    if style in ('round_framed', 'round_dark'):
        # Only the inlaid light guide glows. Mask the cylinder's shoulders.
        r = w / 2
        outer = r-.67
        framed = style == 'round_framed'
        S.tube(p,0,0,.01,r-.42,r+.11,.34,S.recess,72,'Switch reveal')
        S.tube(p,0,0,.08,outer-.02,r-.18,h-.28,S.poly,72,'Cap shoulder')
        if framed:
            S.tube(p,0,0,.08,outer-.81,outer,h-.07,S.gel(c['light']),80,'Light guide')
        rr = outer-.93 if framed else outer
        caption = S.ink.marks.label(c)
        if caption:
            color, base = S.ink.cap_colors(dev.id,c,c['light'],'#15161b')
            tw = 2*rr
            finish = S.mat(f'Cap • {tw:.3f}x{tw:.3f} {color} {base} {caption}',
                           r=.47,glow=.14,image=lambda: S.ink.cap(caption,color,base,tw,tw))
            g = S.M._Part()
            g.turn([(rr-.18,.08),(rr,.35),(rr,h-.25),(rr-.08,h-.08),(rr-.23,h)],finish,72,seal=True)
            S.holder('Key insert',p,mesh=g.mesh('Printed cap',(tw,tw)))
        else:
            S.cyl(p,0,0,.08,rr,h-.07,S.black,.07,72,'Key insert')
        return True
    if c['type'] != 'knob':
        return False
    filter_cap = style in ('filter','resonance')
    r = w/2
    grip = S.mat('V10 trim grey','77777b',.46,.09) if style=='grey_cap_ring' else S.mat('V10 dark grip','28282b',.51,.02)
    stripe = S.gel('#ffea41') if style=='compress' else S.ice

    def shape():
        g = S.M._Part()
        g.turn([(r-.53,.08),(r,.38),(r,1.22),(r*.93,1.85),(r*.82,2.49)],grip,96,seal=True)
        def flutes(i, j):
            return -.49*(0,.5,1,1,.73,.32,0,0)[j]*(.5+.5*cos(tau*i/8))**2
        g.turn([(r*.93,1.74),(r*.975,2.21),(r*.99,2.64),(r*.897,h-1.22),
                (r*.88,h-.79),(r*.84,h-.34),(r*.81,h-.13),(r*.76,h-.065)],
               grip,192 if style=='iso' else 96,seal=True,warp=flutes)
        if filter_cap:
            g.turn([(r*.462,h-.081),(r*.47,h-.01),(r*.585,h-.01),(r*.597,h-.081)],
                   stripe,96,ring=True)
        if style != 'encoder':
            span, offset = (.36,.685) if filter_cap else (.87,.427)
            g.mould([(1.28,r*span,h-.41),(1.19,r*span,h-.061),(.95,r*span,h)],
                    stripe,.21,offset=(0,r*offset,0))
            g.mould([(.98,r*.17,h*.49),(.98,r*.195,h-.34)],
                    stripe,.19,offset=(0,r*.833,0))
        return g
    S.turn(p,'Mixer dial '+style,('six-channel',style,r,h),shape)
    return True
