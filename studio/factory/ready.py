"""Ready faceplate print, registered to the 315 mm manual drawing.
The flat product view and retailer photos show one shared parameter pair,
separate selector strips and a directional FX rule (not a filled patch).
"""
def panel(d, draw, P, text, segment, white):
    dark, silver = "#191a1e", "#acadb1"
    def strip(x,y,width,caption):
        draw.rectangle(P(x-width/2,y-1.08,x+width/2,y+1.08),fill=silver)
        text(x,y,caption,1.94,width-.6,dark)
    def arrow(x,y,sign,r,ink):
        draw.polygon(P(x+sign*r,y,x-sign*.7*r,y-r,x-sign*.7*r,y+r),fill=ink)
    for side,dx in enumerate((0,196.5),1):
        text(dx+38.5,5.7,'FX UNIT '+str(side),3,16)
        segment(dx+31.7,9.7,dx+87,9.7,silver,.27)
        segment(dx+87,9.7,dx+88.5,11,silver,.27)
        segment(dx+88.5,11,dx+88.5,23.8,silver,.27)
        for x in (39.25,59.25,79.25):
            strip(x+dx,22.9,14,'SEL')
        strip(dx+99.25,27.5,16.5,'FX BEATS // TAP')
        text(dx+99,122,'PARAMETER 1',2.32,14.8)
        strip(dx+99,135,23,'PARAMETER 2')
        for sign in (-1,1):
            arrow(dx+99+sign*8.4,122,sign,.82,white)
            arrow(dx+99+sign*8.4,135,sign,.68,dark)
        for i,caption in enumerate(('HOT CUE','AUTO LOOP','MANUAL LOOP','SAMPLER',
                                   'PITCH PLAY','SCRATCH BANK','LOOP ROLL','BEAT GRID')):
            x=dx+19.5+26.5*(i%4)
            y=165.49+26.5*(i//4)
            text(x+2.2,y,str(i+1)+' '+caption,2.02,18.1,silver)
    for x,sign in ((122.5,-1),(192.5,1)):
        arrow(x,91.2,sign,2.2,dark)
    for x in (135.5,179.5):
        text(x-6.3,121.3,'LPF',2.01,5.5)
        text(x+6.3,121.3,'HPF',2.01,5.5)
    draw.ellipse(P(144.25,77.75,170.75,104.25),fill='#85868b')
    # Follow the printed encoder collar. The lower text is read upright.
    from math import cos,sin,radians
    for word,start,stop,ink in (('BROWSE',205,258,dark),('ENTER',292,336,dark),('BACK',103,77,white)):
        for i,ch in enumerate(word):
            a=radians(start+i*(stop-start)/(len(word)-1))
            text(157.5+11.65*cos(a),91+11.65*sin(a),ch,2.0,1.54,ink)
    # Symbols above the wall-mounted lock and headphones.
    for x,y in ((4.6,14),(309.7,105.5)):
        if x<10:
            draw.arc(P(x-1,y-2.1,x+1,y+.2),180,360,white,2)
            draw.rectangle(P(x-1.5,y-1,x+1.5,y+1.55),outline=white,width=2)
            segment(x,y-.28,x,y+.78,white)
        else:
            draw.arc(P(x-1.75,y-1.9,x+1.75,y+1.6),180,360,white,2)
            for sign in (-1,1):
                a=x+sign*1.48
                draw.rounded_rectangle(P(a-.45,y-.31,a+.45,y+1.51),2,fill=white)
