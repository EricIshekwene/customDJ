# 3D model built from the dossier

Everything here is generated from `../dossier.json`. No downloaded 3D model is used and no maker logo is drawn.

- `index.html`: the finished viewer, one self-contained file (three.js, the font and the geometry data are inlined; no network). Drag to orbit, scroll to zoom.
- `src/device.js`: turns the dossier into meshes (chassis, end caps, feet, keys, pads, knobs, jog wheels, faders, paddles, displays, sockets). Units are mm, y is up, the desk is y = 0.
- `src/textures.js`: draws the printed panels (legends, scales, frames) on canvases at 6 px per mm from the dossier's labels and positions.
- `src/main.js`: scene, lights and cameras. URL options: `?view=top|front|rear|angle1|angle3|hero`, `&shot=1` (fixed camera for screenshots), `&w=` (ortho width in mm), `&cx= &cz= &cy=`, `&fov= &pos=x,y,z &look=x,y,z &roll=deg`, `&dpr=`, `&bg=`.
- `build.mjs`: `npm i` then `node build.mjs ../dossier.json` writes `dist/index.html`. Brand names, source notes and file lists are stripped from the data that goes into the page.
- `shoot.mjs`: headless screenshots with Playwright (software WebGL). Takes a JSON list of `{w,h,q,out,dpr}`.
- `compare.py`: puts a real photo and a render side by side.
- `renders/`: top, front, rear, angle1, hero, mixer and pads close-ups (2x).
- `comparisons/`: real photo next to our render for top, front, rear, 3/4 angle, mixer close-up and pad close-up. The real photos are private reference material: do not publish or commit them.

Known differences from the real unit are listed in `../REPORT.md`.
