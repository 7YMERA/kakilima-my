// Playwright smoke test for the built site.
//   npm run build && node tools/smoke.mjs            (starts Next itself)
//   node tools/smoke.mjs --url https://host/         (test a deployed copy)
//   node tools/smoke.mjs --pages plan,3d/map         (subset of pages in the pages and keyboard suites)
//   node tools/smoke.mjs --only pages,dialogs         (subset of suites)
// Needs Playwright (preinstalled in Claude Code cloud sessions; otherwise `npm i -D playwright`).
// Exit code is the number of failed checks (0 = pass). SwiftShader has no GPU, so nothing here is timed.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { execSync, spawn } from 'node:child_process';

const args = process.argv.slice(2);
const arg = (k) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : null; };
const only = (arg('only') || '').split(',').filter(Boolean);
let base = arg('url');

async function loadPlaywright() {
  try { return await import('playwright'); } catch (_) { /* fall through */ }
  const root = execSync('npm root -g', { encoding: 'utf8' }).trim();
  return createRequire(path.join(root, 'x.js'))('playwright');
}
const pw = await loadPlaywright();
const chromium = pw.chromium || pw.default?.chromium;

// ── the built site, served by Next ─────────────────────────────────────────
let server = null;
if (!base) {
  if (!fs.existsSync('.next/BUILD_ID') || !fs.existsSync('public/3d/map.html')) { console.error('No build found: run `npm run build` first'); process.exit(2); }
  const port = Number(arg('port')) || 3000 + Math.floor(Math.random() * 5000);
  server = spawn(process.execPath, ['node_modules/next/dist/bin/next', 'start', '-p', String(port)], { stdio: 'ignore' });
  process.on('exit', () => server.kill());
  base = `http://127.0.0.1:${port}/`;
  for (let i = 0; i < 60; i++) { try { await fetch(base); break; } catch { await new Promise((r) => setTimeout(r, 250)); } }
}
if (!base.endsWith('/')) base += '/';

// ── tiny test harness ──────────────────────────────────────────────────────
let failed = 0, passed = 0;
const ok = (name, cond, detail = '') => {
  if (cond) { passed++; console.log(`  ok   ${name}`); }
  else { failed++; console.log(`  FAIL ${name}${detail ? ' : ' + detail : ''}`); }
};
const NOISE = /GL Driver Message|GPU stall|ReadPixels|Texture marked for update|fonts\.g(oogle|static)|Failed to load resource.*(font|ERR_)/i;

// one browser per page: software GL leaks memory fast and a shared browser can die mid-suite
const LAUNCH = { args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] };
async function open(url, { w = 1440, h = 900, reduce = true, wait = 5000 } = {}) {
  const browser = await chromium.launch(LAUNCH);
  const ctx = await browser.newContext({ viewport: { width: w, height: h }, reducedMotion: reduce ? 'reduce' : 'no-preference' });
  const page = await ctx.newPage();
  page.errs = []; page.bad = [];
  page.on('console', (m) => { if (m.type() === 'error' && !NOISE.test(m.text())) page.errs.push(m.text().slice(0, 160)); });
  page.on('pageerror', (e) => page.errs.push('PAGEERROR ' + e.message.slice(0, 160)));
  page.on('response', (r) => { if (r.status() >= 400 && r.url().startsWith(base)) page.bad.push(r.status() + ' ' + r.url().replace(base, '')); });
  await page.goto(base + url, { waitUntil: 'load' });
  await page.waitForTimeout(wait);
  page.close2 = async () => { await ctx.close().catch(() => {}); await browser.close().catch(() => {}); };
  return page;
}

// ── suites ─────────────────────────────────────────────────────────────────
const PAGES = arg('pages') ? arg('pages').split(',') : ['', 'jalan-kita', 'oku-safety', 'clean-energy', 'ideas', 'bring-back-brt', 'why-trains', 'tolls', 'who-decides', 'worth-it', 'nuclear-101', 'courtyard-flats', 'explore', 'people', 'early-days', 'trailer', 'about', '3d/map', '3d/drive', '3d/klang-valley', '3d/play', '3d/city.html', '3d/buses', '3d/brt', '3d/asia-jaya'];

async function suitePages() {
  for (const url of PAGES) for (const [w, h] of [[1440, 900], [390, 844]]) {
    console.log(`pages  ${url || '/'} @${w}`);
    const p = await open(url, { w, h, wait: 7000 });
    ok('no console or page errors', p.errs.length === 0, p.errs.slice(0, 3).join(' | '));
    ok('no 4xx/5xx on own assets', p.bad.length === 0, p.bad.slice(0, 3).join(' | '));
    const info = await p.evaluate(() => {
      const q = (s) => [...document.querySelectorAll(s)];
      const name = (e) => (e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.innerText || e.title || '').trim();
      return {
        scroll: document.documentElement.scrollWidth - innerWidth,
        h1: q('h1').length, main: q('main').length, lang: document.documentElement.lang,
        noAlt: q('img:not([alt])').length,
        title: document.title.length > 3,
        // visible controls only: collapsed drawers legitimately hide their text. Links in a closed <details> have no innerText, so read textContent
        unnamed: q('button,a[href]').filter((e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden' && !name(e) && !(e.closest('details:not([open])') && e.textContent.trim()) && !e.querySelector('img[alt]:not([alt=""])'); }).map((e) => e.outerHTML.slice(0, 80)),
        dups: (() => { const c = {}; q('[id]').forEach((e) => (c[e.id] = (c[e.id] || 0) + 1)); return Object.keys(c).filter((k) => c[k] > 1); })(),
      };
    });
    ok('no sideways scroll', info.scroll <= 1, `${info.scroll}px`);
    ok('one h1', info.h1 === 1, String(info.h1));
    ok('has <main>', info.main === 1, String(info.main));
    ok('lang + title', !!info.lang && info.title);
    ok('every img has alt', info.noAlt === 0, String(info.noAlt));
    ok('every visible button/link has a name', info.unnamed.length === 0, info.unnamed.slice(0, 2).join(' '));
    ok('no duplicate ids', info.dups.length === 0, info.dups.join(','));
    await p.close2();
  }
}

// Tab through the page: focus must keep moving and must be visible.
async function suiteKeyboard() {
  for (const url of PAGES) {
    console.log(`keyboard  ${url || '/'}`);
    const p = await open(url, { wait: 4000 });
    const seen = new Set(); let invisible = 0, stuck = 0, last = '';
    for (let i = 0; i < 45; i++) {
      await p.keyboard.press('Tab');
      const d = await p.evaluate(() => {
        const e = document.activeElement; if (!e || e === document.body) return null;
        const s = getComputedStyle(e);
        const sig = e.tagName + '#' + e.id + '.' + String(e.getAttribute("class")).slice(0, 30) + ':' + (e.textContent || e.getAttribute('aria-label') || '').slice(0, 20) + '@' + [...document.querySelectorAll('*')].indexOf(e);
        return { sig, ring: (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== 'none' };
      });
      if (!d) continue;
      if (d.sig === last) stuck++; else stuck = 0;
      last = d.sig; seen.add(d.sig); if (!d.ring) invisible++;
      if (stuck > 3) break;
    }
    const focusable = await p.evaluate(() => document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])').length);
    if (!focusable) { ok('no interactive controls (nothing to trap)', true); await p.close2(); continue; }
    ok('focus keeps moving (no keyboard trap)', (stuck <= 3 || focusable < 2) && seen.size >= Math.min(3, focusable), `distinct=${seen.size} stuck=${stuck}`);
    ok('focused controls show a ring', invisible <= 2, `${invisible} without`);
    await p.close2();
  }
}

// Popovers, dialogs: open, Escape closes, focus returns to the opener.
async function suiteDialogs() {
  const h = await open('', { wait: 2500 });
  console.log('dialogs  trailer');
  ok('trailer downloads nothing before the tap', await h.evaluate(() => !document.querySelector('.trailer-box video').src));
  await h.focus('.ride-trailer'); await h.keyboard.press('Enter'); await h.waitForTimeout(2500);
  const tr = await h.evaluate(() => { const v = document.querySelector('.trailer-box video'); return { open: v.closest('dialog').open, t: v.currentTime, muted: v.muted, wide: v.videoWidth, secs: Math.round(v.duration) }; });
  ok('trailer opens and plays with sound', tr.open && tr.t > 0 && !tr.muted && tr.wide > 0 && tr.secs === 38, JSON.stringify(tr));
  await h.keyboard.press('Escape'); await h.waitForTimeout(300);
  ok('Escape closes and stops the trailer', await h.evaluate(() => { const v = document.querySelector('.trailer-box video'); return !v.closest('dialog').open && v.paused; }));
  ok('focus returns to the trailer button', await h.evaluate(() => document.activeElement.classList.contains('ride-trailer')));
  await h.close2();
  // Real taps on a phone: whatever is under the finger has to be the button itself, with nothing lying on top of the 3D.
  const tapped = (p, sel) => p.evaluate((s) => { const e = document.querySelector(s), r = e.getBoundingClientRect(), t = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return e === t || e.contains(t); }, sel);
  const clear = (p) => p.evaluate(() => { const c = document.getElementById('stage').getBoundingClientRect(); return [...document.querySelectorAll('.panel, .numbers')].every((e) => { const r = e.getBoundingClientRect(); return r.top >= c.bottom - 1 || r.left >= c.right - 1 || r.right <= c.left + 1; }); });
  for (const [w, h] of [[1280, 800], [390, 740], [360, 600]]) {
    console.log(`dialogs  Klang Valley @${w}`);
    const p = await open('3d/klang-valley', { w, h, wait: 500, reduce: true }); await p.waitForSelector('body[data-ready]');
    ok('nothing covers the map', await clear(p));
    for (const b of ['#ride', '#next', '[data-mode=under]', '#in']) ok(`${b} can be tapped`, await tapped(p, b));
    await p.click('label:has([name=year][value="1"])'); ok('2036 changes the words and the link', p.url().includes('year=2036') && (await p.textContent('#text')).startsWith('Same valley'));
    await p.click('#next'); ok('next goes to Shah Alam', (await p.textContent('#title')).startsWith('Shah Alam'));
    if (w < 860) { await p.click('#fixes-btn'); ok('the fixes open', await p.isVisible('#tiles')); }
    await p.click('.tile'); ok('a fix switches off', (await p.getAttribute('.tile', 'aria-pressed')) === 'false' && await p.evaluate(() => !window.VALLEY.engine.getLayers().busLane));
    if (w < 860) await p.click('#fixes-btn');
    await p.click('#ride'); ok('the bus ride starts', (await p.textContent('#ride')) === 'Get off the bus'); await p.click('#ride'); ok('and stops', (await p.textContent('#ride')) === 'Ride the bus');
    await p.close2();
  }

  console.log('dialogs  home to KL map');
  const m = await open('3d/map', { wait: 3000, reduce: true });
  await m.click('#stops button:nth-child(1) >> nth=3'); await m.waitForTimeout(300);
  ok('a stop changes the card', (await m.textContent('#title')) === 'The main road', await m.textContent('#title'));
  const before = await m.textContent('#text');
  await m.focus('#flip'); await m.keyboard.press('Enter'); await m.waitForTimeout(300);
  ok('the year switch changes the words', (await m.textContent('#text')) !== before);
  ok('the year switch says 2036', (await m.getAttribute('[data-year="2036"]', 'aria-pressed')) === 'true');
  ok('the link keeps the stop and year', m.url().endsWith('?stop=road&year=2036'), m.url());
  await m.close2();

  console.log('dialogs  drive my bus');
  const d = await open('3d/drive', { wait: 500, reduce: true });
  await d.waitForSelector('body[data-ready]', { timeout: 40000 });
  await d.focus('#start'); await d.keyboard.press('Enter'); await d.waitForTimeout(300);
  ok('starting moves focus to Go', (await d.evaluate(() => document.activeElement.id)) === 'go');
  await d.keyboard.down('Space'); await d.evaluate(() => window.DRIVE.tick(2)); await d.keyboard.up('Space');
  ok('holding Space drives the bus', await d.evaluate(() => window.DRIVE.state.s > 17));
  await d.focus('#lane'); await d.keyboard.press('Enter'); await d.waitForTimeout(300);
  ok('the lane button turns the street to 2036', (await d.textContent('#year')) === '2036' && await d.evaluate(() => window.DRIVE.state.lane));
  await d.evaluate(() => { window.DRIVE.release(); window.DRIVE.at(72); window.DRIVE.tick(1); });
  ok('stopping at a stop offers to open the doors', (await d.textContent('#go')) === 'Open doors');
  await d.focus('#go'); await d.keyboard.press('Enter'); await d.evaluate(() => window.DRIVE.tick(18));
  ok('people get on and tap in', await d.evaluate(() => window.DRIVE.state.tapped === 5 && window.DRIVE.state.aboard === 5 && !window.DRIVE.state.doors));
  for (const v of ['Inside', 'Driver', 'Outside']) { await d.focus('#view'); await d.keyboard.press('Enter'); ok(`the view changes to ${v}`, (await d.textContent('#view-name')) === v); }
  await d.evaluate(() => { window.DRIVE.at(1499); window.DRIVE.tick(1); }); await d.focus('#go'); await d.keyboard.press('Enter'); await d.evaluate(() => window.DRIVE.tick(15));
  ok('arriving shows the result and moves focus there', (await d.textContent('#title')).startsWith('To KL in') && (await d.evaluate(() => document.activeElement.id)) === 'start');
  await d.close2();

  console.log('dialogs  BRT stop');
  const r = await open('3d/brt', { wait: 500, reduce: false });
  await r.waitForSelector('body[data-ready]', { timeout: 40000 });
  for (const [v, title] of [['crossing', 'Just walk across'], ['under', 'Go under the road'], ['bridge', 'Take the flyover']]) {
    await r.evaluate((v) => document.querySelector(`[value=${v}]`).click(), v);
    ok(`${v} shows its own step`, (await r.textContent('#title')) === title && await r.evaluate(() => !document.getElementById('catch').hidden));
    const end = await r.evaluate(() => { window.BRT.startWalk(); let n = 0; const seen = new Set(); while (window.BRT.tour && n++ < 2400) { seen.add(window.BRT.tour.step); window.BRT.draw(.05, false); } return { secs: n / 20, seen: [...seen].join() }; });
    ok(`the ${v} walk gets on the bus`, end.secs < 60 && end.seen.endsWith('3,4,5'), JSON.stringify(end));
  }
  ok('every step that makes a claim has a source', await r.evaluate(() => [0, 2, 3, 4, 5, 6].every((i) => { window.BRT.show(i); return !document.getElementById('src').hidden && /^https/.test(document.getElementById('src-link').href); })));
  await r.evaluate(() => window.BRT.startWalk()); await r.keyboard.press('Escape');
  ok('Escape stops the walk', await r.evaluate(() => !window.BRT.tour));
  await r.close2();

  console.log('dialogs  the cancelled stop');
  const j = await open('3d/asia-jaya', { w: 390, h: 740, wait: 500, reduce: true }); await j.waitForSelector('body[data-ready]', { timeout: 40000 });
  ok('it opens on the original', (await j.textContent('#title')) === 'The stop they drew' && await j.isHidden('#views-mine'));
  await j.click('label:has([value=mine])'); ok('my changes swap the buttons and the words', (await j.textContent('#title')) === 'Their stop, my changes' && await j.isHidden('#views-theirs') && j.url().endsWith('?plan=mine'));
  for (const [v, t] of [['bridge', 'Take the flyover'], ['crossing', 'Just walk across'], ['under', 'Go under the road']]) { await j.click(`label:has([value=${v}])`); ok(`${v} shows its own step`, (await j.textContent('#title')) === t); }
  await j.reload(); await j.waitForSelector('body[data-ready]'); ok('the link opens my changes', (await j.textContent('#title')) === 'Their stop, my changes');
  await j.close2();

  for (const [w, h] of [[1280, 800], [390, 740], [360, 600]]) {
    console.log(`dialogs  street builder @${w}`);
    const b = await open('3d/play', { w, h, wait: 500, reduce: true }); await b.waitForSelector('body[data-ready]');
    ok('nothing covers the street', await clear(b)); ok('no window in the way at the start', await tapped(b, '.tile'));
    const people = () => b.evaluate(() => +document.getElementById('n-people').textContent.replace(/,/g, '')), was = await people();
    await b.click('.tile >> nth=1'); ok('bus stops bring their bus lane', await b.evaluate(() => window.BUILDER.state.bus && window.BUILDER.state.stops === 2) && (await people()) > was);
    await b.click('label:has([value=charter])'); ok('my 2036 street fits in 36 metres', (await b.textContent('#room')) === 'All 36 m used', await b.textContent('#room'));
    await b.click('[data-add=cars][data-by="1"]'); ok('one lane too many says so', (await b.textContent('#room')).includes('too wide'));
    await b.click('#view'); ok('the view changes', (await b.textContent('#view-name')) === 'Street');
    const link = b.url(); await b.goto(link); await b.waitForSelector('body[data-ready]'); ok('the link keeps the street', (await b.textContent('#cars')) === '3' && await b.evaluate(() => window.BUILDER.state.bus));
    await b.close2();
  }
}

// Text over 3D or imagery: sample the real pixels behind each label.
// The 3D films start on their own when they are on screen, and stop when told to.
// Sound is on by default: it starts at the first thing the browser accepts, and never after the visitor turned it off.
async function suiteSound() {
  const state = (p) => p.evaluate(() => document.querySelector('[data-sound]').getAttribute('aria-pressed'));
  const until = (p, want) => p.waitForFunction((w) => document.querySelector('[data-sound]').getAttribute('aria-pressed') === w, want, { timeout: 4000 }).then(() => true, () => false);
  await Promise.all([['ideas', 'tap'], ['ideas', 'key'], ['', 'tap'], ['3d/drive', 'tap'], ['3d/map', 'key'], ['3d/play', 'tap'], ['3d/brt', 'tap']].map(async ([pg, how]) => {
    const p = await open(pg, { wait: 2500 }); const got = []; p.on('request', (r) => r.url().includes('/audio/') && got.push(r.url()));
    const before = await state(p);
    if (how === 'tap') await p.mouse.click(5, 300); else await p.keyboard.press('Shift');
    ok(`/${pg} sound starts at the first ${how}`, before === 'false' && await until(p, 'true'), `before=${before} after=${await state(p)}`);
    if (pg === 'ideas' && how === 'tap') {
      await p.waitForTimeout(800); ok('sound downloads its music', got.length === 5, String(got.length));
      await p.click('[data-sound]'); ok('the speaker turns it off', await until(p, 'false'));
      await p.reload(); await p.waitForTimeout(1500); await p.mouse.click(5, 300); await p.mouse.wheel(0, 300); await p.waitForTimeout(700);
      ok('it stays off after that', await state(p) === 'false');
      await p.click('[data-sound]'); ok('the speaker turns it on again', await until(p, 'true'));
    }
    await p.close2();
  }));
}

async function suiteFilms() {
  // The pilot has music, so it must wait for a press and then play with sound, whatever the motion setting.
  await Promise.all([[390, 844, true], [1280, 800, false]].map(async ([w, h, reduce]) => {
    const p = await open('bring-back-brt', { w, h, reduce, wait: 1500 }); const name = `pilot ${w}`, sel = 'video[src*=federal-pilot]';
    const got = []; p.on('request', (r) => r.url().includes('federal-pilot.mp4') && got.push(1));
    await p.locator(sel).scrollIntoViewIfNeeded(); await p.waitForTimeout(1500);
    ok(`${name} waits for a press`, !got.length && await p.$eval(sel, (v) => v.paused && !v.autoplay && v.controls));
    await p.focus(sel); await p.keyboard.press('Space');
    await p.waitForFunction((s) => document.querySelector(s).currentTime > 0.5, sel, { timeout: 25000 }).catch(() => {});
    const v = await p.$eval(sel, (v) => ({ t: v.currentTime, muted: v.muted, w: v.videoWidth, secs: Math.round(v.duration), err: v.error?.message }));
    ok(`${name} plays with sound`, v.t > 0.5 && !v.muted && v.w === 1280 && v.secs === 77, JSON.stringify(v));
    await p.close2();
  }));
  await Promise.all(['', 'courtyard-flats', 'bring-back-brt', 'why-trains', 'tolls'].flatMap((path) => [[390, 844], [1280, 800]].map(async ([w, h]) => {
    const name = `${path || 'home'} ${w}`;
    const p = await open(path, { w, h, reduce: false, wait: 500 });
    const film = () => p.evaluate(() => { const v = document.querySelector('.film video'); return { t: v.currentTime, paused: v.paused, w: v.videoWidth, wide: innerWidth > innerHeight }; });
    await p.evaluate(() => scrollTo(0, document.querySelector('.film').getBoundingClientRect().top + scrollY - 60));
    await p.waitForFunction(() => document.querySelector('.film video').currentTime > 0.5, null, { timeout: 25000 }).catch(() => {});
    const a = await film();
    ok(`${name} film plays by itself`, a.t > 0.5 && !a.paused, JSON.stringify(a));
    ok(`${name} film is HD and the right shape`, a.w === (a.wide ? 1920 : 1080), String(a.w));
    await p.click('.film-bar:nth-child(3)'); await p.waitForTimeout(600);
    ok(`${name} film jumps to a part`, await p.evaluate(() => document.querySelectorAll('.film-words li')[2].classList.contains('is-on')));
    await p.click('.film-words button[aria-label=Pause]'); await p.waitForTimeout(300);
    ok(`${name} film pauses`, (await film()).paused);
    await p.close2();
  })));
}
async function suiteContrastOver3D() {
  for (const url of ['3d/map?stop=station&year=2036', '3d/drive', '3d/city.html']) {
    console.log(`contrast  ${url}`);
    const p = await open(url, { wait: 8000 });
    // late buttons (Story mode) push the others along, so wait until nothing has moved for 2 seconds before measuring
    for (let last = '', same = 0, i = 0; same < 4 && i < 40; i++) {
      const now = await p.evaluate(() => [...document.querySelectorAll('button, a, h1, h2, p')].map((e) => { const r = e.getBoundingClientRect(); return `${Math.round(r.left)},${Math.round(r.top)}`; }).join(' '));
      same = now === last ? same + 1 : 0; last = now; await p.waitForTimeout(500);
    }
    const els = await p.evaluate(() => {
      const out = []; const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n; const seen = new Set();
      while ((n = w.nextNode())) {
        const t = n.textContent.trim(); if (!t) continue; const e = n.parentElement; if (seen.has(e)) continue; seen.add(e);
        const s = getComputedStyle(e); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) continue;
        const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2 || r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth) continue;
        const top = document.elementFromPoint(Math.min(innerWidth - 1, r.left + r.width / 2), Math.min(innerHeight - 1, r.top + r.height / 2)); if (!top || !(e === top || e.contains(top) || top.contains(e))) continue;
        // the box of the letters, not of the button around them: a button can hold an icon too
        const g = document.createRange(); g.selectNodeContents(n); const b = g.getBoundingClientRect(); if (b.width < 2 || b.height < 2) continue;
        out.push({ t: t.slice(0, 26), color: s.color.match(/[\d.]+/g).map(Number), r: [b.left, b.top, b.width, b.height], fs: parseFloat(s.fontSize), fw: +s.fontWeight });
      }
      return out;
    });
    // hide the glyphs so the screenshot shows only what is behind them
    await p.addStyleTag({ content: '*{color:transparent !important;text-shadow:none !important;-webkit-text-fill-color:transparent !important} svg{opacity:0 !important}' });
    await p.waitForTimeout(300);
    const b64 = (await p.screenshot({ type: 'png' })).toString('base64');
    const bad = await p.evaluate(async ({ b64, els }) => {
      const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
      const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0);
      const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
      const cr = (a, b) => { const p = lum(a), q = lum(b); return (Math.max(p, q) + 0.05) / (Math.min(p, q) + 0.05); };
      const res = [];
      for (const e of els) {
        let [l, t, w, h] = e.r; l += w * 0.15; t += h * 0.25; w *= 0.7; h *= 0.5;
        const d = x.getImageData(Math.max(0, Math.floor(l)), Math.max(0, Math.floor(t)), Math.max(1, Math.min(Math.floor(w), innerWidth - Math.floor(l))), Math.max(1, Math.min(Math.floor(h), innerHeight - Math.floor(t)))).data;
        const rs = []; for (let i = 0; i < d.length; i += 28) rs.push(cr(e.color.slice(0, 3), [d[i], d[i + 1], d[i + 2]]));
        rs.sort((a, b) => a - b); const worst = rs[Math.floor(rs.length * 0.15)] ?? 99;
        const need = e.fs >= 24 || (e.fs >= 18.66 && e.fw >= 700) ? 3 : 4.5;
        if (worst < need) res.push(`${e.t} ${worst.toFixed(2)}<${need}`);
      }
      return res;
    }, { b64, els });
    ok(`text over 3D/imagery meets AA (${els.length} labels)`, bad.length === 0, bad.slice(0, 4).join(' | '));
    await p.close2();
  }
}

// Every page must link to every other page, and every link inside the site must land somewhere real.
async function suiteLinks() {
  console.log('links');
  const browser = await chromium.launch(LAUNCH); const p = await (await browser.newContext()).newPage();
  const info = new Map(), files = new Set(), queue = ['/']; // files: downloads, which have to load but aren't pages
  while (queue.length) {
    const url = queue.shift(); if (info.has(url)) continue;
    const r = await p.goto(base.slice(0, -1) + url, { waitUntil: 'domcontentloaded' });
    if (url.startsWith('/3d/')) await p.waitForSelector('.sm-btn', { state: 'attached', timeout: 15000 }).catch(() => {});
    const d = await p.evaluate(() => ({ ids: [...document.querySelectorAll('[id]')].map((e) => e.id), links: [...document.querySelectorAll('a[href]')].filter((a) => a.origin === location.origin).map((a) => [a.pathname, decodeURIComponent(a.hash.slice(1))]), bare: [...document.querySelectorAll('a[target=_blank]')].filter((a) => !/noopener/.test(a.rel)).length }));
    info.set(url, { status: r.status(), end: new URL(p.url()).pathname, ...d });
    for (const [to] of d.links) if (/\.\w+$/.test(to)) files.add(to); else if (!info.has(to) && !queue.includes(to)) queue.push(to);
  }
  for (const u of files) { const r = await p.request.head(base.slice(0, -1) + u); ok(`${u} loads`, r.status() === 200, r.status()); }
  await browser.close();
  const all = [...info.keys()];
  for (const [url, d] of info) {
    const to = new Set(d.links.map((l) => l[0])), miss = all.filter((u) => u !== url && !to.has(u));
    ok(`${url} opens`, d.status === 200 && d.end === url, `${d.status} ${d.end}`);
    ok(`${url} reaches all ${all.length - 1} other pages`, miss.length === 0, miss.join(' '));
    const lost = [...new Set(d.links.filter(([u, h]) => h && !(info.get(u)?.ids.includes(h))).map((l) => l.join('#')))];
    ok(`${url} has no links to missing sections`, lost.length === 0, lost.join(' '));
  }
}

const SUITES = { links: suiteLinks, pages: suitePages, keyboard: suiteKeyboard, dialogs: suiteDialogs, sound: suiteSound, films: suiteFilms, contrast: suiteContrastOver3D };
for (const [name, fn] of Object.entries(SUITES)) {
  if (only.length && !only.includes(name)) continue;
  try { await fn(); } catch (e) { failed++; console.log(`  FAIL suite ${name} crashed: ${e.message.split('\n')[0]}`); }
}
server?.kill();
console.log(`\n${passed} passed, ${failed} failed`);
process.exit(Math.min(failed, 100));
