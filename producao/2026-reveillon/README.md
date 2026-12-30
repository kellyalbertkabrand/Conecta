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

`card-ano-novo-2027.mp4`: 1080x1350, 8 s, 30 fps, sem áudio. Zoom lento na foto
das taças, fogos em turquesa e branco (cores da marca) e textos entrando em
sequência: título, texto, assinatura e logo. Termina igual ao card estático.
Gerar de novo: `python3 scripts/video.py <fonts Sora> assets/logo producao/2026-retrospectiva/capa/fotos/tacas.jpg producao/2026-reveillon/card-ano-novo-2027.mp4`.
