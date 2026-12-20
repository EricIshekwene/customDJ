"""Reopen each packed Blender source without executing embedded scripts."""
import bpy, os, json, hashlib
from pathlib import Path

site=Path(os.environ['OUT'])/'BuilderV3'
db=json.loads((site/'catalog.json').read_text())
rows={}
for d in db['devices']:
    id=d['id']
    path=site/'blender'/(id+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    all_objects=bpy.context.scene.objects
    assert len(all_objects)>len(d['parts'])
    matched=set()
    for p in d['parts']:
        root=all_objects.get(p['id'])
        assert root is not None, (id,p['id'])
        assert root.type=='MESH' or any(o.type=='MESH' for o in root.children_recursive),(id,p['id'])
        matched.add(root.name)
    assert len(matched)==len(d['parts'])
    textures=[i for i in bpy.data.images if i.source=='FILE']
    assert not [i.name for i in textures if not i.packed_file],(id,'missing textures')
    assert not bpy.data.libraries,(id,'external dependencies')
    rows[id]=dict(parts=len(matched),objects=len(all_objects),materials=len(bpy.data.materials),texts=len(bpy.data.texts),
        textures=len(textures),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
(site/'checks/native-files.json').write_text(json.dumps(rows,indent=2)+'\n')
print('Checked',len(rows),'Blender files',sum(q['parts'] for q in rows.values()),'part roots',sum(q['textures'] for q in rows.values()),'packed textures')
