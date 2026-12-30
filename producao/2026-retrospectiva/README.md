# Retrospectiva Conecta 2026 (horizontal)

**Versão atual: v10** · `retrospectiva-conecta-2026-v10.mp4` · 3min30s

## Capa

`capa/`: capa do post em 3 formatos, no padrão do manual (navy, título leve com
**histórias** em negrito turquesa, tag RETROSPECTIVA 2026, assinatura e wordmark
oficial em PNG). Foto: o grupo na confraternização.
- `capa-reels-1080x1920.png`: capa do Reels; o texto fica dentro da área que o
  grid mostra (1080x1350, y 285 a 1635).
- `capa-feed-1080x1350.png` e `capa-horizontal-1920x1080.png` (YouTube/LinkedIn).
- Gerar de novo: `python3 scripts/capa.py <fonts Sora> insercoes/confraternizacao/f1.jpg assets/logo/conecta-wordmark-branco.png capa`.

### Opções de capa do Reels (1080x1920)

`capa/opcoes/`, com as fotos do brinde em `capa/fotos/` (capturas de tela, sem as
faixas pretas). Gerar de novo: `python3 scripts/capa_opcoes.py <fonts Sora> capa/fotos assets/logo/conecta-wordmark-branco.png capa/opcoes`.
1. Taças do Conecta em tela cheia, texto embaixo.
2. Brinde do grupo em tela cheia, texto embaixo.
3. Brinde com o título em cima, foto ocupando o centro.
4. Díptico: taças e brinde lado a lado.

## v10

- Na última cena, abaixo do logo CONECTA 2026: "Que venha **2027**!" (Sora Light
  branca, 2027 em ExtraBold). Entra com fade 1,8 s depois do início da animação
  final, e a cena final fica 1,5 s a mais para dar tempo de ler.
- Passo extra depois do `montar.py`: `python3 scripts/finalizar.py <fonts> <video montado> <saida.mp4>`.

## v9

- **Pitch do Livro:** +3,5 s no fim da seção, antes do card 05: duas fotos lado a
  lado (nucleada lendo "DNA do Negócio e da Vida" | "O Cavaleiro Preso na Armadura").
- **Visitas 1:1:** +4 s no fim da seção, antes do card 03: três fotos na Clínica
  Juliana Kerbes, lado a lado.
- Restos de cards antigos: no v1, os cards 02, 04, 07, 09 e 29 fundem com a cena
  seguinte por 0,5 a 0,6 s, e a tela antiga aparecia depois do card novo. Agora o
  v1 é retomado depois dessa transição (`SPAN` em `scripts/montar.py`). Conferido
  quadro a quadro depois de cada card.

## v8

- Todos os títulos dos cards em **CAIXA ALTA e bold** (Sora Bold; a palavra-chave
  segue em ExtraBold). Ex.: CEO DE SI MESMO, PITCH DE TRAJETÓRIA. Subtítulos,
  listas e tags não mudaram.
- "Rap do Conecta" passou a se chamar **HAPPY CONECTA** (o arquivo do card segue `cards/rap.png`).
- Eventos externos aparecia 2 vezes: no v1, a tela antiga "07 EVENTOS EXTERNOS"
  fica até 122,5 s fundindo com o mosaico. Agora o v1 volta só em 122,5 s
  (`SPAN["c07"]=6.6` em `scripts/montar.py`) e sobra apenas o card novo.

## v7

- **Confraternização** é o último evento: depois do Rap e antes da frase final.
  Card "**Confraternização**" (2,5 s) + 24 s de cenas (`insercoes/confraternizacao/conf_extra.mp4`):
  1. 4 s · taças Conecta | vídeo das nucleadas brindando (câmera lenta) | foto com o presente
  2. 4 s · foto das premiadas com os troféus | vídeo do brinde
  3. 4 s · vídeo do karaokê | foto das seis nucleadas
  4. 4 s · foto dos homens do núcleo | vídeo do salão
  5. 8 s · **fechamento**: vídeo do brinde geral | **último vídeo (pista cantando)** no
     centro | foto oficial do grupo com os troféus
- Ordem final: … 29 Pitch de Trajetória · Rap do Conecta · Confraternização ·
  frase "2026 foi feito de conexões que viraram histórias." · logo CONECTA 2026.

## v6

- **Rap do Conecta** (na v8 renomeado para Happy Conecta) entra como penúltimo evento, depois de Pitch de Trajetória e
  antes da frase final: card "Rap do **Conecta**" (sem número, 2,5 s) + 3 telas de
  3,5 s com duas cenas diferentes lado a lado (`insercoes/rap-do-conecta/rap_extra.mp4`):
  1. Grazi no palco | plateia
  2. palestrante do painel | pista com as luzes
  3. brinde "Entre brindes e ideias" | foto do grupo no Beck Pub (quadro congelado
     do vídeo, porque a foto dura só 2 s no original)
  Fonte: `RAP_Conecta.mp4` (540×960, 3min33s), enviado pela Kelly; não versionado aqui.

## v5

- **CEO de Si Mesmo** ganhou 14 s de material novo, depois das cenas que já
  existiam e antes do card 09 (fontes em `insercoes/ceo-de-si-mesmo/`, trecho
  montado em `ceo_extra.mp4`):
  1. 5 s · foto selfie | vídeo da corrida | foto na frente da ACIGRA
  2. 5 s · foto do grupo Sunset Wellness | vídeo do buffet | selfie do evento
  3. 4 s · foto com as sacolas Sunset Wellness | selfie na academia
  Mesmo estilo do resto: painéis verticais lado a lado, estourados (cover-crop).
- "EVENTOS EXTERNOS" gravado sobre o mosaico de fotos também foi apagado: o
  título aparece só no card 07. "MARCAS E LÍDERES" continua.
- `scripts/montar.py` reescrito: `python3 montar.py <pasta de trabalho> <pasta do mp4 v1> <saida.mp4>`.
  A pasta de trabalho precisa ter `cards_v2/` (os PNGs de `cards/`) e `ceo_extra.mp4`.

## v4 (ajustes pedidos pela Kelly)

- Tirados os cards "Atividades do Conecta 2026" e "As trilhas" (lista das reuniões).
- "Visitas 1:1" aparece só no card 02: o título gravado na cena de fotos foi
  apagado (`delogo` na cena, ver `EXTRA` em `scripts/montar.py`).
- Card 05 junta tudo numa tela: Divulgação do **livro** + "Livro da nossa
  nucleada **Kelly Albert**". O card separado da Kelly saiu.
- "Eventos externos" aparece só no card 07: as duas listas de eventos ficaram
  sem a tag.
- Os cards removidos ficam definidos em `REMOVER` (`scripts/montar.py`). Os PNGs
  continuam em `cards/` caso precisem voltar.

## v3 (ajustes pedidos pela Kelly)

- Cards mais curtos: títulos com **2,5 s** e listas com **4 s** (antes 6 s). A
  regra antiga de "mínimo 6 s por card" deixa de valer para este vídeo.
- Frase do título **toda em branco**: a palavra-chave continua em negrito, mas em
  **branco** (não turquesa). Vale também para o rótulo das listas. Número e
  tags seguem em turquesa.
- **Sem o logo CONECTA nos cards de título** (abertura "Atividades", numerados e
  Kelly Albert). As listas mantêm o wordmark no rodapé.
- Escolha específica deste vídeo; o manual da marca não muda.

## v2

Vídeo: `retrospectiva-conecta-2026-v2.mp4` · 1920×1080 · 30 fps · 3min32s · sem áudio.

## O que mudou em relação à v1

A v1 está no repositório **SistemaKA**, branch `claude/conecta-repository-7h00xx`,
em `conecta/midia/videos_finais/` (o README da v1 fica em `retrospectiva_2026_fontes/`).
A v2 mantém **toda a montagem, os tempos e os fades** da v1 (cada card com 6,0 s e
fade de 0,3 s) e troca só os **17 cards de seção** pelo padrão do manual:

- Título em **Sora leve** com a **palavra-chave em negrito turquesa**
  (ex.: Visitas **técnicas**), em vez de tudo em ExtraBold maiúsculo.
- Número decorativo em Sora ExtraLight grande, turquesa.
- Tags em MAIÚSCULAS turquesa espaçadas (RETROSPECTIVA, EVENTOS EXTERNOS…).
- Listas com o rótulo em turquesa e a descrição em leve (regra da Lista).
- Wordmark oficial (`assets/logo/conecta-wordmark-branco.png`) no rodapé.
- "Pitch livro · 25 títulos" virou Pitch do **livro** + subtítulo "25 títulos".

## Como refazer

```bash
python3 scripts/gencards_v2.py <pasta fonts Sora> ../../assets/logo/conecta-wordmark-branco.png cards
```

`scripts/montar.py <pasta com cards_v2/> <pasta com o mp4 da v1>` substitui os cards
no vídeo original nos tempos registrados no próprio script.

## Pendências (fora dos cards)

Ainda vêm da v1 e não seguem 100% o manual: os rótulos gravados sobre as cenas
(VISITAS 1:1, PITCHS DO LIVRO, MARCAS E LÍDERES, CAPACITAÇÕES INTERNAS), a frase
final em SemiBold e o "PITCHS" (o certo é "PITCHES" ou "PITCH").
