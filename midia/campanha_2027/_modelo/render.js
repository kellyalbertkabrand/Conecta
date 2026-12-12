// Conecta 2027 · Visão de Quem Empreende
// Gera os 8 cards (1080x1350) de um nucleado a partir de dados.json.
//
// Uso:  node midia/campanha_2027/_modelo/render.js midia/campanha_2027/<pasta> [tema]
//       tema: padrao (default), petroleo, claro ou esmeralda; também pode ir em dados.json ("tema").
// Saída: <pasta>/cards/card01.png ... card08.png
//
// Sequência (alterna navy / claro, nunca 2 navy seguidos):
//   01 navy  capa: tag + foto + nome + pergunta 1 na elipse
//   02 claro resposta 1
//   03 navy  foto + nome + pergunta 2 na elipse
//   04 claro resposta 2
//   05 navy  foto + nome + pergunta 3 na elipse
//   06 claro resposta 3
//   07 navy  frase de encerramento + foto + nome
//   08 claro convite aos comentários em destaque
//
// Destaque em turquesa: envolver o trecho com *asteriscos*.

const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '../../..');
const FONTE = path.join(ROOT, 'assets/fontes/sora-var.woff2');

const PADRAO = {
  tag: 'CONECTA 2027 · VISÃO DE QUEM EMPREENDE',
  papel: 'Nucleada do Conecta',
  perguntas: [
    'Como você está preparando sua empresa para *2027?*',
    'Quais serão suas principais prioridades para *2027?*',
    'Que ações você já colocará em prática a partir de *janeiro de 2027?*',
  ],
  cta: 'E você, como está preparando a sua empresa para *2027?*',
  cta2: 'Conte aqui nos comentários.',
  arraste: 'arraste',
};

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// Destaque: *trecho*. Pontuação e aspas (. , ; : ! ? … " “ ” ') nunca ficam na cor
// do destaque: são empurradas para fora do <b> e ficam na cor do texto.
const PONT = '.,;:!?…"“”\'';
const rich = (s) => esc(s).replace(/\*([^*]+)\*/g, (_, t) => {
  let ini = '', fim = '';
  while (t && PONT.includes(t[0])) { ini += t[0]; t = t.slice(1); }
  while (t && PONT.includes(t[t.length - 1])) { fim = t[t.length - 1] + fim; t = t.slice(0, -1); }
  return `${ini}<b class="kw">${t}</b>${fim}`;
});

function dataUri(file) {
  const ext = path.extname(file).slice(1).toLowerCase();
  const mime = { jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', woff2: 'font/woff2' }[ext];
  return `data:${mime};base64,${fs.readFileSync(file).toString('base64')}`;
}

// Elipse "feita à mão": contorno levemente irregular, inclinado, com sobreposição no fim.
function elipse(w, h, seed = 1) {
  const cx = w / 2, cy = h / 2, rx = w / 2 - 6, ry = h / 2 - 6;
  const rot = (-2.2 * Math.PI) / 180;
  const pts = [];
  const N = 160, start = Math.PI * 0.98, total = Math.PI * 2 + 0.12;
  for (let i = 0; i <= N; i++) {
    const t = start + (total * i) / N;
    const k = 1 + 0.012 * Math.sin(3 * t + seed) + 0.008 * Math.sin(5 * t + seed * 2) - 0.012 * (i / N);
    const x = rx * k * Math.cos(t), y = ry * k * Math.sin(t);
    pts.push([cx + x * Math.cos(rot) - y * Math.sin(rot), cy + x * Math.sin(rot) + y * Math.cos(rot)]);
  }
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(' ');
  return `<svg class="elipse" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><path d="${d}"/></svg>`;
}

const CSS = (fonte) => `
@font-face{font-family:Sora;src:url(${fonte}) format('woff2');font-weight:100 800}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Sora,sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.kw{font-weight:inherit;color:var(--kw);font-style:normal}
.navy{--kw:#00CEC9;color:#FFFFFF;
  background:
    radial-gradient(circle at 80% 6%, rgba(0,206,201,.34) 0%, rgba(0,206,201,.13) 28%, rgba(0,206,201,0) 62%),
    linear-gradient(170deg,#0A1222 0%,#0F1B33 40%,#1B2A4A 100%)}
.claro{--kw:#1C9E8C;color:#1B2A4A;
  background:
    radial-gradient(circle at 88% 6%, rgba(0,206,201,.10) 0%, rgba(0,206,201,0) 45%),
    #FAF9F7}
.tag{position:absolute;top:86px;left:0;right:0;text-align:center;color:#00CEC9;font-weight:700;font-size:19px;letter-spacing:.2em}
.foto{position:absolute;left:50%;transform:translateX(-50%);border-radius:50%;border:8px solid #00CEC9;background:#FFFFFF center/cover no-repeat}
.nome{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:43px;letter-spacing:-.01em}
.papel{position:absolute;left:0;right:0;text-align:center;font-weight:600;font-size:26px;color:#00CEC9}
.bloco{position:absolute;left:50%;transform:translateX(-50%);display:flex;align-items:center;justify-content:center}
.elipse{position:absolute;inset:0}
.elipse path{fill:none;stroke:#00CEC9;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}
.pergunta{position:relative;text-align:center;font-weight:800;font-size:64px;line-height:1.19;letter-spacing:-.015em;max-width:760px}
.arraste{position:absolute;left:0;right:0;text-align:center;font-weight:500;font-size:26px;color:#8395A7}
.arraste svg{vertical-align:middle;margin-left:14px}
.resposta{position:absolute;left:86px;right:108px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;padding-bottom:110px}
.aspas{font-weight:800;font-size:96px;line-height:.6;color:inherit;height:46px;margin-bottom:38px;letter-spacing:-.06em}
.resposta p{font-weight:600;font-size:44px;line-height:1.39;letter-spacing:-.012em}
.resposta p + p{margin-top:28px}
.frase{text-wrap:balance;position:absolute;left:115px;right:115px;text-align:center;font-weight:800;font-size:60px;line-height:1.34;letter-spacing:-.015em}
.convite{position:absolute;left:110px;right:110px;text-align:center;font-weight:800;font-size:78px;line-height:1.2;letter-spacing:-.02em;text-wrap:balance}
.convite2{position:absolute;left:0;right:0;text-align:center;font-weight:600;font-size:36px;color:var(--kw)}
`;

const seta = (w = 36) =>
  `<svg width="${w}" height="16" viewBox="0 0 ${w} 16"><path d="M0 8H${w - 8}" stroke="#00CEC9" stroke-width="3.5"/><path d="M${w - 12} 1.5L${w} 8L${w - 12} 14.5Z" fill="#00CEC9"/></svg>`;
const setaBaixo = `<svg width="18" height="40" viewBox="0 0 18 40"><path d="M9 0V28" stroke="#00CEC9" stroke-width="3.5"/><path d="M1.5 26L9 40L16.5 26Z" fill="#00CEC9"/></svg>`;

// Temas de cor (todos dentro da paleta do Conecta) para diferenciar nucleados no feed.
// "padrao": navy com brilho turquesa no canto superior direito + claro warm.
// "petroleo": navy puxado para o petróleo, brilho no canto inferior esquerdo + claro gelo.
const TEMAS = {
  // Todas as cores vêm de tokens/conecta-tokens.css (paleta oficial + estendida).
  // "padrao": navy oficial (#0A1222 > #0F1B33 > #1B2A4A), brilho turquesa no alto à direita; claros em warm #FAF9F7.
  padrao: '',
  // "petroleo": marinho-profundo #16294A com brilho teal #1C9E8C no canto inferior esquerdo; claros em quase-branco #EDF1F7 > gelo #DBE4EC.
  petroleo: `
.navy{background:
    radial-gradient(circle at 12% 96%, rgba(28,158,140,.55) 0%, rgba(28,158,140,.18) 32%, rgba(28,158,140,0) 64%),
    linear-gradient(200deg,#0A1222 0%,#0F1B33 45%,#16294A 100%)}
.claro{--kw:#1C9E8C;color:#16294A;
  background:
    radial-gradient(circle at 10% 94%, rgba(0,206,201,.12) 0%, rgba(0,206,201,0) 48%),
    linear-gradient(180deg,#EDF1F7 0%,#DBE4EC 100%)}`,
  // "claro": perguntas em warm #FAF9F7, respostas em quase-branco #EDF1F7; texto navy #1B2A4A, destaques teal #1C9E8C.
  claro: `
.navy{--kw:#1C9E8C;color:#1B2A4A;
  background:
    radial-gradient(circle at 82% 6%, rgba(0,206,201,.16) 0%, rgba(0,206,201,.05) 30%, rgba(0,206,201,0) 60%),
    #FAF9F7}
.navy .tag,.navy .papel{color:#1C9E8C}
.navy .arraste{color:#636E72}
.claro{--kw:#1C9E8C;color:#1B2A4A;
  background:
    radial-gradient(circle at 10% 94%, rgba(0,206,201,.12) 0%, rgba(0,206,201,0) 48%),
    linear-gradient(180deg,#EDF1F7 0%,#DBE4EC 100%)}`,
  // "esmeralda": teal #1C9E8C dominante no alto descendo para marinho-profundo #16294A e #0F1B33;
  // destaques em turquesa-vivo #2FE0D2; claros em gelo #DBE4EC com texto marinho-profundo.
  esmeralda: `
.navy{--kw:#2FE0D2;color:#FFFFFF;
  background:
    radial-gradient(circle at 50% -10%, rgba(47,224,210,.35) 0%, rgba(47,224,210,0) 45%),
    linear-gradient(180deg,#1C9E8C 0%,#16294A 52%,#0F1B33 100%)}
.navy .tag{color:#FFFFFF}
.navy .papel{color:#2FE0D2}
.navy .arraste{color:#C8D6E5}
.navy .elipse path{stroke:#2FE0D2}
.navy .foto{border-color:#2FE0D2}
.claro{--kw:#1C9E8C;color:#16294A;
  background:
    radial-gradient(circle at 50% 100%, rgba(28,158,140,.22) 0%, rgba(28,158,140,0) 55%),
    linear-gradient(180deg,#EDF1F7 0%,#DBE4EC 100%)}`,
  // "teal": cards escuros inteiros em teal #1C9E8C (paleta estendida), brilho turquesa-vivo #2FE0D2;
  // texto branco, destaque em marinho-profundo #16294A; claros em quase-branco #EDF1F7.
  teal: `
.navy{--kw:#16294A;color:#FFFFFF;
  background:
    radial-gradient(circle at 80% 4%, rgba(47,224,210,.55) 0%, rgba(47,224,210,0) 55%),
    radial-gradient(circle at 10% 100%, rgba(22,41,74,.35) 0%, rgba(22,41,74,0) 60%),
    #1C9E8C}
.navy .tag{color:#FFFFFF}
.navy .papel{color:#16294A}
.navy .arraste{color:#EDF1F7}
.navy .elipse path{stroke:#FFFFFF}
.navy .foto{border-color:#FFFFFF}
.claro{--kw:#1C9E8C;color:#16294A;
  background:
    radial-gradient(circle at 85% 6%, rgba(28,158,140,.16) 0%, rgba(28,158,140,0) 50%),
    #EDF1F7}`,
  // "ardosia": cards escuros em ardósia #52627E > aço #73839E (cinza-azulado), destaques turquesa-vivo #2FE0D2;
  // claros em gelo #DBE4EC com texto navy e destaque teal #1C9E8C.
  ardosia: `
.navy{--kw:#2FE0D2;color:#FFFFFF;
  background:
    radial-gradient(circle at 80% 6%, rgba(47,224,210,.28) 0%, rgba(47,224,210,0) 50%),
    linear-gradient(180deg,#73839E 0%,#52627E 100%)}
.navy .tag,.navy .papel{color:#2FE0D2}
.navy .arraste{color:#EDF1F7}
.navy .elipse path{stroke:#2FE0D2}
.navy .foto{border-color:#2FE0D2}
.claro{--kw:#1C9E8C;color:#1B2A4A;
  background:
    radial-gradient(circle at 85% 6%, rgba(255,255,255,.6) 0%, rgba(255,255,255,0) 50%),
    #DBE4EC}`,
};

// Variações do destaque nos cards escuros (opcional, "destaque" no dados.json).
const DESTAQUES = {
  vivo: `.navy{--kw:#2FE0D2}.navy .papel{color:#2FE0D2}`,
  branco: `.navy{--kw:#FFFFFF;color:#DBE4EC}.navy .nome{color:#FFFFFF}.navy .papel{color:#FFFFFF;font-weight:500}`,
  grifo: `.navy{--kw:#FFFFFF}.navy .kw{background:linear-gradient(transparent 62%, rgba(22,41,74,.55) 62%, rgba(22,41,74,.55) 92%, transparent 92%);padding:0 .06em}.navy .papel{color:#FFFFFF;font-weight:500}`,
};

function pagina(fonte, classe, corpo, tema = 'padrao', destaque = '') {
  return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>${CSS(fonte)}${TEMAS[tema] || ''}${DESTAQUES[destaque] || ''}</style></head><body class="${classe}">${corpo}</body></html>`;
}

function cardPergunta(d, i, capa) {
  // capa: foto e nome em cima, elipse embaixo. Internas: elipse em cima, nome embaixo.
  const q = `<div class="bloco" id="bloco"><div class="pergunta" id="q">${i + 1}. ${rich(d.perguntas[i])}</div></div>`;
  if (capa) {
    return `<div class="tag">${esc(d.tag)}</div>
      <div class="foto" style="top:197px;width:310px;height:310px;background-image:url(${d._foto})"></div>
      <div class="nome" style="top:546px">${esc(d.nome)}</div>
      <div class="papel" style="top:603px">${esc(d.papel)}</div>
      ${q.replace('id="bloco"', 'id="bloco" data-cy="900"')}
      <div class="arraste" style="top:1250px">${esc(d.arraste)}${seta()}</div>`;
  }
  return `<div class="foto" id="foto" style="width:156px;height:156px;border-width:6px;background-image:url(${d._foto})"></div>
    <div class="nome" id="nome" style="font-size:40px">${esc(d.nome)}</div>
    <div class="papel" id="papel" style="font-size:26px">${esc(d.papel)}</div>
    ${q.replace('id="bloco"', 'id="bloco" data-acima="1"')}
    <div class="arraste" style="top:1198px">${esc(d.arraste)}${seta()}</div>`;
}

function cardResposta(d, i) {
  const ps = d.respostas[i].map((p) => `<p>${rich(p)}</p>`).join('');
  return `<div class="resposta"><div class="aspas">“</div>${ps}</div>`;
}

function cardFinal(d) {
  return `<div class="frase" id="frase" style="top:300px">“${rich(d.frase)}”</div>
    <div class="foto" id="foto" style="width:156px;height:156px;border-width:6px;background-image:url(${d._foto})"></div>
    <div class="nome" id="nome" style="font-size:40px">${esc(d.nome)}</div>
    <div class="papel" id="papel" style="font-size:26px">${esc(d.papel)}</div>
`;
}

// Card 8: convite aos comentários em destaque (fundo claro, depois do navy).
function cardConvite(d) {
  return `<div class="convite" id="convite">${rich(d.cta)}</div>
    <div class="convite2" id="convite2">${esc(d.cta2)}</div>
    <div id="seta" style="position:absolute;left:531px">${setaBaixo.replace(/#00CEC9/g, '#1C9E8C')}</div>`;
}

// Ajustes que dependem da medida real do texto (elipse e posições).
async function ajustar(page) {
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => {
    const b = document.getElementById('bloco');
    if (b) {
      const q = document.getElementById('q').getBoundingClientRect();
      const w = Math.min(1010, q.width + 290), h = q.height + 175;
      b.style.width = w + 'px'; b.style.height = h + 'px';
      b.insertAdjacentHTML('afterbegin', window.__elipse(w, h));
      if (b.dataset.acima) {
        // grupo foto + nome + papel + elipse centralizado no card
        const total = 300 + h, y = Math.round((1170 - total) / 2);
        document.getElementById('foto').style.top = y + 'px';
        document.getElementById('nome').style.top = y + 186 + 'px';
        document.getElementById('papel').style.top = y + 240 + 'px';
        b.style.top = y + 300 + 'px';
      } else {
        const cy = +b.dataset.cy; b.style.top = cy - h / 2 + 'px';
      }
    }
    const f = document.getElementById('frase');
    if (f) {
      const r = f.getBoundingClientRect();
      const top = Math.round((1250 - (r.height + 70 + 290)) / 2);
      f.style.top = top + 'px';
      const y = top + r.height + 70;
      document.getElementById('foto').style.top = y + 'px';
      document.getElementById('nome').style.top = y + 186 + 'px';
      document.getElementById('papel').style.top = y + 240 + 'px';
    }
    // resposta longa: reduz a fonte até caber (mínimo 36px)
    const resp = document.querySelector('.resposta');
    if (resp) {
      const ps = [...resp.querySelectorAll('p')];
      let fs = 44;
      // resposta curta: aumenta a fonte (até 66px) para o card não ficar vazio
      const alt = () => ps[ps.length - 1].getBoundingClientRect().bottom - ps[0].getBoundingClientRect().top;
      while (alt() < 430 && fs < 66) { fs += 2; ps.forEach((p) => { p.style.fontSize = fs + 'px'; p.style.lineHeight = fs > 52 ? '1.3' : ''; }); }
      while (resp.scrollHeight > 1350 - 0 || resp.firstElementChild.getBoundingClientRect().top < 120) {
        if (fs <= 36) break;
        fs -= 1; ps.forEach((p) => { p.style.fontSize = fs + 'px'; });
      }
    }
    const c = document.getElementById('convite');
    if (c) {
      const h = c.getBoundingClientRect().height, top = Math.round((1250 - (h + 150)) / 2);
      c.style.top = top + 'px';
      document.getElementById('convite2').style.top = top + h + 56 + 'px';
      document.getElementById('seta').style.top = top + h + 130 + 'px';
    }
  });
}

async function main() {
  const pasta = path.resolve(process.argv[2] || '.');
  const dados = JSON.parse(fs.readFileSync(path.join(pasta, 'dados.json'), 'utf8'));
  const d = { ...PADRAO, ...dados };
  if (process.argv[3]) d.tema = process.argv[3];
  if (process.argv[4]) d.destaque = process.argv[4];
  if (d.tema && !(d.tema in TEMAS)) throw new Error('tema inexistente: ' + d.tema + ' (use ' + Object.keys(TEMAS).join(', ') + ')');
  if (!d.nome || !d.foto || !d.respostas || d.respostas.length !== 3 || !d.frase) {
    throw new Error('dados.json precisa de: nome, foto, respostas (3 listas de parágrafos) e frase');
  }
  d._foto = dataUri(path.resolve(pasta, d.foto));
  const fonte = dataUri(FONTE);

  const cards = [
    ['navy', cardPergunta(d, 0, true)],
    ['claro', cardResposta(d, 0)],
    ['navy', cardPergunta(d, 1, false)],
    ['claro', cardResposta(d, 1)],
    ['navy', cardPergunta(d, 2, false)],
    ['claro', cardResposta(d, 2)],
    ['navy', cardFinal(d)],
    ['claro', cardConvite(d)],
  ];

  const out = path.join(pasta, (d.tema && d.tema !== 'padrao' ? `cards-${d.tema}` : 'cards') + (process.argv[4] ? `-${d.destaque}` : ''));
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (let i = 0; i < cards.length; i++) {
    const [classe, corpo] = cards[i];
    await page.setContent(pagina(fonte, classe, corpo, d.tema, d.destaque));
    await page.evaluate(`window.__elipse = ${elipse.toString()}`);
    await ajustar(page);
    const file = path.join(out, `card${String(i + 1).padStart(2, '0')}.png`);
    await page.screenshot({ path: file });
    console.log('ok', path.relative(ROOT, file));
  }
  await browser.close();
}

main().catch((e) => { console.error(e.message); process.exit(1); });
