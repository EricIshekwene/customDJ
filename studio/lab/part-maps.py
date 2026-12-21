"""Pixel ownership for the visual part picker. Use the actual inspected poses."""
from pathlib import Path
import hashlib, json, sys
import numpy as np
from visibility import site, capture, raster, catalog

read=lambda f:json.loads(f.read_text())
sha=lambda buf:hashlib.sha256(buf).hexdigest()
def publish(m):
    k=m['id']
    # The primary inspection set stays bound to its exact exported model.
    folder=m.get('folder','angles/'+k)
    src=site/folder
    pose=read(src/'views.json')
    visibility=read(src/'visibility.json')
    raw=(site/m['model']).read_bytes()
    assert m['hash']==sha(raw)==pose['source']['sha256']==visibility['sha256']
    assert set(catalog[k])==set(visibility['parts'])
    dest=site/'maps'/k
    dest.mkdir(parents=True,exist_ok=True)
    path=dest/'index.json'
    stamp=sha((src/'views.json').read_bytes()+(src/'visibility.json').read_bytes()+Path(__file__).read_bytes())
    if path.exists() and read(path).get('stamp')==stamp and read(path)['ids']==catalog[k]:
        if all((dest/r['map']).is_file() for r in read(path)['views'].values()):return
    verts,tri,owners,ids,_,_=capture(raw,catalog[k])
    assert list(ids)==catalog[k]
    views={}; seen=set()
    for name in ['top','front','rear','left','right','front-left','front-right','rear-left','rear-right']:
        cam=pose['views'][name]
        w=cam['width'];h=cam['height'];px=max(w,h)/cam['span']
        a=np.array(cam['worldToCamera'],float)
        a[0,:]*=px;a[0,3]+=w/2;a[1,:]*=-px;a[1,3]+=h/2
        out=np.zeros(w*h,'i4')
        raster(w,h,len(verts),verts.ctypes.data,len(tri)//3,tri.ctypes.data,owners.ctypes.data,a.ctypes.data,out.ctypes.data)
        counts=np.bincount(out,minlength=len(ids)+1)
        for key,i in ids.items():
            assert counts[i]==visibility['parts'][key]['view'][name][-1],(k,name,key)
            if counts[i]>=5:seen.add(key)
        ends=np.r_[np.flatnonzero(out[1:]!=out[:-1])+1,out.size]
        values=out[ends-1]
        assert np.array_equal(out,np.repeat(values,np.diff(np.r_[0,ends])))
        data=json.dumps(np.column_stack((ends,values)).ravel().tolist(),separators=(',',':')).encode()
        token=name+'-'+sha(data)[:12]+'.json'
        (dest/token).write_bytes(data)
        views[name]=dict(width=w,height=h,map=token,image=folder+'/'+name+'.jpg',pixels=int(counts[1:].sum()))
    index=dict(model=m['hash'],stamp=stamp,ids=list(ids),views=views,obscured=sorted(set(ids)-seen))
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(index,separators=(',',':')));temp.replace(path)
    print(k,len(seen),len(ids),index['obscured'],flush=True)
for m in read(site/'angles/index.json'):
    if m['stock'] and (len(sys.argv)==1 or m['id'] in sys.argv[1:]):publish(m)
