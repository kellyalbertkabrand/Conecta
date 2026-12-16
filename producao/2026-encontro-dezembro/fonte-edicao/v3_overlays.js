const fs=require('fs');const {chromium}=require('playwright');
const V=JSON.parse(fs.readFileSync('build/v3.json','utf8'));
const F='fonts/x/package/files/';
const u=f=>`data:font/woff2;base64,${fs.readFileSync(F+f).toString('base64')}`;
const css=`@font-face{font-family:Outfit;font-weight:800;src:url(${u('outfit-latin-800-normal.woff2')});unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:Outfit;font-weight:800;src:url(${u('outfit-latin-ext-800-normal.woff2')});unicode-range:U+0100-024F}
@font-face{font-family:'Inter Tight';font-weight:500;src:url(${u('inter-tight-latin-500-normal.woff2')});unicode-range:U+0000-00FF,U+2000-206F}
@font-face{font-family:'Inter Tight';font-weight:500;src:url(${u('inter-tight-latin-ext-500-normal.woff2')});unicode-range:U+0100-024F}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;-webkit-font-smoothing:antialiased}
.sh{text-shadow:0 3px 6px rgba(10,20,30,.55)}.shl{text-shadow:0 2px 4px rgba(10,20,30,.28)}`;
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const TITULOS=JSON.parse(fs.readFileSync('build/titulos3.json','utf8'));
(async()=>{
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const set=async h=>{await p.setContent(`<html><head><style>${css}</style></head><body>${h}</body></html>`);await p.evaluate(()=>document.fonts.ready);};
 // degradê do rodapé (fundo claro)
 await set(`<div style="position:absolute;left:0;right:0;top:1080px;height:840px;background:linear-gradient(180deg,rgba(10,20,30,0) 0%,rgba(10,20,30,.34) 45%,rgba(10,20,30,.42) 100%)"></div>`);
 await p.screenshot({path:'build/v2_grad.png',omitBackground:true});
 // legendas
 let k=0;
 for(const r of V.ranges) for(const c of r.caps){
  await set(`<div class="sh" style="position:absolute;left:180px;width:720px;bottom:${1920-1400}px;text-align:center;color:#fff;font-family:'Inter Tight';font-weight:500;font-size:46px;line-height:48px;text-wrap:balance">${esc(c[1])}</div>`);
  await p.screenshot({path:`build/v3_cap_${k++}.png`,omitBackground:true});
 }
 // títulos: quadros de entrada (15), fixo (1) e saída (9)
 for(const [ti,t] of TITULOS.entries()){
  fs.mkdirSync(`build/t3_${ti}`,{recursive:true});
  const topo=t.pos==='topo';
  const html=(op,blur,dy)=>`<div style="position:absolute;left:0;right:0;top:${topo?220:740}px;height:${topo?440:440}px;opacity:${op};background:linear-gradient(180deg,rgba(10,20,30,0),rgba(10,20,30,.16) 40%,rgba(10,20,30,.16) 60%,rgba(10,20,30,0))"></div>
   <div id="t" class="shl" style="position:absolute;left:90px;right:90px;${topo?'top:390px;transform:translateY('+dy+'px)':'top:50%;transform:translateY(calc(-50% + '+dy+'px))'};text-align:center;color:#fff;font-family:Outfit;font-weight:800;font-size:64px;line-height:1.1;text-transform:uppercase;opacity:${op};filter:blur(${blur}px)">${t.linhas.map(l=>`<span style="display:block;white-space:nowrap">${esc(l)}</span>`).join('')}</div>`;
  await set(html(1,0,0));
  let fsz=64; while(fsz>40 && await p.evaluate(()=>Math.max(...[...document.querySelectorAll('#t span')].map(s=>s.getBoundingClientRect().width)))>900){fsz-=2;await p.evaluate(f=>document.getElementById('t').style.fontSize=f+'px',fsz);}
  let n=0;
  const snap=async(op,bl,dy)=>{await set(html(op,bl,dy));await p.evaluate(f=>document.getElementById('t').style.fontSize=f+'px',fsz);await p.screenshot({path:`build/t3_${ti}/f${String(n++).padStart(3,'0')}.png`,omitBackground:true});};
  const total=Math.round(t.dur*30);
  for(let i=1;i<=15;i++){const q=i/15,e=1-Math.pow(1-q,3);await snap(e,(1-e)*8,(1-e)*14);}
  await snap(1,0,0); const holdIdx=n-1;
  for(let i=1;i<=9;i++) await snap(1-i/9,0,0);
  fs.writeFileSync(`build/t3_${ti}/meta.json`,JSON.stringify({hold:holdIdx,total}));
 }
 await b.close();
})();
