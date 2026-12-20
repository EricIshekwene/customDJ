"""glTF uses metres. Convert the scene root while retaining joint coordinates in mm."""
import json,struct
from common import out
path=out/'Twin.glb'
b=path.read_bytes()
length=struct.unpack_from('<I',b,12)[0]
spec=json.loads(b[20:20+length])
for i in spec['scenes'][0]['nodes']:
    spec['nodes'][i]['scale']=[.001]*3
spec['asset']['extras']={'physicalUnit':'metre','partCoordinates':'mm'}
head=json.dumps(spec,separators=(',',':')).encode()
head+=b' '*(-len(head)%4)
tail=b[20+length:]
path.write_bytes(b[:8]+struct.pack('<II',20+len(head)+len(tail),len(head))+b'JSON'+head+tail)
