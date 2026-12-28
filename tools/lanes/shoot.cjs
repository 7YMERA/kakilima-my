// Films src/lanes/film.js frame by frame, or src/lanes/roads.js with FILM=toll or FILM=federal. Start `npx vite --config tools/lanes/vite.config.mjs` first, then: node tools/lanes/shoot.cjs wide|tall OUT_DIR [FROM_SECOND TO_SECOND] [STEP_SECONDS]
const { chromium } = require('playwright'), fs = require('fs');
const [kind, out, a = 0, b = 1e9, step = 1 / 30] = process.argv.slice(2), size = kind === 'tall' ? { width: 1080, height: 1800 } : { width: 1920, height: 1080 };
(async () => {
  const br = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await br.newPage({ viewport: size });
  p.on('console', (m) => console.log(m.text().slice(0, 300))); p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto('http://127.0.0.1:5199/tools/lanes/index.html' + (process.env.FILM ? '?film=' + process.env.FILM : '')); await p.waitForSelector('body[data-ready]', { timeout: 60000 }); fs.mkdirSync(out, { recursive: true });
  const T = await p.evaluate(() => window.LANES.T), n = Math.round(T / step), t0 = Date.now(); let k = 0;
  for (let i = Math.round(a / step); i <= Math.min(n, Math.round(b / step) - (b < T ? 1 : 0)); i++) {
    const [info, jpg] = await p.evaluate((t) => [window.LANES.to(t), window.LANES.shot(.95)], i * step); fs.writeFileSync(`${out}/${kind}-${String(i).padStart(4, '0')}.jpg`, Buffer.from(jpg.split(',')[1], 'base64')); k++;
    if (step > .5) console.log(JSON.stringify(info));
  }
  console.log(kind, k, 'frames', ((Date.now() - t0) / k).toFixed(0), 'ms each'); await br.close();
})();
