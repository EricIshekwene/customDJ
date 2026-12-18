"""Write layout-top.csv (flat list of top controls) from a dossier.  usage: python3 -I layout_csv.py <dossier.json> <out.csv>"""
import sys, json, csv
d = json.load(open(sys.argv[1])); rows = []
for c in d['top_panel']['controls']:
    size = f"{c['dia']}" if c.get('dia') else (f"{c.get('w')}x{c.get('d')}" if c.get('w') else (f"travel {c.get('travel_mm')}" if c.get('slot') else ''))
    conf = c.get('conf') or {}
    rows.append([c['id'], c.get('section', ''), c['type'], c.get('style', ''), c['x'], c['y'], size, c.get('h', ''), c.get('light', '') if isinstance(c.get('light'), str) else '', c.get('label') or c.get('cap_text') or '', c.get('sublabel') or '', conf.get('pos', ''), (conf.get('tol_mm') or {}).get('pos', '')])
with open(sys.argv[2], 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'section', 'type', 'style', 'x_mm', 'y_mm', 'size_mm', 'h_mm', 'light', 'label', 'sublabel', 'pos_conf', 'pos_tol_mm']); w.writerows(rows)
print(len(rows), 'rows ->', sys.argv[2])
