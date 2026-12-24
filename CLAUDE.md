# Instruções para a IA · Marca Conecta

Você está no repositório-mestre da marca **Conecta · Núcleo de Negócios
ACIGRA**, um cliente da **KA | Inteligência para Marcas** (Kelly Albert). Use-o
como fonte de verdade antes de criar ou revisar qualquer coisa do Conecta.

## Ordem de leitura

1. `README.md`: visão geral e mapa do repositório.
2. `01-estrategia/posicionamento-e-essencia.md`: o que a marca é e o que diz.
3. `02-identidade-visual/README.md` e os arquivos `01` a `06`: o visual.
4. `tokens/conecta-tokens.css` (ou `.json`): valores exatos para código.

## Regras inegociáveis

**Visual**
- Navy `#1B2A4A` dominante · Turquesa `#00CEC9` como **acento único** · Warm
  `#FAF9F7` como fundo claro (nunca `#FFFFFF` puro como fundo).
- Turquesa **nunca** é fundo inteiro de card (a única exceção é a capa de
  destaque turquesa já entregue).
- Fonte **Sora** apenas. Título em peso leve (200 a 300). A palavra-chave fica em
  **negrito turquesa**. **Nunca itálico.**
- **Pontuação e aspas acompanham a cor da palavra a que estão coladas**: se a
  palavra está em destaque turquesa, o ponto, o "?", a vírgula e as aspas
  depois dela também ficam turquesa (ex.: "**2027?**" inteiro em turquesa).
  Depois de palavra na cor do texto, ficam na cor do texto.
- Tag de categoria: MAIÚSCULAS, turquesa, letras espaçadas, sem emoji.
- Logo: **nunca redesenhar nem recriar em SVG**. Use os PNGs de `assets/logo/`
  (fundo escuro: branco ou turquesa; fundo claro: navy).
- Feed: alternar fundos, **nunca 2 cards navy seguidos**.
- Formatos: 1080×1350 (feed), 1080×1920 (story), 1080×1080, 1920×1080.
- **Reels (vídeo)**: títulos em Outfit 800 e legendas em Inter Tight 500,
  conforme `producao/PADRAO-REELS.md` (exceção à regra "só Sora").

**Verbal**
- Tom editorial, sóbrio, humano e profissional.
- **Sem emoji.** Sem travessão (—) em texto corrido de peças públicas; usar
  "·" ou ":".
- Falar da **transformação** (desenvolvimento, confiança, rede de apoio,
  oportunidades), não só das atividades ("temos reuniões, palestras…").
- Evitar o discurso genérico de "conexão humana": mostrar **o que o Conecta
  faz de diferente** (Pitch de Trajetória, 1:1, Conecta Leitura, Trilha
  Capacitar, visitas empresariais).
- Não afirmar resultados como alcançados sem depoimento, dado ou caso real.
- Quem participa é **nucleado(a)**.
- Assinatura: *Pessoas que fortalecem pessoas. Negócios que crescem juntos.*
- Os valores de out/2026 ainda **não foram aprovados formalmente** pelo núcleo.
  Ver "Pontos em aberto" no documento de estratégia.

## Onde as peças são produzidas

- Cards do Instagram: **Estúdio de Marca KA**
  (https://estudiodemarca.kellyalbert.com.br/conecta). O código desses cards
  está espelhado em `codigo-estudio/` (o original fica no repo SistemaKA,
  branch `estudiodemarca`, pasta `estudio-marca-ka/`).
- Guia de Negócios: `guia-de-negocios/index.html` (publicado em
  https://guiaconecta.netlify.app). O deploy do Netlify ainda sai do repo
  SistemaKA (branch `claude/conecta-repository-7h00xx`, pasta `conecta/`): ao
  alterar o guia lá, copie a versão nova para `guia-de-negocios/` aqui.
- Foto, logo e dados de cada nucleado: `assets/nucleados/` (fotos, logos e
  `nucleados.csv`). Ao trocar foto, logo ou descrição no guia, atualize aqui.
- Biblioteca de mídia (logos dos nucleados, fotos de eventos, vídeos, PDFs,
  campanha 2027): `midia/`.

## Modelos de peças

Antes de criar carrossel, card comemorativo, story, capa ou Reels, leia
`02-identidade-visual/08-modelos-de-pecas.md`: lá estão os modelos prontos
(geradores) e o padrão de texto, elementos, fotos e legendas.

## Ao alterar algo

Se mudar uma regra, cor ou layout, atualize o arquivo `.md` correspondente e
os `tokens/`, para que o próximo chat encontre a versão certa.
