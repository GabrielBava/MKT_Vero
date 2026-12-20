---
titulo: Ensaio geral da agência · segunda 21/12/2026 (esboço do mecanismo completo, sem publicar)
tipo: plano
campanha: crescimento-organico-10k
agente: chefe-de-marketing
data: 2026-12-20
status: interno
---

## Objetivo
Mostrar ao usuário, com dados reais, como a rotina de segunda vai funcionar a partir de 04/01: coleta → radar → engenharia reversa → pauta → roteiro → simulação de publicação. **Nada é publicado, agendado ou enviado.**

## Orçamento do ensaio
- Fontes grátis sempre: YouTube (yt-dlp), Google (WebSearch), decupagem e transcrição locais.
- Instagram via Apify: **somente se** `ferramentas/config.json` → `apify.ensaio_2026_12_21_teto_teste_usd` for maior que 0. Nesse caso, use `--teste --teto-usd <esse valor>`. Com 0, pule a coleta do Instagram e diga isso no resumo.

## Passos (o Chefe executa, delegando aos agentes)

1. **Checagem:** `python3 ferramentas/apify_run.py --checar`; leia `00-marca/` e veja se o @ da marca já está no plano 10k.
2. **Radar grátis, em paralelo:**
   - `analista-tendencias` Modo C (YouTube): 5 termos, entre eles "consórcio vale a pena", "consórcio imóvel", "consórcio Porto Alegre", "consórcio ou financiamento" e "como funciona lance consórcio". Limite de 30 resultados por termo.
   - `analista-tendencias` Modo D (busca): as mesmas intenções no Google.
3. **Mini radar do Instagram** (só se o orçamento do ensaio permitir):
   - `analista-tendencias` Modo B em escala mínima: 3 contas locais ou nacionais do nicho, 10 reels cada;
   - comece por @carolconsorcioporto e @edisonconsorcio e descubra mais 1 pelo Google.
4. **Engenharia reversa de 2 peças:** `engenheiro-reverso` com o maior múltiplo do Instagram (se houver) e o Short ou vídeo do YouTube com maior múltiplo (decupagem via `ferramentas/decupar_video.py` com o link do YouTube).
5. **Conta própria:** se o @ estiver informado e o orçamento permitir, faça a auditoria de conteúdo (`analista-dados`) com 10 posts. Se não, pule e registre.
6. **Esboço de produção (DEMONSTRAÇÃO, status interno):**
   - `diretor-conteudo`: 1 pauta de reel baseada no molde mais forte;
   - `editor-video`: o roteiro desse reel;
   - `copywriter`: 1 carrossel em texto sobre a pergunta mais frequente do radar de busca.

   Onde faltar dado da marca, use `[PENDENTE]`. Marque no topo de cada arquivo: "DEMONSTRAÇÃO — não publicar (00-marca incompleto)". Essas peças **não** passam pelo auditor nem vão para `aprovados/`.
7. **Simulação de publicação:** escreva em `06-ciclo/planos/2026-12-21_ensaio-geral_resultado.md`:
   - o PEDIDO DE APROVAÇÃO (CLAUDE.md §4.3) que seria enviado para agendar o reel e o carrossel no Metricool;
   - os horários sugeridos;
   - a lista do que ainda falta para isso ser real (Metricool, @, onboarding, gravação).
8. **Resultado:** no mesmo arquivo, registre:
   - o que funcionou e o que falhou em cada passo, com o erro exato;
   - o tempo e o custo de cada passo;
   - os ajustes recomendados antes de 04/01.

   Faça commit e push na branch `claude/relaxed-bell-b7s9jy`.
9. **Resumo para o usuário (curto):**
   - os 3 achados mais interessantes do radar, com links;
   - o molde mais forte;
   - onde estão o roteiro e o carrossel de demonstração;
   - o que falhou;
   - o que falta conectar.
