// Films camera moves through /3d/asia-jaya, one frame at a time. Build first (npx vite build), serve public/ and run:
//   node tools/asia-jaya/film.cjs http://127.0.0.1:5301 <shot> <out.mp4>
const { chromium } = require('playwright'), { spawn } = require('child_process');
// cam and aim are [x across, y up, s along the road], from -> to
const SHOTS = {
  jam: { plan: 'theirs', fov: 31, cam: [[-28, 33, -296], [-29, 31, -196]], aim: [[-26.5, 1, -268], [-26, 3, -167]] }, // straight down on the traffic: the stop was never built, so it stays out of frame
  theirs: { plan: 'theirs', fov: 20, cam: [[-62, 50, -450], [-46, 40, -372]], aim: [[0, 2, -150], [0, 3, -120]] },
  stop: { plan: 'theirs', fov: 44, cam: [[-10.5, 5.5, -226], [-10.5, 5.5, -190]], aim: [[0, -2.5, -207], [0, -2.5, -171]] },
  // these three add a train on a viaduct beside the highway, for the film only
  train: { plan: 'theirs', lrt: true, fov: 46, cam: [[-14, 15, -300], [-16, 15, -276]], aim: [[-36, 4, -252], [-36, 4, -230]] },
  trainjam: { plan: 'theirs', lrt: true, fov: 38, cam: [[-22, 30, -330], [-20, 27, -296]], aim: [[-30, 6, -240], [-29, 6, -206]] },
  trainwide: { plan: 'theirs', lrt: true, fov: 40, cam: [[14, 30, -350], [8, 34, -322]], aim: [[-16, 4, -230], [-16, 4, -200]] },
  mine: { plan: 'mine', fov: 40, cam: [[-44, 42, -392], [-40, 30, -232]], aim: [[0, 0, -290], [-1, 4, -140]] },
};
const [, , base, name, out] = process.argv, shot = SHOTS[name], W = 1080, H = +(process.env.H || 900), FPS = 30, N = +(process.env.FRAMES || 300);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto(`${base}/3d/asia-jaya.html`); await p.waitForSelector('body[data-ready]', { timeout: 60000 });
  await p.addStyleTag({ content: 'body > *:not(.stage), .tools, .hint { display: none !important } .stage { inset: 0 !important }' });
  await p.evaluate((s) => { window.requestAnimationFrame = () => 0; dispatchEvent(new Event('resize')); ASIAJAYA.swap(s.plan, true); ASIAJAYA.clock = s.plan === 'mine' ? 22 : 0; ASIAJAYA.cam.fov = s.fov; ASIAJAYA.cam.updateProjectionMatrix(); }, shot);
  if (shot.lrt) await p.evaluate(() => {
    const { scene, THREE } = ASIAJAYA, g = new THREE.Group(), X = -37, Y = 11, box = (c, w, h, d, x, y, s, to = g) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshLambertMaterial({ color: new THREE.Color(c).convertSRGBToLinear() })); m.position.set(x, y, -s); to.add(m); return m; };
    box('#cfcabb', 9.4, 1.2, 1300, X, Y - .6, 190); for (const e of [-4.6, 4.6]) box('#e4dfd0', .3, 1, 1300, X + e, Y + .5, 190);
    for (let s = -440; s < 800; s += 32) { box('#bdb8aa', 1.9, Y - 1, 1.9, X, (Y - 1) / 2, s); box('#bdb8aa', 7, 1, 2.2, X, Y - 1.6, s); }
    window.TRAINS = []; for (const d of [1, -1]) for (let i = 0; i < 6; i++) { const t = new THREE.Group(); for (let c = 0; c < 4; c++) { const s = c * 17.4;
      box('#f2f4f5', 2.8, 3.2, 16.8, 0, 1.9, s, t); box('#0b55c4', 2.84, .5, 16.84, 0, .75, s, t); box('#8b949b', 2.3, .3, 15, 0, 3.6, s, t); for (let w = -3; w <= 3; w++) box('#26323c', 2.88, 1.1, 1.7, 0, 2.3, s + w * 2.3, t); for (const e of [-8.42, 8.42]) box('#26323c', 2.2, 1.3, .1, 0, 2.3, s + e, t); }
      t.position.set(X + d * 2.1, Y, 0); g.add(t); TRAINS.push({ t, d, at: i * 190 + (d > 0 ? 70 : 20) }); }
    window.LRT = (s) => { for (const o of TRAINS) { const u = (o.at + 15 * s) % 1140; o.t.position.z = -(o.d > 0 ? u - 480 : 660 - u); } }; scene.add(g);
  });
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i++) {
    const k = i / (N - 1), url = await p.evaluate(([s, k, dt, n]) => {
      const e = k * k * (3 - 2 * k) * .7 + k * .3, at = ([a, b]) => a.map((v, i) => v + (b[i] - v) * e), c = at(s.cam), t = at(s.aim), A = ASIAJAYA;
      A.cam.position.set(c[0], c[1], -c[2]); A.ctl.target.set(t[0], t[1], -t[2]); A.ctl.enableDamping = false; if (window.LRT) LRT(n / 30); A.draw(dt); return document.getElementById('cv').toDataURL('image/jpeg', .94);
    }, [shot, k, i ? 1 / FPS : 0, i]);
    if (!ff.stdin.write(Buffer.from(url.split(',')[1], 'base64'))) await new Promise((r) => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await b.close();
})();
