// Films the moving map. Serve the repo root and run: node tools/brt-map/film.cjs http://127.0.0.1:5302 plan|both out.mp4
const { chromium } = require('playwright'), { spawn } = require('child_process');
const [, , base, v, out] = process.argv, N = +(process.env.FRAMES || 300);
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1000 } }); p.on('pageerror', (e) => console.log(e.message));
  await p.goto(`${base}/tools/brt-map/map.html?v=${v}`); await p.waitForSelector('body[data-ready]', { timeout: 20000 });
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '20', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i++) { await p.evaluate((t) => at(t), i / 30); ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 94 })); }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await b.close();
})();
