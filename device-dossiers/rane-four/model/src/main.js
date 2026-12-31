import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { buildDevice } from './device.js';

async function start() {
  const d = window.__DOSSIER__ || await (await fetch('dossier.json')).json();
  await Promise.all([document.fonts.load('600 20px "Barlow Condensed"'), document.fonts.load('500 20px "Barlow Condensed"')]);
  const q = new URLSearchParams(location.search); const view = q.get('view') || 'hero';
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(Number(q.get('dpr')) || window.devicePixelRatio); renderer.setSize(innerWidth, innerHeight);
  renderer.toneMapping = THREE.NeutralToneMapping; renderer.toneMappingExposure = 1.0; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(q.get('bg') || '#ffffff');
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), 0.03).texture; scene.environmentIntensity = 0.5;
  const dev = buildDevice(d); scene.add(dev); const { W, D, TOP } = dev.userData;
  const key = new THREE.DirectionalLight(0xffffff, 2.4); key.position.set(-250, 900, 350); key.castShadow = true; key.shadow.mapSize.set(4096, 4096);
  Object.assign(key.shadow.camera, { left: -520, right: 520, top: 420, bottom: -420, near: 100, far: 2000 }); key.shadow.bias = -0.0004; key.shadow.radius = 5; scene.add(key);
  const fill = new THREE.DirectionalLight(0xffffff, 0.7); fill.position.set(400, 500, -300); scene.add(fill);
  for (const z of [1, -1]) { const fl = new THREE.DirectionalLight(0xffffff, 1.15); fl.position.set(z * -150, 200, z * 1000); scene.add(fl); }
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(6000, 6000), new THREE.ShadowMaterial({ opacity: 0.22 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
  const asp = innerWidth / innerHeight; let cam;
  const ortho = (wmm, pos, look, up) => { const c = new THREE.OrthographicCamera(-wmm / 2, wmm / 2, wmm / asp / 2, -wmm / asp / 2, 1, 5000); c.position.set(...pos); if (up) c.up.set(...up); c.lookAt(...look); return c; };
  const persp = (fov, pos, look) => { const c = new THREE.PerspectiveCamera(fov, asp, 10, 8000); c.position.set(...pos); c.lookAt(...look); return c; };
  if (view === 'top') cam = ortho(Number(q.get('w')) || 951.8, [Number(q.get('cx')) || 0, 1500, Number(q.get('cz')) || 0], [Number(q.get('cx')) || 0, 0, Number(q.get('cz')) || 0], [0, 0, -1]);
  else if (view === 'front') cam = ortho(Number(q.get('w')) || 785, [0, Number(q.get('cy')) || 53.5, 1500], [0, Number(q.get('cy')) || 53.5, 0]);
  else if (view === 'rear') cam = ortho(Number(q.get('w')) || 785, [0, Number(q.get('cy')) || 53.5, -1500], [0, Number(q.get('cy')) || 53.5, 0]);
  else if (view === 'angle3') cam = persp(Number(q.get('fov')) || 24, (q.get('pos') || '0,900,1150').split(',').map(Number), (q.get('look') || '0,30,10').split(',').map(Number));
  else if (view === 'angle1') cam = persp(Number(q.get('fov')) || 30, (q.get('pos') || '-330,800,930').split(',').map(Number), (q.get('look') || '25,0,-10').split(',').map(Number));
  else { const k = Math.max(1, 1.75 / asp); cam = persp(28, [-620 * k, 720 * k + 40 * (1 - k), 1050 * k], [0, 40, 0]); }
  if (view === 'top' || view === 'front' || view === 'rear') { floor.visible = view === 'top' ? false : true; }
  const render = () => renderer.render(scene, cam);
  if (!q.get('shot')) { const controls = new OrbitControls(cam, renderer.domElement); if (cam.isPerspectiveCamera) controls.target.set(0, 40, 0); controls.enableDamping = false; controls.update(); controls.addEventListener('change', render); }
  else if (q.get('roll')) cam.rotateZ(Number(q.get('roll')) * Math.PI / 180);
  addEventListener('resize', () => { renderer.setSize(innerWidth, innerHeight); if (cam.isPerspectiveCamera) { cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); } render(); });
  render(); window.__ready = true;
}
start().catch((e) => { document.body.innerHTML = '<pre>' + e.stack + '</pre>'; window.__error = String(e.stack); });
