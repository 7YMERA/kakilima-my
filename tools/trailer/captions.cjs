// OUT=folder node captions.cjs : the words of the trailer as see-through pictures, wide and tall
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const N=path.join(__dirname,'../../node_modules/@fontsource-variable/');
const f=(p)=>'data:font/woff2;base64,'+fs.readFileSync(N+p).toString('base64');
const T={ask:['ask','what if i were to have power to change my country in 10 years?'],ask2:['ask','what would i do?'],wel:['wel','welcome to my manifesto'],
home:['sign','Sidewalks that<br>stay level'],park:['sign','Car parks you’d<br>hang out in'],flats:['sign','Homes around<br>a garden'],bus:['sign','A lane for<br>every bus'],power:['sign','Clean power<br>to run it all'],
slogan:['slogan','Lintas dengan selamat dan tak harapkan nasib.'],end:['end','']};
const css=(t)=>`@font-face{font-family:O;src:url(${f('overpass/files/overpass-latin-wght-normal.woff2')});font-weight:100 900}
*{margin:0;box-sizing:border-box}body{width:${t?1080:1920}px;height:${t?1920:1080}px;font-family:O;position:relative;overflow:hidden;color:#fff}p{text-wrap:balance}
.ask{position:absolute;left:${t?80:120}px;${t?'top:330px':'top:110px'};width:${t?920:1500}px;font-weight:850;font-size:${t?96:104}px;line-height:1.04;letter-spacing:-.03em;text-shadow:0 3px 28px rgb(0 0 0/.75),0 0 4px rgb(0 0 0/.5)}
.wel{position:absolute;inset:${t?'330px 60px auto':'120px 100px auto'};text-align:center;color:#14191f;font-weight:900;font-size:${t?108:118}px;line-height:1;letter-spacing:-.04em}
.sign{position:absolute;left:${t?60:90}px;${t?'top:270px':'bottom:90px'};width:max-content;padding:${t?'44px 50px 34px':'40px 52px 30px'};border-radius:26px;background:#0b4fc4;outline:7px solid #fff;outline-offset:-15px;font-weight:850;font-size:${t?88:84}px;line-height:1.02;letter-spacing:-.025em}
.slogan{position:absolute;inset:0;padding:${t?'290px 60px':'100px 120px'};background:linear-gradient(rgb(8 14 30/.86),rgb(8 14 30/${t?.8:.55}) 34%,transparent 62%);font-weight:900;font-size:${t?116:128}px;line-height:.98;letter-spacing:-.04em;text-shadow:0 4px 34px rgb(8 16 34/.8)}
.end{position:absolute;inset:0;background:#ffc02e;color:#14191f;display:flex;flex-direction:column;justify-content:center;padding:${t?'0 80px 120px':'0 140px'}}
.end b{font-weight:900;font-size:${t?218:330}px;line-height:.9;letter-spacing:-.055em}.end p{margin-top:${t?40:34}px;font-weight:750;font-size:${t?62:66}px;line-height:1.12;letter-spacing:-.02em;max-width:${t?800:1500}px}
.end i{align-self:start;margin-top:${t?70:56}px;padding:${t?'34px 42px 24px':'34px 48px 24px'};border-radius:22px;background:#0b4fc4;color:#fff;outline:6px solid #fff;outline-offset:-13px;font:800 ${t?58:68}px/1.1 O;letter-spacing:-.01em}`;
(async()=>{const b=await chromium.launch();for(const t of [0,1]){const p=await b.newPage({viewport:t?{width:1080,height:1920}:{width:1920,height:1080}});
for(const [k,[c,s]] of Object.entries(T)){await p.setContent(`<style>${css(t)}</style><div class="${c}">${c=='end'?'<b>KakiLima</b><p>My ideas for safer streets in Malaysia.</p><i>kakilima-my.vercel.app</i>':`<p>${s}</p>`}</div>`);await p.evaluate(()=>document.fonts.load('900 20px O').then(()=>document.fonts.ready));await p.screenshot({path:`${process.env.OUT}/c-${k}-${t?'tall':'wide'}.png`,omitBackground:true})}}await b.close()})()
