const {chromium}=require('playwright');const [sz,...want]=process.argv.slice(2),J="document.getElementById('start').click();",D0=process.env.OUT+'/f/';
// Needs the site running on port 3100 and OUT set to a work folder that has an f folder in it.
const SC={jam:[J+"D.press();D.tick(6,false)",124],jamseat:[J+"D.look('seat');D.at(150);D.press();D.tick(5,false)",64],lane:[J+"D.own();D.tick(20,false);D.at(560);D.press();D.tick(2.5,false)",64],seat:[J+"D.own();D.tick(30,false);D.look('seat');D.at(1112);D.press();D.tick(2.5,false)",64],tap:[J+"D.own();D.tick(20,false);D.release();D.at(690);D.tick(1,false);D.look('in');D.press();D.tick(4.9,false)",64]};
const V=sz=='wide'?{viewport:{width:1920,height:1080}}:{viewport:{width:720,height:1280},deviceScaleFactor:1.5};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const k of want){const p=await b.newPage(V);await p.goto('http://localhost:3100/3d/drive');await p.waitForSelector('body[data-ready]',{timeout:60000});
await p.addStyleTag({content:'body>:not(#cv){display:none!important}#cv{height:100%!important}'});await p.evaluate(c=>{const D=window.DRIVE;eval(c)},SC[k][0]);
for(let i=0;i<SC[k][1];i++){await p.evaluate(()=>window.DRIVE.tick(1/30));await p.screenshot({path:D0+`${k}-${sz}-${String(i).padStart(3,'0')}.jpg`,quality:94,type:'jpeg'})}console.log(k,sz,JSON.stringify(await p.evaluate(()=>window.DRIVE.state)));await p.close()}await b.close()})()
