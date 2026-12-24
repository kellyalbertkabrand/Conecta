// Card de Natal do Conecta (25/12/2026): feed 1080x1350 e story 1080x1920
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'../..');
const b64=f=>fs.readFileSync(f).toString('base64');
const fonte=`data:font/woff2;base64,${b64(ROOT+'/assets/fontes/sora-var.woff2')}`;
const logo=`data:image/png;base64,${b64(ROOT+'/assets/logo/conecta-wordmark-branco.png')}`;
// árvore em rede: pontos em fileiras formando um triângulo, ligados aos vizinhos
function arvore(w,h){
  const rows=7,pts=[];let rnd=7;const r=()=>((rnd=rnd*16807%2147483647)/2147483647-.5);
  for(let i=0;i<rows;i++){const n=i+1,y=60+i*(h-120)/(rows-1);for(let j=0;j<n;j++){const x=w/2+(j-(n-1)/2)*(w*0.8/(rows-1))+r()*14;pts.push({x,y:y+r()*10,i,j});}}
  const L=[];const at=(i,j)=>pts.find(p=>p.i===i&&p.j===j);
  for(const p of pts){const a=at(p.i,p.j+1),b=at(p.i+1,p.j),c=at(p.i+1,p.j+1);for(const q of [a,b,c])if(q)L.push([p,q]);}
  const lines=L.map(([p,q])=>`<line x1="${p.x.toFixed(1)}" y1="${p.y.toFixed(1)}" x2="${q.x.toFixed(1)}" y2="${q.y.toFixed(1)}"/>`).join('');
  const dots=pts.map((p,k)=>p.i===0?'':`<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="${k%4===0?7:4.5}" fill="${k%4===0?'#00CEC9':'#F5F8FC'}" opacity="${k%4===0?1:.75}"/>`).join('');
  const t=pts[0];
  const star=`<g transform="translate(${t.x},${t.y})"><circle r="34" fill="#00CEC9" opacity=".18"/><path d="M0,-22 L5.5,-6.5 L22,-6.5 L8.5,3.5 L13.5,20 L0,10 L-13.5,20 L-8.5,3.5 L-22,-6.5 L-5.5,-6.5 Z" fill="#00CEC9"/></g>`;
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><g stroke="#00CEC9" stroke-width="1.6" opacity=".45">${lines}</g>${dots}${star}</svg>`;
}
const pagina=(W,H,story)=>`<html><head><style>
@font-face{font-family:Sora;src:url(${fonte}) format('woff2');font-weight:100 800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:${W}px;height:${H}px;overflow:hidden;font-family:Sora;-webkit-font-smoothing:antialiased;color:#fff;
 background:radial-gradient(circle at 50% ${story?30:26}%,rgba(0,206,201,.16),rgba(0,206,201,0) 42%),linear-gradient(180deg,#1B2A4A 0%,#0F1B33 60%,#0A1222 100%);
 display:flex;flex-direction:column;align-items:center;text-align:center;padding:${story?260:96}px 100px ${story?250:84}px}
.tag{color:#00CEC9;font-size:24px;font-weight:600;letter-spacing:.34em}
.arv{margin-top:${story?70:46}px}
h1{margin-top:${story?80:52}px;font-weight:200;font-size:${story?60:56}px;line-height:1.12;letter-spacing:-.01em;text-wrap:balance}
h1 b{display:block;margin-top:6px;font-weight:700;font-size:1.5em;line-height:1.05;color:#00CEC9}
p{margin-top:${story?44:32}px;font-weight:300;font-size:${story?40:36}px;line-height:1.45;color:#DCE4EE;max-width:820px;text-wrap:balance}
.fim{margin-top:auto;display:flex;flex-direction:column;align-items:center;gap:22px}
.ass{font-weight:300;font-size:24px;color:#F5F8FC;opacity:.85}
.logo{height:46px}
</style></head><body>
<div class="tag">FELIZ NATAL</div>
<div class="arv">${arvore(story?560:470,story?470:390)}</div>
<h1>Natal é estar junto.<br>E juntos foi como vivemos<b>todo este ano.</b></h1>
<p>Obrigado a cada nucleado pelas amizades, pela confiança e pela rede de apoio que construímos em 2026.</p>
<div class="fim"><div class="ass">Pessoas que fortalecem pessoas. Negócios que crescem juntos.</div><img class="logo" src="${logo}"></div>
</body></html>`;
(async()=>{const b=await chromium.launch();
for(const [W,H,s,n] of [[1080,1350,false,'natal-conecta-feed.png'],[1080,1920,true,'natal-conecta-story.png']]){
 const p=await b.newPage({viewport:{width:W,height:H}});await p.setContent(pagina(W,H,s));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 await p.screenshot({path:path.join(__dirname,n)});await p.close();}
await b.close();})();
