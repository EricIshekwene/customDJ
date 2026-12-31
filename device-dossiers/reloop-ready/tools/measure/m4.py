import json, collections
exec(open('meas.py').read().split("circ=")[0])
def bb(r): return (round((r['x0']-X0)*S,2), round((r['y0']-Y0)*S,2), round((r['x1']-X0)*S,2), round((r['y1']-Y0)*S,2))
H=collections.defaultdict(set); V=collections.defaultdict(set)
for r in top:
    if r['types']=='l':
        b=bb(r)
        if abs((b[2]-b[0])-21.0)<0.15 and b[3]-b[1]<0.01: H[round((b[0]+b[2])/2,2)].add(b[1])
        if abs((b[3]-b[1])-21.0)<0.15 and b[2]-b[0]<0.01: V[round((b[1]+b[3])/2,2)].add(b[0])
print('H-lines (x centre -> y values)')
for k in sorted(H): print(k, sorted(H[k]))
print('V-lines (y centre -> x values)')
for k in sorted(V): print(k, sorted(V[k]))
