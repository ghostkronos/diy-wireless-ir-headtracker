import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { toCreasedNormals } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const D = JSON.parse(document.getElementById('model').textContent);
const $ = (id) => document.getElementById(id);
const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const stage = $('stage');

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
stage.prepend(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(32, 1, 5, 4000);
camera.up.set(0, 0, 1);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.addEventListener('start', () => { tween = null; });
scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f98, 2.0));
const key = new THREE.DirectionalLight(0xffffff, 2.2); key.position.set(1.5, -1, 2); scene.add(key);
const rim = new THREE.DirectionalLight(0xffffff, 0.9); rim.position.set(-2, 1.5, 0.5); scene.add(rim);

function decode(b64) {
  const bin = atob(b64), u8 = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u8[i] = bin.charCodeAt(i);
  return new Float32Array(u8.buffer);
}
const edgeMat = new THREE.LineBasicMaterial({ transparent: true, opacity: 0.55 });
const groups = { tac: new THREE.Group(), tripod: new THREE.Group() };
scene.add(groups.tac, groups.tripod);
const parts = {};
for (const p of D.parts) {
  let g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(decode(p.mesh), 3));
  const edges = new THREE.EdgesGeometry(g, 35);
  g = toCreasedNormals(g, 0.5);
  const mat = new THREE.MeshStandardMaterial({ color: p.color, roughness: 0.62, metalness: 0.02,
    polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
  const o = new THREE.Group();
  o.add(new THREE.Mesh(g, mat), new THREE.LineSegments(edges, edgeMat));
  groups[p.view].add(o);
  parts[p.id] = { ...p, o, on: true };
}

// LED'ler ve ölçü çizgileri (sağ kolla birlikte hareket eder)
const clip = parts.sag_led_kolu.o;
const ledGroup = new THREE.Group(), dimGroup = new THREE.Group();
clip.add(ledGroup, dimGroup);
for (const l of D.leds) {
  const dir = new THREE.Vector3(...l.dir), pos = new THREE.Vector3(...l.pos);
  const m = new THREE.Mesh(new THREE.CapsuleGeometry(2.45, 3.2, 8, 24),
    new THREE.MeshStandardMaterial({ color: 0xd9c8ff, emissive: 0x8a3ffc, emissiveIntensity: 0.9, roughness: 0.3 }));
  m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
  m.position.copy(pos).addScaledVector(dir, -2.8);
  ledGroup.add(m);
}
const [T, M, B] = D.leds.map((l) => new THREE.Vector3(...l.pos));
const X = M.x + 12;
const labels = [];
function dim(a, b, text) {
  const g = new THREE.BufferGeometry().setFromPoints([a, b]);
  dimGroup.add(new THREE.LineSegments(g, dimMat));
  for (const p of [a, b]) { const s = new THREE.Mesh(new THREE.SphereGeometry(1.1, 12, 8), dotMat); s.position.copy(p); dimGroup.add(s); }
  const el = document.createElement('div'); el.className = 'dim'; el.textContent = text; stage.append(el);
  labels.push({ el, p: a.clone().add(b).multiplyScalar(0.5), on: () => dimGroup.visible && parts.sag_led_kolu.on, base: clip.position });
}
const dimMat = new THREE.LineBasicMaterial(), dotMat = new THREE.MeshBasicMaterial();
const v = (y, z) => new THREE.Vector3(X, y, z);
dim(v(M.y, M.z), v(M.y, T.z), `Y ${Math.round(T.z - M.z)} mm`);
dim(v(M.y, T.z), v(T.y, T.z), `Z ${Math.round(T.y - M.y)} mm`);
dim(v(M.y, M.z), v(M.y, B.z), `Y ${Math.round(M.z - B.z)} mm`);
dim(v(M.y, B.z), v(B.y, B.z), `Z ${Math.round(B.y - M.y)} mm`);

// Satın alınan bileşenler (ait oldukları parçayla birlikte kayar)
const compGroups = [];
for (const c of D.components) {
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(decode(c.mesh), 3));
  const m = new THREE.Mesh(toCreasedNormals(g, 0.5), new THREE.MeshStandardMaterial({ color: c.color, roughness: 0.55 }));
  parts[c.parent].o.add(m); compGroups.push(m);
}

// Ağırlık merkezi: her zaman üstte görünen işaret + orta çizgiden sapma
const B0 = D.balance, com = new THREE.Vector3(...B0.com), comGroup = new THREE.Group();
groups.tac.add(comGroup);
{
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const x = cv.getContext('2d');
  x.fillStyle = '#fff'; x.beginPath(); x.arc(64, 64, 60, 0, 7); x.fill();
  x.fillStyle = '#111';
  for (const a of [0, Math.PI]) { x.beginPath(); x.moveTo(64, 64); x.arc(64, 64, 54, a, a + Math.PI / 2); x.fill(); }
  x.lineWidth = 6; x.strokeStyle = '#111'; x.beginPath(); x.arc(64, 64, 54, 0, 7); x.stroke();
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, depthTest: false, depthWrite: false }));
  s.scale.setScalar(11); s.position.copy(com); s.renderOrder = 11; comGroup.add(s);
}
const comMat = new THREE.LineBasicMaterial({ depthTest: false, transparent: true });
const midMat = new THREE.LineDashedMaterial({ depthTest: false, transparent: true, dashSize: 4, gapSize: 3 });
function comLine(a, b, mat) {
  const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints([a, b]), mat);
  l.computeLineDistances(); l.renderOrder = 10; comGroup.add(l);
}
const axis = (z) => new THREE.Vector3(0, com.y, z);
comLine(com, axis(com.z), comMat);
comLine(axis(-50), axis(B0.top), midMat);
{
  const el = document.createElement('div'); el.className = 'dim com';
  el.textContent = `Ağırlık merkezi, ${Math.abs(com.x).toFixed(0)} mm ${com.x < 0 ? 'solda' : 'sağda'}`;
  stage.append(el);
  labels.push({ el, p: com.clone().add(new THREE.Vector3(0, 0, 13)), on: () => comGroup.visible, base: new THREE.Vector3() });
}
const g0 = (v) => v.toFixed(0), g1 = (v) => v.toFixed(1).replace('.', ',');
$('com-x').textContent = `${g0(Math.abs(com.x))} mm ${com.x < 0 ? 'solda' : 'sağda'}`;
$('com-y').textContent = Math.abs(com.y) < 3 ? 'Bandın ortasında' : `${g0(Math.abs(com.y))} mm ${com.y > 0 ? 'önde' : 'arkada'}`;
$('com-z').textContent = `${g0(B0.top - com.z)} mm altında`;
$('com-total').textContent = `${g0(B0.total)} g`;
$('com-side').textContent = `${g0(B0.side.sol)} / ${g0(B0.side.tac)} / ${g0(B0.side.sag)} g`;
$('com-range').textContent = `Ağırlıklar hesap ve satıcı değeri, tartılmadı. Pil ağırlığı ve baskı doluluğuna göre ${g0(-B0.range_x[2])}–${g0(-B0.range_x[0])} mm arasında değişebilir. Tam ortalamak için sağ kola yaklaşık ${g0(B0.counter)} g eklemek gerekir.`;
for (const [n, m] of B0.weights) {
  const tr = document.createElement('tr'), a = document.createElement('td'), b = document.createElement('td');
  a.textContent = n; b.textContent = `${g1(m)} g`; tr.append(a, b); $('weights').append(tr);
}

// Şematik baş (ölçü değil, yön fikri için)
const head = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32),
  new THREE.MeshStandardMaterial({ color: 0xb9a596, transparent: true, opacity: 0.35, depthWrite: false, roughness: 1 }));
head.scale.set(71, 94, 94); head.position.set(0, 8, -23); groups.tac.add(head);

// Durum
let view = 'tac', tween = null;
const state = { explode: 0, shutter: 0 };
const VIEWS = { iso: [1.1, 1.25, 0.6], on: [0, 1, 0.04], sag: [1, 0, 0.04], sol: [-1, 0, 0.04], arka: [-0.75, -1.1, 0.35], ust: [0, -0.02, 1] };

function apply() {
  for (const p of Object.values(parts)) {
    p.o.visible = p.on;
    const e = p.explode;
    p.o.position.set(e[0] * state.explode, e[1] * state.explode, e[2] * state.explode);
  }
  parts.sarj_surgusu.o.position.z += state.shutter;
  const inside = $('inside').checked;
  for (const m of compGroups) m.visible = inside;
  for (const p of Object.values(parts)) if (p.view === 'tac') {
    const m = p.o.children[0].material;
    if (m.transparent !== inside) { m.transparent = inside; m.needsUpdate = true; }
    m.opacity = inside ? 0.25 : 1; m.depthWrite = !inside;
  }
  comGroup.visible = $('com').checked && state.explode === 0;
  $('comNote').hidden = !($('com').checked && state.explode > 0);
  head.visible = $('head').checked;
  dimGroup.visible = $('dims').checked;
  groups.tac.visible = view === 'tac'; groups.tripod.visible = view === 'tripod';
  const s = state.shutter;
  $('lock').textContent = s <= 1 ? 'LED açık, şarj portu kapalı'
    : s >= D.travel - 0.3 ? 'Şarj portu açık, LED kapalı' : 'Ara konum, port kısmen örtülü';
}
function bounds() {
  const box = new THREE.Box3();
  for (const p of Object.values(parts)) if (p.on && p.view === view) {
    const m = p.o.children[0]; m.geometry.computeBoundingBox();
    box.union(m.geometry.boundingBox.clone().translate(p.o.position));
  }
  return box.isEmpty() ? new THREE.Box3(new THREE.Vector3(-50, -50, -50), new THREE.Vector3(50, 50, 50)) : box;
}
let lastDir = 'iso';
function frame(name = lastDir, instant = false) {
  lastDir = name;
  const s = bounds().getBoundingSphere(new THREE.Sphere());
  const half = THREE.MathUtils.degToRad(camera.fov / 2);
  const fit = Math.min(half, Math.atan(Math.tan(half) * camera.aspect));
  const pos = new THREE.Vector3(...VIEWS[name]).normalize().multiplyScalar(s.radius * 0.92 / Math.sin(fit)).add(s.center);
  if (instant || matchMedia('(prefers-reduced-motion: reduce)').matches) { camera.position.copy(pos); controls.target.copy(s.center); tween = null; }
  else tween = { start: performance.now(), p0: camera.position.clone(), p1: pos, c0: controls.target.clone(), c1: s.center };
}
function theme() {
  edgeMat.color.set(css('--edge')); dimMat.color.set(css('--accent')); dotMat.color.set(css('--accent'));
  comMat.color.set(css('--com')); midMat.color.set(css('--mute'));
}
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', theme);

// Arayüz
function list() {
  const ul = $('parts'); ul.replaceChildren();
  for (const p of Object.values(parts)) if (p.view === view) {
    const li = document.createElement('li'), lab = document.createElement('label'), c = document.createElement('input');
    c.type = 'checkbox'; c.checked = p.on; c.onchange = () => { p.on = c.checked; apply(); };
    const sw = document.createElement('i'); sw.style.background = p.color;
    const n = document.createElement('span'); n.textContent = p.name;
    const d = document.createElement('small'); d.textContent = p.dims;
    lab.append(c, sw, n, d); li.append(lab); ul.append(li);
  }
  $('tacOnly').hidden = view !== 'tac';
}
document.querySelectorAll('[data-model]').forEach((b) => b.onclick = () => {
  view = b.dataset.model;
  document.querySelectorAll('[data-model]').forEach((x) => x.setAttribute('aria-pressed', x === b));
  list(); apply(); frame('iso', true);
});
document.querySelectorAll('[data-view]').forEach((b) => b.onclick = () => frame(b.dataset.view));
$('explode').oninput = (e) => { state.explode = e.target.value / 100; apply(); };
$('explode').onchange = () => frame(lastDir);
$('shutter').oninput = (e) => { state.shutter = +e.target.value; apply(); };
for (const id of ['head', 'dims', 'com', 'inside']) $(id).onchange = apply;

function resize() {
  const r = stage.getBoundingClientRect(); if (!r.width || !r.height) return;
  renderer.setSize(r.width, r.height, false); camera.aspect = r.width / r.height; camera.updateProjectionMatrix();
}
let first = true;
new ResizeObserver(() => { resize(); if (first) { frame(lastDir, true); first = false; } }).observe(stage);

const tmp = new THREE.Vector3();
renderer.setAnimationLoop(() => {
  if (tween) {
    const t = Math.min(1, (performance.now() - tween.start) / 450), k = 1 - Math.pow(1 - t, 3);
    camera.position.lerpVectors(tween.p0, tween.p1, k); controls.target.lerpVectors(tween.c0, tween.c1, k);
    if (t === 1) tween = null;
  }
  controls.update(); renderer.render(scene, camera);
  const r = stage.getBoundingClientRect();
  for (const l of labels) {
    const show = view === 'tac' && l.on(); l.el.hidden = !show; if (!show) continue;
    tmp.copy(l.p).add(l.base).project(camera);
    l.el.style.transform = `translate(${(tmp.x + 1) / 2 * r.width}px, ${(1 - tmp.y) / 2 * r.height}px) translate(-50%, -50%)`;
  }
});
$('shutter').max = D.travel;
theme(); list(); apply();
