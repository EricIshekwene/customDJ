# Usage: python3 -I glbnodes.py <file.glb> [maxNodes]   Prints node names and transforms from the JSON chunk.
import sys, json, struct
p = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
with open(p, 'rb') as f:
    f.read(12); clen, ctype = struct.unpack('<I4s', f.read(8)); j = json.loads(f.read(clen).decode('utf-8'))
for i, nd in enumerate(j.get('nodes', [])[:n]):
    print(i, repr(nd.get('name')), 'mesh' if 'mesh' in nd else '', 'ch', nd.get('children'), 'R', nd.get('rotation'), 'T', nd.get('translation'), 'S', nd.get('scale'), 'M', [round(x, 3) for x in nd['matrix']] if 'matrix' in nd else None)
