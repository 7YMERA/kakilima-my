// Films camera moves through /3d/asia-jaya, one frame at a time. Build first (npx vite build), serve public/ and run:
//   node tools/asia-jaya/film.cjs http://127.0.0.1:5301 <shot> <out.mp4>
const { chromium } = require('playwright'), { spawn } = require('child_process');
// cam and aim are [x across, y up, s along the road], from -> to
const SHOTS = {
  jam: { plan: 'theirs', fov: 31, cam: [[-28, 33, -296], [-29, 31, -196]], aim: [[-26.5, 1, -268], [-26, 3, -167]] }, // straight down on the traffic: the stop was never built, so it stays out of frame
  theirs: { plan: 'theirs', fov: 20, cam: [[-62, 50, -450], [-46, 40, -372]], aim: [[0, 2, -150], [0, 3, -120]] },
  mine: { plan: 'mine', fov: 40, cam: [[-44, 42, -392], [-40, 30, -232]], aim: [[0, 0, -290], [-1, 4, -140]] },
};
const [, , base, name, out] = process.argv, shot = SHOTS[name], W = 1080, H = 900, FPS = 30, N = +(process.env.FRAMES || 300);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto(`${base}/3d/asia-jaya.html`); await p.waitForSelector('body[data-ready]', { timeout: 60000 });
  await p.addStyleTag({ content: 'body > *:not(.stage), .tools, .hint { display: none !important } .stage { inset: 0 !important }' });
  await p.evaluate((s) => { window.requestAnimationFrame = () => 0; dispatchEvent(new Event('resize')); ASIAJAYA.swap(s.plan, true); ASIAJAYA.clock = s.plan === 'mine' ? 22 : 0; ASIAJAYA.cam.fov = s.fov; ASIAJAYA.cam.updateProjectionMatrix(); }, shot);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i++) {
    const k = i / (N - 1), url = await p.evaluate(([s, k, dt]) => {
      const e = k * k * (3 - 2 * k) * .7 + k * .3, at = ([a, b]) => a.map((v, i) => v + (b[i] - v) * e), c = at(s.cam), t = at(s.aim), A = ASIAJAYA;
      A.cam.position.set(c[0], c[1], -c[2]); A.ctl.target.set(t[0], t[1], -t[2]); A.ctl.enableDamping = false; A.draw(dt); return document.getElementById('cv').toDataURL('image/jpeg', .94);
    }, [shot, k, i ? 1 / FPS : 0]);
    if (!ff.stdin.write(Buffer.from(url.split(',')[1], 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await b.close();
})();
