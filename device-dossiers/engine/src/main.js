// Viewer for any device built by the engine. URL options:
//   view=hero|top|front|rear|left|right|persp   shot=1 (fixed camera, no orbit)   w= (ortho width, mm)   cx= cz= cy= (ortho centre)
//   fov= pos=x,y,z look=x,y,z up=x,y,z (persp)   dpr=   bg=   exp= (exposure)
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { buildDevice } from './device.js';

async function start() {
  const d = window.__DOSSIER__ || await (await fetch('dossier.json')).json(); const A = window.__ASSETS__ || {};
  if (window.__EXTEND__) A.extend = window.__EXTEND__;
  try { await Promise.all([document.fonts.load('600 20px "Barlow Condensed"'), document.fonts.load('500 20px "Barlow Condensed"')]); } catch (e) { /* fonts optional */ }
  const q = new URLSearchParams(location.search); const view = q.get('view') || 'hero';
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(Number(q.get('dpr')) || window.devicePixelRatio); renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = Number(q.get('exp')) || 1.0; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(q.get('bg') || '#ffffff');
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; scene.environmentIntensity = 0.45;
  let loaded = !A.top; THREE.DefaultLoadingManager.onLoad = () => { loaded = true; render(); };
  const dev = buildDevice(d, A); scene.add(dev); const { W, D, TOP, maxH } = dev.userData; const L = Math.max(W, D);
  const key = new THREE.DirectionalLight(0xffffff, 2.3); key.position.set(-0.5 * L, 1.9 * L, 0.8 * L); key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
  Object.assign(key.shadow.camera, { left: -0.75 * L, right: 0.75 * L, top: 0.65 * L, bottom: -0.65 * L, near: 10, far: 6 * L }); key.shadow.bias = -0.0004; key.shadow.radius = 4; scene.add(key);
  const fill = new THREE.DirectionalLight(0xffffff, 0.7); fill.position.set(0.8 * L, 1.1 * L, -0.7 * L); scene.add(fill);
  for (const s of [1, -1]) { const fl = new THREE.DirectionalLight(0xffffff, 0.9); fl.position.set(s * 2 * L, 0.45 * L, 0.6 * L); scene.add(fl); }
  const fr = new THREE.DirectionalLight(0xffffff, 0.8); fr.position.set(0, 0.45 * L, 2.6 * L); scene.add(fr);
  const rr = new THREE.DirectionalLight(0xffffff, 0.75); rr.position.set(0.15 * L, 0.4 * L, -2.6 * L); scene.add(rr); // rear faces
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(20 * L, 20 * L), new THREE.ShadowMaterial({ opacity: 0.2 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const asp = innerWidth / innerHeight; let cam; const num = (k, v) => (q.get(k) !== null ? Number(q.get(k)) : v); const vec = (k, v) => (q.get(k) || v).split(',').map(Number);
  const ortho = (wmm, pos, look, up) => { const c = new THREE.OrthographicCamera(-wmm / 2, wmm / 2, wmm / asp / 2, -wmm / asp / 2, 1, 20 * L); c.position.set(...pos); if (up) c.up.set(...up); c.lookAt(...look); return c; };
  // near and far follow the camera distance, so a far-away, near-orthographic solved camera keeps its depth precision
  const persp = (fov, pos, look) => { const dist = Math.hypot(pos[0] - look[0], pos[1] - look[1], pos[2] - look[2]);
    const c = new THREE.PerspectiveCamera(fov, asp, q.get('shot') ? Math.max(5, dist - 2 * L) : 5, dist + (q.get('shot') ? 2 * L : 30 * L)); c.position.set(...pos); if (q.get('up')) c.up.set(...vec('up', '0,1,0')); c.lookAt(...look); return c; };
  const cy = num('cy', (maxH || TOP) / 2), far = 6 * L;
  if (view === 'top') cam = ortho(num('w', W * 1.08), [num('cx', 0), far, num('cz', 0)], [num('cx', 0), 0, num('cz', 0)], [0, 0, -1]);
  else if (view === 'front') cam = ortho(num('w', W * 1.08), [num('cx', 0), cy, far], [num('cx', 0), cy, 0]);
  else if (view === 'rear') cam = ortho(num('w', W * 1.08), [num('cx', 0), cy, -far], [num('cx', 0), cy, 0]);
  else if (view === 'left') cam = ortho(num('w', D * 1.1), [-far, cy, num('cz', 0)], [0, cy, num('cz', 0)]);
  else if (view === 'right') cam = ortho(num('w', D * 1.1), [far, cy, num('cz', 0)], [0, cy, num('cz', 0)]);
  else if (view === 'persp') cam = persp(num('fov', 24), vec('pos', `${0.6 * L},${0.9 * L},${1.3 * L}`), vec('look', `0,${TOP / 2},0`));
  else { const k = Math.max(1, 1.6 / asp); cam = persp(26, [-0.9 * L * k, 1.35 * L * k, 1.75 * L * k], [0, TOP * 0.4, D * 0.04]); }
  if (view === 'top') floor.visible = false;
  const render = () => renderer.render(scene, cam);
  if (!q.get('shot')) { const controls = new OrbitControls(cam, renderer.domElement); if (cam.isPerspectiveCamera) controls.target.set(0, TOP * 0.4, 0); controls.update(); controls.addEventListener('change', render); }
  addEventListener('resize', () => { renderer.setSize(innerWidth, innerHeight); if (cam.isPerspectiveCamera) { cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); } render(); });
  render();
  const wait = () => new Promise((res) => { const t0 = performance.now(); const tick = () => (loaded || performance.now() - t0 > 20000 ? res() : setTimeout(tick, 50)); tick(); });
  await wait(); render(); window.__ready = true; window.__dims = { W, D, TOP, maxH };
}
start().catch((e) => { document.body.innerHTML = '<pre>' + e.stack + '</pre>'; window.__error = String(e.stack); });
