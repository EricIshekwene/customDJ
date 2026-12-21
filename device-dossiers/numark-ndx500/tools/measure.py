"""NDX500. Manual v1.1 page 4 drawing in PDF points and page 8 elevation."""
import json,math
from pathlib import Path
base=Path(__file__).resolve().parents[1]
src='raw/manuals/NDX500-UserGuide-v1.1.pdf'
top=src+'#page=4'; rear=src+'#page=8'
pic='raw/photos-official/numark_ndx500_angle_web.jpg'
def v(a,c='drw',s=top):return dict(v=a,c=c,src=s)
def pub(a):return v(a,'pub',src+'#page=33')
# The crown follows the outermost perimeter of paths 498–516. Leave room for the switch shoulders.
P=[(0,0),(216,0),(216,267)]+[(round(x,3),round(292-0.001927*(x-108)**2,3)) for x in range(208,7,-10)]+[(0,267)]
C=[];B=[];F=[];A=[];L=[]
d=dict(schema_version='1.1',id=base.name,identity=dict(brand='Numark',model='NDX500',category='player',decks=1),
body=dict(published=dict(width_mm=pub(216),depth_mm=pub(292),height_mm=pub(106),weight_kg=pub(3.2)),
measured=dict(top_face_width_mm=v(216),top_face_depth_mm=v(292),top_face_above_desk_mm=v(89.5,'drw',rear),top_tilt_deg=v(0)),silhouette_top=dict(corner_radius_mm=v(11),points=P),
feet=dict(height_mm=v(6.8,'drw',rear),diameter_mm=v(24,'drw',rear),centres_mm=[[28,27],[188,27],[28,241],[188,241]],conf='Depth estimated from side views.'),
engine=dict(top_color='#111115',body_color='#202127',legend_color='#ebebed',legend_dim_color='#b9b9bc')),
materials=dict(deck=v('black gloss','photo',pic),dial=v('grain and brushed metal','photo',pic)),
specs=dict(speed_range=pub([4,8,16,100]),disc=pub('CD / MP3')),
io=dict(outputs=['line L','line R'],inputs=['USB A','USB B','remote','disc']),
models_3d=dict(exact=None),internals=dict(not_known=['disc mechanism','boards']),reference_links=['raw/sources.json'],
gaps=['The pitch end stops, cover glass thickness, grip profile, chassis draft and disc door depth are photo estimates.'],
top_panel=dict(size_mm=[216,292],controls=C,panels_and_prints=A,screws=[]),
front_panel=dict(size_mm=[216,89.5],controls=F),rear_panel=dict(size_mm=[216,89.5],controls=B,wall_ink=dict(text=L,frames=[])))
def X(x):return round(108+(x-273.97)*216/185.55,2)
def Y(y):return round((y-86.75)*292/250.83,2)
def conf(k='drw'):return dict(pos=k,size=k,h='est',tol_mm=dict(pos=.7,size=.8,h=1.5))
def part(key,n,t,x,y,h,st,**kw):
 C.append(dict(id=key,name=n,type=t,x=X(x),y=Y(y),h=h,style=st,section=key.split('.')[0],surface='top',conf=conf(),src=top,**kw))
def text(x,y,t,w=11,h=2.3):
 a,b=X(x),Y(y)
 A.append(dict(kind='printed_text',rect=[a-w/2,b-h/2,a+w/2,b+h/2],text=t,text_size=h,src=top,conf='drw'))
def key(k,x,y,cap,size,colour='',h=2.15):
 kw=dict(shape='round',dia=size) if isinstance(size,(int,float)) else dict(w=size[0],d=size[1],shape='rect')
 if cap in ('play_pause','eject'):kw['cap_icon']=cap
 elif cap:kw['cap_text']=cap
 if colour:kw['light']=colour
 part(k,k.split('.')[-1].replace('_',' ').capitalize(),'button',x,y,h,'ndx_ring' if colour else 'ndx_clear',**kw)
red='#f1343e'
part('deck.display','Segment LCD','display',273.97,111.3,5.8,'blue_lcd',w=128,d=55,screen=dict(x=108,y=Y(111.3),w=103,d=25.3))
part('media.usb','USB memory','socket',202.76,103.37,1.9,'usb_a',w=22.5,d=16.6)
key('media.eject',202.73,120.98,'eject',15)
for k,y in [('source',139.3),('folder',153.65)]:key('media.'+k,202.73,y,k.upper(),(14.5,10.65))
part('media.track','Track selection','encoder',202.73,172.49,16.5,'push',dia=16.9)
for k,y in [('time',104.2),('single',118.3),('prog',132.55)]:key('mode.'+k,345.21,y,k.upper(),(14.5,10.6))
for i,x in enumerate([241.3,273.97,306.65],1):
 key('deck.'+['loop_in','loop_out','reloop'][i-1],x,146.74,['LOOP IN','LOOP OUT','RELOOP'][i-1],(19.9,9.75),'#ffbd36')
 key('deck.hot_cue_'+str(i),x,163.9,str(i),(19.9,9.75),red)
for k,x,y in [('reverse',236.21,182.79),('brake',220.76,195.66),('scratch',311.74,182.79),('search',327.18,195.67)]:
 key('deck.'+k,x,y,k.upper(),15.1,red,2.4)
key('deck.tap',202.73,232.58,'TAP',15)
key('deck.rec',220.76,163.9,'',11)
key('deck.master_tempo',345.21,146.95,'',11,red)
key('deck.tempo_range',345.21,176.78,'',11,'#d9dfdf')
key('deck.pitch_bend_minus',337.97,301.2,'−',(12.9,10))
key('deck.pitch_bend_plus',351.5,301.2,'+',(12.9,10))
key('deck.cue',203.36,270.22,'CUE',(29,19.3),red,2.7)
key('deck.play',203.36,295.95,'play_pause',(29,19.3),'#42aeff',2.7)
part('deck.jog','Touch sensitive platter','jog_wheel',273.97,242.88,12.6,'radial_grip',dia=138.5,top_dia=106.3,bumps=36)
part('deck.tempo','Pitch adjustment','pitch_fader',345.16,237.82,10.9,'ndx_pitch',shape='slot',orientation='vertical',travel_mm=100,slot=dict(x=X(345.16),y0=Y(191.01),y1=Y(284.64),w=3.25),cap=dict(w=20.2,d=18.7,h=10.9,finish='black ribbed'))
for k,x,y in [('cd',215.2,130.45),('usb',215.2,140.6),('4',345.21,156.49),('8',345.21,161.71),('16',345.21,166.91)]:
 part('lamps.mode_'+k,k+' indicator','led',x,y,.68,'ruby',dia=3.1)
for x,y,t in [(202.7,94,'USB'),(202.7,130,'EJECT'),(215.2,127,'CD'),(218.2,135.2,'MIDI'),(215,144.5,'USB'),(202.7,183.5,'TRACK'),(202.7,186.7,'PUSH +10'),(220.76,172,'REC'),(320,163,'HOT'),(320,165.6,'CUE'),(333,146,'MASTER'),(333,149,'TEMPO'),(354,156.5,'4%'),(354,161.8,'8%'),(354,167,'16%'),(335,162,'100%'),(345,185,'PITCH'),(356,191,'−%'),(356,286,'+%'),(345,309.5,'PITCH BEND'),(249.3,302,'FWD'),(298.3,302,'RWD')]:text(x,y,t,18 if len(t)>6 else 11)
for x,y in [(214.7,111.5),(333.2,111.5),(211.9,217.45),(335.6,217.45),(216.3,318.4),(331.6,318.4)]:d['top_panel']['screws'].append([X(x),Y(y)])
def wall(key,n,x,y,style,w,h,dep,typ='socket'):
 a=round((x-72.94)*216/249.79,2)
 B.append(dict(id='rear.'+key,name=n,type=typ,section='rear',surface='rear',style=style,x=round(216-a,2),x_rear_view=a,z=round((170.4-y)*216/249.79,2),w=w,hgt=h,d=h,protrude=dep,src=rear,conf=conf()))
for s,y,col in [('l',122.91,'white'),('r',139.11,'red')]:wall('audio_'+s,'Line out '+s,122.99,y,'rca_'+col,11.35,11.35,5.8)
wall('usb','USB B',162.84,120.98,'usb_b',12.97,11.7,.8)
wall('remote','Remote',162.65,141.05,'jack_3_5_black',8.4,8.4,1.7)
wall('ac','AC inlet',217.5,120.72,'figure8',27,16.8,1.1)
wall('voltage','Voltage selector',217.5,140.48,'recessed',12.4,6.8,.4,'switch')
wall('power','Power',248.59,120.72,'switch',19.2,13,2.9,'button')
for x,y,t in [(139,122.9,'LEFT'),(139,139,'RIGHT'),(123,151,'LINE OUT'),(163,130.7,'USB'),(163,149.6,'REMOTE'),(248,132,'POWER'),(208,148.6,'115V'),(227,148.6,'230V'),(217,155,'AC IN')]:L.append([round((x-72.94)*216/249.79,2),round((170.4-y)*216/249.79,2),t,2.35,16])
F.append(dict(id='front.slot',name='CD slot',section='front',type='socket',style='disc_slot',surface='front',x=108,z=44,w=166,d=32,hgt=32,protrude=1.2,src=pic,conf=conf('photo')))
(base/'dossier.json').write_text(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
print(len(C),'top')
