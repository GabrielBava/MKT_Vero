# ferramentas/ · scripts da agência

Scripts usados pelos agentes do D1 (`analista-tendencias`, `engenheiro-reverso`). Sem dependências além de Python 3, `ffmpeg`, `yt-dlp` e `faster-whisper`.

| Script | Faz | Quem usa |
|---|---|---|
| `apify_run.py` | Roda um Actor do Apify (Instagram, YouTube, Google) com teto de gasto, anonimiza quem comentou e salva em `06-ciclo/dados-brutos/` | analista-tendencias |
| `ranquear.py` | Normaliza os dados (Apify, yt-dlp, CSV manual), calcula o múltiplo sobre a mediana de cada conta, ranqueia por métrica e monta a fila de engenharia reversa | analista-tendencias |
| `decupar_video.py` | Baixa o vídeo, detecta cortes, extrai frames e mosaicos, transcreve com tempo por palavra e mede o gancho falado | engenheiro-reverso |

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
| `apify/instagram-scraper` | Posts (fotos, carrosséis, reels) de perfis ou hashtags | curtidas, comentários, legenda, tipo |
| `apify/instagram-profile-scraper` | Perfis | seguidores, nº de posts, bio |
| `apify/instagram-hashtag-scraper` | Descoberta por hashtag | posts mais relevantes ou recentes |

Sempre use `--teto-usd`. A mídia baixada fica em `06-ciclo/dados-brutos/midia/` (no `.gitignore`).
