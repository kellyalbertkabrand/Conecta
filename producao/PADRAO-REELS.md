# Padrão de títulos e legendas para Reels (1080 x 1920, vertical)

Vale para os Reels produzidos para o Conecta. **Exceção à regra "só Sora"**:
nos Reels, títulos em Outfit e legendas em Inter Tight (definido em dez/2026).
Cartões de marca (abertura/encerramento com logo) seguem em Sora.

## Título (caixa alta, bold)
- Outfit 800 (ExtraBold), caixa alta, branco, centralizado.
- 62 a 66 px; se a linha passar de 900 px, diminuir até caber.
- Sempre 2 linhas equilibradas, entrelinha cerca de 1,1.
- **Sempre no centro da tela** (centralizado na horizontal e na vertical,
  bloco centrado em y = 960 px). Ajuste de dez/2026: substitui a regra
  anterior de topo em y ≈ 370 a 420 px.
- **Exceção: título no topo** quando o centro da tela tem pessoas (plano aberto,
  foto de grupo): topo do título em y = 390 px, abaixo da barra superior do
  Instagram.
- Margens laterais mínimas de 90 px (texto entre x 90 e 990).
- Sombra bem leve: rgb(10,20,30) a 28%, desfoque 4 px, 2 px para baixo (ajuste
  de dez/2026: menos sombra no lettering). Sem tarja.
- Entrada: fade com leve desfoque que some, subindo 14 px, em 0,5 s. Saída: fade de 0,3 s.
- Título de abertura nos primeiros 5 a 7 s; outros só em momentos-chave.
- Faz sentido sozinho (sem som) e complementa a fala, sem repetir o que é dito.
- Fundo claro atrás do título: escurecer a faixa com degradê bem suave (até 16%), nunca tarja.

## Legenda (discreta)
- Inter Tight 500 (Medium), 46 px, branca, caixa normal, centralizada.
- Sombra suave: rgb(10,20,30) a 55%, desfoque 6 px, 3 px para baixo. Sem tarja.
- Até 4 palavras por vez, quebradas por sentido; nunca terminar com palavra
  curta solta (a, o, de, da, do, que, com...).
- Largura máxima 720 px (x 180 a 900). Base da última linha em y ≈ 1400 px;
  nada abaixo disso nem à direita de x 940 (área do perfil e dos botões).
- Se não couber, 2 linhas equilibradas, cerca de 48 px entre elas, crescendo para cima.
- Sincronizada palavra a palavra com a fala.
- Não repete o título: se o título com a mesma frase estiver na tela, a legenda some.
- Fundo claro atrás da legenda: degradê suave no rodapé.

Implementação de referência: `producao/2026-encontro-dezembro/fonte-edicao/`
(`v2_*.py`, `v2_overlays.js`, `chunks_manual.py`).
