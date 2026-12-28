// The street builder (play.html): 36 metres to share out, and what each choice does.
import { createStreetStudio3D, computeLayout, WIDTHS } from '../play3d.js';
import { PRESETS, evaluateStreet } from './street-model.js';
import { mountSoundButton, sound } from '../sound.js';

const $ = (id) => document.getElementById(id), q = new URLSearchParams(location.search);
// key, label, and the lane it can't do without
const TILES = [['bus', 'Bus lane'], ['stops', 'Bus stops', 'bus'], ['moto', 'Motorbike lane'], ['bike', 'Bike lane'], ['zebra', 'Raised crossings'], ['bridge', 'Bridge with lifts'], ['wall', 'Green noise wall'], ['tunnel', 'Motorbike tunnel', 'moto'], ['bikepark', 'Bike parking', 'bike'], ['lrt', 'LRT overhead']];
const COLOURS = { cars: '#6b7682', wall: '#7dbb6a', bus: '#0b55c4', moto: '#ffc02e', bike: '#0e7c59', walk: '#d8b98a' };
const VIEWS = [['elevated', 'Above'], ['street', 'Street'], ['ride-bus', 'On the bus'], ['top', 'Straight down']];
const HOW_MANY = { stops: 2, zebra: 2 };

const s = { ...(PRESETS[q.get('preset')] ?? PRESETS.federal), festive: 'none', tod: q.get('tod') === 'night' ? 'night' : 'noon', rain: q.get('rain') === '1' };
if (q.has('cars')) s.cars = Math.max(1, Math.min(4, parseInt(q.get('cars'), 10) || s.cars));
if (q.has('walk')) s.walk = Math.max(1.5, Math.min(6, +q.get('walk') || s.walk));
for (const [k] of TILES) if (q.has(k)) s[k] = HOW_MANY[k] ? Math.max(0, Math.min(k === 'zebra' ? 3 : 2, +q.get(k) || 0)) : /^(1|true)$/.test(q.get(k));
let view = 0, told = '';

const street = createStreetStudio3D($('cv'), s); if (!street) { $('lost').hidden = false; document.querySelector('.tools').hidden = true; }
const today = evaluateStreet(PRESETS.federal).totalPph;
const tiles = TILES.map(([k, label, needs]) => {
  const b = document.createElement('button'); b.type = 'button'; b.className = 'tile'; b.textContent = label; $('tiles').append(b);
  b.onclick = () => {
    const v = !s[k]; s[k] = HOW_MANY[k] ? (v ? HOW_MANY[k] : 0) : v;
    if (v && needs) s[needs] = true;
    if (!v) for (const [other, , n] of TILES) if (n === k) s[other] = HOW_MANY[other] ? 0 : false;
    if (v) sound.cue('lane'); fit(); show();
  };
  return [b, k];
});

/** Anything new takes its space from the cars, down to one lane each way. */
function fit() { let n = 0; while (computeLayout(s).overTotal > .05 && s.cars > 1) { s.cars--; n++; } told = n ? `That took ${n === 1 ? 'a car lane' : `${n} car lanes`} each way.` : ''; }
const same = (p) => ['cars', 'walk', ...TILES.map(([k]) => k)].every((k) => Number(p[k]) === Number(s[k]));

function words(ev) {
  const L = ev.layout;
  if (L.overTotal > .05) return 'Too wide. You’re building over the shops’ kaki lima.';
  if (told) return told;
  if (!s.bus) return s.cars >= 4 ? 'More lanes, more cars. The bus is still stuck.' : 'The bus is stuck behind every car.';
  if (s.moto && s.walk >= 2) return `${(ev.totalPph / today).toFixed(1)} times as many people as today.`;
  return s.moto ? 'Now give people more room to walk.' : 'The bus gets through. What about motorbikes?';
}
function show() {
  const ev = evaluateStreet(s), L = ev.layout, w = { cars: L.cars * WIDTHS.car, wall: L.wall && WIDTHS.wall, bus: L.bus && WIDTHS.bus, moto: L.moto && WIDTHS.moto, bike: L.bike && WIDTHS.bike, walk: L.walk };
  const all = Math.max(18, L.usedTotal / 2); $('bar').innerHTML = Object.keys(w).filter((k) => w[k]).map((k) => `<i style="width:${(w[k] / all) * 100}%;background:${COLOURS[k]}"></i>`).join('');
  const over = L.overTotal > .05; $('fit').classList.toggle('over', over); $('room').textContent = over ? `${L.overTotal.toFixed(1)} m too wide` : L.remainingTotal > .2 ? `${L.remainingTotal.toFixed(1)} m left` : 'All 36 m used';
  $('say').textContent = words(ev); told = '';
  $('cars').textContent = s.cars; $('walk').textContent = `${s.walk.toFixed(1)} m`;
  for (const b of document.querySelectorAll('[data-add]')) { const k = b.dataset.add, up = b.dataset.by > 0; b.disabled = k === 'cars' ? (up ? s.cars >= 4 : s.cars <= 1) : up ? s.walk >= 6 : s.walk <= 1.5; }
  tiles.forEach(([b, k]) => b.setAttribute('aria-pressed', String(!!s[k])));
  for (const r of document.querySelectorAll('[name=start]')) r.checked = same(PRESETS[r.value]);
  $('n-people').textContent = (Math.round(ev.totalPph / 100) * 100).toLocaleString('en'); $('n-bus').textContent = s.bus ? `about ${ev.busMin}` : '60 to 90'; $('n-noise').textContent = `about ${ev.noiseDb}`;
  $('rain').setAttribute('aria-pressed', String(!!s.rain)); $('night').setAttribute('aria-pressed', String(s.tod === 'night')); $('view-name').textContent = VIEWS[view][1];
  street?.setConfig(s); sound.mood({ band: s.bus ? 1 : .3, jam: s.bus ? .1 : .7, day: s.tod === 'night' ? .1 : s.walk >= 2 ? .8 : .3, night: s.tod === 'night' ? 1 : 0 });
  const u = new URLSearchParams({ cars: s.cars, walk: s.walk.toFixed(2) }); for (const [k] of TILES) u.set(k, Number(s[k])); if (s.rain) u.set('rain', 1); if (s.tod === 'night') u.set('tod', 'night');
  history.replaceState(null, '', `${location.pathname}?${u}`);
}

for (const b of document.querySelectorAll('[data-add]')) b.onclick = () => { const k = b.dataset.add, by = +b.dataset.by; if (k === 'cars') s.cars += by; else { s.walk = Math.max(1.5, Math.min(6, Math.round((s.walk + by * .5) * 2) / 2)); if (by > 0) fit(); } show(); };
for (const r of document.querySelectorAll('[name=start]')) r.onchange = () => { Object.assign(s, PRESETS[r.value], { rain: s.rain }); show(); };
$('rain').onclick = () => { s.rain = !s.rain; show(); }; $('night').onclick = () => { s.tod = s.tod === 'night' ? 'noon' : 'night'; show(); };
$('view').onclick = () => { view = (view + 1) % VIEWS.length; street.setView(VIEWS[view][0]); $('view-name').textContent = VIEWS[view][1]; };
$('in').onclick = () => street.zoom(.8); $('out').onclick = () => street.zoom(1.25);
$('cv').addEventListener('keydown', (e) => { const a = { ArrowLeft: [-.12, 0], ArrowRight: [.12, 0], ArrowUp: [0, .08], ArrowDown: [0, -.08] }[e.key]; if (a) { e.preventDefault(); street.turn(...a); } else if (e.key === '+' || e.key === '=') street.zoom(.85); else if (e.key === '-') street.zoom(1.18); });
$('share').onclick = async () => {
  const say = (t) => { $('share').textContent = t; setTimeout(() => { $('share').textContent = 'Share my street'; }, 2500); };
  if (navigator.share && matchMedia('(pointer: coarse)').matches) { try { await navigator.share({ title: 'The street I built', url: location.href }); } catch { /* closed without sharing */ } return; }
  try { await navigator.clipboard.writeText(location.href); say('Link copied'); } catch { say('Copy the link at the top'); }
};
mountSoundButton($('sound')); window.BUILDER = { street, state: s, show }; show(); document.body.dataset.ready = '1';
