import * as THREE from 'three';
import { bake, lin, load, MODELS, PEOPLE, shapes } from '../journey/world.js';
import { lit, made } from '../drive/town.js';

/*
 * Two more road films, shot the same way as film.js: ?film=toll (/tolls) and ?film=federal (/bring-back-brt#federal-highway).
 * Cars follow each other with the same model (IDM). They look at where the car in front is on their own path, so merging after the booths jams by itself.
 * x runs along the road, +z is towards the camera. u is how far a car has come along its own side. Metres and seconds.
 */
const film = new URLSearchParams(location.search).get('film'), TOLL = film === 'toll', wide = innerWidth > innerHeight;
const T = TOLL ? 32 : 36, DUSK = TOLL ? 2 : .7;
const GANTRY = 9.2, OPEN = 11.4, LAND = 1000; // toll: the cameras go up, the booths stop charging, LAND + n is n seconds after the road has shrunk
const MOTO = 7.5, BIKE = 13.5, BUS = 20; // federal: when each lane goes in
const W = 3.5, MID = 2, NB = 7, X = 66, L = 176, GX = -53;
const clamp = (v) => Math.max(0, Math.min(1, v)), smooth = (k) => k * k * (3 - 2 * k), ease = (t, a, b) => smooth(clamp((t - a) / (b - a))), mix = (a, b, k) => a + (b - a) * k;
const pop = (k) => (k >= 1 ? 1 : k <= 0 ? 0 : 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2);
let seed = 23; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, pick = (a) => a[Math.floor(rnd() * a.length)];
const ROAD = '#39414a', PAVE = '#b8b3a6', GRASS = '#7fa35c', WHITE = '#f4f5f5', PATH = '#eadfc8', BLUE = '#0b55c4', GREEN = '#11875f', YEL = '#f5b518', INK = '#1b2127', GREYS = ['#eef0f1', '#8b98a3', '#5d6973', '#2f3a44', '#c9ccd0', '#a9b3bb', '#b9433a', '#3f6f9c'], WALLS = ['#f0e6d2', '#f7d9b0', '#d8e3ea', '#e6efd6', '#f3cfc0', '#fff4d6'];

const canvas = document.getElementById('c'), R = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(innerWidth, innerHeight); R.outputEncoding = THREE.sRGBEncoding; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.clippingPlanes = [new THREE.Plane(new THREE.Vector3(1, 0, 0), X + .04), new THREE.Plane(new THREE.Vector3(-1, 0, 0), X + .04)];
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(24, innerWidth / innerHeight, 10, 900); scene.background = new THREE.Color();
const sun = new THREE.DirectionalLight(0xffffff, 1), amb = new THREE.AmbientLight(0xffffff, 1); scene.add(sun, sun.target, amb);
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -.0006; Object.assign(sun.shadow.camera, { left: -100, right: 100, top: 85, bottom: -85, near: 10, far: 440 });

const night = { value: 0 }, flat = new THREE.MeshLambertMaterial({ vertexColors: true }), windows = lit(flat.clone(), night), geo = { ...shapes(), ...made() }, sets = {};
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), V = new THREE.Vector3(), ONE = new THREE.Color(1, 1, 1);
const items = [], add = (shape, x, z, o = {}) => { const it = { shape, x, z, y: 0, r: 0, k: 1, ...o, s: Array.isArray(o.s) ? o.s : Array(3).fill(o.s ?? 1), c: o.c ? lin(o.c) : ONE }; items.push(it); return it; };
const box = (x, z, w, h, d, c, o = {}) => add('box', x, z, { ...o, s: [w, h, d], c });
const glow = (c, n, g) => { const m = new THREE.InstancedMesh(g, new THREE.MeshBasicMaterial({ color: c }), n); m.frustumCulled = false; scene.add(m); return m; };
const side = (f) => [-1, 1].map(f);

/* ── land and road ── */
const Z0 = TOLL ? -66 : -60, Z1 = TOLL ? 44 : 33, HALF = MID + 3 * W + .9, PLAZA = MID + .6 + NB * 4.4 + 1.2;
const main = (l) => MID + (l + .5) * W, booth = (b) => MID + .6 + (b + .5) * 4.4, taper = (x) => 1 - smooth(clamp((Math.abs(x) - 15) / 32));
box(0, (Z0 + Z1) / 2, X * 2, 5, Z1 - Z0, '#6e5a45', { y: -5.3 }); box(0, (Z0 + Z1) / 2, X * 2, .3, Z1 - Z0, GRASS, { y: -.3 });
let spread = TOLL ? 1 : 0; const halfAt = (x) => mix(HALF, PLAZA, taper(x) * spread);
const strip = (extra, y, c) => { const N = 132, g = new THREE.BufferGeometry(), pos = new Float32Array((N + 1) * 6), nor = new Float32Array((N + 1) * 6), idx = []; for (let i = 0; i <= N; i++) { nor[i * 6 + 1] = nor[i * 6 + 4] = 1; if (i < N) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); g.setIndex(idx); const m = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ color: lin(c) })); m.receiveShadow = true; m.frustumCulled = false; scene.add(m);
  return () => { for (let i = 0; i <= N; i++) { const x = -X + (i * 2 * X) / N, h = halfAt(x) + extra; pos.set([x, y, -h, x, y, h], i * 6); } g.attributes.position.needsUpdate = true; }; };
const paintRoad = [strip(1.2, .05, PAVE), strip(0, .1, ROAD)]; box(0, 0, X * 2, .5, 1.1, PAVE);
const dashes = []; for (const l of [1, 2]) for (const d of [-1, 1]) for (let x = -62; x < 64; x += 8) dashes.push(box(x, d * (MID + l * W), 3, .02, .16, WHITE, { y: .1 }));
const trees = [], tree = (x, z, at = -9, s = .3) => { const o = add('tree', x, z, { s: s + rnd() * .06, r: rnd() * 6 }); trees.push([o, at]); return o; };
const lamps = []; for (let x = -55; x <= 56; x += 22) for (const d of [-1, 1]) lamps.push([add('lamp', x, 0, { r: d * Math.PI / 2, s: 1.15 }), d]);

/* ── traffic ── */
const cars = [], arms = []; let clock = 0, opened = false, shrink = null, id = 0;
const zOf = (c, u) => c.d * (c.lat ?? (c.b == null ? main(c.l) : mix(main(c.l), booth(c.b), taper(u))));
const car = (d, l, u, o = {}) => { const c = { id: id++, d, l, u, v: 5, a: 0, len: 4.5, v0: 17 + rnd() * 3, shape: 'car', c: lin(pick(GREYS)), k: 1, k0: 1, ...o }; cars.push(c); return c; };
const share = [[0, 1], [2, 3, 4], [5, 6]], used = [[], []];
function drive(dt) {
  opened = TOLL && clock > OPEN;
  for (const c of cars) {
    let gap = 1e9, vl = c.v;
    for (const o of cars) { if (o === c || o.d !== c.d || o.off) continue; let du = o.u - c.u; if (!TOLL) du = ((du % L) + L) % L; if (du < 0 || du > 60 || (du === 0 && o.id > c.id)) continue; const near = (u) => Math.abs(zOf(c, u) - zOf(o, u)) < (c.w ?? 2.1); if (!near(o.u) && !(TOLL && du < 16 && (near(o.u + 5) || near(o.u + 10)))) continue; const g = du - (c.len + o.len) / 2; if (g < gap) { gap = g; vl = o.v; } }
    if (TOLL && c.b != null && !c.paid) { if (opened) c.paid = true; const g = -2.4 - (c.u + c.len / 2); if (g > -1 && g < gap) { gap = g + 1.4; vl = 0; } if (g < 1.4 && c.v < .5) { c.wait = (c.wait ?? 0) + dt; if (c.wait > 1.7 + (c.id % 3) * .5) c.paid = true; } }
    if (c.kind === 'bus' && !c.off) { const s = SX * (c.d < 0 ? 1 : -1) + 7 - c.u; if (s < -8) c.done = 0; if (s > -2 && s < 60 && !c.done) { if (s < gap) { gap = Math.max(.3, s + 1.7); vl = 0; } if (c.v < .3 && s < 3) { c.wait = (c.wait ?? 0) + dt; if (c.wait > 2.2) { c.done = 1; c.wait = 0; } } } }
    const want = 1.9 + c.v * (opened && c.b != null ? .45 : c.head ?? .8) + (c.v * (c.v - vl)) / 5.6; c.a = Math.max(-9, 2.7 * (1 - (c.v / c.v0) ** 4 - (Math.max(1.7, want) / Math.max(.35, gap)) ** 2));
  }
  for (const c of cars) { c.v = Math.max(0, c.v + c.a * dt); c.u += c.v * dt; if (!TOLL && c.u > L / 2) c.u -= L; }
  if (!TOLL) return;
  for (let i = cars.length - 1; i >= 0; i--) if (cars[i].u > 92) cars.splice(i, 1);
  for (let k = 0; k < 2; k++) for (let l = 0; l < 3; l++) {
    const d = k * 2 - 1, last = Math.min(...cars.filter((c) => c.d === d && c.l0 === l).map((c) => c.u - c.len / 2), 1e9); if (last < -88 + (shrink !== null ? 19 : opened ? 1e9 : 4.6) + ((l * 7 + k * 3) % 5)) continue;
    const bus = shrink !== null && l === 2 && rnd() < .12, c = car(d, l, bus ? -98 : -94, { l0: l, v: opened ? 15 : 4, ...(bus ? { shape: 'bus', len: 12, v0: 18, c: ONE } : {}) });
    if (!opened) { const n = (used[k][l] = (used[k][l] ?? 0) + 1); c.b = share[l][n % share[l].length]; }
  }
  if (shrink === null && opened && !cars.some((c) => c.b != null && c.u < 46)) { shrink = clock; console.log('shrink', clock.toFixed(2)); }
}

/* ── the toll plaza ── */
const plaza = [], gantry = [], freed = [], riders = [];
if (TOLL) {
  plaza.push(box(0, 0, 12, 1, PLAZA * 2 + 4, WHITE, { y: 6.4 }), box(0, 0, 10.4, .3, PLAZA * 2 + 2.4, BLUE, { y: 7.3 }), ...[-3, 0, 3].map((x) => box(x, 0, .5, .2, PLAZA * 2 + 2.4, WHITE, { y: 7.5 })));
  for (const d of [-1, 1]) for (let b = 0; b <= NB; b++) { const z = d * (MID + .6 + b * 4.4); plaza.push(box(0, z, 13, .35, 1, YEL, { y: .1 }), box(0, z, .5, 6.4, .5, WHITE, { y: 0 })); if (b < NB) { plaza.push(box(d * 1.6, z, 2.6, 2.5, .95, b % 2 ? '#d8e3ea' : WHITE, { y: .4 }), box(d * 1.6, z, 2.65, .8, 1, INK, { y: 1.5 }), box(d * 5.6, d * booth(b), .2, .9, 2.6, b > 4 ? GREEN : YEL, { y: 5.2 })); } }
  for (const d of [-1, 1]) for (let b = 0; b < NB; b++) { const g = new THREE.Group(), a = new THREE.Mesh(new THREE.BoxGeometry(.2, .2, 3.1).translate(0, 0, 1.55), new THREE.MeshLambertMaterial({ color: lin('#d92332') })); a.castShadow = true; g.add(a); g.position.set(d * -.4 + d * 2, 1.15, d * (MID + .6 + b * 4.4 + .5)); if (d < 0) g.rotation.y = Math.PI; g.scale.setScalar(1); scene.add(g); arms.push({ g, a, d, b, up: 0 }); }
  for (const s of [-1, 1]) gantry.push(box(GX, s * (HALF + 1.6), .7, 8.4, .7, '#dfe3e5')); gantry.push(box(GX, 0, 1.1, 1, (HALF + 1.6) * 2 + .7, '#dfe3e5', { y: 7.6 }));
  for (const d of [-1, 1]) for (let l = 0; l < 3; l++) gantry.push(box(GX + d * 1, d * main(l), 1.3, .8, .9, INK, { y: 6.9 }), box(GX + d * .2, d * main(l), .25, .9, .3, WHITE, { y: 6.8 }));
  for (let x = -60; x < 62; x += 7.1) if (Math.abs(x) > 3) add('house', x, -54, { c: pick(WALLS) }); for (const x of [-54, -27, 27, 54]) box(x, -64.4, 20, 1.4, 1, '#4c8f55');
  for (const d of [-1, 1]) for (const x of [-60, -53, 53, 60]) for (const z of [21, 28]) if (!(x < -50 && z < 25)) tree(x + rnd() * 2, d * (z + rnd() * 2));
  for (const d of [-1, 1]) for (let i = 0; i < 9; i++) for (let r = 0; r < 2; r++) { if (d > 0 && r === 0) continue; tree(-44 + i * 11 + r * 5, d * (d > 0 ? 31.4 : 20 + r * 8) + rnd() * 1.5, LAND + .06 * i + r * .3); }
  for (let i = 0; i < 9; i++) tree(-46 + i * 11.4, 18.4, LAND + .3 + i * .06, .24);
  freed.push(box(0, 22.8, X * 2, .12, 3.2, GREEN), box(0, 27, X * 2, .12, 2.6, PATH)); for (let x = -62; x < 64; x += 6) freed.push(box(x, 22.8, 2, .02, .14, WHITE, { y: .12 })); for (const x of [-22, 14]) freed.push(Object.assign(add('wakaf', x, 35.6, { s: .8 }), { lift0: 0 }));
  for (let i = 0; i < 8; i++) riders.push({ o: add('bike', 0, 22.8 + (i % 2 ? .8 : -.8), { y: .12 }), at: i * 21, v: (i % 2 ? 1 : -1) * 4.2 }); for (let i = 0; i < 9; i++) riders.push({ o: add(PEOPLE[[0, 2, 1, 5, 4, 0, 3, 1, 2][i]], 0, 27 + (i % 2 ? .6 : -.6), { y: .12 }), at: i * 16 + 5, v: (i % 2 ? 1 : -1) * 1.3 });
  for (const d of [-1, 1]) for (let l = 0; l < 3; l++) for (let i = 0; i < 7; i++) { const c = car(d, l, -90 + i * 11 + l * 2, { l0: l }); c.b = share[l][i % share[l].length]; } cars.forEach((c) => { if (c.u > -14) c.u -= 14; });
}

/* ── the Federal Highway ── */
const lanes = [], station = [], SX = 10;
if (!TOLL) {
  for (const [k, x, z, o] of [['office', -56, -47, { c: '#d8e3ea' }], ['mall', -12, -45, {}], ['office', 27, -47, { c: '#f7d9b0' }], ['flatsYellow', 54, -46, {}]]) add(k, x, z, o);
  for (const d of [-1, 1]) {
    const Zm = d * 16.1, Zb = d * 23.2;
    lanes.push({ at: -9, o: box(0, d * 15.4, X * 2, .1, 1.9, '#4d565f') }, { at: MOTO, o: box(0, Zm, X * 2, .12, 3.5, YEL, { y: 0 }) }, { at: MOTO + .25, o: box(0, Zm, X * 2, .14, 3.1, '#4d565f', { y: 0 }) }, { at: BIKE, o: box(0, Zb, X * 2, .12, 3.2, GREEN) }, { at: BIKE + .3, o: box(0, d * 27, X * 2, .12, 2.6, PATH) }, { at: BUS, o: box(0, d * main(0), X * 2, .03, W - .25, BLUE, { y: .1 }) });
    for (let x = -62; x < 64; x += 6) lanes.push({ at: BIKE + .3, o: box(x, Zb, 2, .02, .14, WHITE, { y: .12 }) }); for (let x = -58; x < 64; x += 11) lanes.push({ at: MOTO + .3, o: box(x, d * 14.1, 7, .8, .3, WHITE, { y: .06 }) });
    for (let i = 0; i < 9; i++) { tree(-58 + i * 14.4 + rnd() * 2, d * 19.9, i % 3 ? BIKE + .5 + i * .06 : -9, .26); if (d > 0 || i % 2) tree(-52 + i * 14.4 + rnd() * 2, d * 30.4, i % 2 ? BIKE + .8 + i * .06 : -9, .24); }
    for (let l = 0; l < 3; l++) for (let i = 0; i < 21; i++) if (!(l === 0 && i === 9)) car(d, l, -L / 2 + (i * L) / 21 + l * 2 + rnd(), { row: l === 0, v: 3 });
    for (let i = 0; i < 14; i++) car(d, 0, -L / 2 + (i * L) / 14 + rnd() * 5, { shape: 'moto', len: 2, v0: 10.5 + rnd() * 2, head: .5, lat: 15.4, old: 15.4, neu: 16.1 + (i % 2 ? .75 : -.75), w: .9, c: ONE });
    for (let i = 0; i < 4; i++) car(d, 0, -L / 2 + 9 + (i * L) / 4 + d * 8, { shape: 'bike', len: 1.9, v0: 4, lat: 15.4, w: .9, c: ONE, kind: 'oldBike' }); for (let i = 0; i < 9; i++) car(d, 0, -L / 2 + (i * L) / 9 + d * 4, { shape: 'bike', len: 1.9, v0: 4.4 + rnd() * 1.4, lat: 23.2 + (i % 2 ? .7 : -.7), w: .5, c: ONE, kind: 'newBike', off: true });
    for (let i = 0; i < 4; i++) car(d, 0, -L / 2 + 12 + i * 44 + d * 9, { shape: 'bus', len: 12, v0: 13.5, c: ONE, kind: 'bus', off: true, v: 10 });
  }
  // the stop in the middle, and the bridge to reach it
  const up = (o, n = 0) => { station.push([o, n]); return o; };
  up(box(SX, 0, 34, .7, 3, PATH)); up(box(SX, 0, 35, .4, 3.8, BLUE, { y: 4.6 })); for (let i = 0; i < 6; i++) up(box(SX - 15 + i * 6, 0, .25, 4.6, .25, WHITE));
  up(box(SX + 14, 0, 3.4, .5, 58, WHITE, { y: 7.4 }), .4); up(box(SX + 14, 0, 4, .3, 58, BLUE, { y: 10.4 }), .4); for (const s of [-1, 1]) up(box(SX + 14 + s * 1.65, 0, .1, 1.1, 58, '#8fc3dc', { y: 7.9 }), .4);
  for (const z of [-29, 0, 29]) { up(box(SX + 14, z, 3.8, 10.6, z ? 3.6 : 2.4, z ? '#dfe3e5' : '#8fc3dc'), .4); } for (const z of [-12.9, 12.9]) up(box(SX + 14, z, .7, 7.4, .5, '#dfe3e5'), .4);
  for (let i = 0; i < 12; i++) up(add(PEOPLE[[0, 1, 5, 2, 0, 3, 1, 4][i % 8]], SX - 14 + i * 2.1, i % 2 ? .7 : -.7, { y: .7, r: i % 2 ? 0 : Math.PI }), 1.2 + i * .05);
  for (let i = 0; i < 16; i++) riders.push({ o: add(PEOPLE[[0, 2, 1, 5, 4, 0, 3, 1][i % 8]], 0, (i % 2 ? 1 : -1) * (27 + (i % 3) * .4), { y: .12 }), at: i * 17, v: (i % 4 < 2 ? 1 : -1) * 1.3 });
}
const phase = (t) => { for (const c of cars) { if (c.kind === 'oldBike') { c.k0 = 1 - ease(t, BIKE + .4, BIKE + .9); if (c.k0 < .5) c.off = true; } if (c.kind === 'newBike') { c.k0 = pop(clamp((t - BIKE - .9) / .5)); c.off = t < BIKE + .9; } if (c.row) { c.k0 = 1 - ease(t, BUS - .6, BUS); if (t > BUS) c.off = true; } if (c.kind === 'bus') { c.k0 = pop(clamp((t - BUS - .5) / .5)); c.off = t < BUS + .4; } if (c.old) c.lat = mix(c.old, c.neu, ease(t, MOTO + .8, MOTO + 2.2)); } };

/* ── light ── */
const lampOn = glow(0xffe3a8, lamps.length, new THREE.SphereGeometry(.5, 8, 6)), tail = glow(0xff2a2a, 400, new THREE.BoxGeometry(1.7, .24, .12)), heads = glow(0xfff4cf, 400, new THREE.BoxGeometry(1.6, .22, .12)), read = glow(0x35d0ff, 6, new THREE.BoxGeometry(.35, .12, 2.7)), beam = new THREE.InstancedMesh(new THREE.ConeGeometry(1.7, 6.6, 20, 1, true).translate(0, -3.3, 0), new THREE.MeshBasicMaterial({ color: 0x35d0ff, transparent: true, opacity: .3, depthWrite: false, side: THREE.DoubleSide }), 6); beam.frustumCulled = false; scene.add(beam);
const poolMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { on: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v = uv - .5; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }', fragmentShader: 'varying vec2 v; uniform float on; void main(){ float d = 1. - smoothstep(0., .5, length(v)); gl_FragColor = vec4(1., .72, .36, 1.) * d * d * on * .5; }' });
const pool = new THREE.InstancedMesh(new THREE.PlaneGeometry(26, 26).rotateX(-Math.PI / 2), poolMat, lamps.length); pool.frustumCulled = false; scene.add(pool);
const DAY = new THREE.Color('#a9d4ee'), DARK = new THREE.Color('#10263f'), MOVE = ['car', 'bus', 'moto', 'bike'];

const from = (at) => (at < LAND ? at : shrink ? shrink + 2.5 + at - LAND : 1e9);
function pose(t) {
  spread = TOLL ? (shrink ? 1 - ease(t, shrink, shrink + 2.4) : 1) : 0; paintRoad.forEach((f) => f()); const q = clamp((t / T - DUSK) / .14), lights = TOLL ? 0 : ease(t, DUSK * T + 1, DUSK * T + 4);
  for (const [o, at] of trees) o.k = at < 0 ? 1 : pop(clamp((t - from(at)) / .7)); for (const d of dashes) d.k = 1 - (TOLL && spread > .02 && Math.abs(d.x) < 46 ? 1 : 0);
  lamps.forEach(([o, d], i) => { o.z = d * (halfAt(o.x) + .7); const z = o.z - d * 2.4; o.k = TOLL && Math.abs(o.x) < 14 && spread > .05 ? 0 : 1; lampOn.setMatrixAt(i, M.makeTranslation(o.x, 7.7, z)); pool.setMatrixAt(i, M.makeTranslation(o.x, .2, z)); }); lampOn.instanceMatrix.needsUpdate = pool.instanceMatrix.needsUpdate = true; lampOn.visible = lights > .05; poolMat.uniforms.on.value = lights;
  if (TOLL) {
    const gone = ease(t, OPEN + 2.6, OPEN + 3.5); for (const o of plaza) { o.k = gone < 1 ? 1 : 0; o.lift = gone * -9; } for (const a of arms) { const up = opened || cars.some((c) => c.d === a.d && c.b === a.b && c.paid && c.u < 5 && c.u > -8); a.up = mix(a.up, up ? 1 : 0, .22); a.a.rotation.x = -a.up * 1.45; a.g.visible = gone < .2; }
    const g = pop(clamp((t - GANTRY) / .9)); for (const o of gantry) { o.k = g > 0 ? 1 : 0; o.lift = (g - 1) * 11; }
    let i = 0; for (const d of [-1, 1]) for (let l = 0; l < 3; l++, i++) { const hit = t > GANTRY + 1 && cars.some((c) => c.d === d && (c.b == null || Math.abs(c.u) > 44) && c.l === l && Math.abs(c.u * -d - GX) < 3); M.makeTranslation(GX, 6.8, d * main(l)); if (!hit) M.scale(V.set(0, 0, 0)); beam.setMatrixAt(i, M); M.makeTranslation(GX, .16, d * main(l)); if (!hit) M.scale(V.set(0, 0, 0)); read.setMatrixAt(i, M); } beam.instanceMatrix.needsUpdate = read.instanceMatrix.needsUpdate = true;
    const f = pop(clamp((t - from(LAND) + .8) / .7)); for (const o of freed) { if (o.shape === 'box') { o.k = f > 0 ? 1 : 0; o.lift = (f - 1) * .4; } else o.k = pop(clamp((t - from(LAND) - .8) / .7)); }
  } else { read.visible = beam.visible = false; for (const [o, n] of station) { const f = pop(clamp((t - BUS - 1 - n) / .8)); if (o.shape === 'box') { o.k = f > 0 ? 1 : 0; o.lift = (f - 1) * 11; } else o.k = f; } for (const { at, o } of lanes) { const f = at < 0 ? 1 : ease(t, at, at + 1.3); o.k = f > 0 ? 1 : 0; o.full ??= [o.s[0], o.x]; if (o.full[0] > 100) { o.s[0] = Math.max(.01, o.full[0] * f); o.x = -X + o.s[0] / 2; } else o.k = o.full[1] < -X + 2 * X * f ? 1 : 0; } }
  for (const { o, at, v } of riders) { const x = (((at + v * t) % 140) + 140) % 140 - 70; o.x = x; o.r = v > 0 ? Math.PI / 2 : -Math.PI / 2; o.k = pop(clamp((t - (TOLL ? from(LAND) + .9 : BIKE + 1.4) - (x + 70) * .006) / .5)); }
  let nt = 0; for (const c of cars) {
    const x = c.u * (c.d < 0 ? 1 : -1), z = zOf(c, c.u), turn = (zOf(c, c.u + 1) - zOf(c, c.u - 1)) / 2; c.x = x; c.z = z; c.y = c.shape === 'moto' || c.shape === 'bike' ? .14 : .11; c.k = Math.abs(x) < X + 7 ? c.k0 : 0; c.r = c.d < 0 ? Math.PI / 2 - Math.atan(turn) : -Math.PI / 2 + Math.atan(turn); c.s = [1, 1, 1];
    if (c.k > .5 && lights > .05 && c.len > 3) { const a = c.d < 0 ? 1 : -1, y = c.len > 6 ? 1 : .78; Q.setFromAxisAngle(UP, Math.PI / 2); tail.setMatrixAt(nt, M.compose(P.set(x - a * (c.len / 2 + .04), y, z), Q, V.set(1, 1, 1))); heads.setMatrixAt(nt++, M.compose(P.set(x + a * (c.len / 2 + .04), y - .1, z), Q, V.set(1, 1, 1))); }
  } tail.count = heads.count = nt; tail.instanceMatrix.needsUpdate = heads.instanceMatrix.needsUpdate = true;
  for (const k in sets) { const m = sets[k], list = MOVE.includes(k) ? [...m.userData, ...cars.filter((c) => c.shape === k)] : m.userData; let i = 0; for (const o of list) { if (o.k < .01) continue; Q.setFromAxisAngle(UP, o.r); if (k === 'box') M.compose(P.set(o.x, o.y + (o.lift ?? 0), o.z), Q, V.set(...o.s)); else M.compose(P.set(o.x, o.y + (o.lift ?? 0), o.z), Q, V.set(o.s[0] * o.k, o.s[1] * o.k, o.s[2] * o.k)); m.setMatrixAt(i, M); m.setColorAt(i++, o.c); } m.count = i; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
  scene.background.copy(DAY).lerp(DARK, q); night.value = lights; sun.intensity = mix(1.02, .42, q); amb.intensity = mix(.66, .72, q); sun.color.set('#fff2dc').lerp(new THREE.Color('#ff9d5c'), q); amb.color.set('#dfeaf5').lerp(new THREE.Color('#7f9bd6'), q); sun.position.set(-90, mix(150, 95, q), 95);
  const e = ease(t, 0, T * .55), f = ease(t, T * .62, T * .9), az = wide ? mix(mix(.34, .06, e), -.26, f) : mix(mix(1.1, .96, e), .84, f), el = wide ? mix(mix(.52, .62, e), .52, f) : mix(mix(.6, .66, e), .56, f), d = (wide ? mix(mix(172, 186, e), 180, f) : mix(mix(262, 280, e), 276, f)) * (TOLL ? 1.09 : 1.03);
  P.set(TOLL && !wide ? -9 : 0, wide ? (TOLL ? 1 : 4) : -4, TOLL ? mix(-4, -1, f) : mix(-8, -6, f)); cam.position.set(P.x - Math.sin(az) * Math.cos(el) * d, Math.sin(el) * d, P.z + Math.cos(az) * Math.cos(el) * d); cam.lookAt(P);
}
const DT = 1 / 60; let at = 0; if (TOLL) { const pre = 45; for (let i = 0; i < pre * 60; i++) drive(DT); } else for (let i = 0; i < 600; i++) { phase(0); drive(DT); }
const fast = (t) => (TOLL ? 1 + 4 * ease(t, OPEN + 1.4, OPEN + 2.6) * (shrink ? 1 - ease(t, shrink, shrink + 1) : 1) : 1); // the queue clears in time-lapse
window.LANES = {
  /** moves the film on to t seconds. Traffic can't run backwards, so go forwards only. */
  to(t, draw = true) { while (at < t - 1e-6) { if (!TOLL) phase(at); clock = at; { const n = Math.ceil(fast(at)); for (let i = 0; i < n; i++) drive((DT * fast(at)) / n); } at += DT; } if (draw) { pose(t); R.render(scene, cam); } const m = cars.filter((c) => c.shape === 'car' && !c.off); return { t, cars: m.length, speed: +(m.reduce((a, c) => a + c.v, 0) / m.length * 3.6).toFixed(1), bus: +(cars.filter((c) => c.shape === 'bus' && !c.off).reduce((a, c, _, l) => a + c.v / l.length, 0) * 3.6).toFixed(1), shrink, crash: cars.filter((c) => !c.off && cars.some((o) => o !== c && !o.off && o.d === c.d && Math.abs(o.u - c.u) < (o.len + c.len) / 2 - .2 && Math.abs(zOf(o, o.u) - zOf(c, c.u)) < (c.len > 3 ? 1.7 : .5) && Math.abs(c.u) < 66)).length }; },
  T, shot: (q) => canvas.toDataURL('image/jpeg', q),
};
Promise.all([...new Set([...items.map((i) => i.shape), 'car', 'bus', ...(TOLL ? [] : ['moto', 'bike'])])].map(async (k) => {
  if (!geo[k]) { const [f, node] = MODELS[k].split('#'), g = await load(f); geo[k] = bake(node ? g.scene.getObjectByName(node) : g.scene); }
  const list = items.filter((i) => i.shape === k), m = new THREE.InstancedMesh(geo[k], ['house', 'office', 'mall', 'flatsYellow'].includes(k) ? windows : flat, list.length + (MOVE.includes(k) ? 200 : 0)); m.userData = list; m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.setColorAt(0, ONE); sets[k] = m; scene.add(m);
})).then(() => { window.LANES.to(0); document.body.dataset.ready = 1; }, (e) => console.error(e));
