const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const R=JSON.parse(fs.readFileSync('build/R.json','utf8'));
const ROOT='/home/user/Conecta';
const uri=(f,m)=>`data:${m};base64,${fs.readFileSync(f).toString('base64')}`;
const FONT=uri(ROOT+'/assets/fontes/sora-var.woff2','font/woff2');
const LOGO=uri(ROOT+'/assets/logo/conecta-wordmark-branco.png','image/png');
const css=`@font-face{font-family:Sora;src:url(${FONT})}*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Sora;-webkit-font-smoothing:antialiased}`;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const shot=async(html,f,bg=false)=>{await p.setContent(`<html><head><style>${css}</style></head><body>${html}</body></html>`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f,omitBackground:!bg});};
 const tags=[...new Set(R.map(r=>r[3]))];
 for(const t of tags){ if(!t) continue;
  await shot(`<div style="position:absolute;inset:0 0 auto 0;height:360px;background:linear-gradient(180deg,rgba(10,18,34,.85),rgba(10,18,34,0))"></div>
  <img src="${LOGO}" style="position:absolute;top:96px;left:50%;transform:translateX(-50%);width:230px">
  <div style="position:absolute;top:186px;left:0;right:0;display:flex;justify-content:center"><div style="background:rgba(15,27,51,.86);border-radius:40px;padding:12px 28px 12px 34px;color:#00CEC9;font-weight:700;font-size:28px;letter-spacing:.22em">${esc(t)}</div></div>`,`build/tag_${tags.indexOf(t)}.png`);
 }
 let k=0;
 for(const r of R){ for(const [ts,txt] of r[4]){
  await shot(`<div style="position:absolute;left:70px;right:70px;top:1380px;display:flex;justify-content:center">
   <div style="background:rgba(15,27,51,.86);border-radius:22px;padding:20px 34px;color:#fff;font-weight:600;font-size:52px;line-height:1.22;text-align:center;letter-spacing:-.01em;text-wrap:balance;max-width:940px">${esc(txt)}</div></div>`,`build/cap_${k++}.png`);
 }}
 await shot(`<div style="position:absolute;inset:0;background:linear-gradient(170deg,#0A1222 0%,#0F1B33 40%,#1B2A4A 100%)"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 8%,rgba(0,206,201,.32),rgba(0,206,201,0) 55%)"></div>
  <img src="${LOGO}" style="position:absolute;top:720px;left:50%;transform:translateX(-50%);width:520px">
  <div style="position:absolute;top:960px;left:120px;right:120px;text-align:center;color:#fff;font-weight:300;font-size:46px;line-height:1.35">Pessoas que fortalecem pessoas.<br><b style="font-weight:700;color:#00CEC9">Negócios que crescem juntos.</b></div>
  <div style="position:absolute;top:1640px;left:0;right:0;text-align:center;color:#00CEC9;font-weight:600;font-size:30px;letter-spacing:.06em">@conecta.acigra</div>`,'build/end.png',true);
 await b.close();
})();
