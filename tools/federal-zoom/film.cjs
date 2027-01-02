// Films zoom.html frame by frame.  node tools/federal-zoom/film.cjs out.mp4 [seconds]   or   film.cjs still out.jpg 12
const { chromium } = require("playwright"), { spawn } = require("child_process"), fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, "../.."), FPS = 30;
(async () => {
  const still = process.argv[2] === "still", out = process.argv[still ? 3 : 2], secs = Number(process.argv[still ? 4 : 3] || 14);
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  p.on("pageerror", (e) => { console.error(e); process.exit(1); });
  await p.route("http://map.local/**", (r) => r.fulfill({ path: path.join(root, decodeURIComponent(new URL(r.request().url()).pathname)) }));
  await p.goto("http://map.local/tools/federal-zoom/zoom.html");
  await p.waitForSelector("body[data-ready]");
  console.log(JSON.stringify(await p.evaluate(() => facts)));
  const shot = (t) => p.evaluate((t) => (render(t), document.getElementById("c").toDataURL("image/jpeg", 0.95).split(",")[1]), t).then((s) => Buffer.from(s, "base64"));
  if (still) fs.writeFileSync(out, await shot(secs));
  else {
    const ff = spawn("ffmpeg", `-y -v error -f image2pipe -framerate ${FPS} -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart`.split(" ").concat(out), { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = 0; i < secs * FPS; i++) if (!ff.stdin.write(await shot(i / FPS))) await new Promise((r) => ff.stdin.once("drain", r));
    ff.stdin.end(); await new Promise((r, j) => ff.on("close", (c) => (c ? j(Error("ffmpeg " + c)) : r())));
  }
  await b.close();
})();
