import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { bake, lin, load, MODELS, PEOPLE } from '../journey/world.js';
import { made } from '../drive/town.js';
import { mountSoundButton, sound } from '../sound.js';

/*
 * Inside a BRT stop. The station is blender/scripts/brt_station.py, and the numbers here match its layout.
 * x runs along the road (KL is +x), +z is the front, metres. Everything that moves repeats every C seconds.
 */
const $ = (id) => document.getElementById(id), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(pointer: coarse)').matches;
const FLOOR = .42, DECK = 6.4, TUN = -4.3, GATE = 15, BAY = -3, DOORS = [-4, 0, 4], X0 = -64, X1 = 70, MIDX = 39;
const C = 34, IN = 8, OUT = 21; // a bus stops from IN to OUT
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), smooth = (k) => k * k * (3 - 2 * k), ease = (t, a, b) => smooth(clamp((t - a) / (b - a))), mix = (a, b, k) => a + (b - a) * k;
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, pick = (a) => a[Math.floor(rnd() * a.length)];

/* ── the ways in: [x, y, z, what] from the feeder stop to the gate. `up` is how people climb, `lift` is step free ── */
const KERB = [54, .14, 36.4], HALL = [[34, FLOOR, 1.8], [18, FLOOR, 1.78]];
const WAYS = {
  bridge: {
    lift: [KERB, [48, .14, 32.2], [40, .14, 32.2], [39, .14, 34.3], [42.3, .14, 34.3, 'in'], [42.3, DECK, 34.3, 'ride'], [39, DECK, 34.3], [39, DECK, 0], [42.3, DECK, 0, 'in'], [42.3, FLOOR, 0, 'ride'], [39, FLOOR, 0], ...HALL],
    walk: [KERB, [48, .14, 31.6], [24.8, .14, 31.6], [24.8, .14, 34], [25.9, .14, 34], [36.6, DECK, 34], [39, DECK, 33], [39, DECK, -1.8], [36.8, DECK, -1.85], [26.4, FLOOR, -1.85], [18.4, FLOOR, -1.3]],
    title: 'Take the flyover', src: ['BRT guide, access for everyone', 'universal-access/station-access'], text: 'It lands on both sides of the road, with stairs, an escalator and a lift on each side. A roof keeps you out of the sun and rain.', catch: 'it’s the biggest climb, because lorries have to fit under it. If the lift breaks, some people can’t get in at all.', climb: 'up and down again',
    cam: [[38, 3.5, 17], .62, .34, 47],
  },
  crossing: {
    lift: [KERB, [46, .14, 33], [39, .14, 30], [39, .12, 22.4, 'wait'], [39, .16, 3], [39, .16, 1.2], [36, .16, 1.7], [31, FLOOR, 1.8], [18, FLOOR, 1.78]],
    title: 'Just walk across', src: ['BRT guide, getting to the station', 'pedestrian-access/station-access'], text: 'Flat the whole way, and the shortest walk. The BRT guide says this is the best way in, as long as the cars are slow.', catch: 'this only works on a city street at 50 km/h or less. On the Federal Highway, you’d be crossing in front of cars doing highway speed.', climb: 'all flat',
    cam: [[39, .5, 11], .6, .5, 40],
  },
  under: {
    lift: [KERB, [48, .14, 34.6], [39.8, .14, 34.6], [39.8, .14, 32.4], [42.8, .14, 32.4, 'in'], [42.8, TUN, 32.4, 'ride'], [39.4, TUN, 32.4], [39.4, TUN, 0], [42.8, TUN, 0, 'in'], [42.8, FLOOR, 0, 'ride'], [40, FLOOR, 1.2], ...HALL],
    walk: [KERB, [48, .14, 29.6], [27.4, .14, 29.6], [27.4, .14, 31.3], [28.6, .14, 31.3], [36.4, TUN, 31.3], [39, TUN, 31], [39, TUN, -1.8], [36.6, TUN, -1.85], [28.6, FLOOR, -1.85], [18.4, FLOOR, -1.3]],
    title: 'Go under the road', src: ['BRT guide, access for everyone', 'universal-access/station-access'], text: 'It’s a shorter climb than the flyover, because people need less headroom than lorries. There’s room for a gentle ramp too, so you don’t need the lift.', catch: 'it has to stay bright, busy and dry. KL floods fast, so the pumps matter as much as the stairs.', climb: 'down and up again',
    cam: [[31, -1.5, 27], .16, .2, 50], tall: [[37.5, -1.2, 28], -.02, .16, 27],
  },
};
for (const w of Object.values(WAYS)) { w.walk ??= w.lift; let d = 0; w.lift.forEach((p, i, a) => { if (i) d += Math.hypot(p[0] - a[i - 1][0], p[2] - a[i - 1][2]); }); w.far = Math.round((d + 3) / 5) * 5; w.high = Math.max(...w.lift.map((p) => p[1])) - Math.min(...w.lift.map((p) => p[1])); }
let way = 'bridge';

/* ── the steps. cam: what to look at, angle round, angle up, distance ── */
const GUIDE = 'https://brtguide.itdp.org/branch/master/guide/';
const STEPS = [
  { title: 'A bus stop that works like a train station', src: ['Wikipedia, the BRT we do have in Sunway', 'https://en.wikipedia.org/wiki/BRT_Sunway_Line'], text: 'Cars crawl on the outside. Buses run in the middle, on their own blue lanes. Pick a way in, then walk through it.', cam: [[10, 0, 3], .5, .55, 128], pin: null },
  { title: 'Get to the stop', text: 'Walk, cycle or take a small feeder bus from home. There’s shade to wait under and somewhere to lock your bike.', cam: [[55, 1, 33], -.35, .4, 34], pin: [58, 3.6, 36.6] },
  { cross: true, pin: { bridge: [39, 10, 17], crossing: [39, 1.8, 12], under: [39, .8, 17] } },
  { title: 'Tap in before the bus comes', src: ['BRT guide, faster boarding', 'system-speed-and-capacity/optimizing-the-station-to-vehicle-interface'], text: 'You pay at a gate, like the MRT. So nobody queues beside the driver, and everyone can use all three doors. One gate is wide, for wheelchairs, prams and luggage.', cam: [[16, 1.1, 0], -.95, .42, 15], open: true, pin: [15, 3.7, 0] },
  { title: 'Wait at the same height as the bus', src: ['BRT guide, faster boarding', 'system-speed-and-capacity/optimizing-the-station-to-vehicle-interface'], text: 'The platform is as high as the bus floor, so you roll straight in. Glass doors keep everyone off the road and only open when a bus is there. The raised yellow line guides a white cane.', cam: [[-2, .8, 0], 1.0, .72, 23], open: true, pin: [4, 4, 0] },
  { title: 'Get on from the right', src: ['BRT guide, planning the service', 'service-planning/basic-service-planning-concepts'], text: 'The platform is in the middle of the road, so it’s on the bus’s right. Our normal buses only have doors on the left. These need doors on both sides.', cam: [[-2.4, 1.2, 3.2], 2.62, .55, 14], open: true, bus: true, pin: [-3, 3.9, 4.6] },
  { title: 'Let the express go past', src: ['BRT guide, station layouts', 'roadway-and-station-configurations/station-configurations'], text: 'A second lane at the stop means a full bus doesn’t wait behind another one. It also makes the road wider right here, so not every spot has room for it.', cam: [[-6, 0, 6], -.45, .5, 42], pin: [-34, 3.8, 8.35] },
];
let step = 0, tour = null, roofUp = false;

/* ── the scene ── */
const stage = $('stage'), cv = $('cv'); let R;
try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); } catch (_) { $('text').textContent = 'This needs 3D graphics, and this browser has them turned off. The story behind it is on the “Bring back the BRT” page.'; throw _; }
R.outputEncoding = THREE.sRGBEncoding; R.shadowMap.enabled = !touch; R.shadowMap.type = THREE.PCFSoftShadowMap; R.clippingPlanes = [new THREE.Plane(new THREE.Vector3(1, 0, 0), -X0 + .02), new THREE.Plane(new THREE.Vector3(-1, 0, 0), X1 + .02)];
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(34, 1, .5, 700); scene.background = new THREE.Color('#a9d4ee');
const sun = new THREE.DirectionalLight('#fff2dc', 1.0); sun.position.set(-70, 110, 80); scene.add(sun, sun.target, new THREE.HemisphereLight('#eaf3fb', '#b9ab93', .72));
sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -.0004; sun.shadow.normalBias = .05; Object.assign(sun.shadow.camera, { left: -80, right: 80, top: 70, bottom: -70, near: 10, far: 320 });
const solid = new THREE.MeshLambertMaterial({ vertexColors: true }), glass = new THREE.MeshLambertMaterial({ vertexColors: true, transparent: true, opacity: .3, depthWrite: false, side: THREE.DoubleSide });
const ctl = new OrbitControls(cam, cv); Object.assign(ctl, { enableDamping: !calm, dampingFactor: .09, minDistance: 3, maxDistance: 240, maxPolarAngle: 1.54, rotateSpeed: .6, zoomSpeed: .8, screenSpacePanning: false }); ctl.listenToKeyEvents?.(cv);

const parts = {}, sets = {}, geo = made(), M = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), V = new THREE.Vector3(), WHITE = new THREE.Color(1, 1, 1);
const mesh = (g, m, cast = true) => { const o = new THREE.Mesh(g, m); o.castShadow = cast && m !== glass; o.receiveShadow = true; return o; };
const flat = (c, w, h, d, m = solid) => { const g = new THREE.BoxGeometry(w, h, d), k = lin(c), a = []; for (let i = 0; i < 24; i++) a.push(k.r, k.g, k.b); g.setAttribute('color', new THREE.Float32BufferAttribute(a, 3)); return mesh(g, m); };
const still = [], put = (k, x, z, o = {}) => still.push({ k, x, z, y: .1, r: 0, s: 1, ...o });
for (let x = -60; x < 70; x += 10.5) for (const s of [-1, 1]) if (Math.abs(x - MIDX) > 5) { put('tree', x + rnd() * 2, s * 22.3, { s: .26 + rnd() * .05, r: rnd() * 6 }); }
for (const [x, z] of [[-36, 34], [-52, 34], [-22, -34], [2, -35], [54, -34]]) put('tree', x, z, { s: .34 + rnd() * .06, r: rnd() * 6 });
put('stall', -4, 32.4, { s: .8 }); put('stall', 5, 32.4, { s: .8 }); put('stall', 14, 32.4, { s: .8 }); put('office', -52, -44, { c: '#d8e3ea' }); put('office', 60, -44, { c: '#e6efd6' }); for (let i = 0; i < 11; i++) put('house', -35 + i * 7.4, -42, { c: ['#f4e3c1', '#d9e8e2', '#f3d2c0', '#e8e2d4'][i % 4] });

/* ── traffic: cars, motorbikes and bicycles, all from the clock ── */
const GREYS = ['#eef0f1', '#8b98a3', '#5d6973', '#2f3a44', '#c9ccd0', '#a9b3bb', '#b9433a', '#3f6f9c'], movers = [];
for (const d of [-1, 1]) {
  for (const [l, z] of [[0, 12.5], [1, 15.9]]) for (let i = 0; i < 22; i++) movers.push({ k: 'car', d, z: d * z, i, at: i * 11, gap: 11, off: l * 3.1 + d * 1.4, c: lin(pick(GREYS)) });
  for (let i = 0; i < 7; i++) movers.push({ k: 'moto', d, z: d * 19.6, at: i * 22, gap: 22, off: 4 });
  for (let i = 0; i < 5; i++) movers.push({ k: 'bike', d, z: d * 24.9, at: i * 31, v: 4.4 });
}
const people = [], inst = [];
/** how far the traffic has come. At the crossing it stops for people, everywhere else it just crawls. */
const crawl = (t, gap) => { const n = 4 * gap; if (way !== 'crossing') return (n * t) / C; const k = Math.floor((t - 18) / C), f = (t - 18) / C - k; return n * (k + ease(f, 0, .5)); };
const wrap = (v, n) => ((v % n) + n) % n;
function traffic(t) {
  for (const m of movers) {
    const jam = m.k === 'car' && way !== 'crossing', long = m.v ? 155 : 154, dist = m.v ? m.at + m.v * t : (jam ? m.i * 7 : m.at) + crawl(t, m.gap) + (way === 'crossing' ? 0 : m.off);
    // people cross at x = 39, so every queue stops with a gap there
    const u = way === 'crossing' && !m.v ? wrap(dist + (m.d < 0 ? 5.5 : 5.5) + (m.d < 0 ? MIDX : -MIDX) + 77, long) - 77 : wrap(dist, long) - long / 2;
    m.on = jam || !(m.i > 13); m.x = m.d < 0 ? u : -u; m.r = m.d < 0 ? Math.PI / 2 : -Math.PI / 2; m.y = m.k === 'bike' ? .1 : .01;
  }
}

/* ── buses: d is -1 for KL (z < 0) and 1 for Klang ── */
const buses = [];
const ride = (tau) => (tau < 0 ? (tau > -6.25 ? .8 * tau * tau : 31.25 + 10 * (-tau - 6.25)) : tau < OUT - IN ? 0 : -(tau - OUT + IN < 7 ? .75 * (tau - OUT + IN) ** 2 : 36.75 + 10.5 * (tau - OUT + IN - 7)));
const openness = (t) => ease(t, IN + .4, IN + 1.4) * (1 - ease(t, OUT - 2, OUT - .9));
function busStep(t) {
  const f = wrap(t, C), k = openness(f);
  for (const b of buses) {
    let gone;
    if (b.express) gone = 70 - 13.5 * (f - 10.6 - (b.d > 0 ? 1.5 : 0)); else { let tau = f - IN; if (tau > C - 17) tau -= C; gone = ride(tau); }
    const x = (b.d < 0 ? -1 : 1) * gone + (b.express ? 0 : BAY); b.g.position.x = x; b.g.visible = x > X0 - 7 && x < X1 + 7;
    if (!b.express) b.leaves.forEach((l) => { l.o.position.x = l.x + l.s * (.36 + k * .66); });
  }
  for (const l of gates) l.o.position.x = l.x + l.s * (.42 + k * .8);
}
const gates = [];

/* ── people: they walk the same ways you do ── */
const DESK = [[12.4, FLOOR, 1.7]];
const route = (p) => { const w = WAYS[way], base = p.wheels ? w.lift : w.walk, side = p.i % 2 ? 1 : -1, door = BAY + DOORS[p.i % 3], j = p.wheels ? 0 : ((p.i * 7) % 5 - 2) * .16; return [...base.map(([x, y, z, a]) => [x, y, z + (y === FLOOR || a ? 0 : j), a]), [GATE + 1.4, FLOOR, p.wheels ? 1.78 : [-2.17, -1.32, -.47, .38][p.i % 4]], [GATE - 1.6, FLOOR, p.wheels ? 1.78 : [-2.17, -1.32, -.47, .38][p.i % 4]], [door + (p.i % 2 ? .5 : -.4), FLOOR, side * 1.45, 'board'], [door, FLOOR, side * 3.4], [door + .2, FLOOR, side * 4.5]]; };
for (let i = 0; i < 26; i++) people.push({ i, k: PEOPLE[i % 13 === 5 ? 5 : i % 5], wheels: i % 13 === 5, v: 1.35 + rnd() * .35 });
const start = (p, k = 0) => { p.path = route(p); p.n = 1; [p.x, p.y, p.z] = p.path[0]; p.on = true; p.hold = 0; p.r ??= 0; for (let s = k; s > 0; s -= .25) move(p, .25, true); };
function move(p, dt, quick) {
  if (p.hold > 0) { p.hold -= dt; if (p.hold <= 0 && p.out) { p.out = false; start(p); } return; }
  const q = p.path[p.n]; if (!q) return; const f = wrap(clock, C), dx = q[0] - p.x, dz = q[2] - p.z, dy = q[1] - p.y, d = Math.hypot(dx, dz), lift = q[3] === 'ride', at = p.path[p.n - 1]?.[3];
  if (at === 'wait' && !quick && !(f > 1 && f < 6)) return; // wait for the cars to stop
  if (at === 'board' && !quick && !(f > IN + 1.6 && f < OUT - 3.4)) { p.r = p.z > 0 ? 0 : Math.PI; return; }
  if (at === 'board' && quick) return;
  const go = (lift ? 1.3 : p.v * (at === 'wait' ? 1.25 : 1)) * dt, left = lift ? Math.abs(dy) : Math.max(d, Math.abs(dy) * .8);
  if (left <= go) { [p.x, p.y, p.z] = q; p.n++; if (p.n >= p.path.length) { p.on = false; p.out = true; p.hold = 1 + (p.i % 5); } return; }
  const k = go / left; p.x += dx * k; p.y += dy * k; p.z += dz * k; if (d > .1) { let a = Math.atan2(dx, dz) - p.r; a = Math.atan2(Math.sin(a), Math.cos(a)); p.r += a * Math.min(1, dt * 9); }
}

/* ── camera ── */
const from = { t: new THREE.Vector3(), p: new THREE.Vector3() }, to = { t: new THREE.Vector3(), p: new THREE.Vector3() }; let flying = 0;
const tall = () => stage.clientWidth < stage.clientHeight * 1.05;
function place([t, az, el, d], o) { const a = tall() ? az + .12 : az, k = d * clamp(1.25 / (stage.clientWidth / stage.clientHeight), 1, 1.95); o.t.set(...t); o.p.set(t[0] - Math.sin(a) * Math.cos(el) * k, t[1] + Math.sin(el) * k, t[2] + Math.cos(a) * Math.cos(el) * k); }
const view = () => (STEPS[step].cross ? (tall() && WAYS[way].tall) || WAYS[way].cam : STEPS[step].cam);
function fly(now) { place(view(), to); from.t.copy(ctl.target); from.p.copy(cam.position); if (now || calm) { ctl.target.copy(to.t); cam.position.copy(to.p); flying = 0; ctl.update(); } else flying = .0001; }

/* ── walking in ── */
const EYE = 1.55, SPEED = 4.2, eyes = () => WAYS[way].lift.concat([[GATE + 1.4, FLOOR, 1.78], [GATE - 1.8, FLOOR, 1.75], [BAY + .3, FLOOR, 1.1, 'board'], [BAY + .1, FLOOR, 4.2, 'end']]);
const look = new THREE.Vector3();
function startWalk() {
  // set off so the lights change, or the bus pulls in, just as you get there
  const path = eyes(), stop = path.findIndex((p) => p[3] === 'wait'), goal = stop > 0 ? stop : path.findIndex((p) => p[3] === 'board'); let secs = 0;
  for (let i = 1; i <= goal; i++) { const [a, b] = [path[i - 1], path[i]]; secs += b[3] === 'ride' ? Math.abs(b[1] - a[1]) / 1.9 : Math.hypot(b[0] - a[0], b[2] - a[2]) / SPEED; }
  seen(); clock = Math.ceil(clock / C + 1) * C + (stop > 0 ? 0 : IN + .5) - secs;
  tour = { path: eyes(), n: 1, pos: new THREE.Vector3(...eyes()[0]), wait: 0, step: 1 }; ctl.enabled = false; flying = 0; look.set(...tour.path[1]); look.y += EYE; cam.fov = tall() ? 68 : 58; cam.updateProjectionMatrix(); show(1, true); ui();
}
function endWalk(to = step) { tour = null; ctl.enabled = true; cam.fov = 34; cam.updateProjectionMatrix(); show(to); }
function walkOn(dt) {
  const w = tour, q = w.path[w.n]; if (!q) { w.wait += dt; if (w.wait > 3.5) endWalk(5); return; }
  const f = wrap(clock, C), at = w.path[w.n - 1][3], ridingNow = q[3] === 'ride', dx = q[0] - w.pos.x, dy = q[1] - w.pos.y, dz = q[2] - w.pos.z, d = ridingNow ? Math.abs(dy) : Math.hypot(dx, dz);
  const s = q[3] === 'end' ? 5 : w.n >= w.path.length - 2 ? 4 : w.pos.x < 20 && w.pos.z < 5 ? 3 : w.pos.x > 28 || w.n > 1 ? 2 : 1; if (s !== w.step) { w.step = s; show(s, true); if (s === 4) sound.cue('tap'); if (s === 5) sound.cue('bell'); }
  let hold = (at === 'wait' && !(f > 1 && f < 7)) || (at === 'board' && !(f > IN + 1.8 && f < OUT - 3.6));
  if (!hold && q[3] === 'end' && !w.boarded) { w.boarded = true; sound.cue('door'); }
  if (!hold) { const go = Math.min(d, (ridingNow ? 1.9 : SPEED) * dt); if (d <= go + .001) { w.pos.set(q[0], q[1], q[2]); w.n++; } else w.pos.add(V.set(dx, dy, dz).multiplyScalar(go / d)); }
  // look a little ahead, or at what you're waiting for
  let a = q; if (!hold && (d < 2.4 || ridingNow)) a = w.path[w.n + 1] && w.path[w.n + 1][3] !== 'ride' ? w.path[w.n + 1] : w.path[w.n + 2] ?? q;
  if (at === 'board' && hold) P.set(BAY + 1.6, FLOOR + 1.3, 6); else if (q[3] === 'end' || !w.path[w.n]) P.set(BAY + 5.5, FLOOR + 1.35, 4.4); else { P.set(a[0], ridingNow ? w.pos.y : a[1], a[2]); P.y += EYE - .1; }
  if (P.distanceTo(V.copy(w.pos).setY(w.pos.y + EYE)) > .7) look.lerp(P, 1 - Math.exp(-dt * 2.6));
  cam.position.lerp(V.copy(w.pos).setY(w.pos.y + EYE), 1 - Math.exp(-dt * 9)); cam.lookAt(look);
}

/* ── words ── */
const pins = STEPS.map((s, i) => { if (!s.pin) return null; const b = document.createElement('button'); b.type = 'button'; b.className = 'pin'; b.innerHTML = `<b>${i}</b>`; b.setAttribute('aria-label', s.title ?? 'Cross over'); b.onclick = () => show(i); $('pins').append(b); return b; });
// loud road outside, calmer once you're in, and quiet underground
const mood = () => sound.mood(step < 2 ? { band: .3, jam: .6, day: .2, night: 0 } : step === 2 ? { band: .6, jam: way === 'under' ? .1 : .4, day: .3, night: 0 } : { band: 1, jam: .1, day: .7, night: 0 });
function ui() {
  mood();
  const s = STEPS[step], w = WAYS[way]; document.body.dataset.step = step; $('title').textContent = s.cross ? w.title : s.title; $('text').textContent = s.cross ? w.text : s.text;
  $('catch').hidden = $('facts').hidden = !s.cross; $('catch').textContent = s.cross ? w.catch : ''; if (s.cross) $('facts').innerHTML = `<div><dt>kerb to gate</dt><dd>${w.far} m</dd></div><div><dt>${w.climb}</dt><dd>${w.high < 1 ? '0' : w.high.toFixed(1)} m</dd></div>`;
  const src = s.cross ? w.src : s.src; $('src').hidden = !src; if (src) { $('src-link').firstChild.data = src[0]; $('src-link').href = /^http/.test(src[1]) ? src[1] : GUIDE + src[1]; }
  $('count').textContent = `${step + 1} of ${STEPS.length}`; $('walk').textContent = tour ? 'Stop' : 'Walk in'; $('walk').hidden = calm; pins.forEach((p, i) => p?.setAttribute('aria-current', i === step)); $('pins').hidden = document.querySelector('.tools').hidden = !!tour; const up = roofUp || !!s.open; $('roof').setAttribute('aria-pressed', up); $('roof').textContent = up ? 'Put the roof back' : 'Lift the roof';
}
function show(i, walking) { step = wrap(i, STEPS.length); roofUp = false; if (!walking) { if (tour) return endWalk(step); fly(); } ui(); }
function pickWay(v) { way = v; for (const k of ['bridge', 'crossing', 'under']) for (const n of [k, k + '_glass', 'roof_' + k]) if (parts[n]) parts[n].visible = k === v; for (const n of ['holed', 'holed_glass']) parts[n].visible = v === 'under'; parts.solid.visible = v !== 'under'; people.forEach((p) => { p.out = false; start(p, rnd() * 95); }); }
document.querySelectorAll('[name=way]').forEach((r) => r.addEventListener('change', () => { if (!r.checked) return; if (tour) endWalk(2); pickWay(r.value); show(2); }));
$('next').onclick = () => show(step + 1); $('prev').onclick = () => show(step - 1); $('walk').onclick = () => (tour ? endWalk() : startWalk());
$('roof').onclick = () => { const s = STEPS[step], up = roofUp || !!s.open; roofUp = !up; if (s.open) { s.open = false; } ui(); };
const zoom = (k) => { if (tour) return; flying = 0; V.copy(cam.position).sub(ctl.target); const d = clamp(V.length() * k, ctl.minDistance, ctl.maxDistance); cam.position.copy(ctl.target).add(V.setLength(d)); }; $('in').onclick = () => zoom(.72); $('out').onclick = () => zoom(1.38);
const seen = () => $('hint').classList.add('off'); if (touch) $('hint').textContent = 'Drag to turn. Pinch to zoom.'; cv.addEventListener('pointerdown', () => { flying = 0; seen(); }); cv.addEventListener('wheel', () => { flying = 0; seen(); }, { passive: true });
cv.addEventListener('keydown', (e) => { const a = { ArrowLeft: [-.12, 0], ArrowRight: [.12, 0], ArrowUp: [0, -.08], ArrowDown: [0, .08] }[e.key]; if (tour) return; if (a) { e.preventDefault(); flying = 0; const s = new THREE.Spherical().setFromVector3(V.copy(cam.position).sub(ctl.target)); s.theta += a[0]; s.phi = clamp(s.phi + a[1], .1, 1.54); cam.position.copy(ctl.target).add(V.setFromSpherical(s)); } else if (e.key === '+' || e.key === '=') zoom(.8); else if (e.key === '-') zoom(1.25); });
addEventListener('keydown', (e) => { if (e.key === 'Escape' && tour) endWalk(); });

/* ── every frame ── */
let clock = 11, last = 0, lifted = 0, shown = true;
function size() { const w = stage.clientWidth, h = stage.clientHeight; R.setPixelRatio(Math.min(devicePixelRatio, touch ? 1.6 : 2)); R.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); }
addEventListener('resize', () => { size(); if (!tour) fly(true); }); document.addEventListener('visibilitychange', () => { shown = !document.hidden; last = 0; if (shown) requestAnimationFrame(frame); });
function draw(dt, paint = true) {
  if (!calm) clock += dt; traffic(clock); busStep(clock); if (!calm) for (const p of people) move(p, dt);
  if (tour) walkOn(dt); else { if (flying) { flying = Math.min(1, flying + dt / 1.5); const k = smooth(flying); ctl.target.lerpVectors(from.t, to.t, k); cam.position.lerpVectors(from.p, to.p, k); cam.position.y += Math.sin(k * Math.PI) * from.p.distanceTo(to.p) * .08; if (flying === 1) flying = 0; } ctl.update(); if (cam.position.y < (way === 'under' ? -3.6 : .5)) cam.position.y = way === 'under' ? -3.6 : .5; }
  const dist = tour ? 1 : cam.position.distanceTo(ctl.target); cam.near = tour ? .08 : clamp(dist * .06, .1, 6); cam.updateProjectionMatrix();
  const s = STEPS[step], want = !tour && (roofUp || s.open) ? 1 : 0; lifted += (want - lifted) * (calm ? 1 : 1 - Math.exp(-dt * 4)); for (const r of ['roof', 'roof_bridge', 'roof_under']) { parts[r].position.y = lifted * 16; if (r === 'roof') parts[r].visible = lifted < .96; else if (r === 'roof_' + way) parts[r].visible = lifted < .96; }
  for (const k in sets) {
    const m = sets[k]; let i = 0; const list = m.userData; for (const o of list) { if (o.on === false || (tour && o.path && Math.hypot(o.x - cam.position.x, o.z - cam.position.z) < 1.7) || o.x < X0 - 5 || o.x > X1 + 5) continue; const sc = o.s ?? 1; m.setMatrixAt(i, M.compose(P.set(o.x, o.y, o.z), Q.setFromAxisAngle(UP, o.r), V.set(sc, sc, sc))); m.setColorAt(i, o.c ?? WHITE); i++; }
    m.count = i; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }
  // the lift cabins go with whoever is in them
  for (const c of cabins) { const w = c.way === way; c.o.visible = w; if (!w) continue; const me = tour && Math.hypot(tour.pos.x - c.x, tour.pos.z - c.z) < 1.2 ? tour.pos.y : null, who = people.find((p) => p.on && p.wheels && Math.hypot(p.x - c.x, p.z - c.z) < 1.2); const y = me ?? who?.y; if (y != null) c.y = y; else { const near = tour ? tour.pos : people.find((p) => p.on && p.wheels && Math.hypot(p.x - c.x, p.z - c.z) < 6); if (near) c.y += (clamp(near.y, c.lo, c.hi) - c.y) * Math.min(1, dt * 2); } c.o.position.y = c.y; }
  if (!paint) return; R.render(scene, cam);
  if (!tour) pins.forEach((p, i) => { if (!p) return; const q = STEPS[i].pin, [x, y, z] = Array.isArray(q) ? q : q[way]; P.set(x, y, z).project(cam); const ok = P.z < 1 && Math.abs(P.x) < .98 && Math.abs(P.y) < .94 && dist > 12; p.hidden = !ok; if (ok) p.style.transform = `translate(${((P.x + 1) / 2) * stage.clientWidth}px, ${((1 - P.y) / 2) * stage.clientHeight}px)`; });
}
function frame(now) { if (!shown) return; const dt = last ? Math.min(.05, (now - last) / 1000) : .016; last = now; draw(dt); requestAnimationFrame(frame); }

mountSoundButton($('sound'));
const cabins = [];
async function build() {
  const g = (await load('brt/station')).scene; g.updateMatrixWorld(true);
  // the packed file stores positions as whole numbers with a scale on the object, so keep each object as it is
  for (const o of [...g.children]) { o.traverse((m) => { if (m.isMesh) { const gl = o.name.endsWith('_glass'); m.material = gl ? glass : solid; m.castShadow = !gl; m.receiveShadow = true; if (gl) m.renderOrder = 2; } }); const h = new THREE.Group(); h.add(o); parts[o.name] = h; if (!o.name.startsWith('bus')) scene.add(h); }
  for (const [d, express] of [[-1, 0], [1, 0], [-1, 1], [1, 1]]) {
    const b = { d, express, g: new THREE.Group(), leaves: [] }; b.g.add(parts.bus.clone(), parts.bus_glass.clone()); b.g.position.z = d * (express ? 8.35 : 4.42); b.g.rotation.y = d < 0 ? 0 : Math.PI; b.g.position.y = .02;
    for (const s of [-1, 1]) for (const x of DOORS) for (const e of [-1, 1]) { const l = flat('#8fc6e4', .72, 2.05, .05); l.position.set(x + e * .36, 1.42, s * 1.24 + s * (s > 0 && !express ? .05 : 0)); b.g.add(l); if (s > 0) b.leaves.push({ o: l, x, s: e }); }
    buses.push(b); scene.add(b.g);
  }
  for (const s of [-1, 1]) for (const b of [-19, BAY]) for (const x of DOORS) for (const e of [-1, 1]) { const l = flat('#bfe0f2', .85, 2.05, .04, glass); l.position.set(b + x + e * .42, FLOOR + 1.1, s * 2.92 - s * .06); scene.add(l); if (b === BAY) gates.push({ o: l, x: b + x, s: e }); }
  for (const [w, x, z, lo, hi] of [['bridge', 42.3, 34.3, .14, DECK], ['bridge', 42.3, 0, FLOOR, DECK], ['under', 42.7, 32.4, TUN, .14], ['under', 42.7, 0, TUN, FLOOR]]) { const o = new THREE.Group(); for (const [y, h] of [[-.12, .12], [2.45, .1]]) { const f = flat('#c9d3da', 2.1, h, 2.1); f.position.y = y + h / 2; o.add(f); } const back = flat('#f5b518', .06, .1, 2); back.position.set(1, .95, 0); o.add(back); o.position.set(x, lo, z); scene.add(o); cabins.push({ way: w, x, z, lo, hi, y: lo, o }); }
  const lists = { car: movers.filter((m) => m.k === 'car'), moto: movers.filter((m) => m.k === 'moto'), bike: movers.filter((m) => m.k === 'bike') }; for (const p of people) (lists[p.k] ??= []).push(p); for (const s of still) (lists[s.k] ??= []).push(Object.assign(s, s.c ? { c: lin(s.c) } : {}));
  await Promise.all(Object.keys(lists).map(async (k) => { if (!geo[k]) { const [f, n] = MODELS[k].split('#'), s = (await load(f)).scene; geo[k] = bake(n ? s.getObjectByName(n) : s); } const m = new THREE.InstancedMesh(geo[k], solid, lists[k].length); m.userData = lists[k]; m.frustumCulled = false; m.castShadow = m.receiveShadow = true; lists[k].forEach((o, i) => m.setColorAt(i, o.c ?? WHITE)); sets[k] = m; scene.add(m); }));
  // /3d/brt?way=crossing opens on that way in
  const asked = document.querySelector(`[name=way][value="${new URLSearchParams(location.search).get('way')?.replace(/\W/g, '')}"]`); if (asked) { asked.checked = true; step = 2; }
  pickWay(document.querySelector('[name=way]:checked').value); size(); fly(true); ui(); requestAnimationFrame(frame); document.body.dataset.ready = '1';
}
window.BRT = { show, view(c) { place(c, to); flying = 0; ctl.target.copy(to.t); cam.position.copy(to.p); ctl.update(); }, startWalk, pick: pickWay, get tour() { return tour; }, draw, set clock(v) { clock = v; }, get clock() { return clock; } };
build().catch((e) => { console.error(e); $('text').textContent = 'The model didn’t load. Please refresh the page to try again.'; });
