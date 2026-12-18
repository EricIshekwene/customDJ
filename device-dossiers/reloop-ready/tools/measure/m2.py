import json
exec(open('meas.py').read().split("circ=")[0])
def bb(r): return (round((r['x0']-X0)*S,2), round((r['y0']-Y0)*S,2), round((r['x1']-X0)*S,2), round((r['y1']-Y0)*S,2))
blk=[r for r in top if r['fill'] is not None and max(r['fill'])<0.15 and (r['w']*S>3 or r['h']*S>3)]
seen=set()
for r in sorted(blk,key=lambda r:(round(r['y0']),r['x0'])):
    m=mm(r); k=(round(m['cx']),round(m['cy']),round(m['w']),round(m['h']))
    if k in seen: continue
    seen.add(k); print('BLK', m, bb(r), r['types'][:10], '%.2f'%r['fill'][0])
