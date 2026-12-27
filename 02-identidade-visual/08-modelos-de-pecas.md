# Modelos de peças do Conecta (padrão de produção)

Este arquivo reúne os modelos criados para o Conecta em dez/2026 e as regras de
texto, elementos e acabamento que valem para todos eles. Qualquer peça nova
parte de um destes modelos. Os geradores ficam no repositório e rodam com Node
+ Playwright (HTML renderizado em PNG), sempre com a fonte `assets/fontes/sora-var.woff2`
e os logos de `assets/logo/`.

## Regras comuns a todas as peças

**Texto**
- Sora em todas as peças estáticas. Título em peso leve (200 a 300) e a
  palavra-chave em **negrito turquesa**. Nunca itálico.
- **Pontuação e aspas acompanham a cor da palavra a que estão coladas**: se a
  palavra está em turquesa, o ponto, o "?", a vírgula e as aspas depois dela
  também ficam turquesa ("**2027?**" inteiro). Depois de palavra na cor do
  texto, ficam na cor do texto. Os geradores aplicam isso sozinhos.
- Tag de categoria em MAIÚSCULAS, turquesa, letras espaçadas.
- Frases em linhas equilibradas; nunca deixar uma palavra sozinha na última
  linha (usar `text-wrap: balance` ou quebra manual).
- Sem emoji. Sem travessão em texto corrido (usar "·" ou ":").

**Cores**
- Só valores de `tokens/conecta-tokens.css`. Navy dominante, turquesa como
  acento. Fundo claro em Warm `#FAF9F7` ou quase-branco `#EDF1F7`, nunca
  `#FFFFFF`.
- Sobre fundo claro, o destaque usa teal `#1C9E8C` (turquesa puro some no claro).

**Logo**
- Sempre o PNG de `assets/logo/` (fundo escuro: branco; fundo claro: navy).
  Nunca redesenhar. Os wordmarks foram refeitos em dez/2026 a partir do
  original completo, porque os antigos tinham a base do C e do O cortada.

**Fotos**
- Foto de nucleado: a do Guia (`assets/nucleados/fotos/`), em círculo, sem
  cortar a testa (ajustar o enquadramento quando necessário).
- Foto de grupo ou de evento com qualidade baixa: restaurar com IA
  (Real-ESRGAN x4 em ONNX, rodando local) antes de usar, e depois ajuste leve
  de contraste (+6%), cor (+8%) e brilho (+3%). Não cortar pessoas nas laterais.

**Legenda (Instagram)**
- Abre com o nome da série ou da data (ex.: "Conecta 2027 | Visão de Quem
  Empreende", "Feliz Natal | Conecta") ou com uma frase de abertura que não
  repita o texto do card.
- Fala da transformação, não só das atividades. Marca o nucleado com @ (perfil
  do Guia; @ provisório quando não houver).
- Termina com a assinatura: *Pessoas que fortalecem pessoas. Negócios que
  crescem juntos.*
- Sempre 5 hashtags: **#acigra #conecta #gravatai** primeiro, mais 2 ligadas ao
  conteúdo.

**Áreas seguras**
- Feed 1080x1350: margens laterais de 90 a 100 px.
- Story 1080x1920: nada importante acima de y 250 nem abaixo de y 1580
  (barra de progresso e campo de resposta).
- Capa de Reels 1080x1920: o essencial dentro do recorte central 1080x1350
  (y 285 a 1635), que é o que aparece na grade do perfil.

---

## 1. Carrossel "Visão de Quem Empreende" (8 cards, 1080x1350)

Gerador: `midia/campanha_2027/_modelo/render.js` ·
`node midia/campanha_2027/_modelo/render.js <pasta> [tema] [destaque]`, com
`dados.json` na pasta (nome, papel, foto, respostas em 3 listas de parágrafos,
frase, tema, destaque). Exemplos em `midia/campanha_2027/_modelo/exemplos/` e
em `midia/campanha_2027/kely/`. A série publicada em 2026 foi gerada com
`midia/campanha_2027/gerador.py` (mesma estrutura), que também produz a
versão quadrada 1080x1080 com `CONECTA_FORMATO=quadrado` (pasta
`slides-1080x1080/` de cada nucleado).

1. Capa escura: tag da série, foto em círculo, nome, "Nucleada do Conecta",
   pergunta 1 dentro de uma elipse desenhada à mão, "arraste →".
2. Card claro com a resposta 1 (aspas grandes no topo, destaques em teal).
3. Pergunta 2 com foto pequena, nome e papel acima da elipse.
4. Resposta 2.
5. Pergunta 3 ("Que ações você já colocará em prática a partir de *janeiro de 2027?*").
6. Resposta 3.
7. Frase de impacto entre aspas, com foto, nome e papel.
8. Convite: "E você, como está preparando a sua empresa para *2027?*" em
   linhas equilibradas + "Conte aqui nos comentários." + seta.

Detalhes: a fonte das respostas se ajusta sozinha (diminui até 36 px se o texto
for longo, cresce até 66 px se for curto). Nunca 2 cards navy seguidos.
**Tons (rodízio, um por carrossel): Azul-marinho (padrão) > Claro > Teal** (o
teal usa destaque `vivo` #2FE0D2). Variações extras: petróleo, esmeralda,
ardósia.

## 2. Reels (vídeo 1080x1920)

Padrão completo em `producao/PADRAO-REELS.md`: título em Outfit 800 no centro
da tela (ou no topo, em y 390, quando há pessoas no centro), sombra leve;
legenda em Inter Tight 500, 46 px, até 4 palavras, base em y 1400; cortes só em
falas com começo, meio e fim (conferidos por transcrição); cartão final com
logo e assinatura. Exemplo: `producao/2026-encontro-dezembro/`.

## 3. Capa de Reels (1080x1920)

Gerador: `producao/2026-encontro-dezembro/capa/capa.js`. Foto do evento em tela
cheia com degradê navy no alto e no rodapé; logo branco, tag turquesa, título
em Sora 200 com a palavra-chave em turquesa, linha turquesa curta e uma frase de
apoio no rodapé. Gera também a prévia do recorte da grade.

## 4. Card comemorativo (datas: Natal, fim de ano)

Geradores em `midia/natal_2026/`:
- `natal.js`: card único em fundo navy (feed 1080x1350 e story 1080x1920).
- `natal_foto.js`: carrossel de 2 cards com a foto do grupo (feed).
- `natal_foto_story.js`: os mesmos 2 cards em story.

Estrutura: tag ("FELIZ NATAL"), ilustração em rede (pontos ligados, estrela
turquesa no topo: a árvore como rede do núcleo), título em duas camadas (frase
em Sora 200 menor + destaque em Sora 700 turquesa bem maior), texto de apoio de
agradecimento, logo. No carrossel com foto: card 1 com a foto do grupo
desfocada (blur 9 px + camada navy) atrás da mensagem; card 2 com a foto
restaurada e clara, degradê navy só no rodapé com a assinatura e o logo.
Frase usada em 2026: "Natal é estar junto. E juntos foi como vivemos **todo este ano.**"
