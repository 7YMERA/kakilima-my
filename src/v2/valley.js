// The Klang Valley map (klang-valley.html): two years, five places, nine fixes.
import { createKlangValleyEngine } from './engine.js';
import { DISTRICT_VIEWS } from './klangValley.js';
import { mountSoundButton, sound } from '../sound.js';

const $ = (id) => document.getElementById(id);
// `pin` is where the number stands on the map; `now` and `next` are the words for 2026 and 2036.
const PLACES = [
  { id: 'overview', title: 'The whole valley', now: 'From my side of Shah Alam to the KL skyline. Pick a number to fly there, then switch the year.', next: 'Same valley, ten years on. The highway stays. Buses, motorbikes, bikes and people get their own space.', more: ['Read the plan', '/jalan-kita'] },
  { id: 'section-13', title: 'Section 13, Shah Alam', now: 'My morning starts here. The bus sits in the same jam as every car, beside a huge car park that’s mostly empty.', next: 'Slow home streets, bike lanes and a bus lane. The parking gets stacked, so the rest is a park, futsal and a pasar malam.', more: ['Watch the car park change', '/#carpark'] },
  { id: 'subang-pj', title: 'Subang and PJ', now: 'The Federal Highway. Buses wait behind cars, and motorbikes squeeze along the edge.', next: 'The highway stays open. Buses get a blue lane, motorbikes get their own, and the shops keep their kaki lima.', more: ['Why I want the BRT back', '/bring-back-brt'] },
  { id: 'midvalley-okr', title: 'Old Klang Road', now: 'I’ve waited for buses right beside this road. One wrong step and you’re on the highway.', next: 'A stop with a railing and a roof that works in the rain, a low bridge with lifts, and a park by the river.', more: ['How everyone gets across', '/oku-safety'] },
  { id: 'kl-sentral', title: 'KL Sentral', now: 'Too many stations drop you beside ramps and car parks, so people drive to the train.', next: 'Homes, clinics and shops a shaded ten minute walk away. Turn on Underground to see the trains below.', more: ['A city around every station', '/jalan-kita#goal-2'] },
  { id: 'klcc-skyline', title: 'KL city centre', now: 'Big towers, but crossing town still feels easier by car.', next: 'Walk, bike, bus and train all join up, so you can leave the car at home.', more: ['Drive my bus to KL', '/3d/drive'] },
];
const FIXES = [['busLane', 'Bus lanes', 2], ['motoLane', 'Motorbike lanes', 2], ['stops', 'Covered bus stops', 3], ['bridges', 'Bridges with lifts', 3], ['safeCrossing', 'Slow, safe streets', 1], ['sharedParks', 'Parks from car parks', 1], ['stationCity', 'Homes at stations', 4], ['greenHighway', 'Greener highways', 3], ['dreamTransit', 'Underground trains', 4]];

const cv = $('cv'), engine = createKlangValleyEngine(cv), q = new URLSearchParams(location.search);
let at = Math.max(0, Math.min(5, +q.get('place') || 0)), year = q.get('year') === '2036' ? 1 : 0, riding = false;
const mode = { rain: false, night: false, under: false }, on = Object.fromEntries(FIXES.map(([k]) => [k, true]));

if (!engine) { const p = document.createElement('p'); p.className = 'lost'; p.textContent = 'The 3D map didn’t start on this device. The words still work.'; $('stage').append(p); document.querySelector('.tools').hidden = $('ride').hidden = true; }

const pins = PLACES.slice(1).map((p, i) => {
  const b = document.createElement('button'), v = DISTRICT_VIEWS[p.id]; b.type = 'button'; b.className = 'pin'; b.innerHTML = `<b>${i + 1}</b>`; b.setAttribute('aria-label', p.title); b.onclick = () => go(i + 1); $('pins').append(b);
  return { b, x: v.x, y: 13, z: v.z };
});
const tiles = FIXES.map(([k, label, place]) => {
  const b = document.createElement('button'); b.type = 'button'; b.className = 'tile'; b.textContent = label; $('tiles').append(b);
  b.onclick = () => { on[k] = !on[k]; if (on[k]) sound.cue('lane'); if (!year) { on[k] = true; year = 1; } engine?.setLayers(on); go(place, false); };
  return [b, k];
});

function show() {
  const p = PLACES[at]; $('title').textContent = p.title; $('text').textContent = year ? p.next : p.now; $('more').textContent = p.more[0]; $('more').href = p.more[1];
  document.querySelector(`[name=year][value="${year}"]`).checked = true;
  pins.forEach(({ b }, i) => b.setAttribute('aria-current', String(i + 1 === at))); $('pins').hidden = riding;
  tiles.forEach(([b, k]) => b.setAttribute('aria-pressed', String(!!year && on[k])));
  $('ride').textContent = riding ? 'Get off the bus' : 'Ride the bus'; $('ride').setAttribute('aria-pressed', String(riding));
  for (const b of document.querySelectorAll('[data-mode]')) b.setAttribute('aria-pressed', String(mode[b.dataset.mode]));
  sound.mood({ band: year ? 1 : .3, jam: year ? .1 : .7, day: mode.night ? .1 : year ? .7 : .2, night: mode.night ? 1 : 0 });
  history.replaceState(null, '', `${location.pathname}?place=${at}&year=${year ? 2036 : 2026}`);
}
function go(i, instant) { at = (i + PLACES.length) % PLACES.length; riding = false; engine?.setYear(year); engine?.flyToDistrict(PLACES[at].id, { instant }); show(); }

$('prev').onclick = () => go(at - 1); $('next').onclick = () => go(at + 1);
for (const r of document.querySelectorAll('[name=year]')) r.onchange = () => { year = +r.value; engine?.setYear(year); if (year) sound.cue('arrive'); show(); };
for (const b of document.querySelectorAll('[data-mode]')) b.onclick = () => { const k = b.dataset.mode; mode[k] = !mode[k]; if (k === 'rain') engine.setRain(mode.rain); if (k === 'night') engine.setTimeOfDay(mode.night ? 'night' : 'midday'); if (k === 'under') engine.setXray(mode.under); show(); };
$('ride').onclick = () => { if (riding) return go(at); riding = true; engine.setView('ride-bus'); sound.cue('board'); show(); };
$('fixes-btn').onclick = () => { const f = document.body.classList.toggle('fixing'); $('fixes-btn').textContent = f ? 'Back to the places' : 'Try my fixes'; $('fixes-btn').setAttribute('aria-expanded', String(f)); };

/* ── moving the map: one finger or the mouse slides it, two fingers pinch and turn ── */
const move = (d) => { if (riding) { riding = false; show(); } engine.setCameraDelta(d); };
if (engine) {
  const down = new Map(); let gap = 0, turn = 0;
  const pair = () => { const [a, b] = [...down.values()]; return [Math.hypot(a.x - b.x, a.y - b.y), Math.atan2(b.y - a.y, b.x - a.x)]; };
  cv.addEventListener('contextmenu', (e) => e.preventDefault());
  cv.addEventListener('pointerdown', (e) => { cv.setPointerCapture(e.pointerId); down.set(e.pointerId, { x: e.clientX, y: e.clientY }); if (down.size === 2) [gap, turn] = pair(); });
  cv.addEventListener('pointermove', (e) => {
    const was = down.get(e.pointerId); if (!was) return; const dx = e.clientX - was.x, dy = e.clientY - was.y; down.set(e.pointerId, { x: e.clientX, y: e.clientY });
    if (down.size === 2) { const [g, t] = pair(); let dt = t - turn; if (dt > Math.PI) dt -= 2 * Math.PI; if (dt < -Math.PI) dt += 2 * Math.PI; move({ zoomDelta: (gap - g) * .7, yawDelta: dt }); gap = g; turn = t; }
    else if (down.size === 1) move(e.shiftKey || e.buttons & 2 ? { yawDelta: -dx * .005, pitchDelta: dy * .004 } : { panX: -dx * .9, panZ: -dy * .9 });
  });
  for (const t of ['pointerup', 'pointercancel']) cv.addEventListener(t, (e) => down.delete(e.pointerId));
  cv.addEventListener('wheel', (e) => { e.preventDefault(); move({ zoomDelta: e.deltaY * .16 }); }, { passive: false });
  const KEYS = { ArrowLeft: { panX: -40 }, ArrowRight: { panX: 40 }, ArrowUp: { panZ: -40 }, ArrowDown: { panZ: 40 }, '+': { zoomDelta: -25 }, '=': { zoomDelta: -25 }, '-': { zoomDelta: 25 }, '[': { yawDelta: -.15 }, ']': { yawDelta: .15 } };
  cv.addEventListener('keydown', (e) => { if (KEYS[e.key]) { e.preventDefault(); move(KEYS[e.key]); } });
  $('in').onclick = () => move({ zoomDelta: -30 }); $('out').onclick = () => move({ zoomDelta: 30 });
  engine.onFrame(() => { if (!riding) for (const { b, x, y, z } of pins) { const p = engine.project(x, y, z); b.hidden = !p; if (p) b.style.transform = `translate(${p.x}px, ${p.y}px)`; } });
}
mountSoundButton($('sound'));
window.VALLEY = { go, engine, set year(v) { year = v; engine.setYear(v); show(); } };
engine?.setYear(year); go(at, true); document.body.dataset.ready = '1';
// The offline page for people who added the map to their home screen.
if ('serviceWorker' in navigator && window.isSecureContext) navigator.serviceWorker.register('./sw.js').catch(() => {});
