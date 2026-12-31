// Rogue Frame Studio: profil resmi + kanal kapağı
const {chromium}=require('playwright'),fs=require('fs');
const font=fs.readFileSync('../../hayvan-kanali/fontlar/Anton-TR.ttf').toString('base64');
// Kare çerçeve; sağ üst köşesi kopup fırlıyor, R harfi içinde
const mark=`<g transform="rotate(-6 512 512)">
<path d="M590 232 H232 V792 H792 V452" fill="none" stroke="#F4F1EA" stroke-width="66" stroke-linejoin="miter"/>
<g transform="translate(44 -44) rotate(9 760 264)"><path d="M668 232 H792 V374" fill="none" stroke="#FF4B1F" stroke-width="66"/></g>
<path d="M664 318 L716 262 L712 344 Z M724 392 L790 408 L738 440 Z" fill="#FF4B1F"/>
<text x="492" y="726" font-family="A" font-size="488" text-anchor="middle" fill="#F4F1EA" transform="skewX(-6) translate(70 0)">R</text></g>`;
const css=`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${font})}*{margin:0}</style>`;
const logo=`${css}<svg width="1024" height="1024" viewBox="0 0 1024 1024"><defs><radialGradient id="g"><stop offset="0" stop-color="#262a3a"/><stop offset="1" stop-color="#0b0c13"/></radialGradient></defs><rect width="1024" height="1024" fill="url(#g)"/><g transform="translate(512 512) scale(.94) translate(-534 -492)">${mark}</g></svg>`;
let hiz='';for(let i=0;i<46;i++){const y=(i*397)%1440,x=(i*811)%2560,w=160+(i*173)%620,h=2+(i%4)*2;hiz+=`<path d="M${x} ${y} l${w} ${-w*.32} l0 ${h} l${-w} ${w*.32}Z" fill="${i%5?'#2b3044':'#FF4B1F'}" opacity="${i%5?.8:.55}"/>`}
const banner=`${css}<svg width="2560" height="1440" viewBox="0 0 2560 1440"><rect width="2560" height="1440" fill="#0b0c13"/>${hiz}<g transform="translate(1280 720) scale(.68) translate(-1270 -720)"><rect x="430" y="470" width="1700" height="500" fill="#0b0c13" opacity=".78"/>
<svg x="520" y="535" width="370" height="370" viewBox="110 110 804 804">${mark}</svg>
<text x="930" y="735" font-family="A" font-size="190" fill="#F4F1EA" textLength="1090" lengthAdjust="spacingAndGlyphs">ROGUE FRAME</text>
<text x="934" y="850" font-family="A" font-size="84" fill="#FF4B1F" letter-spacing="30">STUDIO</text></g></svg>`;
(async()=>{const b=await chromium.launch();for(const[n,h,w,y]of[['logo',logo,1024,1024],['banner',banner,2560,1440]]){const p=await b.newPage({viewport:{width:w,height:y}});await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:`kanal/${n}.png`})}
const p=await b.newPage({viewport:{width:1500,height:620}});const u=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');await p.setContent(`<body style="background:#fff;margin:20px"><img src="${u('kanal/logo.png')}" width=400 style="border-radius:50%"> <img src="${u('kanal/logo.png')}" width=98 style="border-radius:50%"> <img src="${u('kanal/logo.png')}" width=40 style="border-radius:50%"> <img src="${u('kanal/banner.png')}" width=850>`);await p.screenshot({path:'/tmp/claude-0/s/300773791732/scratchpad/logo_on.png'});await b.close()})()
