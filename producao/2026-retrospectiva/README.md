# Retrospectiva Conecta 2026 · v2 (horizontal, alinhada ao manual)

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
