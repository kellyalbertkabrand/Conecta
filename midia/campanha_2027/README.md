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

## Padrão de 8 cards (dez/2026) · gerador automático

Versão enxuta aprovada a partir da Fefa: **uma pergunta por card navy, a
resposta inteira no card claro seguinte**, alternando fundos.

| # | Fundo | Conteúdo |
| --- | --- | --- |
| 01 | navy | tag da série + foto + nome + **1. pergunta** dentro da elipse + "arraste →" |
| 02 | claro | aspas + resposta 1 (até 3 parágrafos) |
| 03 | navy | foto pequena + nome + papel em cima · **2. pergunta** na elipse |
| 04 | claro | resposta 2 |
| 05 | navy | foto pequena + nome + papel em cima · **3. pergunta** na elipse |
| 06 | claro | resposta 3 |
| 07 | navy | frase de impacto entre aspas + foto + nome (mesmo tamanho dos cards 03 e 05) |
| 08 | claro | convite grande: "E você, como está preparando a sua empresa para 2027?" (linhas equilibradas) + "Conte aqui nos comentários." + seta |

Elementos fixos: Sora, navy com brilho turquesa no canto superior direito,
elipse turquesa com traço "feito à mão", palavra-chave e "2027" em turquesa
(no claro, turquesa escuro `#0B8C80` para leitura).

### Como gerar para um novo nucleado

1. Criar a pasta `midia/campanha_2027/<apelido>/` com um `dados.json`
   (copie `fefa/dados.json`): `nome`, `papel` ("Nucleada/Nucleado do
   Conecta"), `foto` (caminho para `assets/nucleados/fotos/...`), `respostas`
   (3 listas de parágrafos) e `frase` (encerramento). Destaques entre
   `*asteriscos*`. Perguntas (a 3 é "Que ações você já colocará em prática a partir de janeiro de 2027?"), tag e convite já vêm prontos (podem ser
   sobrescritos no JSON com `perguntas`, `tag`, `cta`, `cta2`).
2. Rodar: `node midia/campanha_2027/_modelo/render.js midia/campanha_2027/<apelido>`
3. Os PNGs saem em `<apelido>/cards/card01.png` a `card08.png` (1080x1350).

Cuidados: respostas fiéis ao que o nucleado enviou (só clareza e concisão);
até ~60 palavras por parágrafo e 3 parágrafos por card; sem emoji e sem
travessão na legenda.

Os `slide01` a `slide14.png` e o `gerador_fefa.py` da Fefa são a versão
anterior (14 slides), mantidos como histórico.
