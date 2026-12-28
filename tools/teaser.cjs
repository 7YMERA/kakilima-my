// Films the two 3D pages for the home page, frame by frame. With the site running: node tools/teaser.cjs valley|builder OUT_DIR [STEP_FRAMES]
const { chromium } = require('playwright'), fs = require('fs');
const [what, out, every = 1] = process.argv.slice(2), FPS = 30;
const FILMS = {
  valley: { url: '3d/klang-valley?place=0&year=2026', secs: 12, cues: { 2.4: 'V.year = 1', 5.2: 'V.go(2)', 8.6: 'V.go(5)' }, always: 'V.engine.setCameraDelta({ yawDelta: .0011 })' },
  builder: { url: '3d/play', secs: 12, cues: Object.fromEntries([['bus: true, stops: 2', 1.6], ['moto: true, cars: 2', 3], ['bike: true', 4.2], ['wall: true, walk: 2.3', 5.4], ['zebra: 2, bridge: true', 6.6], ['lrt: true', 7.8]].map(([s, t]) => [t, `Object.assign(V.state, { ${s} }); V.show()`])), always: 'V.street.turn(-.0009, 0)' },
};
(async () => {
  const f = FILMS[what], br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage({ viewport: { width: 1280, height: 720 } });
  p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto(`${process.env.URL || 'http://127.0.0.1:3100/'}${f.url}`); await p.waitForSelector('body[data-ready]');
  await p.addStyleTag({ content: '.stage { inset: 0 !important; } .top, .panel, .tools, .numbers, #pins { display: none !important; }' });
  await p.waitForFunction(() => !document.querySelector('.stage').dataset.loading); await p.waitForTimeout(1500); fs.mkdirSync(out, { recursive: true });
  await p.evaluate(() => { window.V = window.VALLEY ?? window.BUILDER; window.VALLEY?.engine.setPaused(true); });
  const cues = Object.entries(f.cues).map(([t, js]) => [Math.round(t * FPS), js]), t0 = Date.now(); let k = 0;
  for (let i = 0; i < f.secs * FPS; i++) {
    const cue = cues.find(([n]) => n === i)?.[1] ?? '', shot = i % every === 0;
    const jpg = await p.evaluate(([js, shot]) => { new Function('V', js)(window.V); if (window.VALLEY) V.engine.draw(1 / 30); else V.street.draw(1 / 30); return shot && document.getElementById('cv').toDataURL('image/jpeg', .94); }, [`${cue};${f.always}`, shot]);
    if (shot) { fs.writeFileSync(`${out}/${String(i).padStart(4, '0')}.jpg`, Buffer.from(jpg.split(',')[1], 'base64')); k++; }
  }
  console.log(what, k, 'frames', Math.round((Date.now() - t0) / 1000), 's'); await br.close();
})();
