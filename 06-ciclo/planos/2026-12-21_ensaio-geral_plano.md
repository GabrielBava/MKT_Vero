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
- Instagram via Apify: o usuário liberou **US$ 0,10 no total** em 2026-12-20 (`ferramentas/config.json` → `apify.testes_liberados`; o `apify_run.py` soma os testes desde 21/12 e bloqueia o que passar do total).
  - Atualização de 2026-12-20: o usuário pediu radar de **posts e carrosséis**, não só reels. O total continua US$ 0,10, dividido em **2 execuções `--teste` de até US$ 0,05**:
    1. `apify/instagram-reel-scraper`: 3 contas × 6 reels (US$ 0,0026 por reel + US$ 0,001 de início ≈ US$ 0,048);
    2. `apify/instagram-post-scraper`: as mesmas 3 contas × 6 posts (fotos, carrosséis e vídeos do feed; US$ 0,0017 por post + US$ 0,001 de detalhes ≈ US$ 0,049).
  - O teto de cada execução (`--teto-usd 0.05`) corta a coleta no limite, mesmo que o preço por item suba.
  - Sem `instagram-profile-scraper` e sem terceira execução. Se o `apify_run.py` bloquear, pare e registre o motivo.
- Conta da marca: **@veroconsorcios** (confirmada pelo Metricool em 2026-12-20). Ela ainda não tem reels nem posts (Metricool: 0 de 01/06 a 20/12), então **não** entra na coleta do Apify.

## Passos (o Chefe executa, delegando aos agentes)

1. **Checagem:** `python3 ferramentas/apify_run.py --checar`; leia `00-marca/` e veja se o @ da marca já está no plano 10k.
2. **Radar grátis, em paralelo:**
   - `analista-tendencias` Modo C (YouTube): 5 termos, entre eles "consórcio vale a pena", "consórcio imóvel", "consórcio Porto Alegre", "consórcio ou financiamento" e "como funciona lance consórcio". Limite de 30 resultados por termo.
   - `analista-tendencias` Modo D (busca): as mesmas intenções no Google.
3. **Mini radar do Instagram** (só se o orçamento do ensaio permitir):
   - `analista-tendencias` Modo B em escala mínima, nas 2 execuções acima (reels, depois posts);
   - comece por @carolconsorcioporto e @edisonconsorcio e descubra a 3ª conta pelo Google (WebSearch, grátis);
   - rode o `ranquear.py` sobre os 2 arquivos juntos: reels por múltiplo de views e carrosséis/fotos por múltiplo de engajamento, cada formato contra a mediana do mesmo formato na conta.
4. **Engenharia reversa de 2 a 3 peças:** `engenheiro-reverso` com o reel de maior múltiplo do Instagram (se houver), o **carrossel** de maior múltiplo de engajamento (Parte C da skill) e o Short ou vídeo do YouTube com maior múltiplo (decupagem via `ferramentas/decupar_video.py` com o link do YouTube).
5. **Conta própria:** @veroconsorcios ainda não tem publicações (Metricool, 2026-12-20). Registre "sem base própria ainda" e pule a auditoria. Quando houver posts, as métricas privadas (alcance, salvamentos, compartilhamentos, seguidores por post, retenção) vêm do Metricool, de graça, e não do Apify.
6. **Esboço de produção (DEMONSTRAÇÃO, status interno):**
   - já existe um reel sem rosto de demonstração, feito em 2026-12-20: roteiro em `03-video/rascunhos/2026-12-20_crescimento-organico-10k_reels_lances-sem-rosto-teste.md` e vídeo renderizado por `ferramentas/video_narrado.py` (voz clonada do HeyGen). Não refaça;
   - `diretor-conteudo`: 1 pauta de reel baseada no molde mais forte do radar (diferente do tema "lances");
   - `editor-video`: o roteiro desse reel, já no formato JSON do `video_narrado.py` se for sem rosto;
   - `copywriter`: 1 carrossel em texto sobre a pergunta mais frequente do radar de busca, seguindo o molde do carrossel campeão do passo 4.

   Onde faltar dado da marca, use `[PENDENTE]`. Marque no topo de cada arquivo: "DEMONSTRAÇÃO — não publicar (00-marca incompleto)". Essas peças **não** passam pelo auditor nem vão para `aprovados/`. A sessão agendada não tem HeyGen nem Metricool conectados: não gere áudio nem agende nada.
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
