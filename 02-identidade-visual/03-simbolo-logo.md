# Conecta — Símbolo e Logo

> Arte oficial em `assets/logo/`. Código: `codigo-estudio/ConectaLogo.tsx`.
> **Nunca** recriar como SVG aproximado — usar sempre os PNGs oficiais.

## 1. O símbolo

Uma **espiral "C"** — um traço contínuo que enrola formando um C com um miolo
em espiral (dá a ideia de conexão/movimento). É a marca máxima do Conecta e
funciona sozinho (avatar, capa de destaque, assinatura).

## 2. Arquivos

| Arquivo | O que é | Cor |
| --- | --- | --- |
| `conecta-simbolo.png` | só o símbolo | Turquesa `#00CEC9` |
| `conecta-simbolo-branco.png` | só o símbolo | Branco |
| `conecta-simbolo-marinho.png` | só o símbolo | Navy `#1B2A4A` |
| `conecta-wordmark.png` | palavra "CONECTA" | Turquesa |
| `conecta-wordmark-branco.png` | palavra "CONECTA" | Branco |
| `conecta-wordmark-marinho.png` | palavra "CONECTA" | Navy |

Proporção do wordmark: `2198 / 375` (largura/altura). Arquivos refeitos em dez/2026 a partir do original completo (`midia/logos/conecta_e_parceiros/Conecta-nome-branco.png`): os PNGs antigos tinham a base do C, do O e do segundo C cortada.

## 3. Lockup (símbolo + palavra + tagline)

Componente `ConectaLogo` monta: **símbolo** + **CONECTA** + a tagline
**"NÚCLEO DE NEGÓCIOS ACIGRA"** (maiúsculas, espaçada).

- Prop `cor`: `'auto'` (segue o fundo) · `'branco'` · `'turquesa'` · `'navy'`.
  - `auto` = **branco** no fundo escuro (com leve sombra) / **turquesa** no claro.
- Prop `altura` controla o tamanho; a tagline e o wordmark escalam junto.
- Nos cards, a **cor do logo** é um controle (`cor_logo`): Automático ou fixa.

## 4. Assinatura discreta (só o ícone)

`ConectaIconeAssinatura` usa só o símbolo, com opacidade baixa, para assinar o
rodapé de alguns cards (ex.: o selo do card com foto no modo claro).

## 5. Regras de uso

- Fundo escuro → símbolo **branco** ou **turquesa**.
- Fundo claro → símbolo **navy** (ou turquesa).
- Turquesa como fundo → símbolo **navy** (contraste).
- Manter o símbolo **centralizado** e com respiro; não distorcer (usa
  `object-fit: contain`).

## Atenção: wordmark com a base cortada

Os arquivos `conecta-wordmark*.png` desta pasta (e os "Logo Conecta" em `midia/logos/`) têm a base das letras C, O e C cortada: falta o fim da curva embaixo.
A versão completa, recortada do arquivo oficial do Drive "logo conecta branco com fundo transparente.png", está em `conecta-wordmark-branco-completo.png`. Use esta versão em fundo escuro até existirem as versões completas em navy e turquesa.
