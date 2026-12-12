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

### Padrão da legenda (vale para todos os carrosséis da série)

1. Abre com `Conecta 2027 | Visão de Quem Empreende`.
2. Apresenta o nucleado **marcando o @** (enquanto não houver o perfil
   confirmado, usar um provisório, ex.: `@fefa`, e trocar antes de publicar),
   seguido do nome completo e do que faz.
3. Resume a visão para 2027 e as ações a partir de janeiro, fiel às respostas.
4. Liga a visão ao que move o Conecta (sem afirmar resultados não comprovados).
5. Fecha com: `E você, como está preparando a sua empresa para 2027? Conte aqui nos comentários.`
6. Assinatura: `Pessoas que fortalecem pessoas. Negócios que crescem juntos.`
7. **Hashtags: sempre 5.** As 3 fixas, nesta ordem: `#acigra #conecta #gravatai`,
   mais 2 ligadas ao tema de empreendedorismo do conteúdo
   (ex.: `#empreendedorismo #planejamento`).

Sem emoji e sem travessão.

### Temas de cor

**Regra: só cores da paleta do Conecta** (`tokens/conecta-tokens.css`). Nenhum
hex fora dos tokens; brilhos usam as próprias cores da paleta com transparência.

| Tema | Cards escuros | Cards claros | Destaque no claro |
| --- | --- | --- | --- |
| `padrao` | navy oficial `#0A1222 > #0F1B33 > #1B2A4A`, brilho turquesa `#00CEC9` no alto à direita | warm `#FAF9F7` | teal `#1C9E8C` |
| `petroleo` | `#0A1222 > #0F1B33 > #16294A`, brilho teal `#1C9E8C` embaixo à esquerda | quase-branco `#EDF1F7 > ` gelo `#DBE4EC` | teal `#1C9E8C` |
| `claro` | (perguntas) warm `#FAF9F7`, texto navy | quase-branco `#EDF1F7 > ` gelo `#DBE4EC` | teal `#1C9E8C` |
| `esmeralda` | teal `#1C9E8C > ` marinho-profundo `#16294A > #0F1B33`, destaques turquesa-vivo `#2FE0D2`, tag branca | quase-branco `#EDF1F7 > ` gelo `#DBE4EC` | teal `#1C9E8C` |
| `teal` | teal `#1C9E8C` inteiro, brilho turquesa-vivo `#2FE0D2`, texto branco, destaque marinho-profundo `#16294A`, elipse e anel da foto brancos | quase-branco `#EDF1F7` | teal `#1C9E8C` |
| `ardosia` | aço `#73839E > ` ardósia `#52627E`, destaques turquesa-vivo `#2FE0D2` (contraste mais fraco) | gelo `#DBE4EC` | teal `#1C9E8C` |

Uso: `"tema": "<nome>"` no `dados.json` ou
`node midia/campanha_2027/_modelo/render.js midia/campanha_2027/<pasta> <tema>`
(sai em `cards-<tema>/`; o padrão sai em `cards/`).

| Nucleado | Tema |
| --- | --- |
| Fefa | padrao |
| Gabriela | claro (também gerado em padrao e petroleo) |
| Eveline | teal + destaque `vivo` (também gerado em esmeralda e ardosia) |
| Grazi | padrao |
| Melissa | claro |

### Destaque nos cards escuros (opcional)

`"destaque"` no `dados.json` muda a cor da palavra-chave nos cards escuros:
`vivo` (turquesa-vivo `#2FE0D2`), `branco` (keyword branca, texto gelo) ou
`grifo` (keyword branca com grifo marinho-profundo). No tema `teal`, usar
`vivo`: o azul-marinho no destaque foi reprovado.

### Rodízio de tons (regra da série)

Cada carrossel usa um tom de fundo, sempre em rodízio, nesta ordem:
**padrao (navy) > claro > teal (destaque `vivo`)** e recomeça. Conferir a
tabela acima para saber qual é o próximo.

Respostas curtas: o gerador aumenta a fonte automaticamente (até 66px) para o
card não ficar vazio; respostas longas reduzem até 36px.

### Pontuação e aspas (regra da série e da marca)

Ponto, vírgula, dois-pontos, "?", "!" e aspas **acompanham a cor da palavra a
que estão colados**. Depois de destaque turquesa, ficam turquesa: "**2027?**"
inteiro em turquesa, “…**se fortalece por dentro.”** com ponto e aspas em
turquesa. Depois de texto comum, ficam na cor do texto. O gerador faz isso
sozinho. As aspas decorativas dos cards de resposta ficam na cor do destaque.
