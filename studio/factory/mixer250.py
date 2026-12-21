"""Compact mixers. Plate and connector legend coordinates are in millimetres.
The molded sections and tooth profiles are inferred from the oblique images.
"""
from math import cos, tau
import __main__ as S


V10 = ('djm-v10', 'djm-v10-lf')
EUPHONIA = 'alphatheta-euphonia'
MODEL1 = 'playdifferently-model-1'
XONE23 = "allen-heath-xone-23c"
XONE = ('allen-heath-xone-92-mk2', 'allen-heath-xone-px5')
MODELS = {*XONE, XONE23, MODEL1, EUPHONIA, *V10, 'djm-250mk2', 'djm-450', 'djm-a7', 'djm-750mk2'}


def deck(dev, case):
    if dev.id == "djm-750mk2":
        import mixer750
        mixer750.lip(dev, case)
    if dev.id == EUPHONIA:
        import euphonia
        euphonia.bridge(dev,case)
    if dev.id == 'allen-heath-xone-px5':
        import px5
        px5.vents(dev, case)
    if dev.id in MODELS:
        for x, y in dev.data['top_panel'].get('screws', []):
            if dev.id == 'allen-heath-xone-px5':
                px5.fastener(case,x-dev.W/2,dev.D/2-y)
            else:
                S.screw(case, x - dev.W / 2, dev.D / 2 - y, 0, 3.15)
        for face, angle in [('front',0),('rear',tau/2),('right',tau/4),('left',-tau/4)]:
            if dev.id not in (*XONE, MODEL1, EUPHONIA, *V10, 'djm-250mk2', 'djm-450', 'djm-a7', 'djm-750mk2'):
                break
            panel = dev.data.get(face+'_panel') or {}
            for offset, z in panel.get('screws', []):
                x = (offset-dev.W/2 if face=='front' else dev.W/2-offset) if face in ('front','rear') else dev.W/2-.29 if face=='right' else -dev.W/2+.29
                y = -dev.D/2+.01 if face=='front' else dev.D/2-.01 if face=='rear' else dev.D/2-offset
                seat = S.holder('Wall fastener', case, (x,y,z-dev.H))
                seat.rotation_euler = (tau/4,0,angle)
                S.screw(seat,0,0,0,2.94)


def pattern(dev, draw, s):
    if dev.id == 'allen-heath-xone-px5':
        import px5
        px5.art(draw,s)
    if dev.id == XONE23:
        import mixer23
        mixer23.art(dev, draw, s)
    if dev.id == MODEL1:
        import model1
        model1.art(dev, draw, s)
    if dev.id not in MODELS:
        return
    if dev.id in V10:
        import v10
        v10.dots(dev, draw, s)
    if dev.id == EUPHONIA:
        import euphonia
        euphonia.artwork(draw,s)
    for x0, y0, x1, y1 in dev.data['top_panel'].get('stipple', []):
        # Approximately one dot per mm in the top press views.
        for x in range(round(x0*s)+2, round(x1*s), round(s)):
            for y in range(round(y0*s)+2, round(y1*s), round(s)):
                draw.rectangle((x, y, x+1, y+1), '#939399')
    if dev.id == 'djm-250mk2':
        light = '#ededee'
        for x, sign in ((64, 1), (166, -1)):
            for y, height in ((58.6, 84), (115.6, 90)):
                draw.line([(s*(x+3*sign),s*y), (s*x,s*y),(s*x,s*height)],light,2)
        # Crossfader shape symbols alongside the bypass setting.
        for x in [113, 120]:
            for direction in (-1,1):
                edge=x+2.4*direction
                draw.line([(s*edge,205.6*s),(s*(x+.6*direction),203*s),
                           (s*(x-2.4*direction if x==113 else x),203*s)], light, 2)


def wall(dev, which, draw, s, lettering, xy):
    if dev.id not in MODELS and dev.id!="numark-ndx500":
        return False
    data = (dev.data.get(which+'_panel') or {}).get('wall_ink')
    if not data:
        return False
    light, dark = '#e0e1e3', '#121214'
    bars = data.get('bars', [])
    for kind in ('frames', 'bars'):
        for x, z, a, b in data.get(kind, []):
            draw.rectangle((xy(x,b),xy(a,z)),
                           fill=light if kind=='bars' else None,outline=light,width=max(1,round(.35*s)))
    for x, z, caption, height, width in data.get('text', []):
        invert = any(x0<=x<=x1 and z0<=z<=z1 for x0,z0,x1,z1 in bars)
        lettering(draw,xy(x,z),caption,dark if invert else light,height*s,width*s)
    for x, z, caption, height, width in data.get('vertical', []):
        from PIL import Image, ImageDraw
        mask=Image.new('L',(round(width*s),round(height*s*1.5)))
        lettering(ImageDraw.Draw(mask),(mask.width/2, mask.height/2),caption,255,height*s,width*s)
        mask=mask.transpose(Image.Transpose.ROTATE_90)
        u,v=xy(x,z)
        draw.bitmap((u-mask.width//2,v-mask.height//2),mask,fill=light)
    if dev.id == XONE23:
        import mixer23
        mixer23.wall(which, draw, xy, light, s)
    if dev.id == 'djm-250mk2' and which == 'rear':
        x, y = xy(12.8,36)
        draw.arc([x-2.3*s,y-2.3*s,x+2.3*s,y+2.3*s],298,602,light,2)
        draw.line([x,y-2.8*s,x,y-.2*s],light,2)
    if dev.id == 'djm-250mk2' and which == 'front':
        x, y = xy(40,57.4)
        draw.arc([x-1.7*s,y-2*s,x+1.7*s,y+1.5*s],180,360,light,3)
        for side in [-1,1]:
            draw.line([x+1.55*s*side,y-.25*s,x+1.55*s*side,y+1.5*s],light,7)
    return True


def component(dev, p, c, w, d, h):
    if dev.id == XONE23:
        import mixer23
        return mixer23.part(p, c, w, d, h)
    if dev.id == MODEL1:
        import model1
        return model1.component(p,c,w,d,h)
    if dev.id not in MODELS:
        return False
    if dev.id in XONE:
        import xone
        return xone.part(dev,p,c,w,d,h)
    if dev.id == EUPHONIA:
        import euphonia
        return euphonia.component(dev,p,c,w,d,h)
    if dev.id == 'djm-750mk2':
        import mixer750
        if mixer750.part(p,c,w,d,h):
            return True
    if dev.id == 'djm-a7':
        import mixer_a7
        if mixer_a7.part(p,c,w,d,h):
            return True
    if dev.id in V10:
        import v10
        if v10.component(dev, p, c, w, d, h):
            return True
    if dev.id == 'djm-250mk2' and c.get('style','').startswith('rca'):
        S.io_housing.phono(p,c,w)
        for child in p.children:
            if child.name.startswith('RCA barrel'):
                for slot in child.material_slots:
                    slot.link = 'OBJECT'
                    slot.material = S.nickel
        return True
    if c['id'] == 'rear.power':
        S.tube(p,0,0,.01,4.72,6.25,.32,S.poly,64,'Switch seat')
        S.tube(p,0,0,.29,5.94,6.25,.09,S.ice,64,'Switch rim')
        S.cyl(p,0,0,.05,w/2,max(.35,h-.05),S.black,.41,64,'Power button')
        return True
    if p.get('surface') != 'top':
        return False
    if c['id'] == 'send.usb' and c.get('style') == 'usb_a_covered':
        S.box(p,0,0,.01,21.5,16.7,.28,S.recess,.91,.08,'Port recess')
        S.box(p,0,0,.23,20.3,15.43,h-.23,S.poly,.62,.26,'Sliding cover')
        for i in range(3):
            S.box(p,0,-4.2-.86*i,h-.03,13.4,.38,.22,S.black,.17,.07,'Thumb ridge')
        return True
    kind = c['type']
    if kind == 'rotary_switch':
        import dials
        dials._flx(dev,p,c,w,h)
        return True
    if kind == 'switch':
        # A horizontal slide with a knurled lip. Keep the outer pocket fixed.
        S.box(p,0,0,.01,w,d,.22,S.recess,.74,.08,'Slide pocket')
        height = max(.56,h-.2)
        sw = min(6.35, w*.48)
        sd = d-.98
        S.box(p,0,0,.2,sw,sd,height-.14,S.poly,.55,.17,'Slide')
        for side in (-1,1):
            S.box(p,side*sw*.36,0,height+.04,.57,sd-.76,.16,S.black,.19,.06,'Grip edge')
        return True
    if kind != 'knob':
        return False
    style = c.get('style')
    chrome = style in ('silver','knob_silver_fluted')
    grey = style in ('grey_cap_ring','knob_silver')
    white = style in ('white_cap_ring','knob_white_skirt')
    foot = c.get('skirt_dia',w)/2
    r = foot if chrome else min(w/2, 6.9 if grey else 7.25)
    grip = (S.mat('Turned aluminium','b4b5b8',.27,.84) if chrome else
            S.mat('Trim polymer','79797e',.42,.13) if grey else
            S.mat('Tactile rubber','232327',.52,.02))
    skirt = S.ice if white else grip if grey else S.poly
    def shape():
        g = S.M._Part()
        g.turn([(foot-.5,.08),(foot,.32),(foot,1.39),(foot-.37,1.88),
                (r*.94,2.3),(r*.77,2.52)],skirt,96,seal=True)
        # The observed edge has twelve shallow, rounded thumb scallops.
        def flute(i, j):
            return -.56 * (0,.45,1,1,.93,.65,0,0)[j] * (.5+.5*cos(tau*i/8))**2
        g.turn([(r*.93,2.08),(r*.98,2.45),(r,2.87),(r*.89,h-1.04),
                (r*.869,h-.54),(r*.83,h-.23),(r*.775,h-.07),(r*.72,h-.035)],
               grip,96,seal=True,warp=flute)
        if chrome:
            for index in range(4):
                rr = r*(.54+.048*index)
                g.turn([(rr-.043,h-.04),(rr,h-.017),(rr+.027,h-.04)],
                       S.nickel,96,ring=True)
        g.mould([(1.27,.83*r,h-.43),(1.19,.826*r,h-.065),(.97,.811*r,h)],
                S.ice,.22,offset=(0,.435*r,0))
        g.mould([(1.01,.14*r,h*.48),(1.01,.17*r,h-.27)],
                S.ice,.18,offset=(0,r*.852,0))
        return g
    S.turn(p,'Mixer dial '+style,('compact mixer',style,foot,r,h),shape)
    return True
