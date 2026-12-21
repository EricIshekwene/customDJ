"""Manual issue 2 p4 scaled to 750 px and the rear elevation at 980 px.
Printed positions use the maker's birdseye image. Coordinates in mm."""
from pathlib import Path
import json
base=Path(__file__).resolve().parents[1]
manual='raw/manuals/Model1-User-Guide-iss2_maker.pdf'
top=manual+'#page=4'
drawing=manual+'#page=19'
back='raw/photos-official/playdifferently_model1-back.jpg'
image='raw/photos-official/playdifferently_model1-birdseye.jpg'
def v(a,c='drw',s=drawing):return dict(v=a,c=c,src=s)
def pub(a):return v(a,'pub',manual)
d=dict(schema_version='1.1',id=base.name,identity=dict(brand='PLAYdifferently',model='MODEL 1',maker='Allen & Heath',category='mixer',mixer_channels=6,decks=6),
body=dict(published=dict(width_mm=pub(320),depth_mm=pub(370),height_mm=pub(115),weight_kg=pub(5.4)),
 measured=dict(top_face_width_mm=v(320),top_face_depth_mm=v(360),top_face_above_desk_mm=v(86),top_tilt_deg=v(0)),silhouette_top=dict(corner_radius_mm=v(6,'est',top)),
 feet=dict(height_mm=v(3),diameter_mm=v(21,'est'),centres_mm=[[34.5,34],[285.5,34],[34.5,326],[285.5,326]],conf='251 mm drawing pitch. Fore and aft estimated.'),
 engine=dict(top_color='#202021',body_color='#232427',legend_color='#eeeeec',legend_dim_color='#b9b9bc')),
materials=dict(deck=v('satin charcoal','photo',image),dial=v('black sleeves with contrasting inset pointers','photo',image)),
specs=dict(mix=pub('six channels plus two stereo returns'),faders=v(60,'est',top)),
io=dict(inputs=pub(['6 line pairs','3 RIAA','2 return pairs']),outputs=pub(['XLR','second master','booth','2 AUX','record out'])),
models_3d=dict(exact=None),internals=dict(not_known=['bus boards','power stages','socket wiring']),reference_links=['raw/sources.json'],
gaps=['Published envelope 320 × 370 × 115. Elevation shows a 360 mm plate, 368 overall depth and 104 to the controls. Drawing governs the assembly.','Estimated dial taper, cap rise, lens recesses, travel stops and contact depths.'])
C=[];A=[];B=[];L=[]
d.update(top_panel=dict(size_mm=[320,360],controls=C,panels_and_prints=A,screws=[]),front_panel=dict(size_mm=[320,86],controls=[]),rear_panel=dict(size_mm=[320,86],controls=B,wall_ink=dict(text=L,frames=[])))
def X(x):return round((x-11)*320/734,2)
def Y(y):return round((y-12.5)*360/824.5,2)
def conf(k='drw'):return dict(pos=k,size=k,h='est',tol_mm=dict(pos=.75 if k=='drw' else 1.1,size=.85,h=1.5))
def part(k,n,t,x,y,h,st,**kw):
 C.append(dict(id=k,name=n,type=t,x=X(x),y=Y(y),h=h,style=st,section=k.split('.')[0],surface='top',conf=conf(),src=top,**kw))
def knob(k,x,y,st,n):
 big=st in ['ring-low','ring-high','sculpt']
 dia=15.8 if big else 10.65
 part(k,n,'knob',x,y,18 if big else 16.8,st,dia=dia,skirt_dia=dia,scale=dict(dots=0))
def key(k,x,y,diam,name,st='opal'):
 part(k,name,'button',x,y,4 if diam<8 else 3.3,st,dia=diam,shape='round')
def meter(k,x,y,count,pitch=5.03):
 part(k,'Level meter','led_meter',x,y,.36,'round_diffuser',w=3.2,d=round((count-1)*pitch+3,2),leds=dict(count=count,columns=[X(x)],pitch=pitch,w=2.5,d=2.5))
def text(x,y,t,w=14,h=2.65):
 a,b=X(x),Y(y)
 A.append(dict(kind='printed_text',rect=[a-w/2,b-h/2,a+w/2,b+h/2],text=t,text_size=h,src=image,conf='photo'))
def screw(x,y):d['top_panel']['screws'].append([X(x),Y(y)])
for x in (27.5,727.5):
 for y in (29.5,150,425,699,819.5):screw(x,y)
for xy in [(183,27),(607,27),(149,822),(607,822)]:screw(*xy)
for i in range(6):
 x=162.85+82.5*i;j=i+1
 prefix=f'mixer.ch{j}_'
 for keyname,y,st,n in [('aux1',70.7,'white','Auxiliary 1'),('aux2',136,'white','Auxiliary 2'),('level',203,'red','Trim'),('lpf',271.4,'ring-low','Low pass'),('frequency',340.9,'sculpt','Sculpt frequency'),('mid',408.8,'sculpt','Cut / boost'),('hpf',477.55,'ring-high','High pass')]:
  knob(prefix+keyname,x,y,st,n+' '+str(j))
 key(prefix+'pre',x+28.2,92,6.8,'Pre fade')
 key(prefix+'input',x+28.2,189.1,6.5,'Input mode')
 key(prefix+'drive',x+29.6,228,7.15,'Drive','clear')
 key(prefix+'filter',x-9.8,527.55,10.85,'Master filter select','clear')
 key(f'mixer.cue_ch{j}',x+19.3,561.8,10.6,'Cue A '+str(j))
 key(f'mixer.cue_b_ch{j}',x-9.8,589.4,10.6,'Cue B '+str(j))
 meter(prefix+'meter',x-11.6,681.7,10,5.06)
 fx=X(x+19.55);fy=Y(706.65)
 part(f'mixer.fader_ch{j}',f'Channel {j} fader','channel_fader',x+19.55,706.65,14,'sculpted',cap=dict(w=12.2,d=23.8,h=14,line_color='#eeeeee'),shape='slot',slot=dict(x=fx,y0=round(fy-36,2),y1=round(fy+36,2),w=3.1),travel_mm=60)
 for y in (613.8,798.3):screw(x+19.55,y)
 for dx,y,t in [(9,43,'AUX'),(-16,53,'1'),(-16,118,'2'),(28,104,'PRE'),(28,110,'FADE'),(-12,180,'TRIM'),(28,201,'LINE /'),(28,208,'PHONO' if j in (3,4,5) else 'DSUB'),(10,228,'DRIVE'),(-5,244,'CONTOUR'),(23,252,'LPF'),(-2,304,'SCULPT'),(22,315,'FREQ'),(23,379,'CUT /'),(23,386,'BOOST'),(-11,449.3,'CONTOUR'),(23,458,'HPF'),(24,527,'FILTER'),(-10,554,'CUE'),(22,581,'CUE'),(-10,614,'CH. '+str(j))]:
  text(x+dx,y,t,18 if t=='CONTOUR' else 13 if t in ('FILTER','SCULPT') else 10,2.34 if t!='FILTER' else 2.8)
 text(x-10,564,'A',7,6.6);text(x+22,593,'B',7,6.6)
 for a,t in enumerate(['PK','+9','+6','+3','0','−3','−6','−9','−12','−25']):text(x-2,629.5+11.6*a,t,5,2.3)
 for dx,y,t in [(-14,88,'OFF'),(14,88,'+12'),(-14,153,'OFF'),(14,153,'+12'),(-16,221,'OFF'),(16,221,'+10'),(-18,295,'500Hz'),(24,295,'FLAT'),(0,313,'1kHz'),(-20,367,'70Hz'),(20,367,'7kHz'),(-14,433,'−20'),(14,433,'+8'),(-21,503,'FLAT'),(21,503,'1kHz')]:text(x+dx,y,t,9,2.13)
for j,off in enumerate((0,201),1):
 k='return'+str(j)+'.'
 knob(k+'trim',79.8,70+off,'red','Return trim');knob(k+'level',79.8,189.8+off,'white','Return level')
 key(k+'cue',70,104.7+off,6.55,'Return cue')
 key(k+'filter',70,229+off,7.4,'Return filter','clear')
 meter(k+'meter',68.7,144.8+off,4)
 for x,y,t in [(82,42,'RETURN '+str(j)),(56,58,'TRIM'),(51,105,'CUE'),(53,179,'LEVEL'),(98,222,'TO LOW CUT' if j==1 else 'TO MASTER'),(98,231,'FILTER')]:text(x,y+off,t,24 if x>80 else 11)
 for a,t in enumerate(['PK','+6','0','−15']):text(80,127.6+11.5*a+off,t,6,2.3)
for k,y,st,n in [('res',478,'sculpt','HPF resonance'),('lpf',546,'ring-low','LPF'),('hpf',614,'ring-high','HPF'),('phones_b',714,'red','Monitor B level')]:knob('master.'+k,79.5,y,st,n)
key('master.filter',70.4,665,11,'Filter on','clear')
for k,x,y,st,n in [('main_level',666,202.5,'red','Master 1'),('master_2',666,247,'red','Master 2'),('eq_high',666,299.5,'sculpt','Master HF'),('eq_mid',666,356,'sculpt','Master MF'),('eq_low',666,413,'sculpt','Master LF'),('booth_hi',666,503,'white','Booth HF'),('booth_lo',666,547,'white','Booth LF'),('booth_level',666,591.5,'red','Booth level'),('cue_mix',666,670,'red','Monitor A mix'),('cue_level',666,714,'red','Monitor A level')]:knob('mixer.'+k,x,y,st,n)
key('mixer.eq_on',656.5,457,11,'Equalizer on','clear')
key('mixer.split_cue',656.5,633,6.65,'Split cue')
for k,x in [('l',654.8),('r',692.6)]:meter('mixer.main_meter_'+k,x,123.3,10)
for a,t in enumerate(['PK','+9','+6','+3','0','−3','−6','−9','−12','−25']):text(673,71+11.56*a,t,6,2.45)
for k,x,y,r,st in [('rec',650,51.3,6,'jack_3_5_black'),('a',658.6,761,10.8,'jack_6_35_gold'),('a_mini',650.5,795.3,6.5,'jack_3_5_black'),('b',71.8,761,10.8,'jack_6_35_black'),('b_mini',63.6,795.3,6.5,'jack_3_5_black')]:
 part('phones.'+k,'Record out' if k=='rec' else 'Headphone '+k,'socket',x,y,1,st,dia=r)
key('aux.light',605,60,6.7,'Meter illumination')
for x,y,t in [(79,446,'MASTER FILTER'),(49,463,'HPF'),(49,471,'RES'),(47,526,'LPF'),(47,595,'HPF'),(98,658,'MASTER'),(98,666,'FILTER'),(98,674,'ON'),(55,695,'LEVEL'),(69,783,'CUE B'),(656,783,'CUE A'),(34,714,'CUE'),(712,713,'CUE'),(674,26,'MASTER'),(675,43,'RECORD'),(675,51,'OUT'),(690,189,'1'),(690,232,'2'),(694,278,'EQ HF'),(694,335,'EQ MF'),(694,392,'EQ LF'),(685,457,'EQ ON'),(669,476,'BOOTH'),(693,491,'EQ HF'),(693,535,'EQ LF'),(695,583,'LEVEL'),(683,629,'SPLIT'),(683,637,'CUE'),(697,652,'SOURCE'),(693,693,'LEVEL')]:text(x,y,t,26 if t=='MASTER FILTER' else 15,2.75)
text(34,730,'B',10,7);text(712,730,'A',10,7)
def wall(k,n,x,y,st,size,h,typ='socket'):
 a=round((x-64)*320/848,2);b=round((326-y)*86/233,2)
 prop=dict(dia=size) if isinstance(size,(int,float)) else dict(w=size[0],hgt=size[1],d=size[1])
 B.append(dict(id='rear.'+k,name=n,type=typ,section='rear',surface='rear',style=st,x=round(320-a,2),x_rear_view=a,z=b,protrude=h,src=back,conf=conf('photo'),**prop))
def label(x,y,t,w=12,h=2.6):L.append([round((x-64)*320/848,2),round((326-y)*86/233,2),t,h,w])
for x in [147,267,364,461.5,559,656,753,855,272,368,466,563]:
 if x==147:continue
 for y0,y1 in ([(129,312)] if x==855 else [(110,187)] if x in (267,364,461.5,559,656,753) else [(217,310)]):
  A1=round((x-64)*320/848,2)
  d['rear_panel']['wall_ink']['frames'].append([A1-7.8,round((326-y1)*86/233,2),A1+7.8,round((326-y0)*86/233,2)])
d['front_panel']['screws']=[[10,21],[310,21],[10,69],[310,69]]
d['rear_panel']['screws']=[[10,21],[310,21],[10,69],[310,69]]
for j,x in enumerate([753,656,559,461.5,364.5,267.5],1):
 for side,y,clr in [('l',127,'white'),('r',165,'red')]:
  wall(f'ch{j}_{side}',f'Ch {j} {side.upper()}',x,y,'rca_'+clr,10.8,5.7)
  label(x+26,y,side.upper(),3)
 label(x,105,f'CH.{j} IN')
 if j in [3,4,5]:
  wall(f'gnd_{j}',f'Signal ground {j}',x-45,185,'post',11.6,8,'terminal')
  wall(f'riaa_{j}',f'RIAA {j}',x-40,214,'recessed_red',5.6,1.6,'button')
  label(x-1,197,'RIAA',11,2.5);label(x-1,207,'PRESSED',14,2.3)
for k,x,y in [('aux_1',563,242),('aux_2',466,242),('booth',368,242),('master_2',272,240),('return_1',855,150),('return_2',855,242)]:
 for off,s in [(0,'l'),(43,'r')]:wall(k+'_'+s,k.upper()+' '+s.upper(),x,y+off,'jack_6_35_hex',12.8,4)
 label(x,y+22,k.upper().replace('_',' '),15,2.25)
for s,y in [('l',179),('r',260)]:
 wall('master_'+s,'Master '+s.upper(),147,y,'xlr_male',22,2.4)
 label(111,y,s.upper(),3)
wall('power','Power',206,171,'power_rocker',[14.8,21.6],3.5,'button')
label(206,122,'POWER');label(206,131,'OFF');label(206,211,'ON')
for i,y in enumerate([236,285],1):
 wall('psu'+str(i),'Power supply '+str(i),225,y,'locking_psu',14.7,2.8)
 label(199,y+8,'PSU '+str(i),10,2.1)
for i,x in enumerate([419,515,617,714,811]):
 wall('link_in' if not i else 'link_out' if i==1 else 'db25_'+str(i-1),'Link' if i<2 else 'DSUB input '+str(i-1),x,268 if i<2 else 238,'de9' if i<2 else 'db25',[10.5,24 if i<2 else 44],3)
 if i<2:
  d['rear_panel']['wall_ink'].setdefault('vertical',[]).append([round((x-64)*320/848-8.5,2),21.4,['LINK IN','LINK OUT'][i],2.7,18])
 else:label(x,140,['LINK IN','LINK OUT','DSUB 2','DSUB 1','DSUB OUT'][i],17,2.25)
(base/'dossier.json').write_text(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
print(len(C),'top',len(B),'rear',len(A),'labels')
