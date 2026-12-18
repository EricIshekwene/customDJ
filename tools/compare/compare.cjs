// Side-by-side proof: a real unit's photos beside our 3D model of the same library unit.
//
//   node tools/compare/compare.cjs <library id> <real-top.png> [real-angle.png] [options]
//
//   --top-body x0,y0,x1,y1     the faceplate's corners in real-top.png, px (default: the dark bounding box)
//   --angle-corners "x,y;x,y;x,y;x,y"   the faceplate's corners in real-angle.png, px, in the order back-left,
//                              front-left, front-right, back-right (as the DJ names them). The camera is fitted to them.
//                              Without it a default three-quarter view from the front-left is used.
//   --angle-points "xmm,ymm,hmm,px,py;..."   more known points for the camera fit: a spot x, y mm on the faceplate, h mm
//                              above it, seen at px, py in real-angle.png (platter centres work well)
//   --angle-cam az,elev,dist   set the camera by hand instead (degrees, degrees above the table, body widths); the
//                              corners still set the scale and position of our picture beside the photo
//   --file <flagship.json>     load this flagship file through flagshipToBuild instead of the library entry
//                              (default: the library entry; falls back to tools/library/flagships/*/<id>.json when the
//                              entry is not hand-laid)
//   --out <dir>                where compare-top.png / compare-angle.png go (default: session/ref-photos/<id>)
//   --stage studio|club        (default studio)
//
// Needs the dev server on http://localhost:5190 (GB_URL overrides). Uses three-dev.html: the stage alone, no UI chrome.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '../..');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const flags = new Set(['top-body', 'angle-corners', 'angle-points', 'angle-cam', 'file', 'out', 'stage']);
const pos = args.filter((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--') && flags.has(args[i - 1].slice(2))));
const [id, realTop, realAngle] = pos;
if (!id || !realTop) { console.error('usage: node tools/compare/compare.cjs <library id> <real-top.png> [real-angle.png] [--top-body x0,y0,x1,y1] [--angle-corners "x,y;x,y;x,y;x,y"] [--file flagship.json] [--out dir]'); process.exit(2); }
const BASE = (process.env.GB_URL || 'http://localhost:5190/').replace(/\/$/, '');
const outDir = path.resolve(opt('out', path.join(ROOT, 'session/ref-photos', id)));
const dataUrl = (p) => 'data:image/png;base64,' + fs.readFileSync(p).toString('base64');
const D2R = Math.PI / 180;

/* ---- a tiny pinhole camera, to fit the view to the photo's corners -------------------------------------------- */
function project(P, cam) {           // cam: { az, polar, dist, fov, aspect }, looking at the origin. Returns NDC x, y
  const sp = Math.sin(cam.polar);
  const C = [cam.dist * sp * Math.sin(cam.az), cam.dist * Math.cos(cam.polar), cam.dist * sp * Math.cos(cam.az)];
  const f = C.map((v) => -v / cam.dist);
  let r = [f[2] * -1 * -1 * 0 - 0, 0, 0];
  r = [f[1] * 0 - f[2] * 1, f[2] * 0 - f[0] * 0, f[0] * 1 - f[1] * 0];          // f x up(0,1,0)
  const rl = Math.hypot(...r); r = r.map((v) => v / rl);
  const u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]];
  const d = [P[0] - C[0], P[1] - C[1], P[2] - C[2]];
  const z = d[0] * f[0] + d[1] * f[1] + d[2] * f[2];
  const t = Math.tan(cam.fov * D2R / 2);
  return [(d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) / (z * t), (d[0] * u[0] + d[1] * u[1] + d[2] * u[2]) / (z * t)];
}
/**
 * least-squares scale + turn + shift taking points a onto points b (round 11: with a turn, because maker renders are
 * often rolled a few degrees); returns the residual per point, relative to b's spread
 */
function similarity(a, b, turn = true) {
  const n = a.length; const mean = (l, k) => l.reduce((s, p) => s + p[k], 0) / n;
  const ma = [mean(a, 0), mean(a, 1)], mb = [mean(b, 0), mean(b, 1)];
  let re = 0, im = 0, den = 0;
  for (let i = 0; i < n; i++) {
    const ax = a[i][0] - ma[0], ay = a[i][1] - ma[1], bx = b[i][0] - mb[0], by = b[i][1] - mb[1];
    re += ax * bx + ay * by; im += ax * by - ay * bx; den += ax * ax + ay * ay;
  }
  if (!turn) im = 0;
  const s = Math.hypot(re, im) / den * Math.sign(re || 1), rot = turn ? Math.atan2(im, re) : 0;
  const c = Math.cos(rot) * Math.abs(s), sn = Math.sin(rot) * Math.abs(s);
  let err = 0, spread = 0;
  for (let i = 0; i < n; i++) {
    const ax = a[i][0] - ma[0], ay = a[i][1] - ma[1];
    err += (c * ax - sn * ay + mb[0] - b[i][0]) ** 2 + (sn * ax + c * ay + mb[1] - b[i][1]) ** 2;
    spread += (b[i][0] - mb[0]) ** 2 + (b[i][1] - mb[1]) ** 2;
  }
  return { s: turn ? Math.abs(s) : s, rot, ma, mb, err: Math.sqrt(err / spread) };
}
/** az / polar / distance of the camera whose view of a W x D rectangle best matches the four photo corners */
function fitCamera(corners, W, D, fov, extra = []) {
  const pts = [[-W / 2, 0, -D / 2], [-W / 2, 0, D / 2], [W / 2, 0, D / 2], [W / 2, 0, -D / 2], ...extra.map((e) => [e[0] - W / 2, e[2], e[1] - D / 2])];
  const target = [...corners, ...extra.map((e) => [e[3], e[4]])].map(([x, y]) => [x, -y]);   // photo y grows downward
  let best = null;
  for (let az = -180; az < 180; az += 1) for (let polar = 10; polar <= 84; polar += 1) for (const k of [1.1, 1.3, 1.6, 2, 2.5, 3.2, 4, 5.5, 8, 14]) {
    const cam = { az: az * D2R, polar: polar * D2R, dist: k * W, fov };
    const pr = pts.map((p) => project(p, cam));
    if (pr.some((p) => !Number.isFinite(p[0]))) continue;
    const f = similarity(pr, target);
    if (f.s > 0 && (!best || f.err < best.err)) best = { ...cam, err: f.err };
  }
  return best;
}

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  // which build to show
  let filePath = opt('file');
  const guess = ['controllers', 'other'].map((d) => path.join(ROOT, 'tools/library/flagships', d, id + '.json')).find((p) => fs.existsSync(p));
  const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1800, height: 1100 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('pageerror', (e) => errors.push(e.message));
  await page.routeWebSocket(/.*/, () => {});
  await page.addInitScript(() => { try { localStorage.setItem('gear-builder.welcome.v1', '1'); } catch (e) { /* no storage */ } });
  await page.goto(BASE + '/three-dev.html', { waitUntil: 'load' });
  await page.waitForFunction(() => window.__builder && window.__stage && window.__stage.controls, null, { timeout: 60000 });
  await page.addStyleTag({ content: '#dev-bar{display:none !important}' });

  const loaded = await page.evaluate(async ({ id, file }) => {
    const lib = await import('/src/core/library/index.ts');
    const fl = await import('/src/core/library/flagship.ts');
    let build = null; let how = '';
    if (!file) {
      try { build = await lib.buildFromLibrary(id); how = 'library entry'; } catch (e) { how = 'library failed: ' + (e && e.message); }
    }
    if (file) {
      const problems = fl.validateFlagship(file, id);
      const ref = build && build.inspiredBy ? { base: build.base, brand: build.inspiredBy.brand, model: build.inspiredBy.model } : undefined;
      build = fl.flagshipToBuild(file, ref); how = 'flagship file' + (problems.length ? ' (format problems: ' + problems.join(' | ') + ')' : '');
    }
    if (!build) return { how, ok: false };
    const st = window.__builder.getState();
    (st.startFrom || st.loadBuild)(build);
    st.setStage && st.setStage('studio');
    const ch = window.__builder.getState().build.chassis;
    return { how, ok: true, W: ch.width, D: ch.depth, H: ch.height, parts: build.modules.length, handLaid: !!(build.inspiredBy && build.inspiredBy.approximate === false) };
  }, { id, file: filePath ? JSON.parse(fs.readFileSync(filePath, 'utf8')) : null });
  if (loaded.ok && !filePath && !loaded.handLaid && guess) {
    console.log(`library entry for ${id} is not the hand-laid one; loading ${path.relative(ROOT, guess)} through flagshipToBuild`);
    filePath = guess;
    Object.assign(loaded, await page.evaluate(async ({ id, file }) => {
      const fl = await import('/src/core/library/flagship.ts');
      const b = fl.flagshipToBuild(file);
      const st = window.__builder.getState(); (st.startFrom || st.loadBuild)(b);
      const ch = window.__builder.getState().build.chassis;
      return { how: 'flagship file', W: ch.width, D: ch.depth, H: ch.height, parts: b.modules.length };
    }, { id, file: JSON.parse(fs.readFileSync(guess, 'utf8')) }));
  }
  if (!loaded.ok) { console.error('could not load ' + id + ': ' + loaded.how); await browser.close(); process.exit(1); }
  if (opt('stage') === 'club') await page.evaluate(() => window.__builder.getState().setStage('club'));
  console.log(`loaded ${id} from the ${loaded.how}: ${loaded.parts} parts, body ${loaded.W} x ${loaded.D} x ${loaded.H} mm`);
  const { W, D } = loaded;
  await page.waitForTimeout(3500);               // the stage's own opening flight and re-frame must be over before we take the camera
  // round 11 likeness (three/Likeness.tsx): when the stage does not mount <BodyLikeness/> yet, add its objects to the
  // body by hand (three-dev.html exposes the R3F roots), so the comparison shows ribs, plates, end-cap and puck feet
  console.log('likeness: ' + await page.evaluate(async () => {
    const roots = window.__r3fRoots; if (!roots || !roots.size) return 'no R3F roots (three-dev.html too old)';
    const scene = [...roots.values()][0].store.getState().scene;
    let has = false, host = null;
    scene.traverse((o) => { if (o.userData && o.userData.likeness) has = true; if (o.userData && o.userData.under !== undefined) host = o.parent; });
    if (has) return 'mounted by the stage';
    if (!host) return 'body group not found';
    const L = await import('/src/three/Likeness.tsx'); const sh = await import('/src/three/shared.ts'); const R = await import('/src/core/resolve.ts');
    const b = window.__builder.getState().build; const plan = L.likenessPlan(R.resolveBuild(b));
    const obj = L.likenessGroup(plan, b.chassis); host.add(obj.group);
    if (obj.led) { sh.leds.add(obj.led); sh.envMats.add(obj.led.mat); }
    sh.wake(10); window.__stage.invalidate(10);
    return `added by hand: ${plan.ribs.length} rib panels, ${plan.plates.length} plates, ${plan.brackets.length} brackets, ${plan.pucks.length} pucks, strip ${!!plan.strip}`;
  }));

  /** put the camera somewhere, wait for the picture to settle, shoot, and say where the faceplate's corners landed (px) */
  const shoot = async (cam, file) => {
    const place = () => page.evaluate(async ({ cam, W, D }) => {
      const c = window.__stage.controls; const camera = c.camera;
      // round 13: near and far follow the distance (near 10 at ~4.5 m left about 0.12 mm of depth per step: the record and the
      // platter top 0.16 mm under it fought, and deck 2's record showed grey shards)
      camera.fov = cam.fov; camera.near = Math.max(10, cam.dist * 0.35); camera.far = cam.dist * 4; camera.updateProjectionMatrix();
      c.minDistance = 1; c.maxDistance = 1e6;
      const plate = window.__stage.plate; const y = plate && plate.normal && Math.abs(plate.normal.y) > 0.5 ? -plate.constant / plate.normal.y : 0;
      const sp = Math.sin(cam.polar);
      await c.setLookAt(cam.dist * sp * Math.sin(cam.az), y + cam.dist * Math.cos(cam.polar), cam.dist * sp * Math.cos(cam.az), 0, y, 0, false);
      c.update(0); camera.updateMatrixWorld(true);
      window.__stage.invalidate(30);
      const v = camera.position.clone();
      const px = (X, Z) => { v.set(X, y, Z).project(camera); return [(v.x + 1) / 2 * innerWidth, (1 - v.y) / 2 * innerHeight]; };
      return [px(-W / 2, -D / 2), px(-W / 2, D / 2), px(W / 2, D / 2), px(W / 2, -D / 2)];
    }, { cam, W, D });
    await place();
    await page.waitForTimeout(1800);            // let the picture settle (shadows, textures)
    const pts = await place();                   // again, in case one of the app's own camera flights was still running
    await page.waitForTimeout(900);
    await page.evaluate(() => window.__stage.invalidate(10));
    await page.waitForTimeout(500);
    await page.screenshot({ path: file });
    return pts;
  };

  /** compose: real left, ours right, both scaled so `a` (real) and `b` (ours) reference points coincide in size */
  const compose = async (realPath, oursPath, realPts, ourPts, outFile, titleL, titleR) => {
    const f = similarity(ourPts, realPts);       // scale that takes our corners onto the real ones
    const url = await page.evaluate(async ({ real, ours, s, rot, ma, mb, titleL, titleR }) => {
      const load = async (u) => { const im = new Image(); im.src = u; await im.decode(); return im; };
      const a = await load(real), b = await load(ours);
      const gap = 24, head = 44, cw = a.width, chh = a.height;
      const cv = document.createElement('canvas'); cv.width = cw * 2 + gap; cv.height = chh + head;
      const g = cv.getContext('2d'); g.fillStyle = '#ffffff'; g.fillRect(0, 0, cv.width, cv.height);
      g.drawImage(a, 0, head);
      // ours: scaled by s and shifted so its reference centre lands on the real one's, clipped to the same frame
      g.save(); g.beginPath(); g.rect(cw + gap, head, cw, chh); g.clip();
      g.fillStyle = '#ffffff'; g.fillRect(cw + gap, head, cw, chh);
      g.imageSmoothingQuality = 'high';
      g.translate(cw + gap + mb[0], head + mb[1]); g.rotate(rot || 0); g.scale(s, s);
      g.drawImage(b, -ma[0], -ma[1]);
      g.restore();
      g.fillStyle = '#111'; g.font = '600 20px -apple-system, "Helvetica Neue", Arial, sans-serif'; g.textBaseline = 'middle';
      g.fillText(titleL, 12, head / 2); g.fillText(titleR, cw + gap + 12, head / 2);
      return cv.toDataURL('image/png');
    }, { real: dataUrl(realPath), ours: dataUrl(oursPath), s: f.s, rot: f.rot, ma: f.ma, mb: f.mb, titleL, titleR });
    fs.writeFileSync(outFile, Buffer.from(url.split(',')[1], 'base64'));
    return f;
  };

  /* ---- top view ---- */
  let body = opt('top-body') ? opt('top-body').split(',').map(Number) : null;
  if (!body) {
    body = await page.evaluate(async (u) => {
      const im = new Image(); im.src = u; await im.decode();
      const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const g = c.getContext('2d'); g.drawImage(im, 0, 0);
      const d = g.getImageData(0, 0, c.width, c.height).data; const cols = new Array(c.width).fill(0), rows = new Array(c.height).fill(0);
      for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) { const i = (y * c.width + x) * 4; if (d[i + 3] > 128 && d[i] + d[i + 1] + d[i + 2] < 200) { cols[x]++; rows[y]++; } }
      const first = (l, min) => l.findIndex((v) => v > min); const last = (l, min) => l.length - 1 - [...l].reverse().findIndex((v) => v > min);
      const x0 = first(cols, c.height * 0.1), x1 = last(cols, c.height * 0.1) + 1, y0 = first(rows, c.width * 0.3), y1 = last(rows, c.width * 0.3) + 1;
      return [x0, y0, x1, y1];
    }, dataUrl(realTop));
    console.log(`faceplate found in the top photo at ${body.join(',')} px (pass --top-body to override)`);
  }
  const topShot = path.join(outDir, 'ours-top.png');
  const topPts = await shoot({ az: 0, polar: 0.0001, dist: Math.max(W, D * 1.7) * 5.7, fov: 9 }, topShot);
  const realTopPts = [[body[0], body[1]], [body[0], body[3]], [body[2], body[3]], [body[2], body[1]]];
  // our depth may differ from the photo's: match on the width (the two back corners and the centre line)
  const fTop = await compose(realTop, topShot, [realTopPts[0], realTopPts[3]], [topPts[0], topPts[3]], path.join(outDir, 'compare-top.png'), 'Real unit (photo)', 'Ours (3D model, same scale)');
  console.log(`compare-top.png written (ours scaled x${fTop.s.toFixed(3)})`);

  /* ---- three-quarter view ---- */
  if (realAngle) {
    const raw = opt('angle-corners');
    let cam = { az: -52 * D2R, polar: 56 * D2R, dist: W * 3.2, fov: 22 };
    const angleShot = path.join(outDir, 'ours-angle.png');
    let realPts = null;
    if (raw) {
      realPts = raw.split(';').map((p) => p.split(',').map(Number));
      const extra = (opt('angle-points') || '').split(';').filter(Boolean).map((p) => p.split(',').map(Number));
      const fit = fitCamera(realPts, W, D, 22, extra);
      // the lens: wide enough that the whole unit (about 1.5 body widths across) is in the frame at this distance
      cam = { az: fit.az, polar: fit.polar, dist: fit.dist, fov: 2 * Math.atan(0.46 / (fit.dist / W)) / D2R };
      console.log(`camera fitted to the photo: azimuth ${(fit.az / D2R).toFixed(0)} deg, ${(90 - fit.polar / D2R).toFixed(0)} deg above the table, distance ${(fit.dist / W).toFixed(1)} body widths, corner error ${(fit.err * 100).toFixed(1)} %`);
    }
    if (opt('angle-cam')) {            // by hand: azimuth (deg, negative = from the left), degrees above the table, distance in body widths
      const [az, el, k] = opt('angle-cam').split(',').map(Number);
      cam = { az: az * D2R, polar: (90 - el) * D2R, dist: k * W, fov: 2 * Math.atan(0.46 / k) / D2R };
      console.log(`camera set by hand: azimuth ${az} deg, ${el} deg above the table, distance ${k} body widths`);
    }
    const pts = await shoot(cam, angleShot);
    if (!realPts) {
      // no corners given: same height in the frame as the photo, centred
      const dim = await page.evaluate(async (u) => { const im = new Image(); im.src = u; await im.decode(); return [im.width, im.height]; }, dataUrl(realAngle));
      const k = 0.62; const cx = dim[0] / 2, cy = dim[1] / 2; const m = similarity(pts, pts);
      const span = Math.max(...pts.map((p) => p[0])) - Math.min(...pts.map((p) => p[0]));
      realPts = pts.map((p) => [cx + (p[0] - m.ma[0]) * (dim[0] * k / span), cy + (p[1] - m.ma[1]) * (dim[0] * k / span)]);
    }
    const fA = await compose(realAngle, angleShot, realPts, pts, path.join(outDir, 'compare-angle.png'), 'Real unit (photo)', 'Ours (3D model, matched camera)');
    console.log(`compare-angle.png written (ours scaled x${fA.s.toFixed(3)}, turned ${(fA.rot * 180 / Math.PI).toFixed(1)} deg to the photo's roll)`);
  }
  if (errors.length) console.log('page errors: ' + errors.slice(0, 5).join(' | '));
  console.log('pictures in ' + outDir);
  await browser.close();
})();
