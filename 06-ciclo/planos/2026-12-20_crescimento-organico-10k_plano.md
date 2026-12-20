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
- **H-004:** Se publicarmos reels educativos sem rosto com a voz clonada (série Lances), a retenção aos 3 s e os seguidores por mil views ficam em pelo menos 80% dos reels com rosto, porque em conteúdo de processo o valor está na clareza da informação.

## Fases, agentes e entregáveis

| Fase | Agente | Entregável (caminho) | Depende de | Status |
|---|---|---|---|---|
| 0 · Plano | Chefe | este arquivo | — | ok |
| 0.1 · Conexões | usuário + Chefe | token do Apify ✔ · orçamento ✔ (US$ 1 a 2/semana a partir de 04/01) · @ da marca e seguidores atuais · Metricool concluído | — | parcial: falta o @ e o Metricool |
| 0.2 · Onboarding mínimo da marca | usuário + Chefe | `00-marca/` (perguntas 1, 2, 4, 5, 6) | — | pendente |
| 1a · Mapa de players | `analista-tendencias` (Modo A) | `01-referencias/tendencias/2026-12-2X_consorcio-poa_mapa-players.md` | 0.1 | aguardando |
| 1b · Radares ∥ | `analista-tendencias` ×3: B Instagram ∥ C YouTube ∥ D Busca | `01-referencias/tendencias/..._radar-instagram.md`, `_radar-youtube.md`, `_radar-busca.md` + fila em `06-ciclo/dados-brutos/` | 1a (B); C e D podem rodar já | aguardando |
| 1c · Engenharia reversa ∥ | `engenheiro-reverso` ×2 a 3 lotes de até 5 peças | `01-referencias/engenharia-reversa/..._engenharia-reversa.md` | 1b | aguardando |
| 1d · Síntese e moldes | `engenheiro-reverso` | `01-referencias/engenharia-reversa/..._consorcio-poa_sintese-padroes.md` (M-01...) | 1c | aguardando |
| 1e · Auditoria da conta própria | `analista-dados` (Modo Auditoria de Conteúdo do Instagram próprio) → `engenheiro-reverso` (top 3 e bottom 3) | `06-ciclo/relatorios/..._instagram-proprio_auditoria-conteudo.md` | 0.1 | aguardando |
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

### Orçamento de coleta (Apify) · definido pelo usuário em 2026-12-20
- **Regra:** gastar só a partir de **04/01/2027**, entre **US$ 1 e US$ 2 por semana**, dentro do crédito gratuito de **US$ 5 por ciclo** do Apify.
  - Trava automática em `ferramentas/config.json`: início 04/01, limite semanal de US$ 2, reserva de US$ 0,30 por ciclo.
  - Registro de cada execução em `06-ciclo/dados-brutos/gastos-apify.csv`.
- **Ciclos do Apify:** o atual vai de 09/12 a 08/01 (usado até agora: US$ 0,022). O próximo vai de 09/01 a 08/02. O crédito não acumula.
- **Estimativas** (preço por evento: reel US$ 0,0026; início de execução US$ 0,001):

| Rodada | O que coleta | Custo estimado | Ciclo do Apify |
|---|---|---|---|
| 04/01 (completa) | perfis de 15 a 20 contas, 30 reels de 12 contas, 15 posts de 12 contas, 30 reels da conta da marca | US$ 1,50 a 2,00 | 09/12 a 08/01 (crédito que expiraria) |
| 11/01, 18/01, 25/01 e 01/02 (incrementais) | só posts dos últimos 7 dias das mesmas contas, mais 1 ou 2 contas novas | US$ 0,30 a 0,80 cada | 09/01 a 08/02 |
| **Total até 08/02** | | **US$ 3 a 5** | dentro do plano gratuito |

- Transcrição, decupagem de vídeo, YouTube e busca no Google (WebSearch) não custam nada.

## Rotina semanal (a partir de 04/01/2027)

| Quando | Quem | O que acontece | Sua parte |
|---|---|---|---|
| Segunda, manhã | Chefe e agentes | coleta (Apify + Instagram da marca) → radar → engenharia reversa de 3 a 5 destaques → auditoria dos seus posts (o que entregou e o que não entregou) → retrospectiva → pautas da semana (5 a 7 reels e 3 carrosséis) → auditor-qualidade | nada |
| Segunda, fim do dia | Chefe → você | resumo de 5 linhas + roteiros aprovados pelo auditor em `aprovados/` | ler e ajustar as pautas (10 min) |
| Terça ou quarta | você | gravação em lote dos reels (1 a 2 horas) | gravar |
| Terça a domingo | você (ou agendamento) | publicação diária. Se usar agendamento via Metricool, o Chefe pede `[APROVAR]` uma vez por lote, com a lista de posts e horários | postar ou aprovar o lote |
| Diário (opcional) | `social-seller` | roteiros de resposta para comentários e Direct | responder |
| Domingo 11/01 | Chefe → você | revisão da meta com dados reais: se 10 mil não fechar, o Chefe propõe meta revisada | decidir |

**Agendada (pedido do usuário em 2026-12-20):** a tarefa "Rotina semanal da agência" (`trig_017HVr5hCTcfaTpRJKm8SQod`) roda toda segunda às 06h37 (America/Sao_Paulo), sempre em uma sessão nova nesta branch, e manda notificação no celular ao terminar.
- Antes de 04/01 ela encerra sem fazer nada.
- Depois de 08/02 ela pausa e espera nova decisão do usuário.
- Ela não tem conectores (MCP) salvos: usa o Apify pela API, o yt-dlp e o WebSearch. Quando o Metricool estiver conectado, é preciso adicioná-lo à tarefa em claude.ai/code/routines.

## Onde entra a aprovação do usuário

| Precisa de `[APROVAR]` explícito | Não precisa (a agência faz e informa) |
|---|---|
| Publicar ou agendar posts, ativar automação de Direct, disparar mensagens | Pesquisa, radar, engenharia reversa, análises e relatórios |
| Gasto acima do orçamento definido (US$ 2/semana) ou qualquer ferramenta paga nova | Coleta no Apify dentro do orçamento, que a trava automática garante |
| Mudanças no DNA da marca (`00-marca/`) | Roteiros, carrosséis e rascunhos (passam pelo `auditor-qualidade` antes de chegar a você) |
| Mudar a meta ou o prazo | Ajustes de pauta dentro da linha aprovada |

## Conexão com o Instagram da marca (para auditar os próprios posts)
1. **Recomendado: Metricool.** A conexão já foi iniciada e falta concluir. Conclua em claude.ai, nos conectores; dentro do Metricool, vincule o Instagram profissional da marca. Traz alcance, salvamentos, compartilhamentos, seguidores ganhos por post e cidades do público, e permite agendar. [VERIFICAR se o plano do Metricool libera o conector]
2. **Alternativa gratuita e mais técnica:** token da API oficial da Meta (app no developers.facebook.com, permissões de insights), salvo como segredo de rede.
3. **Mínimo, já funcionando:** dados públicos do perfil via Apify (views, curtidas, comentários), cerca de US$ 0,08 por 30 posts, a partir de 04/01.

## Pedidos de aprovação e execuções
| Data/hora | Ação | Aprovado pelo usuário? | Resultado da ferramenta |
|---|---|---|---|
| 2026-12-20 | Teste de leitura: Apify `rag-web-browser` (busca Google "consórcio Porto Alegre instagram", 3 resultados) | leitura, não exige | 200 OK · encontrou @carolconsorcioporto e @edisonconsorcio |
| 2026-12-20 | Teste de leitura: Supermetrics `instagram_profile_lookup` | leitura, não exige | erro TRIAL_EXPIRED (teste expirou em 2026-12-07) |
| 2026-12-20 | Teste de leitura: Ahrefs `subscription-info` | leitura, não exige | plano Free, 0 unidades de workspace |
| 2026-12-20 | Teste local: `yt-dlp` busca no YouTube | leitura, não exige | ok (views e títulos de 8 vídeos) |
| 2026-12-20 | Token do Apify salvo como segredo de rede (`api.apify.com`) | formulário seguro preenchido pelo usuário | API respondeu 200 · plano FREE · US$ 5 de crédito mensal |
| 2026-12-20 | Validação ponta a ponta: `apify/instagram-reel-scraper` (5 reels de @carolconsorcioporto, teto US$ 0,10) → `ranquear.py` → `decupar_video.py` | leitura dentro de teto de teste | SUCCEEDED · custo US$ 0,001 · views, curtidas, comentários, duração e `videoUrl` ok · decupagem com transcrição, cortes e mosaicos ok |
| 2026-12-20 | Tarefa agendada "Rotina semanal da agência" (segundas 06h37 BRT, sessão nova por execução, notificação por push) | sim, botão "Agendar rotina" | criada · trig_017HVr5hCTcfaTpRJKm8SQod · sem conectores MCP salvos |
| 2026-12-20 | Ensaio geral de 21/12 (rotina agendada): até US$ 0,10 no Apify para mini radar do Instagram (1 execução de teste) | sim, botão "Liberar 10 centavos" | config atualizado; executa em 21/12 às 06h37 |
| 2026-12-20 | Metricool conectado: leitura de marca, Instagram e concorrentes | leitura, não exige | marca "Vero Consórcios" · Instagram @veroconsorcios · 0 reels e 0 posts de 01/06 a 20/12 · concorrentes: nenhum cadastrado no app |
| 2026-12-20 | HeyGen conectado: conta, vozes e avatares | leitura, não exige | plano Free · voz clonada "Gabriel Bavaresco" e avatar com 8 visuais |
| 2026-12-20 | ElevenLabs: plugin instalado no projeto e tentativa de login do MCP | pedido do usuário | plugin ok (`.claude/settings.json`) · login falhou: precisa de terminal interativo e retorno em localhost, o que não existe na nuvem |
| 2026-12-20 | Narração do reel teste (HeyGen `create_speech`, voz clonada, 44 s) + render com `ferramentas/video_narrado.py` | pedido do usuário ("fazer um teste, ver um vídeo") · nada publicado | ok · `03-video/rascunhos/midia/2026-12-20_lances-parte1_teste_v1.mp4` (fora do git) · cota de fala do HeyGen usada, sem gastar vídeos do plano |
| 2026-12-20 | Ensaio: US$ 0,10 divididos em 2 testes de US$ 0,05 (reels + posts/carrosséis); `apify_run.py` passa a somar os testes e bloquear o que passar do total | o total é o mesmo aprovado no "Liberar 10 centavos"; divisão feita pelo Chefe a pedido do usuário (radar de posts e carrosséis) | config `testes_liberados` · bloqueio testado |
| 2026-12-20 | Chave de API do ElevenLabs salva como segredo de rede (`api.elevenlabs.io`, `xi-api-key`) + conector ElevenLabs do claude.ai | formulário seguro preenchido pelo usuário ("Salvar chave ElevenLabs") | text-to-speech 200 OK · a chave não lista vozes nem lê a assinatura (401 missing_permissions) · conector: plano Starter, voz "Gabriel Bavaresco" `qygb11ioNi58ktgX62ge` = voz do agente "Consultor Vero Consórcios" |
| 2026-12-20 | Varredura de players (consultores, representantes e escritórios; POA/RMPA, SC, Brasil), só fontes grátis | missão interna, US$ 0 | 27 contas em `01-referencias/tendencias/2026-12-20_crescimento-organico-10k_mapa-players.md` · 15 @ para cadastrar no Metricool · 3ª conta do ensaio: @mr.consorciopoa (reserva @corsoconsorcios) |
| 2026-12-20 | Metricool: nova leitura do @veroconsorcios | leitura, não exige | seguidores, seguindo, conteúdo, feed posts e reels zerados; nenhum concorrente. O usuário informa 18 posts, 1 seguidor, 1 seguindo: sincronização pendente. Reconferir |
| 2026-12-20 | Reel teste v2: narração com a voz do Consultor Vero (ElevenLabs eleven_v3, 725 caracteres, 2 tomadas) + render no visual Liquid Glass do site (`ferramentas/video_liquid_glass.py`) | pedido do usuário ("recrie o mesmo vídeo" com a voz do ElevenLabs e o design do site) · nada publicado | `03-video/rascunhos/midia/2026-12-20_lances-parte1_teste_v2_liquid-glass.mp4` (fora do git) · 1.450 caracteres do plano ElevenLabs |
| 2026-12-20 | Proposta de atualização da marca: incluir @mr.consorciopoa, @corsoconsorcios, @carolconsorcioporto, @edisonconsorcio e @hsconsorcios.floripa como concorrentes em `00-marca/identidade-e-tom-de-voz.md` §3 | não · o usuário respondeu "Agora não" | `00-marca/` sem alteração · as contas seguem só no mapa de players e na lista do Metricool; não repropor sem fato novo (ex.: dados do radar de janeiro) |

## Próximos passos
1. Usuário: informar @ e seguidores atuais; concluir a conexão do Metricool; trazer a lista de agentes da Fase 1.
2. Até 03/01, sem gasto: estrutura pronta; podem rodar os radares grátis (YouTube e busca no Google) e o onboarding da marca.
3. Em paralelo, onboarding mínimo de `00-marca/`.
4. 04/01: primeira rodada completa (fases 1a a 1e).
