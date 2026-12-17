# Usage: python3 -I glbinfo.py <file.glb>...   Prints extensions, counts, scene-root info. Reads only the JSON chunk.
import sys, json, struct, os
for p in sys.argv[1:]:
    with open(p, 'rb') as f:
        magic, ver, length = struct.unpack('<4sII', f.read(12))
        clen, ctype = struct.unpack('<I4s', f.read(8))
        j = json.loads(f.read(clen).decode('utf-8'))
    print(os.path.basename(p), os.path.getsize(p), 'used=', j.get('extensionsUsed'), 'req=', j.get('extensionsRequired'),
          'nodes', len(j.get('nodes', [])), 'meshes', len(j.get('meshes', [])), 'mats', len(j.get('materials', [])),
          'tex', len(j.get('textures', [])), 'img', len(j.get('images', [])), 'gen', j.get('asset', {}).get('generator'))
