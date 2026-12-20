# ferramentas/ · scripts da agência

Scripts usados pelos agentes do D1 (`analista-tendencias`, `engenheiro-reverso`). Sem dependências além de Python 3, `ffmpeg`, `yt-dlp` e `faster-whisper`.

| Script | Faz | Quem usa |
|---|---|---|
| `apify_run.py` | Roda um Actor do Apify (Instagram, YouTube, Google) com teto de gasto, anonimiza quem comentou e salva em `06-ciclo/dados-brutos/` | analista-tendencias |
| `ranquear.py` | Normaliza os dados (Apify, yt-dlp, CSV manual), calcula o múltiplo sobre a mediana de cada conta, ranqueia por métrica e monta a fila de engenharia reversa | analista-tendencias |
| `decupar_video.py` | Baixa o vídeo, detecta cortes, extrai frames e mosaicos, transcreve com tempo por palavra e mede o gancho falado | engenheiro-reverso |
| `video_narrado.py` | Renderiza um Reels sem rosto (1080x1920, 30 fps) a partir do roteiro JSON do `editor-video`, da narração (voz clonada) e do tempo de cada palavra: cenas sincronizadas com a fala, legenda palavra a palavra, barra de progresso, aviso legal fixo, efeitos de transição, capa e SRT | Chefe (depois do `editor-video`) |
| `narrar_elevenlabs.py` | Gera a narração do roteiro com a voz clonada do ElevenLabs (voz do agente "Consultor Vero Consórcios") e salva o tempo de cada palavra no formato da agência; registra os caracteres gastos em `06-ciclo/dados-brutos/gastos-elevenlabs.csv` | Chefe |
| `video_liquid_glass.py` | Renderiza o mesmo roteiro no visual **Liquid Glass V2 do site da Vero** (HTML + Chromium): fundo do hero animado, nav de vidro com logo e partes da série, card de vidro que muda de forma a cada cena, legenda com a pílula do botão do site, efeitos sonoros, capa e SRT. **Padrão para os reels da Vero** | Chefe (depois do `editor-video`) |

## Pré-requisitos

```bash
pip3 install faster-whisper yt-dlp
```

`ffmpeg` já vem no ambiente. O primeiro uso do `decupar_video.py` baixa o modelo `small` do whisper (cerca de 500 MB, uma vez só).

## Credenciais

- **Apify:** token salvo como segredo de rede do ambiente para o host `api.apify.com` (o proxy injeta o token; o script não o vê). Fora da nuvem, `export APIFY_TOKEN=...`.
- **YouTube:** o `yt-dlp` lê dados públicos sem chave.

## Atores do Apify usados

| Ator | Para quê | Campos principais |
|---|---|---|
| `apify/instagram-reel-scraper` | Reels de uma lista de contas | views, curtidas, comentários, compartilhamentos (opcional), duração, `videoUrl`, transcrição (opcional) |
| `apify/instagram-post-scraper` | Posts do feed (fotos, carrosséis, vídeos) de uma lista de contas · US$ 0,0017 por post + US$ 0,001 de detalhes (plano grátis) | curtidas, comentários, legenda, tipo (`Sidecar` = carrossel), views dos vídeos |
| `apify/instagram-scraper` | Posts de perfis ou hashtags (alternativa mais cara: US$ 0,0027 por resultado) | curtidas, comentários, legenda, tipo |
| `apify/instagram-profile-scraper` | Perfis | seguidores, nº de posts, bio |
| `apify/instagram-hashtag-scraper` | Descoberta por hashtag | posts mais relevantes ou recentes |

Sempre use `--teto-usd`. A mídia baixada fica em `06-ciclo/dados-brutos/midia/` (no `.gitignore`).

## Narração com a voz do Consultor Vero (`narrar_elevenlabs.py`)

A chave do ElevenLabs está salva como segredo de rede do ambiente "VERO - Agência de Marketing" (host `api.elevenlabs.io`, cabeçalho `xi-api-key`): o proxy injeta a chave e o script nunca a vê. A chave tem permissão de text-to-speech, mas não de listar vozes nem ler a assinatura (para isso, use o conector ElevenLabs do claude.ai).

```bash
python3 ferramentas/narrar_elevenlabs.py \
  --roteiro 03-video/rascunhos/<roteiro>.md --voz qygb11ioNi58ktgX62ge --modelo eleven_v3 --estabilidade 0.5 \
  --saida-audio 03-video/rascunhos/midia/<nome>_voz-elevenlabs.mp3 \
  --saida-tempos 03-video/rascunhos/midia/<nome>_timestamps-elevenlabs.json --slug <nome>
```

- `qygb11ioNi58ktgX62ge` = voz clonada "Gabriel Bavaresco", a mesma do agente "Consultor Vero Consórcios".
- `eleven_v3` é o motor expressivo do agente; a estabilidade aceita só 0.0, 0.5 (natural) ou 1.0. Para leitura mais estável, `--modelo eleven_multilingual_v2`.
- Custa 1 caractere do plano por caractere da fala (~730 por reel de 45 s). Plano Starter: 30 mil por mês.
- Escreva a fala com números por extenso, como se fala; a legenda mostra os algarismos com `legenda_trocas` (abaixo).

## Reel no visual do site (`video_liquid_glass.py`)

Visual em `ferramentas/modelos/reels-liquid-glass/` (`reel.html` com os tokens do site, `render.js`, fontes Manrope e Poppins com licença OFL, logo e textura). Lê o mesmo roteiro JSON do `video_narrado.py`.

```bash
python3 ferramentas/video_liquid_glass.py \
  --roteiro 03-video/rascunhos/<roteiro>.md \
  --audio 03-video/rascunhos/midia/<nome>_voz-elevenlabs.mp3 \
  --timestamps 03-video/rascunhos/midia/<nome>_timestamps-elevenlabs.json \
  --ritmo 1.08 --handle @veroconsorcios \
  --saida 03-video/rascunhos/midia/<nome>.mp4 --capa 03-video/rascunhos/midia/<nome>_capa.jpg --srt 03-video/rascunhos/midia/<nome>.srt
```

- Revisão rápida: `--quadros 0,4.5,12 --dir-quadros <pasta>` (PNGs 1080x1920). Renderizar 45 s leva cerca de 4 minutos com `--workers 3` (teste de 2026-12-20: 1.373 quadros em 213 s).
- `--ritmo 1.08` acelera a voz 8% sem mudar o tom (a voz do v3 sai calma, cerca de 149 palavras por minuto).
- Campos extras do roteiro: `serie` (rótulo da série), `partes` (nomes no seletor da nav; padrão: tirados dos tópicos), `legenda_trocas` (ex.: `{"vinte por cento": "20%"}`), `apoio` + `apoio_inicio` no tópico (linha extra com 12 meses marcados, e o card cresce), `rotulo` no alerta (padrão "Atenção").
- Alertas com dois-pontos quebram a linha depois deles ("Empate:" em destaque). Títulos de tópico encolhem até caber numa linha.
- Música: não há trilha. Ao publicar, acrescente um áudio em alta do Instagram em volume baixo (5 a 10%).

## Vídeo sem rosto (`video_narrado.py`, visual neutro v1)

Fluxo: `editor-video` escreve o roteiro com um bloco ```json → o Chefe gera a narração com a voz clonada (HeyGen `create_speech` com `with_timestamps`, ou ElevenLabs quando conectado) → salva o áudio e os tempos em `03-video/rascunhos/midia/` → roda o script → `auditor-qualidade` → aprovação → agendamento.

```bash
python3 ferramentas/video_narrado.py \
  --roteiro 03-video/rascunhos/<arquivo-do-roteiro>.md \
  --audio 03-video/rascunhos/midia/<voz>.wav \
  --timestamps 03-video/rascunhos/midia/<tempos>.json \
  --handle @veroconsorcios \
  --saida 03-video/rascunhos/midia/<reel>.mp4 --capa 03-video/rascunhos/midia/<capa>.png --srt 03-video/rascunhos/midia/<legenda>.srt
```

Revisão sem renderizar tudo: `--quadros 0,3.5,12 --dir-quadros <pasta>` gera só esses quadros em PNG.

Campos do roteiro JSON: `texto_fala` (fala completa), `cenas` (lista), `aviso_rodape`, `legenda_post`, `capa`. Toda cena tem `tipo` e `inicio` (trecho literal da fala em que entra; precisa ser único e estar na ordem). Por tipo:

| tipo | campos | o que aparece |
|---|---|---|
| `gancho` | `texto`, `destaque` (opcional: `destaque_inicio`) | 1ª frase gigante; o destaque ganha cor e sublinhado quando é falado. Visível desde o quadro 0 |
| `topico` | `numero` (ex.: "1/3"), `texto`, `sub` | selo do número, título grande e subtítulo; vira trilha no topo nas cenas seguintes |
| `numero` | `valor` (ex.: "20%"), `texto`, `nota` | número contando até o valor |
| `barra` | `total`, `parte_pct`, `parte_rotulo`, `resto_rotulo`, `nota` (opcionais: `divisao_inicio`, `resto_inicio`) | barra que se divide na parte e no resto, sincronizada com a fala |
| `alerta` | `texto` | cartão com ícone de atenção |
| `cta` | `texto`, `sub` | chamada final com botão "Seguir" pulsando |

Paleta neutra de trabalho; troque com `--paleta cores.json`. Para a Vero, use o `video_liquid_glass.py`. Áreas seguras do Reels respeitadas (topo e base cobertos pela interface do app). Mídia gerada fica fora do git (`**/midia/*.mp4`, `*.wav`, `*.mp3`).
