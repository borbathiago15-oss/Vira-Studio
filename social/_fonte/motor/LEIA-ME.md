# Motor de Reels VIRA (Fase Clara)

Este motor gera, a partir de um roteiro em `posts/<slug>.js`, três arquivos em `social/<slug>/`:
- o Reel 9:16 sem narração (`.mp4`);
- a capa (`-capa.png`);
- a versão estática 4:5 (`-estatico.png`).

## Uso
1. Requisitos: Python com Playwright (o Chromium já vem instalado) e ffmpeg.
2. Copie um roteiro de `posts/` e troque o nome para `AAAA-MM-DD-tema.js`.
3. Rode `python3 render.py AAAA-MM-DD-tema`. Para escolher o segundo da capa, acrescente o número no fim, por exemplo `2.5`.
4. Escreva a legenda em `social/<slug>/<slug>.txt`.

## Tipos de tela (`screens`, cada uma com `d` = duração em segundos)
- `hook`: `kicker` (opcional) + `h`. Texto entre `[colchetes]` ganha o marca-texto dourado.
- `list`: `h` + `items[]` + `mark` (`?`, `−`, `✓`).
- `bars`: `h` + `bars[{l,v,txt}]` + `max`, `gap` e `note`, todos opcionais. Número inventado leva `note: 'Valores ilustrativos'`.
- `say`: frase forte em `h` + `sub` (opcional).
- `img`: `h` + `src` (caminho relativo ao motor, imagem com dados de exemplo) + `cap`.
- `end`: cartão preto do diagnóstico. `s`, `h` e `b` são opcionais.

O `tag` do post aparece no canto superior direito. Duração ideal: 13 a 16 s.
