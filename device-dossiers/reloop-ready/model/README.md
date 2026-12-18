# 3D model built from the dossier

Everything here is generated from `../dossier.json`. No downloaded 3D model is used and no maker or partner logo is drawn.

- `index.html`: the finished viewer, one self-contained file (three.js, textures and geometry data inlined; no network). Drag to orbit, scroll to zoom.
- `src/device.js`: turns the dossier into meshes: drafted shell with a rounded top-plate lip, printed top and end faces, rubber feet,
  framed lit keys, RGB pads, ribbed knobs with skirts, knurled encoders, scalloped jog wheels, fin-cap faders, the long pitch cap,
  and the end-face I/O (USB-B, PC/iOS switch, USB-A, RCA pair, three side knobs, 3.5 mm jack). Units are mm, y is up, the desk is y = 0.
- `assets/`: textures made by `../tools/make_textures.py` from the maker's vector drawing in the manual: the printed panel layer
  (legends, scales, bands; brand marks masked out), the two end faces with their I/O wells, the jog top print (dash rings only;
  the centre logo is skipped) and each lit key's legend recoloured to its lit colour. These are derived from the manual: keep them private.
- `src/main.js`: scene, lights and cameras. URL options: `?view=top|left|right|front|persp|hero`, `&shot=1` (fixed camera),
  `&w=` (ortho width in mm), `&cx= &cz= &cy=`, `&fov= &pos=x,y,z &look=x,y,z &up=x,y,z`, `&dpr=`, `&bg=`, `&exp=`.
- `build.mjs`: `npm i` then `node build.mjs ../dossier.json` writes `dist/index.html`. Names, sources and brand data are stripped from the page.
- `shoot.mjs`: headless screenshots with Playwright (software WebGL). Takes a JSON list of `{w,h,q,out,dpr}`.
- `renders/`: top (4.813 px per mm, the maker render's scale), angle, right, left, pads, mixer, hero.
- `comparisons/`: maker renders and real photos next to ours, plus 50/50 overlays. The angle, right-end and pad cameras were
  solved from the maker images with OpenCV solvePnP on known control positions (reprojection error 7.7, 4.2 and 1.0 px), so the
  overlays line up part for part. The reference images are private: do not publish or commit `comparisons/`.

Cameras used for the comparisons:
- angle: `view=persp&fov=36.24&pos=330.4,475.1,402.7&look=1.3,1.9,-3.2` (1200 x 1200)
- right end: `view=persp&fov=19.85&pos=852.6,88.4,-19.2&look=-1.4,14.5,1.0` (1200 x 1200)
- pads: `view=persp&fov=11.22&pos=108.2,575.0,131.9&look=107.7,-19.8,54.8&up=-0.290,0.123,-0.949` (1208 x 752)

Known differences from the real unit are listed in `../REPORT.md`.
