import sys, json, subprocess
T = sys.argv[1]
items = json.load(open(sys.argv[2]))
out = {}
for k, (cx, cy, r) in items.items():
    o = subprocess.run(['python3', '-I', 'scripts/circfit.py', T, str(cx), str(cy), str(r - 1.3), str(r + 1.3), '1'], capture_output=True, text=True).stdout.split()
    out[k] = {'x': float(o[1]), 'y': float(o[2]), 'hole_dia': float(o[6]), 'rms': float(o[10])}
    print(k, out[k])
json.dump(out, open(sys.argv[3], 'w'), indent=1)
