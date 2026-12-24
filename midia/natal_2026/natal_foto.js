// Carrossel de Natal com a foto do grupo: card 1 (foto desfocada + mensagem) e card 2 (foto)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'../..');
const b64=f=>fs.readFileSync(f).toString('base64');
const fonte=`data:font/woff2;base64,${b64(ROOT+'/assets/fontes/sora-var.woff2')}`;
const logo=`data:image/png;base64,${b64(ROOT+'/assets/logo/conecta-wordmark-branco.png')}`;
const foto=`data:image/jpeg;base64,${b64(__dirname+'/foto-grupo-tratada.jpg')}`;
function arvore(w,h){
  const rows=7,pts=[];let rnd=7;const r=()=>((rnd=rnd*16807%2147483647)/2147483647-.5);
  for(let i=0;i<rows;i++){const n=i+1,y=60+i*(h-120)/(rows-1);for(let j=0;j<n;j++){const x=w/2+(j-(n-1)/2)*(w*0.8/(rows-1))+r()*14;pts.push({x,y:y+r()*10,i,j});}}
  const L=[];const at=(i,j)=>pts.find(p=>p.i===i&&p.j===j);
  for(const p of pts){for(const q of [at(p.i,p.j+1),at(p.i+1,p.j),at(p.i+1,p.j+1)])if(q)L.push([p,q]);}
  const lines=L.map(([p,q])=>`<line x1="${p.x.toFixed(1)}" y1="${p.y.toFixed(1)}" x2="${q.x.toFixed(1)}" y2="${q.y.toFixed(1)}"/>`).join('');
  const dots=pts.map((p,k)=>p.i===0?'':`<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${k%4===0?7:4.5}" fill="${k%4===0?'#00CEC9':'#F5F8FC'}" opacity="${k%4===0?1:.8}"/>`).join('');
  const t=pts[0];
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><g stroke="#00CEC9" stroke-width="1.8" opacity=".6">${lines}</g>${dots}<g transform="translate(${t.x},${t.y})"><circle r="34" fill="#00CEC9" opacity=".2"/><path d="M0,-22 L5.5,-6.5 L22,-6.5 L8.5,3.5 L13.5,20 L0,10 L-13.5,20 L-8.5,3.5 L-22,-6.5 L-5.5,-6.5 Z" fill="#00CEC9"/></g></svg>`;
}
const base=`@font-face{font-family:Sora;src:url(${fonte}) format('woff2');font-weight:100 800}
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:Sora;-webkit-font-smoothing:antialiased;color:#fff;background:#0F1B33}`;
const card1=`<html><head><style>${base}
.bg{position:absolute;inset:-60px;background:url(${foto}) center/cover;filter:blur(9px) saturate(.95)}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(27,42,74,.78) 0%,rgba(15,27,51,.60) 48%,rgba(10,18,34,.88) 100%)}
.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;text-align:center;padding:96px 100px 84px}
.tag{color:#00CEC9;font-size:24px;font-weight:600;letter-spacing:.34em}
.arv{margin-top:40px}
h1{margin-top:44px;font-weight:200;font-size:56px;line-height:1.16;letter-spacing:-.01em}
h1 b{display:block;margin-top:6px;font-weight:700;font-size:86px;line-height:1.05;color:#00CEC9}
p{margin-top:34px;font-weight:300;font-size:36px;line-height:1.45;color:#E4EAF2;max-width:820px;text-wrap:balance}
.fim{margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:20px}
.sw{font-weight:400;font-size:22px;letter-spacing:.08em;color:#F5F8FC;opacity:.85}
.logo{height:46px}
</style></head><body><div class="bg"></div><div class="ov"></div><div class="c">
<div class="tag">FELIZ NATAL</div><div class="arv">${arvore(450,370)}</div>
<h1>Natal é estar junto.<br>E juntos foi como vivemos<b>todo este ano.</b></h1>
<p>Obrigado a cada nucleado pelas amizades, pela confiança e pela rede de apoio que construímos em 2026.</p>
<div class="fim"><div class="sw">arraste &rarr;</div><img class="logo" src="${logo}"></div></div></body></html>`;
const card2=`<html><head><style>${base}
.f{position:absolute;inset:0;background:url(${foto}) center/cover;filter:brightness(1.16) contrast(1.02)}
.g{position:absolute;left:0;right:0;bottom:0;height:600px;background:linear-gradient(0deg,rgba(10,18,34,.90) 0%,rgba(15,27,51,.78) 40%,rgba(15,27,51,0) 100%)}
.t{position:absolute;left:0;right:0;bottom:150px;display:flex;flex-direction:column;align-items:center;gap:22px;text-align:center}
.ass{text-shadow:0 2px 8px rgba(10,18,34,.5);font-weight:300;font-size:32px;line-height:1.4;color:#F5F8FC}.ass b{font-weight:600;color:#00CEC9}
.logo{height:42px}
</style></head><body><div class="f"></div><div class="g"></div>
<div class="t"><div class="ass">Pessoas que fortalecem pessoas.<br><b>Negócios que crescem juntos.</b></div><img class="logo" src="${logo}"></div></body></html>`;
(async()=>{const b=await chromium.launch();
for(const [h,n] of [[card1,'natal-carrossel-01.png'],[card2,'natal-carrossel-02.png']]){
 const p=await b.newPage({viewport:{width:1080,height:1350}});await p.setContent(h);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:path.join(__dirname,n)});await p.close();}
await b.close();})();
