"""Project the as-exported GLB against three independent local orthogonal and angled views.
OpenCV and NumPy are required. Original image files are only used for optional private overlays.
"""
import itertools, argparse, json, struct
from pathlib import Path
import cv2, numpy as np
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('glb',type=Path)
p.add_argument('--photos',type=Path,help='Private photos-official directory')
p.add_argument('--overlays',type=Path,help='Private output directory, requires --photos')
args=p.parse_args()
if args.overlays:
    assert args.photos
    args.overlays.mkdir(parents=True,exist_ok=True)
with args.glb.open('rb') as f:
    sig,version,total,n,tag=struct.unpack('<4sIII4s',f.read(20))
    assert (sig,version,tag)==(b'glTF',2,b'JSON')
    g=json.loads(f.read(n))
def to_world(node,parent):
    # This exporter stores TRS, in glTF's right-handed Y-up frame.
    assert 'matrix' not in node
    x,y,z,w=node.get('rotation',(0.,0.,0.,1.))
    m=np.eye(4)
    m[:3,:3]=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
                       [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
                       [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]) @ np.diag(node.get('scale',(1.,1.,1.)))
    m[:3,3]=node.get('translation',(0.,0.,0.))
    return parent @ m
centers,bounds={},{}
def walk(i,parent):
    node=g['nodes'][i]
    world=to_world(node,parent)
    name=node['name']
    centers[name]=world[:3,3].copy()
    parts=[walk(j,world) for j in node.get('children',[])]
    if 'mesh' in node:
        for prim in g['meshes'][node['mesh']]['primitives']:
            a=g['accessors'][prim['attributes']['POSITION']]
            box=np.array(list(itertools.product(*zip(a['min'],a['max']))))
            parts.append(box@world[:3,:3].T+world[:3,3])
    pts=np.vstack(parts) if parts else centers[name][None,:]
    bounds[name]=np.array([pts.min(0),pts.max(0)])
    return bounds[name]
for i in g['scenes'][g['scene']]['nodes']:
    walk(i,np.diag([1000.,1000.,1000.,1.]))
# Pixel landmarks manually read from native images. Front rows are relative to the crop starting at y=450.
front=dict(mic2_on=(203,154),mic2_level=(258,146),mic2_high=(318,146),mic2_low=(378,146),
           xf_tension=(897,111),xf_assign_ch3=(725,188),xf_assign_ch1=(814,188),
           xf_contour=(897,177),xf_assign_ch2=(980,188),xf_assign_ch4=(1069,188),
           cue_mix=(1382,145),cue_level=(1442,145),split_cue=(1498,155),
           phones_quarter=(1548,152),phones_mini=(1587,160))
rear=dict(power=(70,149),ac_in=(163,150),fan=(270,143),usb_b=(555,156),usb_a=(595,156),
          main_xlr_r=(731,141),main_xlr_l=(792,141),stereo_mono=(860,153),
          main_rca_l=(890,122),main_rca_r=(890,154),booth_l=(937,111),booth_r=(937,154),
          line_phono_4=(995,153),ch4_rca_l=(1029,122),ch4_rca_r=(1029,154),
          ch3_rca_l=(1065,122),ch3_rca_r=(1065,154),line_phono_3=(1100,153),
          ground=(1098,102),mic2_in=(1166,135),mic1_in=(1226,135))
def assess(name,file,landmarks,projection,shape,anchors=None):
    im=None
    if args.photos:
        im=cv2.imread(str(args.photos/file))
        assert im.shape[:2]==shape
    errors=[]
    for key,(xyz,uv) in landmarks.items():
        estimated=projection(np.array(xyz))
        diff=estimated-uv
        errors.append(np.linalg.norm(diff))
        print(f'{key:26} dx {diff[0]:6.2f}  dy {diff[1]:6.2f}  error {errors[-1]:6.2f}')
        if args.overlays:
            cv2.circle(im,tuple(np.rint(uv).astype(int)),5,(0,225,255),1,cv2.LINE_AA)
            cv2.drawMarker(im,tuple(np.rint(estimated).astype(int)),(255,255,0),cv2.MARKER_CROSS,7,1,cv2.LINE_AA)
    print(name,len(errors),'mean, median, p95, max px',np.round([np.mean(errors),np.median(errors),np.quantile(errors,.95),max(errors)],3))
    if args.overlays:
        if anchors is not None:
            for pt in anchors:cv2.circle(im,tuple(np.rint(pt).astype(int)),4,(80,100,255),2,cv2.LINE_AA)
        cv2.imwrite(str(args.overlays/(name+'.png')),im)
# Match the photographed case at its upper left and upper right ends. No controls in this fit.
x0,x1=bounds['RailLeft'][0,0],bounds['RailRight'][1,0]
height=bounds['PanelLeft'][1,1]
for name,file,points,sign,left,right,upper,offset,shape in [
    ('front','serato-front-xl.jpg',front,1,111.5,1684.5,532.5,450,(1200,1800)),
    ('rear','rane-rear-89e415.jpg',rear,-1,4.5,1733.5,61.5,0,(268,1739))]:
    px=(right-left)/(x1-x0)
    def straight(xyz):
        return np.array([(left+right)/2+sign*xyz[0]*px,upper+(height-xyz[1])*px])
    fit={key:(centers[name+'.'+key],[u,v+offset]) for key,(u,v) in points.items()}
    assess(name,file,fit,straight,shape)
    if name=='rear' and straight(fit['main_xlr_r'][0])[0]>straight(fit['main_xlr_l'][0])[0]:
        print('WARNING: Main XLR IDs are reversed relative to the printed R and L legends.')
        print('Physical center positions with channel labels ignored:')
        fit['main_xlr_l'],fit['main_xlr_r']=(fit['main_xlr_r'][0],fit['main_xlr_l'][1]),(fit['main_xlr_l'][0],fit['main_xlr_r'][1])
        assess('rear_geometry',file,fit,straight,shape)
# Estimate pinhole camera pose from panel bounds and break lines, holding out ALL controls.
def corner(part,ix,iy,iz):
    return bounds[part][[ix,iy,iz],[0,1,2]]
xyz=np.array([corner('PanelLeft',0,1,0),corner('PanelLeft',0,1,1),
              corner('PanelRight',1,1,0),corner('PanelRight',1,1,1),
              corner('PanelLeft',1,1,1),corner('PanelRight',0,1,1),
              corner('Front1',0,0,1),corner('Front1',1,0,1)])
uv=np.array([(386.,293.),(62.,423.),(1156.,545.),(896.,798.),
             (290.,524.),(524.,629.),(294.,602.),(524.,714.)])
def fit_pose(f):
    K=np.array([[f,0.,599.5],[0.,f,599.5],[0.,0.,1.]])
    _,r,t=cv2.solvePnP(xyz,uv,K,None,flags=cv2.SOLVEPNP_ITERATIVE)
    def project(x):
        return cv2.projectPoints(x,r,t,K,None)[0].reshape(-1,2)
    return np.mean(np.sum((project(xyz)-uv)**2,axis=1))**.5,project
f=600.
for fs in [range(600,5001,25),range(-24,25)]:
    values=fs if fs.start>0 else [f+i for i in fs]
    f=min(values,key=lambda q:fit_pose(q)[0])
rms,P=fit_pose(f)
print('Camera focal length px',f,'fit RMS px',round(rms,3))
print('Anchor residuals',np.round(P(xyz)-uv,2))
hero={}
def add(group,**points):
    for key,target in points.items():
        n=group+'.'+key
        q=centers[n].copy()
        if group=='front':
            if key.startswith('phones'):q[2]=bounds[n][1,2]
        else:q[1]=bounds[n][1,1]
        hero[n]=(q,target)
add('deck_left',beat_jump_back=(393,304),beat_jump_fwd=(410,309),slip=(503,340),censor=(523,346),
    beat_jump_length=(429,301),scroll_load=(572,345),cue=(153,400),start_stop=(117,413),
    platter=(366,355),pitch_fader=(424,417),acapella=(313,486),instrumental=(290,498),
    pad_1=(169,421),pad_2=(195,432),pad_3=(220,443),pad_4=(248,455),
    pad_5=(144,432),pad_6=(169,443),pad_7=(195,455),pad_8=(222,466))
add('deck_right',beat_jump_back=(849,453),beat_jump_fwd=(875,462),slip=(1008,507),censor=(1038,517),
    beat_jump_length=(904,454),scroll_load=(1109,519),cue=(627,597),start_stop=(592,618),
    platter=(871,534),pitch_fader=(994,628),acapella=(896,734),instrumental=(877,752),
    pad_1=(663,631),pad_2=(704,648),pad_3=(745,666),pad_4=(789,684),
    pad_5=(638,648),pad_6=(679,665),pad_7=(721,684),pad_8=(766,703))
add('front',xf_assign_ch3=(318,598),xf_assign_ch1=(361,619),xf_assign_ch2=(446,659),
    xf_assign_ch4=(495,682),phones_quarter=(789,805),phones_mini=(821,818))
assess('angle','rane-angle-a424e9.jpg',hero,lambda xyz:P(xyz)[0],(1200,1200),uv)
