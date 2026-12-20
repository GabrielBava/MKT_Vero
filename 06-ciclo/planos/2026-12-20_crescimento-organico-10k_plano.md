---
titulo: Crescimento orgânico no Instagram · 10 mil seguidores até 31/01/2027 (consórcios · Porto Alegre e região metropolitana)
tipo: plano
campanha: crescimento-organico-10k
agente: chefe-de-marketing
data: 2026-12-20
status: interno
---

## Objetivo e métrica
- **Objetivo de negócio:** construir audiência local qualificada para vender consórcio em Porto Alegre e região metropolitana (RMPA), 100% orgânico, sem anúncios.
- **Métrica principal e meta:** **10.000 seguidores** no Instagram da marca até **31/01/2027**.
  - Conta: [PENDENTE: @ do Instagram da marca]
  - Ponto de partida: [PENDENTE: seguidores em 20/12/2026]
- **Métricas de apoio (semanais):**
  - seguidores líquidos por semana;
  - views de reels por semana;
  - seguidores por 1.000 views de não seguidores;
  - mediana de views dos reels da conta;
  - % do público em Porto Alegre e RMPA (Insights de localização);
  - compartilhamentos e salvamentos por post.
- **Prazo:** 42 dias (20/12/2026 → 31/01/2027).

## Contexto e suposições
- **Nicho:** consórcios (imóvel, auto e serviços; produto foco [PENDENTE: confirmar em 00-marca/produtos-e-ofertas.md §2]).
- **Praça:** Porto Alegre/RS e região metropolitana. A administradora parceira está [PENDENTE].
- **Restrição:** 100% orgânico. Proibido comprar seguidores, curtidas ou views; proibido usar "follow/unfollow" automatizado ou grupos de engajamento. Isso viola os termos do Instagram e destrói o alcance.
- **Base da marca:** `00-marca/` ainda está em template. Pesquisa e planejamento podem rodar já; **peças públicas exigem o onboarding mínimo** (CLAUDE.md §4.1: identidade §1, §4 e §5; ICP §1, §4 e §8; produtos §2 e §3).
- **Conta da marca (inferência):** o time no Supermetrics se chama "veroconsorciosbr" e o repositório "MKT_Vero". `[INFERIDO — validar]` a marca é "Vero Consórcios".

### Realismo da meta `[INFERÊNCIA — validar com dados da conta]`
- **Ganho necessário** = 10.000 − seguidores atuais. Partindo de ~500, são ~9.500 em 42 dias, **~226 seguidores por dia**.
- **Views necessárias:** se a conta converter 1 seguidor a cada 150 a 300 views de não seguidores (medir nas 2 primeiras semanas), seriam **1,4 a 2,9 milhões de views** no período.
- **Para chegar lá:** isso só acontece com 1 a 3 reels passando de 100 mil views. Por isso a premissa é engenharia reversa de vencedores, não volume.
- **Leitura honesta:** é uma meta agressiva para nicho financeiro e local. Proposta de marcos:
  - 31/12: linha de base medida e 10 a 12 reels publicados;
  - 15/01: ~4.000;
  - 31/01: 10.000.

  Na reunião de 11/01, se a taxa real indicar que 10.000 não fecha, o Chefe propõe a meta revisada com dados.

## Hipóteses (registradas em 06-ciclo/registro-hipoteses.md)
- **H-001:** Se os reels seguirem moldes com múltiplo ≥ 3x no nicho (engenharia reversa), a mediana de views da conta sobe ≥ 3x em 3 semanas, porque formatos já validados no mesmo público reduzem a aposta.
- **H-002:** Se os conteúdos usarem referências locais (bairros, preços e situações de Porto Alegre e RMPA), a taxa de seguidores por mil views será ≥ 30% maior que a de conteúdos genéricos, porque relevância geográfica aumenta identificação e dá motivo para seguir uma conta local.
- **H-003:** Se publicarmos séries numeradas ("parte 1, 2, 3") com CTA de seguir para a próxima parte, os seguidores por mil views sobem ≥ 25% contra reels avulsos, porque a série promete continuidade, que é o motivo de seguir.

## Fases, agentes e entregáveis

| Fase | Agente | Entregável (caminho) | Depende de | Status |
|---|---|---|---|---|
| 0 · Plano | Chefe | este arquivo | — | ok |
| 0.1 · Conexões | usuário + Chefe | token do Apify como segredo de rede (`api.apify.com`) ✔; @ e seguidores atuais | — | parcial: falta o @ |
| 0.2 · Onboarding mínimo da marca | usuário + Chefe | `00-marca/` (perguntas 1, 2, 4, 5, 6) | — | pendente |
| 1a · Mapa de players | `analista-tendencias` (Modo A) | `01-referencias/tendencias/2026-12-2X_consorcio-poa_mapa-players.md` | 0.1 | aguardando |
| 1b · Radares ∥ | `analista-tendencias` ×3: B Instagram ∥ C YouTube ∥ D Busca | `01-referencias/tendencias/..._radar-instagram.md`, `_radar-youtube.md`, `_radar-busca.md` + fila em `06-ciclo/dados-brutos/` | 1a (B); C e D podem rodar já | aguardando |
| 1c · Engenharia reversa ∥ | `engenheiro-reverso` ×2 a 3 lotes de até 5 peças | `01-referencias/engenharia-reversa/..._engenharia-reversa.md` | 1b | aguardando |
| 1d · Síntese e moldes | `engenheiro-reverso` | `01-referencias/engenharia-reversa/..._consorcio-poa_sintese-padroes.md` (M-01...) | 1c | aguardando |
| 1e · Linha de base própria | `analista-tendencias` (Modo E) | radar da conta da marca | 0.1 | aguardando |
| 2a · Mensagem | `estrategista-mensagens` | pilares de conteúdo + ângulos de crescimento | 1d + 0.2 | aguardando |
| 2b · Direção ∥ | `diretor-conteudo` (pautas de Reels, 2 semanas) ∥ `diretor-copy` (carrosséis) ∥ `diretor-marca` (guia visual) | `03-video/planejamento/`, `02-criacao/planejamento/` | 2a | aguardando |
| 2c · Produção ∥ | `editor-video` ∥ `copywriter` → `criador-criativos` | `03-video/rascunhos/`, `02-criacao/rascunhos/` | 2b | aguardando |
| 3 · Auditoria | `auditor-qualidade` | `06-ciclo/auditorias/` | 2c | aguardando |
| 4 · Publicação | usuário (manual) ou Chefe via conector com `[APROVAR]` | `*/aprovados/` → publicado | 3 | aguardando |
| 5 · Otimização semanal | Workflow B + radar (Workflow K, Modo B) | relatórios e diretrizes | 4 | 28/12, 04/01, 11/01, 18/01, 25/01 e fechamento em 01/02 |

### Ritmo de publicação proposto `[INFERÊNCIA — ajustar após o radar]`
- 1 reel por dia (2 nos dias de maior audiência, segundo os Insights);
- 3 carrosséis por semana;
- stories diários com caixa de perguntas.

### Teto de gasto de coleta (Apify) [PENDENTE: aprovar]
- Proposta: até **US$ 3 por rodada semanal**. Estimativa: ~450 reels a US$ 0,0026 cada, mais perfis. Transcrição e decupagem rodam localmente, sem custo.
- O crédito gratuito mensal do Apify cobre poucas rodadas. Para rodar toda semana, deve ser preciso o plano pago de entrada. [VERIFICAR preço no site do Apify]

## Pedidos de aprovação e execuções
| Data/hora | Ação | Aprovado pelo usuário? | Resultado da ferramenta |
|---|---|---|---|
| 2026-12-20 | Teste de leitura: Apify `rag-web-browser` (busca Google "consórcio Porto Alegre instagram", 3 resultados) | leitura, não exige | 200 OK · encontrou @carolconsorcioporto e @edisonconsorcio |
| 2026-12-20 | Teste de leitura: Supermetrics `instagram_profile_lookup` | leitura, não exige | erro TRIAL_EXPIRED (teste expirou em 2026-12-07) |
| 2026-12-20 | Teste de leitura: Ahrefs `subscription-info` | leitura, não exige | plano Free, 0 unidades de workspace |
| 2026-12-20 | Teste local: `yt-dlp` busca no YouTube | leitura, não exige | ok (views e títulos de 8 vídeos) |
| 2026-12-20 | Token do Apify salvo como segredo de rede (`api.apify.com`) | formulário seguro preenchido pelo usuário | API respondeu 200 · plano FREE · US$ 5 de crédito mensal |
| 2026-12-20 | Validação ponta a ponta: `apify/instagram-reel-scraper` (5 reels de @carolconsorcioporto, teto US$ 0,10) → `ranquear.py` → `decupar_video.py` | leitura dentro de teto de teste | SUCCEEDED · custo US$ 0,001 · views, curtidas, comentários, duração e `videoUrl` ok · decupagem com transcrição, cortes e mosaicos ok |

## Próximos passos
1. Usuário: informar @ e seguidores atuais; aprovar o plano e o teto de coleta (token do Apify já salvo).
2. Chefe: disparar 1a (Modo A) e, em paralelo, 1b-C (YouTube) e 1b-D (Busca), que já rodam sem o token.
3. Em paralelo, onboarding mínimo de `00-marca/`.
