import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { buildDevice } from './device.js';

async function start() {
  const d = window.__DOSSIER__ || await (await fetch('dossier.json')).json(); const A = window.__ASSETS__;
  const q = new URLSearchParams(location.search); const view = q.get('view') || 'hero';
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(Number(q.get('dpr')) || window.devicePixelRatio); renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = Number(q.get('exp')) || 1.0; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(q.get('bg') || '#ffffff');
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; scene.environmentIntensity = 0.45;
  THREE.DefaultLoadingManager.onLoad = () => { loaded = true; render(); };
  let loaded = false;
  const dev = buildDevice(d, A); scene.add(dev);
  const key = new THREE.DirectionalLight(0xffffff, 2.3); key.position.set(-180, 700, 300); key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
  Object.assign(key.shadow.camera, { left: -260, right: 260, top: 220, bottom: -220, near: 100, far: 1600 }); key.shadow.bias = -0.0004; key.shadow.radius = 4; scene.add(key);
  const fill = new THREE.DirectionalLight(0xffffff, 0.7); fill.position.set(300, 400, -250); scene.add(fill);
  for (const s of [1, -1]) { const fl = new THREE.DirectionalLight(0xffffff, 0.9); fl.position.set(s * 700, 150, 200); scene.add(fl); }
  const fr = new THREE.DirectionalLight(0xffffff, 0.8); fr.position.set(0, 160, 900); scene.add(fr);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(4000, 4000), new THREE.ShadowMaterial({ opacity: 0.2 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const asp = innerWidth / innerHeight; let cam; const num = (k, v) => (q.get(k) !== null ? Number(q.get(k)) : v); const vec = (k, v) => (q.get(k) || v).split(',').map(Number);
  const ortho = (wmm, pos, look, up) => { const c = new THREE.OrthographicCamera(-wmm / 2, wmm / 2, wmm / asp / 2, -wmm / asp / 2, 1, 5000); c.position.set(...pos); if (up) c.up.set(...up); c.lookAt(...look); return c; };
  const persp = (fov, pos, look) => { const c = new THREE.PerspectiveCamera(fov, asp, 10, 8000); c.position.set(...pos); if (q.get('up')) c.up.set(...vec('up', '0,1,0')); c.lookAt(...look); return c; };
  if (view === 'top') cam = ortho(num('w', 340), [num('cx', 0), 1500, num('cz', 0)], [num('cx', 0), 0, num('cz', 0)], [0, 0, -1]);
  else if (view === 'left') cam = ortho(num('w', 240), [-1500, num('cy', 22), 0], [0, num('cy', 22), 0]);
  else if (view === 'right') cam = ortho(num('w', 240), [1500, num('cy', 22), 0], [0, num('cy', 22), 0]);
  else if (view === 'front') cam = ortho(num('w', 340), [0, num('cy', 22), 1500], [0, num('cy', 22), 0]);
  else if (view === 'persp') cam = persp(num('fov', 20), vec('pos', '520,620,860'), vec('look', '0,10,0'));
  else { const k = Math.max(1, 1.6 / asp); cam = persp(26, [-300 * k, 470 * k, 610 * k], [0, 12, 10]); }
  if (view === 'top') floor.visible = false;
  const render = () => renderer.render(scene, cam);
  if (!q.get('shot')) { const controls = new OrbitControls(cam, renderer.domElement); if (cam.isPerspectiveCamera) controls.target.set(0, 12, 10); controls.update(); controls.addEventListener('change', render); }
  addEventListener('resize', () => { renderer.setSize(innerWidth, innerHeight); if (cam.isPerspectiveCamera) { cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); } render(); });
  render();
  const wait = () => new Promise((res) => { const t0 = performance.now(); const tick = () => (loaded || performance.now() - t0 > 20000 ? res() : setTimeout(tick, 50)); tick(); });
  await wait(); render(); window.__ready = true;
}
start().catch((e) => { document.body.innerHTML = '<pre>' + e.stack + '</pre>'; window.__error = String(e.stack); });
