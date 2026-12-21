"""Six input analogue panel. Machined details inferred from maker and review photos."""
from math import pi, sin, cos
import __main__ as S

def art(dev,draw,s):
    def pt(x,y):return ((x-11)*320*s/734,(y-12.5)*360*s/824.5)
    def frame(x,y,a,b,r=3):
        draw.rounded_rectangle([pt(x,y),pt(a,b)],radius=r*s,outline='#979796',width=max(1,round(.32*s)))
        if y in (42,304,445):
            cut=30 if y==445 else 18 if y==42 else 24
            u=(x+a)/2
            draw.line([pt(u-cut,y),pt(u+cut,y)],fill='#202021',width=max(2,round(.8*s)))
    for i in range(6):
        x=162.85+i*82.5
        frame(x-31,42,x+48,161,1.9)
        frame(x-31,304,x+48,440,2)
        frame(x+6,519,x+41,535,3)
        frame(x-20,546,x,574,1)
        frame(x+11,576,x+32,604,1)
        draw.line([pt(x+48,166),pt(x+48,300)],fill='#b0ada9',width=round(.41*s))
        draw.line([pt(x+48,603),pt(x+48,804)],fill='#b0ada9',width=round(.41*s))
        for j in range(30):
            y=625+j*5.55
            draw.line([pt(x+32,y),pt(x+38,y)],fill='#eeeeec',width=max(1,round(.45*s)))
        for j in range(9):
            for yy in [562,589]:
                xx=x+36+j*2.94 if yy==562 else x+36+j*2.94
                if i<5 and (yy==562 or j<8):draw.ellipse([pt(xx,yy),pt(xx+1.2,yy+1.2)],fill='#a8a8a6')
    for a in [(37,42,113,213),(37,247,113,408),(37,445,113,682),(634,25,712,472),(634,478,712,614)]:frame(*a)
    for c in dev.deck:
        if c['type']!='knob':continue
        x,y=c['x'],c['y']
        big=c['dia']>13
        ring=c['style'].startswith('ring')
        for j in range(11):
            angle=(j-5)*.493
            if c['style']=='ring-low':angle=-angle
            def polar(r):return ((x+sin(angle)*r)*s,(y-cos(angle)*r)*s)
            start=c['dia']/2+.45
            length=2.2 if big else 1.15
            weight=.98 if j==5 else .38
            if ring or c['style']=='sculpt':
                weight=(.49+max(0,j-5)*.32) if not ring else (.45+(10-j)*.12)
                length=1.95 if j in (4,5,6) else 2.55
            draw.line([polar(start),polar(start+length)],'#ededeb',width=max(1,round(weight*s)))

def component(p,c,w,d,h):
    style=c['style']
    satin=S.mat('Carbon phenolic','161719',.52)
    ivory=S.mat('Milk polymer','e2e2d9',.36)
    ruby=S.mat('Vermilion indicator','af2423',.46)
    if c['type']=='channel_fader':
        S.box(p,0,0,.035,3.65,72.42,.085,S.black,.43,.02,'Fader channel')
        S.box(p,0,0,.111,3.1,72,.03,S.recess,.54,.009,'Slot opening')
        root=S.holder('Cap:'+c['id'],p,(0,0,0))
        S.box(root,0,0,.18,2.1,6.8,5.52,S.nickel,.24,.07,'Fader post')
        S.box(root,0,0,4.75,12.1,23.7,5.95,satin,1.4,.67,'Finger saddle')
        for sign in (-1,1):
            lip=S.box(root,0,sign*6.19,9.15,11.96,11.38,3.52,satin,1.13,.65,'Finger rest')
            lip.rotation_euler.x=sign*.21
        S.box(root,0,0,10.63,11.77,1.04,1.16,ivory,.24,.12,'Travel stripe')
        return True
    if style=='post':
        S.cyl(p,0,0,.02,3.14,3.5,S.nickel,.28,48,'Threaded post')
        S.cyl(p,0,0,3.29,w/2,4.71,S.nickel,.32,64,'Ground collar')
        for i in range(24):
            a=i*pi/12
            S.cyl(p,5.7*sin(a),5.7*cos(a),3.55,.23,4.18,S.nickel,.07,10,'Knurl')
        return True
    if c['type']=='knob':
        r=w/2
        S.cyl(p,0,0,.02,r,.62,S.recess,.14,64,'Recess')
        S.cyl(p,0,0,.44,r-.15,1.22,S.poly,.16,64,'Knob base')
        S.cyl(p,0,0,1.56,r-.54,h-1.64,satin,.59,72,'Phenolic sleeve')
        ring=style.startswith('ring')
        angle=2.38 if style=='ring-low' else -2.38 if style in ('ring-high','red','white') and 'booth_' not in c['id'] else 0
        head=S.holder('Index axis',p,(0,0,0))
        head.rotation_euler.z=-angle
        ink=ivory if style!='red' else ruby
        if ring:
            S.tube(p,0,0,h-.15,r-2.04,r-1,.15,ivory,72,'White annulus')
        elif style=='sculpt':
            S.cyl(p,0,0,h-.16,4.5,.16,ivory,.06,64,'White center')
            ink=S.poly
        length=1.95 if ring else r-.58
        S.box(head,0,r-.62-length/2,h-.095,1.16 if not ring else 2,length,.17,ink,.09,.028,'Index line')
        S.box(head,0,r-.555,2.1,1.4 if not ring else 2,.232,h-2.36,ink,.094,.035,'Index spine')
        return True
    if c['type']=='led_meter':
        id=c['id'].split('.')[1]
        lane=1 if id.endswith('meter_r') else 0
        group='main_meter' if 'main' in id else id if id.startswith('ch') else c['id'].replace('.','_')
        for i in range(c['leds']['count']):
            y=(i-(c['leds']['count']-1)/2)*c['leds']['pitch']
            S.tube(p,0,y,.01,1.18,1.57,.22,S.black,36,'Lamp well')
            S.cyl(p,0,y,.06,1.22,.3,S.mat('Smoked acrylic','343538',.28),.11,40,f'LED.mixer.{group}.{lane}.{i}' if group in ('main_meter','ch1_meter','ch2_meter','ch3_meter','ch4_meter') else f'Passive cell {i}')
        return True
    if style in ['clear','opal','recessed_red']:
        r=w/2
        S.cyl(p,0,0,.01,r,.28,S.black,.05,48,'Button well')
        if style=='clear':
            S.tube(p,0,0,.17,r-.97,r-.31,h-.22,S.mat('Smoke lens','414245',.23),56,'Switch lens')
            S.cyl(p,0,0,.24,r-.98,h-.4,S.mat('Switch diffuser','333337',.32),.3,56,'Lens center')
            S.cyl(p,0,0,h-.23,1.18,.16,S.mat('Red lens','68292d',.26),.045,36,'Status jewel')
        else:
            S.cyl(p,0,0,.19,r-.36,h-.19,ivory if style=='opal' else ruby,.64,64,'Button')
        return True
    if c['surface']=='top' and style.startswith('jack_'):
        S.io_housing.phone(p,c,w,h)
        return True
    if style in ('de9','db25'):
        count=9 if style=='de9' else 25
        core=12.5 if count==9 else 34.8
        S.box(p,0,0,.03,10.4,core+1.72,.87,S.nickel,1.76,.13,'D-sub flange')
        S.box(p,0,0,.86,9.45,core,1.68,S.nickel,1.68,.19,'D-sub shield')
        S.box(p,0,0,2.49,8.57,core-.94,.28,satin,1.27,.06,'D-sub insert')
        for j,num in enumerate([count//2+1,count//2]):
            for i in range(num):
                x=1.45-j*2.9;y=(i-(num-1)/2)*2.62
                S.tube(p,x,y,2.74,.48,.74,.23,S.nickel,22,'Contact')
                S.cyl(p,x,y,2.745,.47,.064,S.recess,.028,22,'Contact bore')
        for s in (-1,1):
            S.tube(p,0,s*(d/2-1.95),.04,.88,1.91,2.9,S.nickel,6,'Threaded post')
        return True
    if style=='locking_psu':
        S.tube(p,0,0,.03,5.81,w/2,h-.03,S.nickel,56,'PSU socket')
        S.cyl(p,0,0,.05,5.88,.23,S.black,.06,56,'PSU floor')
        for i in range(4):
            S.cyl(p,3*sin(i*pi/2),3*cos(i*pi/2),.25,.66,h-.64,S.nickel,.11,24,'Power pin')
        return True
    if style=='power_rocker':
        S.box(p,0,0,.03,w,d,.73,S.poly,.94,.19,'Rocker frame')
        tilt=S.holder('Switch pivot',p,(0,0,1.24))
        tilt.rotation_euler.x=.1
        S.box(tilt,0,0,0,w-2,d-3,2,S.black,.98,.31,'Rocker')
        S.box(tilt,0,-4,1.98,.54,2.9,.14,ivory,.04,.035,'Power index')
        S.tube(tilt,0,4,1.98,1.55,2,.1,ivory,32,'Off index')
        return True
    return False
