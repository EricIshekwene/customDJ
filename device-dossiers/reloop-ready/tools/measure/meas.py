import json, collections, math
R=json.load(open('p2_draw.json'))
X0,Y0=61.79,65.95; S=220/314.14
def mm(r): return dict(cx=round(((r['x0']+r['x1'])/2-X0)*S,2), cy=round(((r['y0']+r['y1'])/2-Y0)*S,2), w=round(r['w']*S,2), h=round(r['h']*S,2))
top=[r for r in R if r['y0']>64 and r['y1']<382 and r['x0']>60 and r['x1']<514]
circ=[r for r in top if r['types'].startswith('cccc') and abs(r['w']-r['h'])<0.3 and r['w']>2]
cl=[]
for r in circ:
    m=mm(r)
    for c in cl:
        if abs(c['cx']-m['cx'])<0.6 and abs(c['cy']-m['cy'])<0.6: c['d'].append(m['w']); break
    else: cl.append(dict(cx=m['cx'],cy=m['cy'],d=[m['w']]))
for c in sorted(cl,key=lambda c:(c['cx'],c['cy'])):
    print(c['cx'],c['cy'],sorted(set(round(x,1) for x in c['d']),reverse=True)[:8])
print('=== rects/shapes > 4mm (left half + mixer) ===')
def col(c):
    if c is None: return '-'
    return '%.2f'%c[0]
seen=set()
rows=[]
for r in top:
    m=mm(r)
    if (m['w']>4 or m['h']>4) and not (r['types'].startswith('cccc') and abs(r['w']-r['h'])<0.3) and m['cx']<160:
        key=(round(m['cx'],1),round(m['cy'],1),round(m['w'],1),round(m['h'],1))
        if key in seen: continue
        seen.add(key); rows.append((m['cy'],m['cx'],m['w'],m['h'],r['types'][:8],col(r['fill']),col(r['color'])))
for row in sorted(rows): print(row)
