// node ride.cjs wide|tall shot...  films clean ride shots on a clock stepped by hand
// Needs the site running on port 3100 and OUT set to a work folder that has an f folder in it.
const {chromium}=require('playwright');const [sz,...want]=process.argv.slice(2),D=process.env.OUT+'/f/';
const e=x=>x*x*(3-2*x),SH={sweep:[132,k=>(sz=='wide'?.196:.152)*(.25*k+.75*Math.pow(k,1.5)),0],home:[124,k=>.232+.068*k,50],power:[124,k=>.822+.066*k,50],map:[124,k=>.918+.042*e(Math.min(1,k*1.15)),50]};
const V=sz=='wide'?{viewport:{width:1920,height:1080}}:{viewport:{width:720,height:1280},deviceScaleFactor:1.5};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const s of want){const p=await b.newPage(V);p.on('pageerror',x=>console.log(x.message));
await p.addInitScript(()=>{const raf=requestAnimationFrame.bind(window);let t=1000,q=[],id=1e6;window.__raf=raf;performance.now=()=>t;window.requestAnimationFrame=f=>{q.push([++id,f]);return id};const c=cancelAnimationFrame.bind(window);window.cancelAnimationFrame=i=>{q=q.filter(x=>x[0]!==i);c(i)};window.__step=ms=>{t+=ms;const r=q;q=[];r.forEach(x=>x[1](t));return r.length}});
// tall: keep the camera back, so the whole name stays in the picture while it lights up
if(sz!='wide'&&s=='sweep')await p.route('**/_next/static/**/*.js',async r=>{const x=await r.fetch();const b=await x.text();await r.fulfill({response:x,body:b.replace('x:-143,y:1,d:135,az:24','x:-168,y:20,d:182,az:10')})});
await p.goto('http://127.0.0.1:3100/',{waitUntil:'load'});await p.addStyleTag({content:'header,.ride-stage>:not(canvas){display:none!important}.ride-stage{margin-top:0!important}.ride-stage canvas{opacity:1!important;transition:none!important}html{scroll-behavior:auto!important}'});
for(let i=0;i<300;i++){if(await p.evaluate(()=>document.querySelector('.ride')?.dataset.state=='on'))break;await new Promise(r=>setTimeout(r,200))}
await p.evaluate(()=>document.fonts.ready);const [n,f,warm]=SH[s];
const go=async(v,subs)=>{await p.evaluate(f=>{const e=document.querySelector('.ride');scrollTo(0,e.offsetTop+f*(e.offsetHeight-innerHeight));return new Promise(r=>__raf(()=>__raf(r)))},v);let r;for(let j=0;j<subs;j++)r=await p.evaluate(()=>__step(1000/60));return r};
await go(f(0),0);await new Promise(r=>setTimeout(r,500));if(warm)await go(f(0),warm);const t0=Date.now();
for(let i=0;i<n;i++){const r=await go(f(i/(n-1)),2);await p.screenshot({path:D+`${s}-${sz}-${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:94});if(i%40==0)console.log(s,sz,i,r,Date.now()-t0)}
await p.close()}await b.close()})()
