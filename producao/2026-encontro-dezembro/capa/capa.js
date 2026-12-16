// Capa do Reels do encontro de dezembro/2026 (1080x1920, Sora, paleta Conecta)
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'../../..');
const b64=f=>fs.readFileSync(f).toString('base64');
const fonte=`data:font/woff2;base64,${b64(ROOT+'/assets/fontes/sora-var.woff2')}`;
const foto=`data:image/jpeg;base64,${b64(__dirname+'/foto-grupo.jpg')}`;
const logo=`data:image/png;base64,${b64(ROOT+'/assets/logo/conecta-wordmark-branco.png')}`;
const html=`<html><head><style>
@font-face{font-family:Sora;src:url(${fonte}) format('woff2');font-weight:100 800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Sora;-webkit-font-smoothing:antialiased;background:#0F1B33}
.foto{position:absolute;inset:0;background:url(${foto}) center 46%/cover}
.g1{position:absolute;left:0;right:0;top:0;height:1050px;background:linear-gradient(180deg,rgba(15,27,51,.96) 0%,rgba(15,27,51,.9) 38%,rgba(15,27,51,.55) 66%,rgba(15,27,51,0) 100%)}
.g2{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(0deg,rgba(15,27,51,.97) 0%,rgba(15,27,51,.85) 40%,rgba(15,27,51,0) 100%)}
.logo{position:absolute;left:50%;top:330px;transform:translateX(-50%);height:54px}
.tag{position:absolute;left:0;right:0;top:440px;text-align:center;color:#00CEC9;font-size:24px;font-weight:600;letter-spacing:.32em}
h1{position:absolute;left:90px;right:90px;top:500px;text-align:center;color:#fff;font-weight:200;font-size:96px;line-height:1.08;letter-spacing:-.01em}
h1 b{font-weight:700;color:#00CEC9}
.rod{position:absolute;left:90px;right:90px;top:1440px;text-align:center;color:#F5F8FC;font-weight:300;font-size:36px;line-height:1.35}
.rod b{font-weight:600;color:#00CEC9}
.linha{position:absolute;left:50%;top:1405px;width:64px;height:3px;margin-left:-32px;background:#00CEC9}
</style></head><body>
<div class="foto"></div><div class="g1"></div><div class="g2"></div>
<img class="logo" src="${logo}">
<div class="tag">ENCONTRO DE DEZEMBRO</div>
<h1>Como foi <b>2026</b><br>para o Conecta</h1>
<div class="linha"></div>
<div class="rod">Balanço, depoimentos, pitch do livro,<br>vivência e o compromisso para <b>2027.</b></div>
</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:__dirname+'/capa-reels-encontro-dez-2026.png'});
await p.screenshot({path:__dirname+'/previa-grade-1080x1350.png',clip:{x:0,y:285,width:1080,height:1350}});
await b.close();})();
