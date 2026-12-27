import * as THREE from 'three';
import { bake, lin, load, MODELS, PEOPLE, shapes } from '../journey/world.js';
import { lit, made } from '../drive/town.js';

/*
 * "Just one more lane": the film on /why-trains. Not part of the site: tools/lanes/shoot.cjs opens it, steps through it and saves every frame.
 * The traffic is a real car-following model (IDM) with simple lane changes. Grey cars were always here. Yellow ones came because of the new lanes.
 * x runs along the road, +z is towards the camera. Metres and seconds.
 */
export const T = 38, DUSK = .64;
const LANES = [0, 0, 4.8, 13, 20], FILL = [[7.6, 12.2], [15.4, 19.2], [21.6, 24.4]]; // when lanes 3, 4 and 5 open each way, and when new cars arrive
const CREW = 20.75, RAIL = 28.6, CX = -14;
const L = 172, FULL = 21, W = 3.5, MID = 2;
const wide = innerWidth > innerHeight, clamp = (v) => Math.max(0, Math.min(1, v)), ease = (t, a, b) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); }, mix = (a, b, k) => a + (b - a) * k;
const pop = (k) => (k >= 1 ? 1 : k <= 0 ? 0 : 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2);
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, pick = (a) => a[Math.floor(rnd() * a.length)];
const ROAD = '#39414a', PAVE = '#b8b3a6', GRASS = '#7fa35c', YEL = '#ffc02e', WHITE = '#f4f5f5', GREYS = ['#eef0f1', '#8b98a3', '#5d6973', '#2f3a44', '#c9ccd0', '#a9b3bb'], WALLS = ['#f0e6d2', '#f7d9b0', '#d8e3ea', '#e6efd6', '#f3cfc0', '#fff4d6'];

const canvas = document.getElementById('c'), R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(+new URLSearchParams(location.search).get('px') || 1); R.setSize(innerWidth, innerHeight); R.outputEncoding = THREE.sRGBEncoding; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.clippingPlanes = [new THREE.Plane(new THREE.Vector3(1, 0, 0), 66.04), new THREE.Plane(new THREE.Vector3(-1, 0, 0), 66.04)]; // the model ends in a clean cut
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, innerWidth / innerHeight, 10, 900); scene.background = new THREE.Color();
const sun = new THREE.DirectionalLight(0xffffff, 1), amb = new THREE.AmbientLight(0xffffff, 1); scene.add(sun, sun.target, amb);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -.0006; Object.assign(sun.shadow.camera, { left: -95, right: 95, top: 75, bottom: -75, near: 10, far: 420 });

/* ── things ── */
const night = { value: 0 }, flat = new THREE.MeshLambertMaterial({ vertexColors: true }), windows = lit(flat.clone(), night), geo = { ...shapes(), ...made() }, sets = {};
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), V = new THREE.Vector3(), ONE = new THREE.Color(1, 1, 1);
const items = [], add = (shape, x, z, o = {}) => { const it = { shape, x, z, y: 0, r: 0, k: 1, ...o, s: Array.isArray(o.s) ? o.s : Array(3).fill(o.s ?? 1), c: o.c ? lin(o.c) : ONE }; items.push(it); return it; };
const box = (x, z, w, h, d, c, o = {}) => add('box', x, z, { ...o, s: [w, h, d], c });
const glow = (c, n, g) => { const m = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ color: c }), n); m.frustumCulled = false; scene.add(m); return m; };

const ZONE = L / 2 - (CX + 2);
const X = 66, Z0 = -52, Z1 = 31;
box(0, (Z0 + Z1) / 2, X * 2, 5, Z1 - Z0, '#6e5a45', { y: -5.3 }); box(0, (Z0 + Z1) / 2, X * 2, .3, Z1 - Z0, GRASS, { y: -.3 });
const half = (n) => MID + n * W + .9, lanesAt = (t) => 2 + [2, 3, 4].reduce((a, i) => a + ease(t, LANES[i], LANES[i] + 1.1), 0);
const kerb = box(0, 0, X * 2, .06, 1, PAVE), road = box(0, 0, X * 2, .1, 1, ROAD), median = box(0, 0, X * 2, .5, 1.1, PAVE);
const dashes = []; for (let i = 1; i < 5; i++) for (const d of [-1, 1]) for (let x = -62; x < 64; x += 8) dashes.push([box(x, d * (MID + i * W), 3, .02, .16, WHITE, { y: .1 }), i]);
for (let x = -60; x < 62; x += 7.1) if (Math.abs(x) > 3) { add('house', x, -41, { c: pick(WALLS) }); }
for (const x of [-54, -27, 27, 54]) add('box', x, -50.6, { s: [20, 1.4, 1], c: '#4c8f55' }); box(0, 28.6, X * 2, .12, 2.4, '#eadfc8'); // a footpath on the near side
for (let i = 0; i < 9; i++) add(PEOPLE[[0, 2, 1, 4, 0, 5, 1, 3, 2][i]], -56 + i * 13.6 + rnd() * 5, 28.6 + (i % 2) * .7, { y: .12, r: (i % 2 ? 1 : -1) * Math.PI / 2 });
// each new lane costs a row of trees
const trees = []; for (let row = 0; row < 4; row++) for (const d of [-1, 1]) for (let i = 0; i < 9; i++) trees.push([add('tree', -58 + i * 14.4 + (row % 2) * 7 + rnd() * 2, d * (13.2 + row * 3.5 - (row === 3 ? .6 : 0)), { s: .3 + rnd() * .06, r: rnd() * 6 }), row]);
const lamps = []; for (let x = -55; x <= 56; x += 22) for (const d of [-1, 1]) lamps.push([add('lamp', x, 0, { r: d * Math.PI / 2, s: 1.15 }), d]);

/* ── the railway ── */
const RZ = -28.5, deck = [box(0, RZ, X * 2, 1.2, 8.4, '#dfe3e5', { y: 7.6 }), box(0, RZ - 4, X * 2, 1, .3, WHITE, { y: 8.8 }), box(0, RZ + 4, X * 2, .7, .3, WHITE, { y: 8.8 })]; for (let x = -55; x < 60; x += 22) deck.push(box(x, RZ, 2.4, 7.7, 2.6, '#c3c7c9'));
const ST = 26, stop = [box(ST, RZ - 6.6, 40, .5, 4.6, '#eadfc8', { y: 9.6 }), box(ST, RZ - 6.6, 42, .5, 6.4, '#0b55c4', { y: 14.4 }), box(ST, RZ - 8.9, 40, 4.6, .2, '#8fc3dc', { y: 10 })]; for (let i = 0; i < 6; i++) stop.push(box(ST - 18 + i * 7.2, RZ - 7.6, .3, 14.4, .3, WHITE));
const queue = Array.from({ length: 16 }, (_, i) => add(PEOPLE[[0, 1, 2, 0, 5, 1, 3, 4][i % 8]], ST - 17 + i * 2.3, RZ - 5.6 - (i % 3) * .7, { y: 10.1, r: (rnd() - .5) * 1.4 }));

/* ── the crew mending the road at night ── */
const crew = [], cz = () => MID + 4.5 * W;
crew.push(box(CX - 1, 0, 6.4, 1.5, 2.3, '#e8792b', { y: .7 }), box(CX - 5.4, 0, 2.2, 2.3, 2.3, WHITE, { y: .7 }), box(CX - 1, 0, 7.6, .7, 2, '#1b2127', { y: .1 }), box(CX + 9, 0, 5, .03, 2.8, '#1b2127', { y: .11 })); for (let i = 0; i < 9; i++) crew.push(Object.assign(add('cone', CX - 8 + i * 3, 0, { s: [.7, 1, .7], c: '#e8792b' }), { dz: -1.75 }));
for (const [x, z] of [[CX + 6, .4], [CX + 10.6, -.6], [CX + 12, .8]]) crew.push(Object.assign(add('Ped_Worker', x, 0, { r: 1.5 + z, y: .1 }), { dz: z }));

/* ── traffic ── */
const JOIN = Array.from({ length: 6 }, (_, i) => (L - 12 + i * 5) % L), cars = []; const zOf = (d, l) => d * (MID + (l + .5) * W);
const car = (d, lane, p, c, o = {}) => { const k = { d, lane, p, v: 1.5, len: 4.5, v0: 15 + rnd() * 3, hold: rnd() * 2, zz: zOf(d, lane), c: lin(c), shape: 'car', ...o }; cars.push(k); return k; };
for (const d of [-1, 1]) for (let l = 0; l < 2; l++) { let p = rnd() * 4; for (let i = 0; i < FULL - (l ? 2 : 0); i++) { const bus = l && i === 7; car(d, l, p + (bus ? 4 : 0), pick(GREYS), bus ? { shape: 'bus', len: 12, v0: 13 } : {}); p += L / FULL + (bus ? 8 : 0); } }
const base = cars.length / 2; let clock = 0, blocked = false, closing = null;
const gaps = (d, lane, p, len, me) => { let f = 1e9, b = 1e9, lead = null, tail = null; for (const o of cars) if (o !== me && o.d === d && o.lane === lane) { const g = (((o.p - p) % L) + L) % L, s = (len + o.len) / 2; if (g - s < f) { f = g - s; lead = o; } if (L - g - s < b) { b = L - g - s; tail = o; } } return { f, b, lead, tail }; };
function drive(dt) {
  clock += dt; const n = Math.floor(lanesAt(clock) + .02);
  for (const c of cars) {
    if (c.still) continue; const g = gaps(c.d, c.lane, c.p, c.len, c), want = 1.9 + c.v * .85 + (c.v * (c.v - (g.lead?.v ?? c.v))) / 5.6;
    c.a = Math.max(-8, 2.6 * (1 - (c.v / c.v0) ** 4 - (Math.max(1.9, want) / Math.max(.4, g.f)) ** 2)); c.hold -= dt;
    if (c.hold < 0 && c.len < 6) for (const to of [c.lane + 1, c.lane - 1]) { if (to < 0 || to >= n || (closing && to === 4 && c.d > 0 && Math.abs(c.p - ZONE) < 24)) continue; const q = gaps(c.d, to, c.p, c.len, c); if (q.f > g.f * 1.35 + 2.5 && q.b > 1.6 + Math.max(0, (q.tail?.v ?? 0) - c.v) * 1.1 && q.f > 2.2) { c.lane = to; c.hold = 1.6 + rnd() * 1.5; break; } }
  }
  for (const c of cars) if (!c.still) { c.v = Math.max(0, c.v + c.a * dt); c.p = (c.p + c.v * dt) % L; const z = zOf(c.d, c.lane), dz = z - c.zz, m = Math.min(Math.abs(dz), (.5 + Math.min(c.v, 6) * .42) * dt); c.zz += Math.sign(dz) * m; c.turn = mix(c.turn ?? 0, Math.abs(dz) > .05 ? Math.sign(dz) * .13 : 0, Math.min(1, dt * 5)); }
  // new cars join where the road leaves the picture
  FILL.forEach(([a, b], i) => { for (const d of [-1, 1]) { const goal = base + (FULL * i) + Math.round((FULL + 1) * clamp((clock - a) / (b - a))), have = cars.filter((c) => c.d === d && !c.still).length; if (clock < a || have >= goal || rnd() < .6) continue; let best = null; for (let l = 0; l < n; l++) for (const p of JOIN) { const g = gaps(d, l, p, 4.5); if (g.f > .7 && g.b > .7 && (!best || g.f + g.b > best.s)) best = { l, p, s: g.f + g.b, v: g.lead?.v ?? 9 }; } if (best) car(d, best.l, best.p, YEL, { v: Math.min(best.v, 9), fresh: true }); } });
  // the crew closes the lane at one end, waits for it to empty, then sets up
  if (clock > CREW && !closing) { const g = gaps(1, 4, ZONE - 13, 1); if (g.f > 0 && g.b > 0) { closing = { still: true, d: 1, lane: 4, p: ZONE - 13, v: 0, len: 1 }; cars.push(closing); } }
  if (closing && !blocked) { const g = gaps(1, 4, ZONE + 1, 25, closing); if (clock > 24.6 && g.f > 0 && g.b > 0) { blocked = clock; closing.p = ZONE; closing.len = 27; } }
}

/* ── light ── */
const lampOn = glow(0xffe3a8, lamps.length, new THREE.SphereGeometry(.5, 8, 6)), tail = glow(0xff2a2a, 400, new THREE.BoxGeometry(1.7, .24, .12)), heads = glow(0xfff4cf, 400, new THREE.BoxGeometry(1.6, .22, .12)), beacon = glow(0xffa51f, 1, new THREE.SphereGeometry(.45, 8, 6));
const poolMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { on: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v = uv - .5; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }', fragmentShader: 'varying vec2 v; uniform float on; void main(){ float d = 1. - smoothstep(0., .5, length(v)); gl_FragColor = vec4(1., .72, .36, 1.) * d * d * on * .5; }' });
const pool = new THREE.InstancedMesh(new THREE.PlaneGeometry(26, 26).rotateX(-Math.PI / 2), poolMat, lamps.length); pool.frustumCulled = false; scene.add(pool);
const trains = [-1, 1].map((d) => { const g = new THREE.Group(); g.position.set(0, 8.9, RZ + d * 1.95); g.rotation.y = d > 0 ? -Math.PI / 2 : Math.PI / 2; g.userData.d = d; scene.add(g); return g; });
const stripe = [];
const DAY = new THREE.Color('#a9d4ee'), DARK = new THREE.Color('#10263f');

function pose(t) {
  const n = lanesAt(t), h = half(n), q = clamp((t / T - DUSK) / .14), lights = ease(t, DUSK * T + 1, DUSK * T + 4), up = pop(clamp((t - RAIL) / 1.5));
  road.s[2] = h * 2; kerb.s[2] = h * 2 + 2.4; kerb.y = .02; for (const [d, i] of dashes) d.k = n > i + .6 ? 1 : 0;
  for (const [o, row] of trees) o.k = 1 - (row < 3 ? ease(t, LANES[row + 2] - .9, LANES[row + 2] - .1) : o.z < 0 ? ease(t, RAIL - .9, RAIL - .1) : 0);
  lamps.forEach(([o, d], i) => { o.z = d * (h + .7); const z = o.z - d * 2.4; lampOn.setMatrixAt(i, M.makeTranslation(o.x, 7.7, z)); pool.setMatrixAt(i, M.makeTranslation(o.x, .2, z)); }); lampOn.instanceMatrix.needsUpdate = pool.instanceMatrix.needsUpdate = true; lampOn.visible = lights > .05; poolMat.uniforms.on.value = lights;
  for (const o of deck) { o.k = up > 0 ? 1 : 0; o.lift = (up - 1) * 12; } for (const o of stop) { o.k = up > 0 ? 1 : 0; o.lift = (up - 1) * 18; } queue.forEach((o, i) => (o.k = pop(clamp((t - RAIL - 1.4 - i * .05) / .4))));
  crew.forEach((o, i) => { o.k = blocked ? pop(clamp((t - blocked - i * .03) / .4)) : 0; o.z = cz() + (o.dz ?? 0); }); beacon.visible = blocked && t % .8 < .45; beacon.setMatrixAt(0, M.makeTranslation(CX - 4.6, 3.4, cz())); beacon.instanceMatrix.needsUpdate = true;
  let nt = 0, nh = 0; for (const c of cars) if (!c.still) {
    const x = (c.p - L / 2) * (c.d < 0 ? 1 : -1); c.x = x; c.z = c.zz; c.y = .1; c.k = Math.abs(x) < X + 7 ? 1 : 0; c.r = (c.d < 0 ? Math.PI / 2 : -Math.PI / 2) - (c.turn ?? 0) * (c.d < 0 ? 1 : -1); c.s = [1, 1, 1];
    if (c.k > .5 && lights > .05) { const a = c.d < 0 ? 1 : -1, y = c.len > 6 ? 1 : .78; Q.identity(); Q.setFromAxisAngle(UP, Math.PI / 2); tail.setMatrixAt(nt++, M.compose(P.set(x - a * (c.len / 2 + .04), y, c.z), Q, V.set(1, 1, 1))); heads.setMatrixAt(nh++, M.compose(P.set(x + a * (c.len / 2 + .04), y - .1, c.z), Q, V.set(1, 1, 1))); }
  } tail.count = nt; heads.count = nh; tail.instanceMatrix.needsUpdate = heads.instanceMatrix.needsUpdate = true;
  for (const g of trains) { const s = t - RAIL - 2 - (g.userData.d > 0 ? 1.3 : 0), x = ((s * 17) % 175) - 92; g.visible = s > 0; g.position.x = -g.userData.d * x; g.position.y = 8.9; }
  for (const k in sets) { const m = sets[k], list = k === 'car' || k === 'bus' ? [...m.userData, ...cars.filter((c) => c.shape === k)] : m.userData; let i = 0; for (const o of list) { if (o.k < .01) continue; Q.setFromAxisAngle(UP, o.r); M.compose(P.set(o.x, o.y + (o.lift ?? 0), o.z), Q, V.set(o.s[0] * o.k, o.s[1] * o.k, o.s[2] * o.k)); if (k === 'box') M.compose(P, Q, V.set(...o.s)); m.setMatrixAt(i, M); m.setColorAt(i++, o.c); } m.count = i; m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; }
  // light: a clear morning, then evening
  scene.background.copy(DAY).lerp(DARK, q); night.value = lights; sun.intensity = mix(1.02, .42, q); amb.intensity = mix(.66, .72, q); sun.color.set('#fff2dc').lerp(new THREE.Color('#ff9d5c'), q); amb.color.set('#dfeaf5').lerp(new THREE.Color('#7f9bd6'), q); sun.position.set(-90, mix(150, 95, q), 95);
  const e = ease(t, 0, 24), f = ease(t, RAIL - .5, RAIL + 4), az = wide ? mix(mix(.42, .1, e), -.3, f) : mix(mix(1.12, .95, e), .8, f), el = wide ? mix(mix(.5, .64, e), .5, f) : mix(mix(.55, .62, e), .52, f), d = wide ? mix(mix(158, 178, e), 198, f) : mix(mix(240, 272, e), 284, f);
  P.set(0, wide ? 1 : -4, mix(-4, -9, f)); cam.position.set(P.x - Math.sin(az) * Math.cos(el) * d, Math.sin(el) * d, P.z + Math.cos(az) * Math.cos(el) * d); cam.lookAt(P);
}
const DT = 1 / 60; let at = 0;
window.LANES = {
  /** moves the film on to t seconds. Traffic can't run backwards, so go forwards only. */
  to(t, draw = true) { while (at < t - 1e-6) { drive(DT); at += DT; } if (draw) { pose(t); R.render(scene, cam); } return { t, cars: cars.length, fresh: cars.filter((c) => c.fresh).length, speed: +(cars.reduce((a, c) => a + c.v, 0) / cars.length * 3.6).toFixed(1), crew: blocked && +blocked.toFixed(1), tris: R.info.render.triangles }; },
  T, DUSK, shot: (q) => canvas.toDataURL('image/jpeg', q),
};
Promise.all([...new Set([...items.map((i) => i.shape), 'car', 'bus', 'train'])].map(async (k) => {
  if (!geo[k]) { const [f, node] = MODELS[k].split('#'), g = await load(f); geo[k] = bake(node ? g.scene.getObjectByName(node) : g.scene); }
  if (k === 'train') { for (const g of trains) { const m = new THREE.Mesh(geo.train, flat); m.castShadow = true; g.add(m); } geo.train.computeBoundingBox(); console.log('train', JSON.stringify(geo.train.boundingBox)); return; }
  const list = items.filter((i) => i.shape === k), m = new THREE.InstancedMesh(geo[k], k === 'house' ? windows : flat, list.length + (k === 'car' ? 320 : k === 'bus' ? 8 : 0)); m.userData = list; m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.setColorAt(0, ONE); sets[k] = m; scene.add(m);
})).then(() => { window.LANES.to(0); document.body.dataset.ready = 1; }, (e) => console.error(e));
