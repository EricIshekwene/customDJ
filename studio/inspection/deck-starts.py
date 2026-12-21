"""Independent first measurements for layout studies. Needs lab/source-queue.mjs.
Seeds are in a 1000-wide top view. Fit each jog separately on original pixels.
The radius is for finding a contrast edge only. It is not an outer diameter.
"""
import hashlib,json,os
from pathlib import Path
import cv2
import numpy as np

work=Path(os.environ['SCR'])/'sources'
raw=Path(os.getenv('RAW_ROOT',str(Path.home()/'code/gear-builder-assets/dossiers')))
data=json.loads(Path(__file__).with_name('deck-inputs.json').read_text())
result={}
def fit(x,y,a,b,r):
    group=(np.hypot(x-a,y-b)<1.22*r)&(np.hypot(x-a,y-b)>.74*r)
    x,y=x[group],y[group]
    for margin in [3,2,1.5,1.1]:
        dist=np.hypot(x-a,y-b)
        hist=np.bincount(np.rint(dist*2).astype(int),minlength=2*r+5)
        d=(np.argmax(hist[r*2-4:r*2+5])+r*2-4)/2
        use=abs(dist-d)<margin
        u,v=x[use],y[use]
        if len(u)<80:raise ValueError('Too few edge samples')
        a,b,z=np.linalg.lstsq(np.array([u*2,v*2,np.ones_like(u)]).T,u*u+v*v,rcond=None)[0]
        radius=np.sqrt(z+a*a+b*b)
    arcs=np.histogram(np.arctan2(v-b,u-a),bins=16,range=(-np.pi,np.pi))[0]
    if np.count_nonzero(arcs)<12:raise ValueError('Insufficient ring coverage')
    return a,b,radius

for slug,cfg in data.items():
    rec=json.loads((work/(slug+'.json')).read_text())
    if rec['task']['folder']!=cfg['folder']:raise ValueError('Wrong source folder')
    path=next(r['file'] for r in rec['images'] if r['sha256']==cfg['digest'])
    root=raw/cfg['folder']/'raw'
    image=root/path
    if hashlib.sha256(image.read_bytes()).hexdigest()!=cfg['digest']:raise ValueError('Source changed')
    if not (root/('manuals' if '#page=' in cfg['source'] else 'pages')/cfg['source'].split('#')[0]).is_file():
        raise FileNotFoundError(cfg['source'])
    im=cv2.imread(str(image))
    k=im.shape[1]/1000
    gr=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    yy,xx=np.where(cv2.Canny(cv2.GaussianBlur(gr,(5,5),1),25,70)>0)
    x=(xx+.5)/k
    y=(yy+.5)/k
    ox,oy,pw=cfg['body']
    width,depth=cfg['size']
    scale=width/pw
    jogs=[]
    for a,b in cfg['centres']:
        u,v,r=fit(x,y,a,b,cfg['radius'])
        if np.hypot(a-u,b-v)>4:raise ValueError('Check camera alignment')
        jogs.append([round(float((u-ox)*scale),1),round(float((v-oy)*scale),1)])
        centre=(round(u*k),round(v*k))
        cv2.circle(im,centre,round(r*k),(20,35,255),int(1.7*k),cv2.LINE_AA)
        cv2.drawMarker(im,centre,(20,235,255),markerSize=int(24*k),thickness=int(2*k))
    cv2.rectangle(im,(round(ox*k),round(oy*k)),(round((ox+pw)*k),round((oy+depth/scale)*k)),(15,170,240),int(1.5*k))
    overlay=cv2.resize(im,(620,round(620*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(work/(slug+'-overlay.jpg')),overlay[max(0,round(.62*oy)-14):round(.62*(oy+depth/scale))+14])
    result[slug]=dict(size=cfg['size'],tag=cfg['tag'],jogs=jogs)
Path(__file__).with_name('deck-starts.json').write_text(json.dumps(result,indent=2)+'\n')
