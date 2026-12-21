"""Four-channel analogue Xone mixers. Dimensions from the panel drawings."""
import __main__ as S
from math import sin, cos, tau, radians


def scales(dev, draw, s):
    color = '#f1f3f7'
    for q in dev.deck:
        if q['type'] != 'knob':
            continue
        x, y = q['x'], q['y']
        style = q.get('style')
        r = q['dia']/2
        if style == 'vcf':
            if q['id'].endswith('freq'):
                for j in range(7):
                    angle = radians(j*45-135)
                    dx,dy = x+11.24*sin(angle),y-11.24*cos(angle)
                    rad = 1+.354*j
                    draw.ellipse([s*(dx-rad),s*(dy-rad),s*(dx+rad),s*(dy+rad)],color)
            else:
                for dx in (-1,1):
                    draw.line([((x+dx*t*.5)*s,(y+t*.866)*s) for t in [r+.4,r+2.2]],color,3)
        elif style in ('mic','eq'):
            for j in range(11):
                rad = r+.73+(j/10)*.97
                angle = -242+30*j
                draw.arc([s*(x-rad),s*(y-rad),s*(x+rad),s*(y+rad)],
                         angle-11,angle+12,color,max(2,round(s*(.51+.096*j))))
        elif style == 'lobed':
            for i in range(3):
                u=x-3.6+i*3.6
                draw.line([(s*(u-1),s*(y+10)),(s*u,s*(y+9)),(s*(u+1),s*(y+8-i*.32))],color,3)
        elif style not in ('output','px_interval'):
            for j in range(9):
                a = radians(j*33-132)
                draw.line([((x+t*sin(a))*s,(y-t*cos(a))*s) for t in [r+.41,r+1.84]],
                          color,max(2,round(s*(.66 if style=='big' else .4))))
    if dev.id == 'allen-heath-xone-92-mk2':
        for x in [85,259]:
            for y,dy in [(248,-1.36),(268,0),(288,1.36)]:
                draw.line([(s*(x-1.6),s*(y+1)),(s*x,s*(y+1+dy)),(s*(x+1.6),s*(y+1))],color,3)


def part(dev,p,c,w,d,h):
    style = c.get('style')
    if p.get('surface') != 'top':
        if style == 'xlr_female_fixed':
            # The unlatched mic socket leaves space for clean-feed selectors.
            import bpy
            import flx_housing
            seat = S.holder('Mic socket',p)
            flx_housing.dmx(seat)
            for child in tuple(seat.children):
                if child.name.startswith('Latch '):
                    bpy.data.objects.remove(child,do_unlink=True)
            S.io_housing.open_well(seat,19.03)
        elif style == 'power_push':
            S.tube(p,0,0,.01,w*.44,w*.55,.53,S.nickel,64,'Switch collar')
            S.cyl(p,0,0,.09,w*.46,h-.09,S.black,.54,64,'Power actuator')
        elif style == 'clean_feed':
            S.box(p,0,0,.01,w+.6,d+.6,.65,S.black,.44,.19,'Selector recess')
            S.box(p,0,0,.63,w-.52,d-.52,h-.63,S.ice,.44,.2,'Clean feed switch')
        elif style == 'fuse':
            S.cyl(p,0,0,.01,w*.5,h-.64,S.poly,.46,72,'Fuse collar')
            S.cyl(p,0,0,h-.66,w*.41,.64,S.black,.21,72,'Fuse holder')
            S.box(p,0,0,h-.04,w*.59,1.28,.07,S.recess,.27,.03,'Release slot')
        else:
            return False
        return True
    if dev.id == 'allen-heath-xone-px5':
        import px5
        if px5.component(p,c,w,d,h):
            return True
    if style.startswith('jack_'):
        S.io_housing.phone(p,c,w,h)
        return True
    if c['type'] == 'led_meter':
        labels = c['id'].split('.')[1]
        if labels.startswith('main_meter'):
            labels = 'main_meter'
        leds = c['leds']
        for i, code in enumerate(reversed(leds['colors'])):
            tint = ''.join('%02x'%round(int(code[j:j+2],16)*.34) for j in [1,3,5])
            y = (i - (leds['count']-1)/2) * leds['pitch']
            S.tube(p,0,y,.01,1.28,1.72,.21,S.poly,48,'LED seat')
            S.cyl(p,0,y,.11,1.39,h-.11,S.mat('Lens '+code,tint,.24),.17,48,
                  f'LED.mixer.{labels}.0.{i}')
        return True
    if c['type'] == 'led':
        lens = S.gel(c['light']) if c.get('lit') else S.mat('Smoke LED','2b232d',.19)
        S.tube(p,0,0,.01,w*.42,w*.52,.18,S.recess,48,'Light collar')
        S.cyl(p,0,0,.11,w*.452,h-.11,lens,.25,48,'Status lamp')
        return True
    if style == 'return':
        x,y,_,sw,sd = S.slot(c)
        S.box(p,0,0,.01,sw+.63,sd,.15,S.recess,.48,.05,'Slot opening')
        cap = S.holder('Cap:'+c['id'],p,(c['x']-x,y-c['y'],0))
        # The two monitor faders have a tall, concave finger rest.
        S.box(cap,0,0,.13,2.47,6.4,4.1,S.nickel,.42,.24,'Slide post')
        S.box(cap,0,0,3.87,10.74,24.36,7.13,S.poly,1.39,.87,'Saddle')
        for side in (-1,1):
            S.box(cap,0,side*10.6,4.5,11.62,4.55,9,S.black,1.12,.91,'Grip end')
        S.box(cap,0,0,10.95,10.49,.94,.17,S.ice,.36,.06,'Inlaid index')
        return True
    if style == 'toggle':
        S.tube(p,0,0,.02,1.8,w/2,.97,S.nickel,6,'Toggle nut')
        S.tube(p,0,0,.82,1.4,w*.391,1.54,S.steel,64,'Threaded bushing')
        S.cyl(p,0,0,.81,1.14,h-1.03,S.nickel,.48,60,'Toggle')
        S.cyl(p,0,0,h-4,1.39,4,S.nickel,.6,64,'Toggle tip')
        return True
    if c['type'] == 'button':
        r = w*.5
        ring = c.get('ring_light')
        if ring:
            outer = ring['outer_dia']/2
            tone = S.gel(ring['color']) if ring['lit'] else S.mat('Smoke surround','3c424e',.26,.27)
            S.tube(p,0,0,.01,r-.21,outer+.34,.21,S.recess,80,'Button collar')
            S.tube(p,0,0,.18,r+.15,outer,.42,tone,80,'Optical ring')
            S.tube(p,0,0,.57,r+.47,outer-.28,.24,tone,80,'Lens lip')
        else:
            S.tube(p,0,0,.01,r-.35,r+.27,.25,S.recess,60,'Actuator seat')
        S.cyl(p,0,0,.01,r,h-.01,S.poly,.73,72,'Round actuator')
        return True
    if c['type'] not in ('knob','rotary_switch','encoder'):
        return False
    r = w/2
    grip = S.mat('Xone charcoal rubber','1e1e24',.51,.03)
    def shape():
        g = S.M._Part()
        g.turn([(r-.37,.08),(r,.41),(r,1.64),(r-.29,1.94),(r*.81,2.22)],S.poly,96,seal=True)
        def ripple(i, j):
            return -.38*(0,.5,1,1,1,.38,0)[j]*(.5+.5*cos(tau*i/8))**2
        g.turn([(r*.91,1.86),(r*.94,2.18),(r*.93,2.92),(r*.86,h-1.05),
                (r*.84,h-.51),(r*.789,h-.15),(r*.75,h-.04)],
               grip,96,seal=True,warp=ripple)
        if style == 'px_select':
            return g
        line = S.ice
        if style in ('px_level','px_focus','px_decay','px_interval'):
            color = dict(px_level='42e8de', px_focus='56e4a1', px_decay='fa2f44', px_interval='fafafa')
            line = S.mat('Illuminated index '+style, color[style],.27,.06,.53)
        g.mould([(1.11,r*.915,h-.42),(1.12,r*.89,h-.064),(.93,r*.85,h)],
                line,.21,offset=(0,r*.421,0))
        g.mould([(1.02,r*.18,1.84),(1,r*.165,h-.26)],
                line,.165,offset=(0,r*.833,0))
        return g
    S.turn(p,'Rubber dial '+style,('Xone',style,r,h),shape)
    return True
