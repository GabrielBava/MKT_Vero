# ferramentas/ · scripts da agência

Scripts usados pelos agentes do D1 (`analista-tendencias`, `engenheiro-reverso`). Sem dependências além de Python 3, `ffmpeg`, `yt-dlp` e `faster-whisper`.

| Script | Faz | Quem usa |
|---|---|---|
| `apify_run.py` | Roda um Actor do Apify (Instagram, YouTube, Google) com teto de gasto, anonimiza quem comentou e salva em `06-ciclo/dados-brutos/` | analista-tendencias |
| `ranquear.py` | Normaliza os dados (Apify, yt-dlp, CSV manual), calcula o múltiplo sobre a mediana de cada conta, ranqueia por métrica e monta a fila de engenharia reversa | analista-tendencias |
| `decupar_video.py` | Baixa o vídeo, detecta cortes, extrai frames e mosaicos, transcreve com tempo por palavra e mede o gancho falado | engenheiro-reverso |
| `video_narrado.py` | Renderiza um Reels sem rosto (1080x1920, 30 fps) a partir do roteiro JSON do `editor-video`, da narração (voz clonada) e do tempo de cada palavra: cenas sincronizadas com a fala, legenda palavra a palavra, barra de progresso, aviso legal fixo, efeitos de transição, capa e SRT | Chefe (depois do `editor-video`) |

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

## Vídeo sem rosto (`video_narrado.py`)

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

Paleta neutra de trabalho até a marca definir cores; troque com `--paleta cores.json`. Áreas seguras do Reels respeitadas (topo e base cobertos pela interface do app). Mídia gerada fica fora do git (`**/midia/*.mp4`, `*.wav`).
