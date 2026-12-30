# Card de Ano Novo · Conecta 2026/2027

`card-ano-novo-2027.png`: post de feed (1080x1350) para 31/12, aprovado na versão
com a foto das taças do Conecta (confraternização). Padrão do manual: navy,
turquesa como acento, Sora, logos oficiais em PNG. Sem a palavra "Réveillon".

Ajustes pedidos pela Kelly:
- Foto subida para mostrar os logos do Conecta nas 4 taças (o de cima inteiro).
- "Que venha" em Sora Bold branco e "2027" em ExtraBold turquesa.
- Texto de apoio mais alto e maior (Light 37).
- Assinatura em 2 linhas e maior (Light 30).

Gerar de novo: `python3 scripts/card.py <fonts Sora> assets/logo producao/2026-retrospectiva/capa/fotos/tacas.jpg producao/2026-reveillon`.
Legenda: `legenda.md`.

## Versão animada

**Para postar (Reels): `card-ano-novo-2027-reels.mp4`**, 1080x1920. Foto mais alta;
título, texto, assinatura e logo dentro da faixa que o grid do perfil mostra
(1080x1350, y 285 a 1635). Os ~285 px de baixo ficam livres para a legenda e os
botões do Reels. Gerar: `python3 scripts/video.py ... card-ano-novo-2027-reels.mp4 reels`.

Versão de feed:

`card-ano-novo-2027.mp4`: 1080x1350, 10 s, 30 fps, sem áudio, em loop contínuo
(o fim emenda no começo, então os fogos ficam rodando quando o Instagram repete).
- Texto e foto fixos do começo ao fim, para dar tempo de ler.
- Só os fogos se movem: estouros coloridos e em chuva (rastros longos que caem
  cintilando), que somem antes de chegar ao texto. Foto levemente escurecida
  (clima de noite) para os fogos aparecerem.
- Fogos coloridos a pedido da Kelly (dourado, rosa, roxo, verde, laranja, azul e
  turquesa). Exceção só desta peça: o manual pede turquesa como acento único.
Gerar de novo: `python3 scripts/video.py <fonts Sora> assets/logo producao/2026-retrospectiva/capa/fotos/tacas.jpg producao/2026-reveillon/card-ano-novo-2027.mp4`.
