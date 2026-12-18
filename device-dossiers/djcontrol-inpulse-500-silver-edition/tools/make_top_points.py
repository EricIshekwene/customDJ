"""Turn work/top_px.json (controls found on the Silver top render) into a solve_camera points file work/cams/cam_top.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
t = json.load(open(os.path.join(ROOT, 'work/top_px.json')))
pts = [{'id': k, 'at': v['at'], 'px': v['px']} for k, v in t.items()]
os.makedirs(os.path.join(ROOT, 'work/cams'), exist_ok=True)
json.dump({'image': 'raw/photos-official/herc_ProductCarousel-DJCI500SilverEdition-1_2000x2000.jpg', 'size': [2000, 2000], 'points': pts},
          open(os.path.join(ROOT, 'work/cams/cam_top.json'), 'w'), indent=1)
print(len(pts), 'points')
