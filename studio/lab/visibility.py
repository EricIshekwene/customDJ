"""Cross-check each camera, actual exported triangles and per-part pixels."""
import ctypes as ct,sys,os,struct,hashlib,json,subprocess,platform
import numpy as np
from pathlib import Path
from PIL import Image
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'inspection'))
from geometry import matrix
site=Path(os.environ['OUT'])/'BuilderV3'
assets=site/'angles'
scratch=Path(os.environ['SCR'])
source=here/'depth.cpp'
library=scratch/('depth.dylib' if platform.system()=='Darwin' else 'depth.so')
if not library.exists() or library.stat().st_mtime<source.stat().st_mtime:
    subprocess.run(['c++','-std=c++17','-O3','-fPIC','-shared',str(source),'-o',str(library)],check=True)
raster=ct.CDLL(str(library)).raster
P=ct.c_void_p
I=ct.c_int
raster.argtypes=[I,I,I,P,I,P,P,P,P]
raster.restype=None
def capture(buf,source_ids):
    size=struct.unpack_from('<I',buf,12)[0]
    g=json.loads(buf[20:20+size])
    def array(i):
        a=g['accessors'][i];b=g['bufferViews'][a['bufferView']]
        dtype=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']])
        n={'SCALAR':1,'VEC3':3}[a['type']]
        return np.ndarray((a['count'],n),dtype=dtype,buffer=buf,offset=28+size+b.get('byteOffset',0)+a.get('byteOffset',0),strides=(b.get('byteStride',n*dtype.itemsize),dtype.itemsize))
    objects={k:i+1 for i,k in enumerate(source_ids)}
    vertices=[];indices=[];owners=[];spans={};names={}
    count=0
    def walk(idx,mat,owner):
        nonlocal count
        o=g['nodes'][idx];m=mat@matrix(o)
        key=o.get('extras',{}).get('slot') or o.get('name','')
        if key in objects:owner=objects[key]
        elif not source_ids and 'slot' in o.get('extras',{}):
            objects[key]=owner=len(objects)+1
            names[key]=o['extras'].get('source','')
        if 'mesh' in o:
            for p in g['meshes'][o['mesh']]['primitives']:
                assert p.get('mode',4)==4
                v=array(p['attributes']['POSITION'])@m[:3,:3].T+m[:3,3]
                idx=array(p['indices']).ravel().astype('i4') if 'indices' in p else np.arange(len(v),dtype='i4')
                assert idx.max()<len(v) and idx.min()>=0 and np.isfinite(v).all()
                indices.append(idx+count)
                vertices.append(v);owners.append(np.full(len(idx)//3,owner,'i4'))
                if owner:spans.setdefault(owner,[]).append((count,count+len(v)))
                count+=len(v)
        for k in o.get('children',[]):walk(k,m,owner)
    transform=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1]],float)
    for k in g['scenes'][g.get('scene',0)]['nodes']:walk(k,transform,0)
    assert len(spans)==len(objects)>0,(len(spans),len(objects))
    return np.ascontiguousarray(np.vstack(vertices),dtype='f4'),np.concatenate(indices),np.concatenate(owners),objects,spans,names
def project(slug,raw,meta,part_ids):
    verts,idx,owners,ids,spans,sources=capture(raw,part_ids)
    rows={k:{'source':sources.get(k,slug+'/'+k),'view':{}} for k in ids}
    for name,view in meta['views'].items():
        w=view['width'];h=view['height'];px=max(w,h)/view['span']
        file=assets/slug/(name+'.jpg')
        with Image.open(file) as image:
            assert image.size==(w,h)
            image.verify()
        a=np.array(view['worldToCamera'],float)
        a[0,:]*=px;a[0,3]+=w/2;a[1,:]*=-px;a[1,3]+=h/2
        out=np.zeros((h,w),'i4')
        raster(w,h,len(verts),verts.ctypes.data,len(idx)//3,idx.ctypes.data,owners.ctypes.data,a.ctypes.data,out.ctypes.data)
        values=np.bincount(out.ravel(),minlength=len(ids)+1)
        xy=verts@a[:2,:3].T+a[:2,3]
        for key,i in ids.items():
            pts=np.concatenate([xy[l:u] for l,u in spans[i]])
            l,t=np.floor(pts.min(0)).astype(int);r,b=np.ceil(pts.max(0)).astype(int)
            assert l>=-1 and t>=-1 and r<=w+1 and b<=h+1,(slug,key,name,l,t,r,b,w,h)
            rows[key]['view'][name]=list(map(int,[l,t,r,b,values[i]]))
    return {'sha256':meta['source']['sha256'],'triangles':len(idx)//3,'views':list(meta['views']),'parts':rows}
catalog={d['id']:[p['id'] for p in d['parts']] for d in json.loads((site/'catalog.json').read_text())['devices']}
def run(slug):
    model=site/('models' if slug in catalog else 'examples')/(slug+'.glb')
    file=assets/slug/'views.json'
    if not file.exists():return
    meta=json.loads(file.read_text())
    if len(meta['views'])!=10:return
    target=file.with_name('visibility.json')
    raw=model.read_bytes()
    sha=hashlib.sha256(raw).hexdigest()
    if sha!=meta['source']['sha256']:
        print('Stale',slug);return
    if target.exists() and target.stat().st_mtime>max(source.stat().st_mtime,Path(__file__).stat().st_mtime,file.stat().st_mtime):return
    info=project(slug,raw,meta,catalog.get(slug,[]))
    for k,v in info['parts'].items():
        v['visible']=[name for name,box in v['view'].items() if box[-1]>=5]
    hidden=[k for k,v in info['parts'].items() if not v['visible']]
    info['hidden']=hidden
    tmp=target.with_suffix('.part');tmp.write_text(json.dumps(info,separators=(',',':')));tmp.replace(target)
    print(slug,len(info['parts']),'parts, hidden',hidden,flush=True)
if __name__=='__main__':
    for slug in sys.argv[1:] or sorted(a.name for a in assets.iterdir() if a.is_dir()):run(slug)
