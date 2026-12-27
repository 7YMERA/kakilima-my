import * as THREE from 'three';
import { at as road } from '../drive/route.js';
import { createTown } from '../drive/town.js';
import { createStreet, STREET } from './street.js';

/*
 * The home page ride. It opens on a street of letters (street.js), then follows the bus from home to KL along the same
 * winding road as Drive my bus (src/drive). Your bus pulls the yellow line along.
 * Everything behind the line is 2036, everything ahead is still 2026.
 * Morning at home, evening by the time you reach the power plant.
 */
// view: s and lat are the point to look at, d the distance, el the height angle, az the angle from straight behind the bus (90 is the right-hand side).
// line: where the yellow line starts and ends while you're there. In between, the camera follows the bus.
export const LEGS = [
  { id: 'start', from: { s: STREET.mid, lat: 17, y: 18.5, d: 122, az: 90, el: 4.5, tall: { d: 222, y: 39, el: 4.5 } }, view: { s: -141, lat: 17, y: 7, d: 66, az: 60, el: 14, tall: { s: -143, y: 1, d: 135, az: 66 } }, len: 1.9, line: [-240, -128], tallLine: [-200, -128] },
  { id: 'home', view: { s: 34, lat: 24, d: 92, az: 62, el: 34 }, line: [8, 66] },
  { id: 'carpark', view: { s: 630, lat: 30, d: 104, az: 78, el: 32 }, line: [600, 664] },
  { id: 'road', view: { s: 1052, along: true }, line: [1022, 1082] },
  { id: 'station', view: { s: 1282, lat: 32, d: 116, az: 70, el: 25, tall: { s: 1290, lat: 26, d: 178, el: 31 } }, line: [1206, 1330] },
  { id: 'city', view: { s: 1426, lat: 44, y: 15, d: 146, az: 80, el: 22, tall: { d: 230, el: 25, y: 12 } }, line: [1390, 1462] },
  { id: 'power', view: { s: 1606, lat: 70, d: 150, az: 74, el: 20 }, line: [1560, 1650] },
  { id: 'end', view: { s: 1000, lat: 0 }, len: 1.3, line: [1650, 1650] },
];
const STAY = .8, PACE = 340; // how much scroll a stop gets, and metres of road per unit of scroll
LEGS.forEach((l, i) => { l.go = i ? (l.id === 'end' ? .9 : Math.max(.45, (l.line[0] - LEGS[i - 1].line[1]) / PACE)) : 0; l.len ??= l.go + STAY; });
const TOTAL = LEGS.reduce((a, l) => a + l.len, 0);
const clamp = (v) => Math.max(0, Math.min(1, v)), mix = (a, b, k) => a + (b - a) * k, ease = (k) => k * k * (3 - 2 * k), RAD = Math.PI / 180;

/** Which leg, how far along the road to it (go), and how far the change has spread (done). */
export function at(p) {
  let t = clamp(p) * TOTAL, i = 0;
  while (i < LEGS.length - 1 && t > LEGS[i].len) t -= LEGS[i++].len;
  const l = LEGS[i], k = clamp(t / l.len);
  return i ? { i, go: clamp(t / l.go), done: clamp((t - l.go) / ((l.len - l.go) * .85)) } : { i, go: ease(clamp((k - .12) / .6)), done: clamp((k - .08) / .84) };
}
/** Scroll position (0 to 1) where a leg is best seen. */
export const seat = (i) => (LEGS.slice(0, i).reduce((a, l) => a + l.len, 0) + (i ? LEGS[i].go + (LEGS[i].len - LEGS[i].go) * .6 : 0)) / TOTAL;

// colours of the day: sky top, sky bottom, sun, ambient, sun strength, ambient strength, sun height
const DAY = [
  { at: 0, top: '#8fcbee', low: '#e9f4fa', sun: '#fff0d6', amb: '#f2f7ff', s: .72, a: .62, h: 1 },
  { at: .52, top: '#7cc0ea', low: '#eef5f4', sun: '#fff3df', amb: '#f2f7ff', s: .74, a: .62, h: 1.1 },
  { at: .72, top: '#f0a65e', low: '#fde3b4', sun: '#ffb45e', amb: '#ffe4c4', s: .86, a: .54, h: .55 },
  { at: .87, top: '#1c2f57', low: '#e08a63', sun: '#ff9a5c', amb: '#8fa6dd', s: .4, a: .56, h: .4 },
  { at: 1, top: '#0f1e3d', low: '#4a5f97', sun: '#a9bcf5', amb: '#90a5e0', s: .34, a: .6, h: .8 },
];

export async function startRide({ canvas, section, onTick }) {
  const R = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  const small = Math.min(innerWidth, innerHeight) < 600 || matchMedia('(pointer: coarse)').matches;
  R.outputEncoding = THREE.sRGBEncoding; R.shadowMap.enabled = true; R.shadowMap.autoUpdate = false; R.shadowMap.type = THREE.PCFSoftShadowMap; R.setPixelRatio(Math.min(devicePixelRatio, small ? 1.5 : 1.75));
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, 4, 3600), amb = new THREE.HemisphereLight(0xffffff, 0xc9b48c, .6), sun = new THREE.DirectionalLight(0xffffff, .7);
  scene.fog = new THREE.Fog(0xe9f4fa, 200, 700);
  sun.castShadow = true; sun.shadow.mapSize.set(small ? 1024 : 2048, small ? 1024 : 2048); sun.shadow.bias = -.0006; sun.shadow.normalBias = .12; scene.add(amb, sun, sun.target);
  R.localClippingEnabled = true;
  const town = await createTown(scene, true, true), street = createStreet(scene, 9);
  const hero = { shape: 'bus', S: 0, x: 0, y: .09, z: 0, r: 0, year: 0, k: 1 }; town.items.push(hero);
  const buses = town.items.filter((i) => i.lane === 1);

  // the line between the two years
  const gate = new THREE.Mesh(new THREE.BoxGeometry(74, 1.1, .7), new THREE.MeshBasicMaterial({ color: 0xffc02e, fog: false })); scene.add(gate);
  const veil = new THREE.Mesh(new THREE.PlaneGeometry(74, 22).translate(0, 11, 0), new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { a: { value: .34 } }, vertexShader: 'varying float h; void main(){ h = uv.y; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying float h; uniform float a; void main(){ gl_FragColor = vec4(1., .74, .16, a * pow(1. - h, 2.2)); }' }));
  gate.add(veil);

  // street lamps come on in the evening, so the road glows all the way home
  const posts = town.items.filter((i) => i.shape === 'lamp'), M = new THREE.Matrix4();
  const lampMat = new THREE.MeshBasicMaterial({ color: 0xfff6dd }), lamp = new THREE.InstancedMesh(new THREE.SphereGeometry(.42, 8, 6), lampMat, posts.length);
  const poolMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { on: { value: 0 } },
    vertexShader: 'varying vec2 v; void main(){ v = uv - .5; gl_Position = projectionMatrix * modelViewMatrix * instanceMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec2 v; uniform float on; void main(){ float d = 1. - smoothstep(0., .5, length(v)); gl_FragColor = vec4(1., .7, .32, 1.) * d * d * on * .55; }' });
  const pool = new THREE.InstancedMesh(new THREE.PlaneGeometry(24, 24).rotateX(-Math.PI / 2), poolMat, posts.length);
  posts.forEach((q, i) => { const x = q.x + Math.cos(q.r) * 2.1, z = q.z - Math.sin(q.r) * 2.1; lamp.setMatrixAt(i, M.makeTranslation(x, 6.7, z)); pool.setMatrixAt(i, M.makeTranslation(x, .36, z)); });
  for (const m of [lamp, pool]) { m.frustumCulled = false; scene.add(m); }

  const tall = () => innerWidth < 760 || innerHeight > innerWidth;
  let w = 1, h = 1, open = 0, shift = -1, p = 0, want = 0, front = 1e9, live = false, dead = false, raf = 0, last = 0, clock = 0, yaw = 0, yawTo = 0, tilt = 0, drag = null, leg = -1, sum = 0, n = 0, slow = 0, prev = 0;
  const size = () => {
    w = canvas.clientWidth; h = canvas.clientHeight; if (!w || !h) return; R.setSize(w, h, false); cam.aspect = w / h;
    street.layout(tall()); aim(Math.max(0, shift)); if (front !== 1e9) paint();
  };
  // the letters sit in the middle of the screen, the stops sit beside their road sign
  const aim = (k) => { shift = k; if (tall()) cam.setViewOffset(w, h, 0, h * .07 * k, w, h); else cam.setViewOffset(w, h, -w * .17 * k, -h * .02 * k, w, h); cam.updateProjectionMatrix(); };
  // measured against the stage, not the window: phone toolbars come and go
  const read = () => { const r = section.getBoundingClientRect(); want = clamp(-r.top / (r.height - canvas.clientHeight)); };
  const A = new THREE.Color(), B = new THREE.Color(), hex = (a, b, k) => A.set(a).lerp(B.set(b), k);
  const v3 = new THREE.Vector3(); let sky = '', tick = 0;
  function light(tgt, dist) {
    let i = 0; while (i < DAY.length - 2 && p > DAY[i + 1].at) i++;
    const a = DAY[i], b = DAY[i + 1], k = ease(clamp((p - a.at) / (b.at - a.at)));
    // only touch the page when the colour really moved: every change repaints the sky
    const top = hex(a.top, b.top, k).getHexString(), low = hex(a.low, b.low, k).getHexString(); scene.fog.color.copy(A); // fog is mixed in after the colours are encoded
    if (top + low !== sky) { sky = top + low; section.style.setProperty('--sky-top', `#${top}`); section.style.setProperty('--sky-low', `#${low}`); }
    sun.color.copy(hex(a.sun, b.sun, k)).convertSRGBToLinear(); amb.color.copy(hex(a.amb, b.amb, k)).convertSRGBToLinear(); sun.intensity = mix(a.s, b.s, k); amb.intensity = mix(a.a, b.a, k);
    const on = clamp((p - .74) / .1); poolMat.uniforms.on.value = on * (dist > 600 ? 2.4 : 1); town.setNight(on); lampMat.color.set(on > .4 ? 0xffe09a : 0xf4f5f5);
    sun.target.position.copy(tgt); sun.position.copy(tgt).add(v3.set(-.55, mix(a.h, b.h, k), .62).multiplyScalar(190));
    const d = Math.min(210, dist * .72), c = sun.shadow.camera; if (Math.abs(c.right - d) > 2) { c.left = c.bottom = -d; c.right = c.top = d; c.near = 10; c.far = 560; c.updateProjectionMatrix(); }
    scene.fog.near = dist + (small ? 90 : 160); scene.fog.far = dist * 2.2 + (small ? 330 : 520);
  }

  /* the camera: a spot beside each stop, and a place behind the bus in between */
  const eye = new THREE.Vector3(), tgt = new THREE.Vector3(), e2 = new THREE.Vector3(), a2 = new THREE.Vector3(), E = {}, Q = {};
  const orbit = (e, t, az, el, d) => e.set(Math.sin(az) * Math.cos(el), Math.sin(el), Math.cos(az) * Math.cos(el)).multiplyScalar(d).add(t);
  const flat = (v) => ({ y: 3, lat: 0, ...v, ...(tall() ? v.tall ?? { d: v.d * 1.75, el: v.el + 7 } : {}) });
  /** where a leg's view puts the eye and what it looks at */
  function spot(l, v, e, t) {
    if (l.id === 'end') { // the whole road home, seen from above
      if (tall()) { t.set(560, 0, -120); return orbit(e, t, 96 * RAD, 40 * RAD, 1500); } t.set(420, 0, -120); return orbit(e, t, 12 * RAD, 36 * RAD, 1040);
    }
    if (v.along) return chase(v.s, e, t); // looking down the road
    road(v.s, v.lat, Q); t.set(Q.x, v.y, Q.z); return orbit(e, t, Q.h + Math.PI + v.az * RAD, v.el * RAD, v.d);
  }
  const chase = (s, e, t) => { const u = tall(); road(s - (u ? 92 : 66), -1, Q); e.set(Q.x, u ? 40 : 25, Q.z); road(s + 12, 2, Q); t.set(Q.x, 2, Q.z); };
  const blend = (k) => { eye.lerp(e2, k); tgt.lerp(a2, k); };
  function paint() { const d = eye.distanceTo(tgt), far = d > 600; town.draw(cam, front, [], far ? 4000 : d + (small ? 190 : 330), far ? 0 : small ? Math.min(60, d * .5) : d * .7 + 30, { spot: tgt, eye, aim: tgt, crowd: far ? 0 : small ? d * .45 + 25 : d + 140 }); R.render(scene, cam); }

  function frame(now) {
    raf = 0; if (dead || !live) return; raf = requestAnimationFrame(frame);
    const dt = Math.min(.05, (now - last) / 1000 || .016); last = now; clock += dt;
    p += (want - p) * (1 - Math.exp(-dt * 7)); if (Math.abs(want - p) < 1e-5) p = want;
    // slow machine: fewer pixels first, then no shadows (before drawing, because a resize clears the canvas)
    if (slow < 2 && prev) { sum += now - prev; if (++n === 40) { if (sum / n > 24) { slow++; if (slow === 1) R.setPixelRatio(1); else { sun.castShadow = false; } size(); } sum = n = 0; } } prev = now;
    const s = at(p), l = LEGS[s.i], k = s.go, was = LEGS[s.i - 1], end = l.id === 'end';
    const mid = s.i ? 1 - (end ? ease(k) * (tall() ? 1 : .35) : 0) : k; if (Math.abs(mid - shift) > .001) aim(mid);
    if (!drag) yawTo *= Math.exp(-dt * (end ? .25 : 1.2)); yaw += (yawTo - yaw) * (1 - Math.exp(-dt * 9));

    const line = (tall() && l.tallLine) || l.line; let f = s.i ? (k < 1 ? mix(was.line[1], line[0], k) : mix(line[0], line[1], s.done)) : mix(line[0], line[1], s.done);
    // the bus drives in from the left when the page opens
    if (open < 1) { open = s.i ? 1 : Math.min(1, open + dt / 2.6); f = Math.min(f, mix(STREET.x0 - 34, f, 1 - (1 - open) ** 3)); }
    if (f !== front) { front = f; street.setFront(road(f).x); }

    let free = 1;
    if (!s.i) { const v = flat(l.view); v.s = Math.max((flat(l.from)).s - 8, front) - 4; spot(l, flat(l.from), eye, tgt); spot(l, v, e2, a2); blend(k); }
    else {
      const out = end ? 0 : ease(clamp(k / .34)), back = end ? ease(k) : ease(clamp((k - .66) / .34)), pv = flat(was.view); if (s.i === 1) pv.s = was.line[1] - 4;
      spot(was, pv, eye, tgt); if (!end) { chase(front, e2, a2); blend(out); } spot(l, flat(l.view), e2, a2); blend(back); free = end ? 1 : Math.max(1 - out, back);
    }
    const turn = (yaw + tilt * 3) * RAD * mix(.3, 1, free); eye.sub(tgt).applyAxisAngle(scene.up, turn).add(tgt);
    cam.position.copy(eye); cam.lookAt(tgt);

    road(front, 0, E); gate.position.set(E.x, .7, E.z); gate.rotation.y = E.h; veil.material.uniforms.a.value = mix(.12, .34, clamp((front + 128) / 60)); gate.visible = front > STREET.x0 - 30 && !end;
    hero.S = front - 6.6; road(hero.S, 5.8, Q); hero.x = Q.x; hero.z = Q.z; hero.r = Q.h;
    const d = eye.distanceTo(tgt); town.move(clock, front, d > 600 ? 0 : 420 + d); town.setFront(front); for (const b of buses) if (Math.abs(b.S - hero.S) < 17) b.edge = 0;
    light(tgt, d);
    R.shadowMap.needsUpdate = !small || slow > 0 && tick % 3 === 0 || !slow && tick % 2 === 0; tick++; // phones redraw the shadows every other frame
    paint();
    road(front, s.i ? (tall() ? 12 : -10) : 1, Q); v3.set(Q.x, 1, Q.z).project(cam);
    // on the road between two stops, the sign you just read stays up until you're nearly at the next one
    const i = s.i && k < .55 ? s.i - 1 : s.i, done = i < s.i ? 1 : s.done;
    onTick({ i, done, away: s.i > 0 || k > .12, p, line: gate.visible && v3.z < 1 && (s.i || !tall()) ? [(v3.x + 1) / 2 * w, (1 - v3.y) / 2 * h] : null, changed: i !== leg }); leg = i;
  }
  const wake = (on) => { live = on; prev = 0; if (on && !raf && !dead) { last = performance.now(); raf = requestAnimationFrame(frame); } };
  const io = new IntersectionObserver(([e]) => wake(e.isIntersecting)); io.observe(section);
  const ro = new ResizeObserver(() => { size(); read(); }); ro.observe(canvas);
  // drag sideways to look round; up and down still scrolls the page
  const down = (e) => { drag = { x: e.clientX, y: yawTo }; canvas.setPointerCapture(e.pointerId); };
  const move = (e) => { if (drag) yawTo = Math.max(-75, Math.min(75, drag.y - (e.clientX - drag.x) * .22)); else if (e.pointerType === 'mouse') tilt = e.clientX / innerWidth - .5; };
  const up = () => { drag = null; };
  canvas.addEventListener('pointerdown', down); canvas.addEventListener('pointermove', move); canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  addEventListener('scroll', read, { passive: true });
  if (typeof location !== 'undefined' && /tris/.test(location.hash)) window.RIDE = { get tris() { return R.info.render.triangles; }, get calls() { return R.info.render.calls; } };
  size(); read(); p = want; await town.ready;
  return () => { dead = true; cancelAnimationFrame(raf); io.disconnect(); ro.disconnect(); removeEventListener('scroll', read); canvas.removeEventListener('pointerdown', down); canvas.removeEventListener('pointermove', move); canvas.removeEventListener('pointerup', up); canvas.removeEventListener('pointercancel', up); scene.traverse((o) => { o.geometry?.dispose(); }); R.dispose(); };
}
