# Modelo de reel · Liquid Glass V2 (Vero Consórcios)

Visual dos reels sem rosto da Vero, com os mesmos tokens do site (HTML "Liquid Glass V2" enviado pelo usuário em 2026-12-20). Quem usa este modelo é o `ferramentas/video_liquid_glass.py`; não precisa rodar nada daqui à mão.

## Arquivos

| Arquivo | O que é |
|---|---|
| `reel.html` | A tela do reel: 360x640 px CSS, renderizada com escala 3 (1080x1920). Expõe `iniciar(dados)`, `renderAt(t)` e `renderCapa()`. Não usa animação CSS: cada quadro é calculado a partir de `t`, então o render é determinístico. |
| `render.js` | Abre o `reel.html` no Chromium do Playwright, captura os quadros em PNG e entrega MP4 mudo (em trechos paralelos), PNGs de revisão ou a capa. |
| `fontes/` | Manrope (400 a 800) e Poppins (300 a 700), licença SIL OFL 1.1 (`OFL-Manrope.txt`, `OFL-Poppins.txt`). |
| `ativos/vero-logo-negativo.webp` | Logo para fundo escuro, extraído do HTML do site (há também `vero-logo-positivo.webp`, para fundo claro). |
| `ativos/grao.png` | Textura de grão de 4,5% que evita faixas (banding) nos degradês escuros. |

## Tokens do site usados

- Paleta: ink `#0D1B2A`, navy `#1B263B`, slate `#415A77`, steel `#778DA9`, mist `#E0E1DD`, steel claro `#A9B8CB`, fundo `#08121D`; semânticas success `#8CC5A2` e warning `#E3BE76`.
- Vidro: `--lg-tint`, `--lg-edge`, `--lg-spec` (borda especular com máscara), `--lg-hl`, `--lg-shadow-3`, blur 18 px e saturação 160%; nav com blur 22 px e saturação 180%.
- Componentes: `.label` (pílula com ponto), `.tag`, `.gi` (ícone em vidro), `.seg` (seletor), números no estilo `.kpi`, barra no degradê de `.bar` e botão primário mist com brilho (`--lg-btn-sheen`).
- Ênfase: `em` com o degradê `--em-grad`; alertas em warning.
- Movimento: `--lg-spring` (cubic-bezier .3, 1.4, .5, 1) nas entradas e `--lg-ease` nas transições.

## Fonte de títulos

O site usa "Famels" nos títulos, mas a fonte vem só por `local()` e não está no HTML. Este modelo usa **Manrope**, que é o segundo nome da pilha do site. Se a Vero tiver o arquivo da Famels com licença para vídeo, coloque em `fontes/` e acrescente o `@font-face` no topo do `reel.html`.

## Áreas seguras (1080x1920)

- Topo: a nav começa em 234 px, abaixo do cabeçalho do app.
- Card: centro em 810 px, altura até cerca de 840 px.
- Legenda: em 1272 px, largura até 840 px, longe dos botões da direita.
- Aviso de compliance: em 1488 px, acima do nome e da legenda do post.

## Cenas

`gancho`, `topico`, `numero`, `alerta`, `barra` e `cta`. Os campos são os mesmos do roteiro JSON do `editor-video`, mais os opcionais do `video_liquid_glass.py`: `serie`, `partes`, `legenda_trocas`, `apoio` e `apoio_inicio` no tópico, `rotulo` no alerta. Os campos estão descritos em `ferramentas/README.md`.
