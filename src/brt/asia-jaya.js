import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { bake, lin, load, MODELS, shapes } from '../journey/world.js';
import { mountSoundButton, sound } from '../sound.js';

/*
 * The planned Asia Jaya stop, copied from SPAD's picture (public/img/brt/spad-asia-jaya.webp).
 * The camera was solved from the picture, taking the buses as 12 m long and the lanes as 3.5 m. Every size below was read back through that camera.
 * x is across the road, s is along it, away from the viewer (so z = -s), y is up. Metres, from the middle of the road.
 * What the picture hides is a guess: the stairs, the glass sides, and everything behind the trees.
 */
const $ = (id) => document.getElementById(id), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(pointer: coarse)').matches;
const PICTURE = { at: [-53.5, 47.8, -486.7], yaw: .127, pitch: .132, fov: 10.42, aspect: 1650 / 925 };
const DECK = 6.5, TOP = [-44, 25]; // the flyover: its height, and where it starts and ends
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), smooth = (k) => k * k * (3 - 2 * k), wrap = (v, n) => ((v % n) + n) % n;
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, pick = (a) => a[Math.floor(rnd() * a.length)];

/* ── the scene ── */
const stage = $('stage'), cv = $('cv'); let R;
try { R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); } catch (_) { $('text').textContent = 'This needs 3D graphics, and this browser has them turned off. The story behind it is on the “Bring back the BRT” page.'; throw _; }
R.outputEncoding = THREE.sRGBEncoding; R.shadowMap.enabled = !touch; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = false;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(PICTURE.fov, 1, 5, 3000); scene.background = new THREE.Color('#a9d4ee'); scene.fog = new THREE.Fog('#a9d4ee', 900, 2400);
const sun = new THREE.DirectionalLight('#fff2dc', .95); sun.position.set(-120, 260, 120); sun.target.position.set(0, 0, 100); scene.add(sun, sun.target, new THREE.HemisphereLight('#eaf3fb', '#b9ab93', .74));
sun.castShadow = true; sun.shadow.mapSize.set(3072, 3072); sun.shadow.bias = -.0006; sun.shadow.normalBias = .12; Object.assign(sun.shadow.camera, { left: -230, right: 230, top: 230, bottom: -230, near: 10, far: 700 });
const solid = new THREE.MeshLambertMaterial({ vertexColors: true }), both = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }), glass = new THREE.MeshLambertMaterial({ vertexColors: true, transparent: true, opacity: .42, depthWrite: false, side: THREE.DoubleSide }), ghost = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .5, depthTest: false, depthWrite: false });
const ctl = new OrbitControls(cam, cv); Object.assign(ctl, { enableDamping: !calm, dampingFactor: .09, minDistance: 40, maxDistance: 900, maxPolarAngle: 1.5, rotateSpeed: .5, zoomSpeed: .8 });

/* ── building blocks: everything still is gathered into one mesh per material ── */
const layers = { all: new Map(), theirs: new Map(), mine: new Map(), under: new Map(), stop: new Map(), go: new Map() }, groups = {}; let layer = 'all';
const heap = (m) => { const l = layers[layer]; if (!l.has(m)) l.set(m, { p: [], c: [] }); return l.get(m); }, on = (l, f) => { layer = l; f(); layer = 'all'; };
const tri = (m, c, ...pts) => { const h = heap(m), k = lin(c); for (const [x, y, s] of pts) { h.p.push(x, y, -s); h.c.push(k.r, k.g, k.b); } };
const quad = (m, c, a, b, d, e) => tri(m, c, a, b, d, a, d, e); // anticlockwise, seen from outside
/** A box from corner to corner. */
function box(c, x0, x1, y0, y1, s0, s1, m = solid) {
  quad(m, c, [x0, y1, s0], [x1, y1, s0], [x1, y1, s1], [x0, y1, s1]); quad(m, c, [x0, y0, s0], [x1, y0, s0], [x1, y1, s0], [x0, y1, s0]); quad(m, c, [x1, y0, s1], [x0, y0, s1], [x0, y1, s1], [x1, y1, s1]);
  quad(m, c, [x0, y0, s1], [x0, y0, s0], [x0, y1, s0], [x0, y1, s1]); quad(m, c, [x1, y0, s0], [x1, y0, s1], [x1, y1, s1], [x1, y1, s0]); quad(m, c, [x0, y0, s1], [x1, y0, s1], [x1, y0, s0], [x0, y0, s0]);
}
const rect = (c, x0, x1, s0, s1, y) => quad(solid, c, [x0, y, s0], [x1, y, s0], [x1, y, s1], [x0, y, s1]);
/** A road that climbs or bends. pts: [s, left x, right x, height]. walls: which sides drop to the ground, L and R. */
function ramp(pts, c, { walls = 'LR', wall = '#b9b4a8', rail = '#d9d4c6', rails = 'LR', slab = 0 } = {}) {
  for (let i = 1; i < pts.length; i++) {
    const [s0, a0, b0, y0] = pts[i - 1], [s1, a1, b1, y1] = pts[i];
    quad(solid, c, [a0, y0, s0], [b0, y0, s0], [b1, y1, s1], [a1, y1, s1]);
    for (const [k, p, q] of [['L', a0, a1], ['R', b0, b1]]) {
      const low = walls.includes(k) ? [0, 0] : [y0 - slab, y1 - slab], w = k === 'L' ? .5 : -.5, h = rails.includes(k) ? 1 : 0;
      quad(both, wall, [p, low[0], s0], [q, low[1], s1], [q, y1 + h, s1], [p, y0 + h, s0]);
      if (h) { quad(both, rail, [p, y0 + h, s0], [p + w, y0 + h, s0], [q + w, y1 + h, s1], [q, y1 + h, s1]); quad(both, rail, [p + w, y0, s0], [q + w, y1, s1], [q + w, y1 + h, s1], [p + w, y0 + h, s0]); }
    }
    if (slab) quad(both, '#8d897f', [a0, y0 - slab, s0], [b0, y0 - slab, s0], [b1, y1 - slab, s1], [a1, y1 - slab, s1]);
  }
}
/** A gently arched roof. */
function roof(c, x0, x1, s0, s1, y, m = solid, rise = .55) { const N = 6, at = (i) => { const k = i / N; return [x0 + (x1 - x0) * k, y + rise * 4 * k * (1 - k)]; }; for (let i = 0; i < N; i++) { const [a, ya] = at(i), [b, yb] = at(i + 1); quad(m === glass ? glass : both, c, [a, ya, s0], [b, yb, s0], [b, yb, s1], [a, ya, s1]); } for (const [x, e] of [[x0, -.05], [x1, .05]]) box('#c6ccd1', Math.min(x, x + e), Math.max(x, x + e), y - .28, y + .03, s0, s1); for (const s of [s0, s1]) for (let i = 0; i < N; i++) { const [a, ya] = at(i), [b, yb] = at(i + 1); quad(both, '#c6ccd1', [a, y - .28, s], [b, y - .28, s], [b, yb, s], [a, ya, s]); } }
/** The pointed white canopies. `w` along x, `d` along the road, `tip` above 0 points the far end of `w`, below 0 the near end. */
function leaf(x, s, y, w, d, { tip = .5, turn = 0, lift = 1.2, t = .5 } = {}) {
  const N = 22, M = 6, ct = Math.cos(turn), st = Math.sin(turn), at = (i, j, drop = 0) => { const u = i / N, half = Math.sin(Math.PI * Math.pow(u, 1 / (1 + tip))) ** 1.05 * d / 2, v = (j / M) * 2 - 1, px = (u - .5) * w, ps = v * half; return [x + px * ct - ps * st, y + lift * (1 - v * v) * Math.sin(Math.PI * u) + .8 * (u - .5) - drop, s + px * st + ps * ct]; };
  for (let i = 0; i < N; i++) for (let j = 0; j < M; j++) { quad(both, '#f7f8f8', at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)); quad(both, '#c9ced2', at(i, j, t), at(i, j + 1, t), at(i + 1, j + 1, t), at(i + 1, j, t)); }
  for (let i = 0; i < N; i++) for (const j of [0, M]) quad(both, '#e4e7e9', at(i, j, t), at(i + 1, j, t), at(i + 1, j), at(i, j));
}

/* ── the ground and the highway ── */
const TAR = '#3b424a', LANE = '#4d545b', EDGE = '#e9dfae', PAINT = '#f4f5f5', GOLD = '#f5b518', NEAR = -460, FAR = 1500;
rect('#7f9c5d', -900, 900, NEAR - 60, FAR, -.06);
rect(TAR, -18.4, -6.4, NEAR, FAR, 0); rect(TAR, 6.4, 17.6, NEAR, FAR, 0); rect(LANE, -6.2, 6.2, NEAR, FAR, .01);
for (const x of [-6.4, 6.4]) { box(EDGE, x - .22, x + .22, 0, .28, NEAR, -342.8); box(EDGE, x - .22, x + .22, 0, .28, -337.2, FAR); on('theirs', () => box(EDGE, x - .22, x + .22, 0, .28, -342.8, -337.2)); } // the kerb drops at my crossing for (const x of [-17.9, 17.1]) rect(EDGE, x - .12, x + .12, NEAR, FAR, .03);
for (const x of [-14.1, -10.2, 10.2, 13.8]) for (let s = NEAR; s < 800; s += 12) rect(PAINT, x - .09, x + .09, s, s + 4.5, .03);
// yellow road markings in the bus lanes
for (const [x, s0] of [[-4.5, -252], [-4.5, -140], [-4.5, 62], [4.5, -240], [4.5, -70], [4.5, 90]]) for (let i = 0; i < 9; i++) rect(GOLD, x - 1.05, x + 1.05, s0 + i * 2.6, s0 + i * 2.6 + 1.1, .035);
for (const x of [-3, 3]) for (const [a, b] of [[NEAR, -343], [-337, -222], [268, FAR]]) box('#cfcabb', x - .15, x + .15, 0, .35, a, b);

/* ── the stop: two platforms on this side of the flyover, and one past it ── */
const PLAT = [[-222, -47], [84, 268]];
for (const [a, b] of PLAT) { box('#d9d3c4', -2.7, 2.7, 0, .45, a, b); for (const x of [-2.45, 2.25]) box(GOLD, x, x + .2, .45, .47, a, b); }
const shelter = (a, b, c = '#f2f4f5', m = both) => { roof(c, -3.3, 3.3, a, b, 3.75, m); for (let s = a + 2; s < b; s += 6) for (const x of [-2.5, 2.4]) box('#9aa4ac', x, x + .14, .45, 3.8, s, s + .14); for (const x of [-2.62, 2.62]) quad(glass, '#bfe0e6', [x, .5, a], [x, .5, b], [x, 3, b], [x, 3, a]); };
shelter(-206, -155); shelter(-130, -84); on('theirs', () => { shelter(-155, -130, '#a8d3c5', glass); for (const s of [-148, -142, -136]) box('#dfe6e8', -3.3, 3.3, 3.95, 4.1, s, s + .25); }); shelter(-84, -58, '#a8d3c5', glass); shelter(110, 165); shelter(192, 262); shelter(165, 192, '#a8d3c5', glass);
for (const s of [-78, -70, 172, 184]) box('#dfe6e8', -3.3, 3.3, 3.95, 4.1, s, s + .25);
leaf(.4, -209.5, 3.9, 15, 10, { turn: -1.42, tip: 1.1, lift: .6 });
leaf(.9, -60, 4.4, 13, 9, { turn: -.3, tip: .6, lift: .6 });
// stairs and escalators up to the flyover, on both sides of it
for (const [s0, s1] of [[-66, -45], [88, 27]]) { const n = 14; for (let i = 0; i < n; i++) { const a = s0 + ((s1 - s0) * i) / n, b = s0 + ((s1 - s0) * (i + 1)) / n, y = .45 + ((DECK - .45) * (i + 1)) / n; box(i % 2 ? '#aab2b8' : '#bcc3c8', -2.1, 2.1, y - .5, y, Math.min(a, b), Math.max(a, b)); } for (const x of [-2.15, 2.15]) quad(glass, '#bfe0e6', [x, .6, s0], [x, DECK, s1], [x, DECK + 1.1, s1], [x, 1.7, s0]); }
// the two big canopies where you come up, and the one just below
const canopy = (x, s, y, w, d, o) => { leaf(x, s, y, w, d, o); for (const k of [-.24, .2]) for (const e of [-1, 1]) box('#7d8790', x + w * k - .16, x + w * k + .16, DECK - .2, y + .5, s + e * d * .2 - .16, s + e * d * .2 + .16); };
canopy(.6, -36, 10.6, 15, 17, { tip: -.5 }); canopy(3.6, 37, 10.8, 14.5, 19, { tip: -.1 }); leaf(2.2, -51, 6.6, 9, 9, { tip: -.3, lift: .6 });
for (const [a, b] of [[-47, -28], [19, 47]]) box('#cdd2d5', -3, 8, DECK, DECK + .2, a, b); box('#cdd2d5', -3, 8, DECK - .6, DECK, 25, 47); for (const x of [-3, 8]) for (const [a, b] of [[-44, -29], [20, 46]]) quad(glass, '#bfe0e6', [x, DECK, a], [x, DECK, b], [x, DECK + 2.6, b], [x, DECK + 2.6, a]);

/* ── the flyover and its ramps ── */
const ROADTOP = '#6b7074', WALL = '#c3beb2';
box('#a49f94', -18.4, 18.4, DECK - 1.3, DECK - .02, ...TOP); rect(ROADTOP, -130, 150, ...TOP, DECK);
for (const [a, b] of [[-130, -33], [37, 150]]) { box('#9d998e', a, b, 0, DECK - .02, ...TOP); }
for (const s of TOP) { for (const [a, b] of [[-18.4, -3], [8, 18.4]]) box('#dcd7ca', a, b, DECK - 1.3, DECK + 1, s - .25, s + .25); box('#dcd7ca', -3, 8, DECK - 1.3, DECK, s - .25, s + .25); }
for (const x of [-18.4, 17.6]) box('#8d897f', x, x + .8, 0, DECK - 1.3, ...TOP); for (const s of [-34, -10, 14]) for (const x of [-6.1, 5.3]) box('#a49f94', x, x + .8, 0, DECK - 1.3, s, s + 1.6);
for (const s of [-17.5, 4.5]) for (let x = -126; x < 146; x += 9) if (x < -8 || x > 9) rect(PAINT, x, x + 4, s, s + .2, DECK + .02); for (const [a, b] of [[-126, -5], [10, 146]]) rect(EDGE, a, b, -6.3, -5.8, DECK + .02); for (let s = -25; s < 17; s += 1.5) rect(PAINT, .5, 4.5, s, s + .75, DECK + .02); // a crossing between the two ways in
const up = (s) => DECK * clamp((s + 300) / 256), up2 = (s) => DECK * clamp((270 - s) / 245);
const steps = (a, b, n = 12) => Array.from({ length: n + 1 }, (_, i) => a + ((b - a) * i) / n);
const leftOut = (s) => (s < -205 ? -25.6 - (s + 300) * .025 : -28 - ((s + 205) / 160) * 9);
ramp(steps(-300, TOP[0]).map((s) => [s, leftOut(s), -18.4, up(s) + .02]), '#85847c', { wall: WALL }); // left, packed with cars and buses
for (let i = 0; i < 20; i++) { const a = -298 + i * 12.6, b = a + 12.6; quad(solid, '#c99a86', [leftOut(a) + .5, up(a) + .05, a], [leftOut(a) + 1.9, up(a) + .05, a], [leftOut(b) + 1.9, up(b) + .05, b], [leftOut(b) + .5, up(b) + .05, b]); }
ramp(steps(-330, TOP[0]).map((s) => [s, 18.2, 27.4, DECK * clamp((s + 345) / 290) + .02]), '#85878a', { walls: '', slab: .9, wall: '#d3cec1' }); // right, on columns
for (let s = -300; s < -50; s += 21) box('#c3beb2', 18.5, 19.5, 0, DECK * clamp((s + 345) / 290) - .8, s, s + 1); box('#8d897f', 27, 27.4, 0, DECK - 1, -215, TOP[0]);
for (const o of [[-28, -18.4], [18.2, 27.4]]) ramp(steps(TOP[1], 270).map((s) => [s, ...o, up2(s) + .02]), '#85878a', { wall: WALL });
// brick path and the curved road on the right
ramp(steps(-300, TOP[0]).map((s) => { const y = DECK * clamp((s + 345) / 290); return [s, 27.5, 33, y]; }), '#c48d78', { rails: '', walls: 'R', wall: '#b3a897' });
const bend = (s) => 38 + Math.max(0, -s - 60) ** 1.6 * .0035; ramp(steps(-330, TOP[0], 24).map((s) => [s, bend(s), bend(s) + 9, DECK]), '#9a9a95', { wall: '#eceae2', rail: '#f4f2ea' });
for (let s = -310; s < -60; s += 13) quad(both, '#3b424a', [bend(s) - .06, 3, s], [bend(s + 7.5) - .06, 3, s + 7.5], [bend(s + 7.5) - .06, 5, s + 7.5], [bend(s) - .06, 5, s]);
rect('#b9ad98', 33, 60, -330, TOP[0], .02);
// the small road beside the left ramp, in its own cutting
rect('#9b9372', -32, -25, NEAR, -60, .01); rect('#8b8d8c', -35, -29.6, NEAR, -50, .04); for (const x of [-35, -29.6]) rect(EDGE, x - .1, x + .1, NEAR, -50, .05); box(WALL, -36, -35.4, 0, 2.2, NEAR, -50);
rect('#5f666c', -53, -42, NEAR, -120, .02);

// The highway's cars sit one to a slot, so every time the lights stop them there is a gap at my crossing.
const ZEBRA = -340, SLOT = 27.5, CYCLE = 40, GO = 24, RUN = 220;
// the two side roads carry on towards you, past the edge of the picture
rect('#85847c', -25.6, -18.4, NEAR, -300, .02); rect('#85878a', 18.2, 27.4, NEAR, -330, .02);

/* ── my changes: three ways in, lifts, and bicycle lanes. Blue and yellow, so you can tell them from the original ── */
const BLUE = '#0b55c4', GREEN = '#11875f', HIGH = 10, WALK = -133, TUNNEL = -100, LEFT = -40, RIGHT = 36.5, PAVE = '#d8c8a8';
const lift = (x, s, y0, y1) => { const w = 1.2; for (const a of [-w, w]) for (const b of [-w, w]) box(BLUE, x + a - .1, x + a + .1, y0, y1, s + b - .1, s + b + .1); for (const a of [-w, w]) { quad(glass, '#bfe0f6', [x + a, y0, s - w], [x + a, y0, s + w], [x + a, y1, s + w], [x + a, y1, s - w]); quad(glass, '#bfe0f6', [x - w, y0, s + a], [x + w, y0, s + a], [x + w, y1, s + a], [x - w, y1, s + a]); } box(BLUE, x - 1.5, x + 1.5, y1, y1 + .35, s - 1.5, s + 1.5); box(GOLD, x - .9, x + .9, y0 + 1, y0 + 3.2, s - .9, s + .9); };
/** Steps with a roof over them, along the road from [s0, y0] to [s1, y1]. */
const stairs = (x, w, s0, y0, s1, y1) => { const n = 24; for (let i = 0; i < n; i++) { const a = s0 + ((s1 - s0) * i) / n, b = s0 + ((s1 - s0) * (i + 1)) / n, y = y0 + ((y1 - y0) * (i + 1)) / n; box(i % 2 ? '#cfd6db' : '#e6eaed', x - w, x + w, y - .6, y, Math.min(a, b), Math.max(a, b)); } for (const e of [-w, w]) quad(glass, '#bfe0f6', [x + e, y0, s0], [x + e, y1, s1], [x + e, y1 + 1.1, s1], [x + e, y0 + 1.1, s0]); quad(both, BLUE, [x - w - .2, y0 + 2.9, s0], [x + w + .2, y0 + 2.9, s0], [x + w + .2, y1 + 2.9, s1], [x - w - .2, y1 + 2.9, s1]); for (const k of [.03, .5, .97]) for (const e of [-w, w]) { const s = s0 + (s1 - s0) * k, y = y0 + (y1 - y0) * k; box('#7d8790', x + e - .07, x + e + .07, y, y + 2.9, s - .07, s + .07); } };
on('mine', () => {
  // the flyover for people
  box('#dfe4e8', LEFT - 3, RIGHT + 3, HIGH - .5, HIGH, WALK - 1.9, WALK + 1.9); for (const s of [WALK - 1.9, WALK + 1.9]) { box(BLUE, LEFT - 3, RIGHT + 3, HIGH - .6, HIGH + .15, s - .1, s + .1); quad(glass, '#bfe0f6', [LEFT - 3, HIGH, s], [RIGHT + 3, HIGH, s], [RIGHT + 3, HIGH + 1.3, s], [LEFT - 3, HIGH + 1.3, s]); }
  box(BLUE, LEFT - 3.4, RIGHT + 3.4, HIGH + 2.9, HIGH + 3.1, WALK - 2.4, WALK + 2.4); for (let x = LEFT - 2.8; x < RIGHT + 3; x += 6.6) for (const s of [WALK - 1.9, WALK + 1.8]) box('#7d8790', x, x + .14, HIGH, HIGH + 2.9, s, s + .14);
  for (const x of [LEFT, 0, RIGHT]) box('#c3ccd3', x - .5, x + .5, x ? 0 : .45, HIGH - .5, WALK - .5, WALK + .5); for (const x of [-18.2, 17.9]) box('#c3ccd3', x - .35, x + .35, 0, HIGH - .5, WALK - .5, WALK + .5);
  stairs(0, 1.3, -154, .45, WALK - 1.9, HIGH); stairs(LEFT - 1, 1.5, -158, .1, WALK - 1.9, HIGH); stairs(RIGHT + 1, 1.5, -158, .1, WALK - 1.9, HIGH);
  lift(0, WALK + 3.2, .45, HIGH + 2.9); lift(LEFT, WALK + 3.2, .1, HIGH + 2.9); lift(RIGHT, WALK + 3.2, .1, HIGH + 2.9);
  // a small square where the local buses stop
  for (const [a, b] of [[-50, -36.2], [33.2, 39.4]]) box(PAVE, a, b, 0, .1, -166, -86); roof(BLUE, -39, -36.4, -122, -110, 2.9, both, .3); for (const s of [-121, -111]) box('#7d8790', -38.9, -38.75, .1, 2.9, s, s + .15); box('#8a5a34', -38.6, -38, .1, .6, -120, -112);
  // the crossing, and a covered path to the platform
  for (let x = -25; x < 27; x += 1.3) rect(Math.abs(x + .3) < 2.6 ? PAVE : PAINT, x, x + .7, ZEBRA - 2.5, ZEBRA + 2.5, .06); for (const x of [-25.6, 27.6]) box(PAVE, x < 0 ? x - 5 : x, x < 0 ? x : x + 5, 0, .1, ZEBRA - 6, ZEBRA + 6);
  box(PAVE, -2.6, 2.6, 0, .12, ZEBRA - 3, -222); roof(BLUE, -1.9, 1.9, ZEBRA + 4, -223, 2.9, both, .3); for (let s = ZEBRA + 5; s < -223; s += 7) for (const x of [-1.7, 1.6]) box('#7d8790', x, x + .12, .12, 2.9, s, s + .12); quad(solid, PAVE, [-2.6, .12, -228], [2.6, .12, -228], [2.6, .46, -221.9], [-2.6, .46, -221.9]);
  for (const x of [-18.7, -6.3, 6.3, 17.9]) for (const s of [ZEBRA - 3.6, ZEBRA + 3.6]) { box('#2f3a44', x - .09, x + .09, 0, 4.4, s, s + .18); box('#14191f', x - .28, x + .28, 3.2, 4.5, s - .1, s + .3); on('stop', () => box('#ff3b3b', x - .16, x + .16, 4.05, 4.35, s - .16, s + .36)); on('go', () => box('#2fd07c', x - .16, x + .16, 3.4, 3.7, s - .16, s + .36)); layer = 'mine'; }
  for (const s of [ZEBRA - 5.4, ZEBRA + 4.8]) for (const [a, b] of [[-17.8, -6.7], [6.7, 17]]) rect(PAINT, a, b, s, s + .5, .05);
  // the ways down to the tunnel
  for (const [x, y] of [[LEFT - 1, .1], [RIGHT, .1], [0, .46]]) { const w = x ? 1.6 : 1.3; rect('#14191f', x - w, x + w, TUNNEL + 2, TUNNEL + 11, y + .03); for (const e of [-w, w]) quad(glass, '#bfe0f6', [x + e, y, TUNNEL + 2], [x + e, y, TUNNEL + 11], [x + e, y + 1.2, TUNNEL + 11], [x + e, y + 1.2, TUNNEL + 2]); if (x) { roof(BLUE, x - 2, x + 2, TUNNEL + 1, TUNNEL + 12, 3, both, .6); for (const s of [TUNNEL + 1.2, TUNNEL + 11.6]) for (const e of [-1.9, 1.8]) box('#7d8790', x + e, x + e + .12, .1, 3, s, s + .12); } lift(x, TUNNEL - 1.6, y, 3.2); }
  // bicycle lanes: along the side road, and up the brick path
  rect(GREEN, -35, -32.5, NEAR, -52, .07); rect(PAINT, -32.5, -32.3, NEAR, -52, .075); for (let i = 0; i < 24; i++) { const a = -328 + i * 11.8, b = a + 11.8, h = (s) => DECK * clamp((s + 345) / 290) + .05; quad(solid, GREEN, [27.9, h(a), a], [30.3, h(a), a], [30.3, h(b), b], [27.9, h(b), b]); }
});
on('under', () => { const a = LEFT - 2, b = RIGHT + 2; box('#ffd34d', a, b, -4.6, -4.3, TUNNEL - 2, TUNNEL + 2, ghost); box('#2f7df0', a, b, -4.3, -1.5, TUNNEL - 2, TUNNEL - 1.8, ghost); box('#2f7df0', a, b, -4.3, -1.5, TUNNEL + 1.8, TUNNEL + 2, ghost); for (const x of [LEFT - 1, 0, RIGHT]) for (let i = 0; i < 12; i++) box('#ffd34d', x - 1.2, x + 1.2, -4.4 + i * .4, -4.1 + i * .4, TUNNEL + 2 + i * .75, TUNNEL + 2.75 + i * .75, ghost); });

/* ── the buildings in the picture ── */
function block(x0, x1, s0, s1, h, c, { glassy = '#55636e', rows = 3.6, face = 'sL', gap = 1 } = {}) {
  box(c, x0, x1, 0, h, s0, s1); for (let y = 2; y < h - 1.6; y += rows) { if (face.includes('s')) for (let x = x0 + gap; x < x1 - gap; x += 4) box(glassy, x, Math.min(x + 2.8, x1 - .3), y, y + 1.5, s0 - .12, s0); if (face.includes('L')) box(glassy, x0 - .12, x0, y, y + 1.5, s0 + gap, s1 - gap); if (face.includes('R')) for (let s = s0 + gap; s < s1 - gap; s += 7) box(glassy, x1, x1 + .12, y, y + 1.5, s, Math.min(s + 4.4, s1 - .3)); }
}
block(-78, -52.5, -222, -192, 27, '#9a9fa6', { face: 'sR' }); box('#a9afb6', -76, -55, 27, 34, -214, -192); box('#8ec3bd', -76, -55, 34, 42, -214, -192); for (const y of [36.6, 39.2]) box('#d8ecea', -76.1, -54.9, y, y + .2, -214.1, -191.9); box('#c65a34', -60, -52, 0, 3.4, -236, -222);
box('#8f949a', -96, -52.5, 0, 7.4, -330, -262); roof('#eef0f2', -97, -51.6, -331, -261, 7.6, both, 1.2); for (let s = -328; s < -262; s += 4) box('#d3d8dc', -52.1, -51.5, 7.1, 7.7, s, s + .3);
block(67, 74, -12, 24, 62, '#eceeec', { face: '' }); box('#39464f', 74, 82, 0, 62, -11, 24); block(82, 130, -14, 24, 62, '#f2f3f1', { rows: 4.4, face: 's', gap: .6 });
block(92, 108, 210, 260, 46, '#eef0ee', { face: 'sL' }); box('#a33a3f', 108, 122, 0, 46, 208, 260); block(122, 170, 212, 260, 44, '#e6e9e8', { face: 's' }); block(62, 104, 330, 380, 34, '#e9ebe9', { face: 'sL' });
block(-75, -42, 380, 420, 20, '#c9ccc9', { face: 'sR' }); box('#a33a3f', -42, -28, 0, 26, 560, 600); block(-130, -84, 150, 200, 15, '#aab4b6', { face: 'sR' });

/* ── things there are many of ── */
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), UP = new THREE.Vector3(0, 1, 0), P = new THREE.Vector3(), V = new THREE.Vector3(), WHITE = new THREE.Color(1, 1, 1), sets = {}, lists = { bike: [], ped: [], ball: [], car: [], moto: [], bus: [], town: [] };
const SHADE = ['#35592f', '#426a37', '#2e4f2b', '#4f7740', '#3a6133'].map(lin);
const MEDIAN = ['#6f9450', '#5f8646', '#7d9f5c'].map(lin), bush = (x, s, w, y = 0, shade = SHADE) => lists.ball.push({ x, y: y + w * .2, s, r: rnd() * 6, k: w, c: pick(shade) });
/** Thick planting: big soft crowns, packed. */
const wood = (x0, x1, s0, s1, every, size = [7, 12]) => { for (let s = s0; s < s1; s += every) for (let x = x0; x < x1; x += every) {
  const w = size[0] + rnd() * (size[1] - size[0]), bx = x + rnd() * every, bs = s + rnd() * every, y = 1 + rnd() * 3; bush(bx, bs, w, y); if (touch || s > 40) continue;
  for (let i = 0; i < 4; i++) { const a = i * 1.57 + rnd(), k = .25 + rnd() * .2; bush(bx + Math.cos(a) * w * k, bs + Math.sin(a) * w * k, w * (.3 + rnd() * .16), y + w * (.3 - k * .45)); }
} };
for (const [a, b] of [[NEAR, -226], [272, 800]]) for (let s = a; s < b; s += 4.4) for (const x of [-1.2, 1.2]) bush(x + rnd() * .4, s + rnd() * 2, 3.2 + rnd() * 1.6, 1.1, MEDIAN);
wood(-50, -38, -260, -60, 6, [6, 10]); wood(-46, -37, NEAR, -260, 6, [6, 9]); wood(-52, -37, -60, -46, 6); wood(-110, -34, 40, 330, 13, [9, 15]); wood(-180, -36, 330, 800, 20, [13, 20]);
wood(34, 92, 40, 205, 9, [9, 14]); wood(34, 62, 205, 420, 12, [10, 15]); wood(34, 260, 420, 850, 21, [14, 22]); wood(52, 84, -130, -50, 8, [6, 10]); wood(60, 110, -330, -140, 9, [7, 12]); wood(130, 260, -140, 420, 20, [12, 20]); wood(-240, -130, -120, 330, 20, [12, 20]);
for (let s = -325; s < -50; s += 3.2) bush(20.6 + rnd() * 4, s, 2 + rnd() * 1.3, .2); for (let s = NEAR; s < -330; s += 4) bush(21 + rnd() * 5, s, 2.6, .2);
for (let s = -290; s < 420; s += 76) for (const x of [-18.1, 17.9]) { const y = x < 0 ? (s < TOP[0] ? up(s) : s > TOP[1] ? up2(s) : DECK) : 0; if (s > TOP[0] - 4 && s < TOP[1] + 4) continue; box('#8b949b', x - .09, x + .09, y, y + 10, s, s + .18); box('#8b949b', x + (x < 0 ? 0 : -2.4), x + (x < 0 ? 2.4 : 0), y + 9.9, y + 10.05, s, s + .18); }

const MOVING = ['car', 'bus', 'town', 'bike', 'ped'], WHO = ['Ped_Student', 'Ped_Worker', 'Ped_Grandmother', 'Ped_Parent_Stroller', 'Ped_Wheelchair', 'Ped_Child'];
const GREYS = ['#eef0f1', '#eef0f1', '#c9ccd0', '#a9b3bb', '#8b98a3', '#5d6973', '#2f3a44', '#2f3a44', '#b9433a', '#2c4fa0'].map(lin), LEN = 1100;
/** v: metres a second. d: 1 drives away from you, -1 towards you. y: height at a place. */
const highway = (x, d) => { for (let i = 0; i < LEN / SLOT; i++) { const s = NEAR + wrap(ZEBRA - NEAR + SLOT * (i + .5) + (rnd() - .5) * 11, LEN); lists.car.push({ x: x + (rnd() - .5) * .3, at: d > 0 ? s - NEAR : LEN - (s - NEAR), v: 9, d, s0: NEAR, len: LEN, main: true, r: d > 0 ? Math.PI : 0, c: pick(GREYS) }); } };
const flow = (x, d, gap, v, o = {}) => { for (let at = rnd() * gap; at < (o.len ?? LEN); at += gap * (.65 + rnd() * .7)) lists.car.push({ x: x + (rnd() - .5) * .3, at, v, d, s0: o.s0 ?? NEAR, len: o.len ?? LEN, high: o.high, xs: o.xs, r: d > 0 ? Math.PI : 0, c: pick(GREYS) }); };
for (const x of [-16, -12.1, -8.3]) highway(x, 1); for (const x of [8.3, 12, 15.5]) highway(x, -1);
for (const k of [.27, .55, .83]) flow(0, 1, 7.4, .9, { s0: -298, len: 250, high: up, xs: (s) => -18.9 + (leftOut(s) + 2 + 18.9) * k });
const up3 = (s) => DECK * clamp((s + 345) / 290); for (const x of [20.8, 24.6]) flow(x, -1, 24, 5, { s0: -326, len: 280, high: up3 }); for (const x of [-25, -21.4]) flow(x, 1, 16, 4, { s0: 28, len: 240, high: up2 }); for (const x of [20.8, 24.6]) flow(x, -1, 18, 4, { s0: 28, len: 240, high: up2 });
flow(-32.3, 1, 70, 7, { len: 400 }); for (const [s, d] of [[-21, 1], [-13, 1], [0, -1], [9, -1]]) for (let at = 0; at < 270; at += 8 + rnd() * 9) lists.car.push({ cross: true, x0: -126, at, v: 2, d, s, len: 270, r: d > 0 ? Math.PI / 2 : -Math.PI / 2, c: pick(GREYS) });
// the buses in the picture start where the picture has them
for (const s of [-258, -100, 120, 309, 520]) lists.bus.push({ x: -4.4, at: s - NEAR, v: 9, d: 1, s0: NEAR, len: LEN, main: true }); for (const s of [-170, 40, 230, 430]) lists.bus.push({ x: 4.4, at: LEN - (s - NEAR), v: 9, d: -1, s0: NEAR, len: LEN, main: true });
for (const at of [126, 168, 208]) lists.town.push({ x: 0, at, v: .9, d: 1, s0: -298, len: 250, high: up, xs: (s) => -18.9 + (leftOut(s) + 2 + 18.9) * .7 });
lists.car = lists.car.filter((c) => !c.xs || !lists.town.some((b) => Math.abs(b.at - c.at) < 10 && Math.abs(c.xs(-100) - b.xs(-100)) < 3.4));
function move(t) {
  const gone = plan === 'mine' ? RUN * (Math.floor(t / CYCLE) + smooth(clamp(wrap(t, CYCLE) / GO))) : 9 * t;
  const halt = wrap(t, CYCLE) > GO || calm; if (groups.stop) { groups.stop.visible = plan === 'mine' && halt; groups.go.visible = plan === 'mine' && !halt; }
  for (const o of lists.ped) { const k = o.cross ? (calm ? .5 : clamp((wrap(t, CYCLE) - GO - 1 - o.wait) / 13)) : wrap(o.at + o.v * t, 1); o.x = o.a[0] + (o.b[0] - o.a[0]) * k; o.y = o.a[1] + (o.b[1] - o.a[1]) * k; o.s = o.a[2] + (o.b[2] - o.a[2]) * k; }
  for (const k of ['car', 'bus', 'town', 'bike']) for (const o of lists[k]) { const u = wrap(o.at + (o.main ? gone : o.v * t), o.len); if (o.cross) { o.x = o.d > 0 ? o.x0 + u : o.x0 + o.len - u; o.y = DECK + .03; } else { o.s = o.d > 0 ? o.s0 + u : o.s0 + o.len - u; o.y = o.high ? o.high(o.s) + .04 : .03; if (o.xs) o.x = o.xs(o.s); } } }

for (let i = 0; i < 9; i++) { lists.bike.push({ x: -33.7, at: i * 44 + rnd() * 20, v: 4.2, d: 1, s0: NEAR, len: 400, r: Math.PI }); lists.bike.push({ x: 29.1, at: i * 30 + rnd() * 12, v: 4, d: -1, s0: -326, len: 276, high: up3, r: 0 }); }
/** Someone walking from a to b and starting again. */
const walk = (a, b, o = {}) => { const l = Math.hypot(b[0] - a[0], b[2] - a[2]); lists.ped.push({ mine: true, a, b, at: rnd(), v: l ? 1.3 / l : 0, r: l ? Math.atan2(b[0] - a[0], -(b[2] - a[2])) : rnd() * 6, who: lists.ped.length % WHO.length, ...o }); };
for (let i = 0; i < 16; i++) { const z = WALK + (rnd() - .5) * 2.4, side = i % 2 ? LEFT : RIGHT, a = [side, HIGH, z], b = [0, HIGH, z]; i % 4 < 2 ? walk(a, b) : walk(b, a); }
for (let i = 0; i < 16; i++) { const x = (rnd() - .5) * 2.4, a = [x, .12, ZEBRA], b = [x, .12, -228]; i % 2 ? walk(a, b) : walk(b, a); }
for (let i = 0; i < 18; i++) { const z = ZEBRA + (rnd() - .5) * 4, side = i % 2 ? -19.5 : 19, a = [side, .06, z], b = [side > 0 ? 1.5 : -1.5, .06, z]; i % 3 ? walk(a, b, { cross: true, wait: rnd() * 2 }) : walk(b, a, { cross: true, wait: rnd() * 2 }); }
for (let i = 0; i < 44; i++) { const a = [(i % 2 ? 1 : -1) * (.9 + rnd()), .46, i < 30 ? -214 + rnd() * 128 : 100 + rnd() * 160]; if (a[2] < -128 && a[2] > -157) a[2] -= 32; walk(a, a, { mine: false }); }
for (let i = 0; i < 10; i++) { const a = [i % 2 ? -44 + rnd() * 2 : 34 + rnd() * 1.5, .1, -126 + rnd() * 24]; walk(a, a); }

/* ── cameras ── */
const away = ([x, y, s]) => new THREE.Vector3(x, y, -s);
const { at, yaw, pitch } = PICTURE, far = 372, aim = [at[0] + Math.sin(yaw) * Math.cos(pitch) * far, at[1] - Math.sin(pitch) * far, at[2] + Math.cos(yaw) * Math.cos(pitch) * far];
const MINE = {
  whole: { cam: [-30, 112, -478], aim: [-2, 0, -222], fov: 36, title: 'Their stop, my changes', text: 'Same stop, more ways to reach it. I added a covered flyover for people, a crossing and an underpass, with lifts wherever you’d climb. Bicycles get their own lanes on both sides.' },
  bridge: { cam: [-48, 32, -212], aim: [-4, 5, -138], fov: 42, title: 'Take the flyover', text: 'It crosses everything and comes down in the middle of the platform, with a lift at every landing. The catch: it has to clear the car ramp, so it’s about 10 metres up.' },
  crossing: { cam: [-34, 20, -378], aim: [2, 0, -322], fov: 44, title: 'Just walk across', text: 'The lights stop the cars, then a covered path takes you to the platform. Nothing to climb. The catch: cars have to slow to 50 km/h, and the ramps push it back, so the path is about 120 metres long.' },
  under: { cam: [-72, 42, -116], aim: [-3, -2, -94], fov: 40, title: 'Go under the road', text: 'No cars, no rain, and a lift at each end. I’ve made the road see-through here so you can spot the tunnel. The catch: digging under a busy highway is the hardest one to build.' },
};
const VIEWS = {
  ...MINE,
  picture: { cam: at, aim, fov: PICTURE.fov, title: 'The stop they drew', text: 'This is the government’s picture of Asia Jaya, rebuilt from the same spot. Platforms run down the middle of the highway, and orange buses get a lane on each side.' },
  stop: { cam: [-34, 19, -262], aim: [1, 2, -168], fov: 34, title: 'Roofs the whole way', text: 'The platforms are long and covered, with glass in between. The stairs and the glass sides are my guess, because the picture is too small to show them.' },
  flyover: { cam: [-44, 30, -128], aim: [3, 6, -18], fov: 36, title: 'In from the flyover', text: 'The white canopies sit where the flyover crosses the highway. I think that’s how you’d get in: walk along the flyover, then go down to the platform.' },
};
let plan = new URLSearchParams(location.search).get('plan') === 'mine' ? 'mine' : 'theirs', view = 'picture', flying = 0; const from = { p: new THREE.Vector3(), t: new THREE.Vector3(), f: 0 }, to = { p: new THREE.Vector3(), t: new THREE.Vector3(), f: 0 };
/** Wide screens see the whole picture. Tall ones keep its height and a bit more, so the stop stays readable. */
const fit = (fov) => { const a = stage.clientWidth / stage.clientHeight, k = clamp(PICTURE.aspect / a, 1, 1.45); return 2 * Math.atan(Math.tan((fov * Math.PI) / 360) * (view === 'picture' ? k : Math.min(k, 1.25))) * (180 / Math.PI); };
function look(name, now) { view = name; stale = true; if (groups.under) groups.under.visible = name === 'under'; const v = VIEWS[name]; to.p.copy(away(v.cam)); to.t.copy(away(v.aim)); if (stage.clientWidth < stage.clientHeight * 1.1 && name === 'picture') to.t.copy(away([aim[0] + 5, aim[1], aim[2] - 30])); to.f = fit(v.fov); from.p.copy(cam.position); from.t.copy(ctl.target); from.f = cam.fov; $('title').textContent = v.title; $('text').textContent = v.text; if (now || calm) { cam.position.copy(to.p); ctl.target.copy(to.t); cam.fov = to.f; cam.updateProjectionMatrix(); flying = 0; } else flying = .0001; }
/** Swap between the original and mine. */
function swap(p, now) { plan = p; document.body.dataset.plan = p; $('views-theirs').hidden = p !== 'theirs'; $('views-mine').hidden = p !== 'mine'; for (const [l, g] of Object.entries(groups)) g.visible = l === 'all' || l === p;  move(clock); for (const k of ['ball', ...MOVING]) place(k); const v = p === 'mine' ? 'whole' : 'picture'; document.querySelector(`[value=${v}]`).checked = true; look(v, now); history.replaceState(null, '', p === 'mine' ? '?plan=mine' : location.pathname); }
document.querySelectorAll('[name=plan]').forEach((r) => r.addEventListener('change', () => r.checked && swap(r.value)));
document.querySelectorAll('[name=view], [name=mine]').forEach((r) => r.addEventListener('change', () => r.checked && look(r.value)));
const seen = () => { flying = 0; $('hint').classList.add('off'); }; if (touch) $('hint').textContent = 'Drag to turn. Pinch to zoom.'; cv.addEventListener('pointerdown', seen); cv.addEventListener('wheel', seen, { passive: true });
const zoom = (k) => { flying = 0; V.copy(cam.position).sub(ctl.target); cam.position.copy(ctl.target).add(V.setLength(clamp(V.length() * k, ctl.minDistance, ctl.maxDistance))); }; $('in').onclick = () => zoom(.75); $('out').onclick = () => zoom(1.33);
cv.addEventListener('keydown', (e) => { const a = { ArrowLeft: [-.1, 0], ArrowRight: [.1, 0], ArrowUp: [0, -.06], ArrowDown: [0, .06] }[e.key]; if (a) { e.preventDefault(); flying = 0; const s = new THREE.Spherical().setFromVector3(V.copy(cam.position).sub(ctl.target)); s.theta += a[0]; s.phi = clamp(s.phi + a[1], .1, 1.5); cam.position.copy(ctl.target).add(V.setFromSpherical(s)); } else if (e.key === '+' || e.key === '=') zoom(.8); else if (e.key === '-') zoom(1.25); });

/* ── every frame ── */
let clock = 0, last = 0, shown = true, frames = 0, stale = true;
function size() { R.setPixelRatio(Math.min(devicePixelRatio, touch ? 1.6 : 2)); R.setSize(stage.clientWidth, stage.clientHeight, false); cam.aspect = stage.clientWidth / stage.clientHeight; cam.updateProjectionMatrix(); }
const CLEAR = [[-51, -35.5, -168, -84], [33, 41, -168, -84], [-3, 3, ZEBRA - 6, -222], [-40, -18, ZEBRA - 5, ZEBRA + 5], [18, 40, ZEBRA - 5, ZEBRA + 5]], inWay = (o) => CLEAR.some(([a, b, c, d]) => { const w = (o.k ?? 1) * .3; return o.x > a - w && o.x < b + w && o.s > c - w && o.s < d + w; });
const gone = (k, o) => (plan === 'mine' ? k === 'ball' && inWay(o) : k === 'bike' || !!o.mine);
function place(k) { for (const [m, list] of sets[k]) { list.forEach((o, i) => { const s = gone(k, o) ? 0 : o.k ?? 1; m.setMatrixAt(i, M4.compose(P.set(o.x, o.y, -o.s), Q.setFromAxisAngle(UP, o.r), V.set(s, k === 'ball' ? s * .8 : s, s))); }); m.instanceMatrix.needsUpdate = true; } }
function draw(dt) {
  if (!calm) clock += dt; move(clock); for (const k of MOVING) place(k);
  if (flying) { flying = Math.min(1, flying + dt / 1.8); const k = smooth(flying); cam.position.lerpVectors(from.p, to.p, k); ctl.target.lerpVectors(from.t, to.t, k); cam.fov = from.f + (to.f - from.f) * k; cam.updateProjectionMatrix(); if (flying === 1) flying = 0; }
  const turned = ctl.update(); if (calm && !turned && !stale && !flying) return; // nothing moved, so nothing to draw
  if (stale || (!calm && frames++ % 3 === 0)) R.shadowMap.needsUpdate = true; stale = false; R.render(scene, cam);
}
function frame(now) { if (!shown) return; const dt = last ? Math.min(.05, (now - last) / 1000) : 0; last = now; draw(dt); requestAnimationFrame(frame); }
addEventListener('resize', () => { size(); look(view, true); }); document.addEventListener('visibilitychange', () => { shown = !document.hidden; last = 0; if (shown) requestAnimationFrame(frame); });

mountSoundButton($('sound'));
/** The stop's own bus, repainted. Its colours are baked into the corners: white body, blue trim. */
function paint(g, body, trim, top = body) { const c = g.attributes.color, p = g.attributes.position; g = g.clone(); const out = new Float32Array(p.count * 3), B = lin(body), T = lin(trim), O = lin(top); for (let i = 0; i < p.count; i++) { const r = c.getX(i), gr = c.getY(i), b = c.getZ(i), k = r > .55 && gr > .55 ? (p.getY(i) > 2.75 ? O : B) : b > .3 && b > r * 2.4 ? T : null; out.set(k ? [k.r, k.g, k.b] : [r, gr, b], i * 3); } g.setAttribute('color', new THREE.BufferAttribute(out, 3)); return g; }
/** The model file packs its numbers into small integers. This is what to divide them by. */
const unit = (a) => { const t = a?.array ?? a?.data?.array; return !a?.normalized ? 1 : t instanceof Int8Array ? 127 : t instanceof Uint8Array ? 255 : t instanceof Int16Array ? 32767 : 65535; };
async function build() {
  for (const [l, heaps] of Object.entries(layers)) { groups[l] = new THREE.Group(); scene.add(groups[l]); for (const [m, h] of heaps) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(h.p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(h.c, 3)); g.computeVertexNormals(); const o = new THREE.Mesh(g, m); o.castShadow = m !== glass && l !== 'under'; o.receiveShadow = l !== 'under'; o.renderOrder = l === 'under' ? 5 : m === glass ? 2 : 0; groups[l].add(o); } }
  const [car, bike, peds, station] = await Promise.all([load(MODELS.car), load(MODELS.bike), load('kl_pedestrians'), load('brt/station')]);
  station.scene.updateMatrixWorld(true); const parts = []; for (const n of ['bus', 'bus_glass']) station.scene.getObjectByName(n).traverse((o) => { if (!o.isMesh) return; const g = o.geometry, ix = g.index, n3 = ix ? ix.count : g.attributes.position.count, p = g.attributes.position, c = g.attributes.color, q = new Float32Array(n3 * 3), k = new Float32Array(n3 * 3); for (let i = 0; i < n3; i++) { const j = ix ? ix.getX(i) : i; V.set(p.getX(j), p.getY(j), p.getZ(j)).divideScalar(unit(p)).applyMatrix4(o.matrixWorld); q.set([V.x, V.y, V.z], i * 3); const d = n === 'bus_glass' ? lin('#33414c') : null, s = unit(c); k.set(d ? [d.r, d.g, d.b] : [c.getX(j) / s, c.getY(j) / s, c.getZ(j) / s], i * 3); } parts.push([q, k]); });
  const join = (j) => { const out = new Float32Array(parts.reduce((a, b) => a + b[j].length, 0)); let n = 0; for (const b of parts) { out.set(b[j], n); n += b[j].length; } return new THREE.BufferAttribute(out, 3); };
  const raw = new THREE.BufferGeometry(); raw.setAttribute('position', join(0)); raw.setAttribute('color', join(1)); raw.computeVertexNormals(); raw.rotateY(-Math.PI / 2).computeBoundingBox(); // now it faces +z, like the cars
  const geo = { car: bake(car.scene), bike: bake(bike.scene), ball: shapes().ball, bus: paint(raw, '#f08a1c', '#d9700e'), town: paint(raw, '#f4f5f5', '#c8352f', '#d9473f') };
  const add = (g, list) => { const m = new THREE.InstancedMesh(g, solid, list.length); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; list.forEach((o, i) => { o.r ??= o.d > 0 ? Math.PI : 0; m.setColorAt(i, o.c ?? WHITE); }); scene.add(m); return [m, list]; };
  for (const k of Object.keys(geo)) sets[k] = [add(geo[k], lists[k])];
  sets.ped = WHO.map((w, i) => { const o = peds.scene.getObjectByName(w); return add(bake(o), lists.ped.filter((p) => p.who === i)); });
  move(0); for (const k of Object.keys(sets)) place(k);
  size(); document.querySelector(`[name=plan][value=${plan}]`).checked = true; swap(plan, true); sound.mood({ band: .5, jam: .4, day: .4, night: 0 }); requestAnimationFrame(frame); document.body.dataset.ready = '1';
}
window.ASIAJAYA = { look, swap, draw, cam, ctl, scene, THREE, set clock(v) { clock = v; } };
build().catch((e) => { console.error(e); $('text').textContent = 'The model didn’t load. Please refresh the page to try again.'; });
