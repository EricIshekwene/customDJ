import json
exec(open('meas.py').read().split("circ=")[0])
def bb(r): return (round((r['x0']-X0)*S,2), round((r['y0']-Y0)*S,2), round((r['x1']-X0)*S,2), round((r['y1']-Y0)*S,2))
import sys
xa,xb,ya,yb,minsz=map(float,sys.argv[1:6])
seen=set()
for r in top:
    b=bb(r)
    if b[0]>=xa and b[2]<=xb and b[1]>=ya and b[3]<=yb and (b[2]-b[0]>minsz or b[3]-b[1]>minsz):
        if r['fill'] and abs(r['fill'][0]-0.85)<0.01: continue
        k=tuple(round(v,1) for v in b)
        if k in seen: continue
        seen.add(k); print(k, round(b[2]-b[0],2), round(b[3]-b[1],2), r['types'][:10], 'F%.2f'%r['fill'][0] if r['fill'] else '', 'S%.2f'%r['color'][0] if r['color'] else '')
