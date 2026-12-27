# Conecta 2027 | Visão de Quem Empreende

Série de carrosséis de fim de ano que dá protagonismo aos nucleados do Conecta.
Cada nucleado responde às mesmas 3 perguntas sobre 2027.

- Formato: carrossel Instagram **1080x1350**, identidade do Conecta
  (azul-marinho + teal `#00CEC9` + fonte Sora + logo/marca d'água do Conecta).
- Estrutura: **capa** (nome da série + foto + nome + marca da empresa + pergunta
  principal) → **perguntas + respostas** (uma ideia por slide, termos e 2027 em
  destaque teal) → **encerramento** (frase de impacto + convite à interação).
- Fotos: usar a imagem do nucleado que está no **guia** (guiaconecta.netlify.app).
- Uma pasta por nucleado (ex.: `fefa/`), com os slides, a foto/marca usadas,
  o gerador e a legenda.
- As respostas são fiéis ao texto enviado pelo empresário (só clareza/concisão),
  sem inventar informações.

## Carrosséis gerados (17/12/2026)

19 carrosséis no padrão da Fefa, um por pasta (aline, andrea, bruna, carolina,
eloisa, eveline, fernanda-chanas, gabriela, grazi, jaina, jaqueline, juliana,
jussara, luiza, marui, pedro, suzana-natalia, zila, zita). Cada pasta tem os 7
slides, o `config.json` com os textos e a `legenda.txt` (sem emoji, sem travessão).

Para gerar de novo: `python3 gerador.py <pasta>/config.json` (o gerador usa as
fotos de `assets/nucleados/fotos/` e as fontes Sora de `midia/videos_finais/`;
ajuste os caminhos ROOT e PHOTOS no topo se rodar em outro lugar).

Cópia de entrega no Google Drive: 23 - Conecta › Carrosséis 2027 - Nuclados,
uma pasta por nucleado com os slides e o doc da legenda.

## Modelo do chat de dez/2026 (`_modelo/`)

`_modelo/render.js` gera o mesmo carrossel em 8 cards a partir de um
`dados.json` (Node + Playwright, Sora, logos de `assets/logo/`):

    node midia/campanha_2027/_modelo/render.js <pasta> [tema] [destaque]

Temas: padrao (azul-marinho), claro, teal (com destaque `vivo`), petroleo,
esmeralda, ardosia. Exemplos com os primeiros nucleados em `_modelo/exemplos/`
e o carrossel da Kely Souza em `kely/`. O padrão completo (textos, cores,
pontuação, legendas) está em `02-identidade-visual/08-modelos-de-pecas.md`.
Controle de quem entregou: `controle.md`.

## Versão quadrada 1080x1080

Todos os 23 carrosséis também existem em 1080x1080, na pasta
`slides-1080x1080/` de cada nucleado (mesmos textos, fotos e cores; o layout
foi refeito para o quadrado, não cortado). Para gerar:

    CONECTA_FORMATO=quadrado python3 midia/campanha_2027/gerador.py midia/campanha_2027/<pasta>/config.json

Sem a variável, o gerador continua produzindo o 1080x1350 em `slides/`
(idêntico ao aprovado). No quadrado, respostas longas podem ocupar um card a
mais ou a menos que no 1080x1350.
