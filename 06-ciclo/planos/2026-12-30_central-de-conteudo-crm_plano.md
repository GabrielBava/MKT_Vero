---
titulo: Central de Conteúdo no CRM (nome provisório) · rodadas de desenho
tipo: plano
campanha: central-de-conteudo
agente: chefe-de-marketing
data: 2026-12-30
versao: v1
status: interno
canal: n/a
etapa-funil: n/a
hipotese: n/a
fontes: [conversas por voz de 2026-12-29 e 2026-12-30 (registro de voz, não verificado), mensagens do usuário de 2026-12-30 (inclusive a lista de 20 blogs), 02-criacao/planejamento/biblioteca-de-pautas.md, 01-referencias/concorrentes/2026-11-23_tramontana-consorcios_teardown.md, calendário do Copom 2027 (Banco Central, Comunicado nº 45.452, de 23/06/2026, via imprensa), 00-marca/, CLAUDE.md]
auditoria: n/a
---

# Central de Conteúdo no CRM (nome provisório, dá para trocar depois)

Documento vivo do desenho, feito em rodadas, ponto a ponto, com o usuário. Cada ponto entra aqui quando ele aprovar.

| Ponto | Tema | Situação |
|---|---|---|
| 1 | Calendário editorial | **rodada 1 aprovada em 2026-12-30** ("Do calendário sim… armazene isso") |
| 2 | Biblioteca de pautas | **rodada 1 aprovada em 2026-12-30** ("Pode ser, vamos fechar assim") · arquivo vivo em `02-criacao/planejamento/biblioteca-de-pautas.md` |
| 2b | Roadmap de iniciativas e YouTube | aprovado para o roadmap ("Todas elas") · como montar o YouTube: validar depois (seção 2.2) |
| 2c | Blog (SEO) e monitor de blogs | requisitos registrados em 2026-12-30 (seção 2.3) · 20 blogs recebidos (seção 2.4) · **1ª coleta feita em 30/12**: 506 posts de 19 blogs, sem Apify. Mapa em `01-referencias/tendencias/2026-12-30_central-de-conteudo_mapa-editorial-blogs.md`; quadro em `2026-12-30_central-de-conteudo_tarefas.md` |
| 3 | Pilares de conteúdo | **MVP aprovado em 2026-12-30** ("Fazem… vamos no primeiro no MVP nesse modelo") · seção 3 |
| 4 | Reciclagem (um conteúdo vira vários) | **aprovada em 2026-12-30** ("Quero, pode ser sim") · formato da conversa por voz, validar (seção 4) |
| 4b | Briefing das 7h | proposta da conversa por voz (seção 1.7), validar |
| 5 | Rastreamento post → lead | **desenho registrado em 2026-12-30** ("Sim, sim, desenha, pode desenhar") · seção 5 e arquivo próprio · nada montado |
| 5b | CAC por post | próxima rodada (o usuário pediu para depois do rastreamento) |

## Objetivo e métrica
- **Objetivo:** levar a gestão do conteúdo da agência para o CRM próprio da Vero. Tudo o que a agência produz vira um item no CRM, passa pela aprovação do usuário e é publicado pelas integrações do CRM.
- **Métricas:**
  - 100% dos posts publicados saem do calendário com a aprovação registrada.
  - Notícia quente (Selic, Focus) publicada em até 1 h depois da divulgação oficial. [meta proposta, validar]
  - CAC por post (ponto 5).
- **Prazo:** 1º Copom de 2027, com a decisão da Selic em **27/01/2027 às 18h30**. Até lá, os modelos da Selic devem estar aprovados (seção 1.3).

## Contexto e suposições
Itens da conversa por voz de 2026-12-29. O registro é de voz e não foi verificado; confirmar o que estiver marcado.
- O usuário tem um **CRM próprio** e é o administrador. O CRM já está integrado a LinkedIn, Instagram, Meta Ads, comunidade e blog, e publica por essas integrações.
- O **ClickUp** fica só para acompanhar tarefas, não para o conteúdo.
- **Canais:** Instagram, YouTube (incluído pelo usuário em 30/12), LinkedIn, blog e comunidade (grupo de notícias). Cada canal tem modelo visual próprio:
  - Instagram: já existe, o Liquid Glass V2 (`ferramentas/modelos/reels-liquid-glass/`);
  - blog e notícias: [PENDENTE: modelos a criar].
- **Fluxo de status, igual para todos os canais:** pauta → roteiro → criação → aprovação → agendado → publicado → análise. A agência escreve no CRM, e o CRM publica.
- **Campos discutidos** [a validar]:
  - **Base comum:** título, canal, status, responsável, data de publicação, link da arte, métricas.
  - **Instagram:** formato (reels, carrossel, foto), gancho, legenda, hashtags, CTA e áudio. Métricas: alcance, salvamentos, compartilhamentos e seguidores ganhos.
  - **Blog:** palavra-chave principal e secundárias, título de SEO, meta descrição, URL, links internos e tempo de leitura. Métricas: visitas, posição no Google e leads.
  - **Notícias:** fonte com link, data da notícia, resumo, comentário sobre o impacto para quem tem ou vai fazer consórcio e ligação com um post ou artigo do blog.
  - **YouTube** [proposta do Chefe, validar]: formato (Short ou aula), título, thumbnail, descrição com capítulos, palavras-chave, playlist e tela final. Métricas: visualizações, retenção média, CTR da thumbnail e inscritos ganhos.
  - **LinkedIn:** [PENDENTE: campos].
- Hoje esta sessão não tem acesso ao CRM. A forma de a agência entregar os itens (API, importação ou cópia manual) está [PENDENTE].

## Hipóteses
Nenhuma registrada nesta rodada.

---

## 1. Calendário editorial (rodada 1, aprovada)

### 1.1 Duas trilhas
- **Planejada:** calendário semanal e mensal, um por canal (Instagram, LinkedIn, blog, comunidade). O usuário valida o calendário da semana com o Chefe.
- **Reativa (notícia quente):**
  - **Notícias do dia:** o usuário revisa pela manhã e aprova o que vai para a comunidade ou para o blog.
  - **Notícias técnicas e urgentes (Selic, Focus):** seguem o fluxo urgente (1.4).

### 1.2 Eventos fixos (horários reservados no calendário com antecedência)
A notícia é urgente, mas a data não é surpresa.

**Copom 2027:** 8 reuniões. A decisão da Selic sai no 2º dia, às 18h30. A ata sai na terça seguinte, às 8h.

| Reunião | Decisão da Selic (18h30) | Ata (8h) |
|---|---|---|
| 26 e 27/01 | qua 27/01 | ter 02/02 |
| 16 e 17/03 | qua 17/03 | ter 23/03 |
| 27 e 28/04 | qua 28/04 | ter 04/05 |
| 15 e 16/06 | qua 16/06 | ter 22/06 |
| 3 e 4/08 | qua 04/08 | ter 10/08 |
| 21 e 22/09 | qua 22/09 | ter 28/09 |
| 26 e 27/10 | qua 27/10 | qua 03/11 (feriado de Finados na terça) |
| 7 e 8/12 | qua 08/12 | ter 14/12 |

Fonte: calendário oficial do Banco Central publicado em 23/06/2026, conferido em várias fontes de imprensa. O BC pode convocar reunião extraordinária. [VERIFICAR no site do BC antes de cada data]

**Boletim Focus:** sai toda segunda de manhã. A 1ª edição de 2027 é em 04/01. [VERIFICAR o horário exato no site do BC]

**Candidatos para a próxima rodada** (não aprovados):
- IPCA (IBGE, mensal);
- INCC (FGV, mensal), que muitos grupos usam para corrigir a carta do imobiliário [VERIFICAR por administradora];
- dados do mercado de consórcios da Abac.

### 1.3 Modelos pré-aprovados
O usuário aprova cada modelo uma vez. Na hora da notícia, entram só o número, a variação e o comentário.
- **Selic:** 3 versões (subiu, manteve, caiu).
- **Focus:** 1 versão semanal, com a Selic e o IPCA projetados e o que isso muda para quem está planejando um consórcio.
- **Formato por canal:** [a definir na produção]
  - comunidade: texto curto com card;
  - Instagram: story ou carrossel curto no Liquid Glass V2;
  - blog: nota com a fonte;
  - LinkedIn: post curto.
- **Regras:**
  - Sempre com a fonte oficial e o horário.
  - Sem promessa nem pressão ("agora é a hora", "garanta já").
  - A comparação entre consórcio e financiamento só sai em peça aprovada pelo auditor.
  - Seguir a compliance de consórcio (skill `viral-reverse-engineering`) e o §8 da identidade, que ainda está vazio.
- **Porteiro (CLAUDE.md §4.2):** o `auditor-qualidade` aprova o modelo com as variáveis marcadas. Cada versão preenchida passa por uma **auditoria expressa**, que confere só número, fonte, data e compliance, antes de ir para o usuário.

### 1.4 Fluxo urgente (Selic e Focus)
1. A fonte oficial publica (BC).
2. A agência coleta o dado e preenche o modelo do resultado.
3. O `auditor-qualidade` faz a auditoria expressa.
4. O pedido de aprovação chega no WhatsApp do usuário, pelo CRM. [PENDENTE: implementar no CRM]
5. Com o "aprovar" explícito (CLAUDE.md §4.3), o CRM publica no grupo da comunidade e nos canais escolhidos.

Limite de hoje: esta sessão não acompanha a divulgação em tempo real nem manda WhatsApp. O disparo precisa vir do CRM ou de uma rotina agendada (próximos passos).

### 1.5 Ritmo da semana
- **Toda manhã:** o usuário revisa as notícias do dia e aprova o que vai para a comunidade ou para o blog.
- **Segunda:** Focus e validação do calendário da semana.
- **Quarta de Copom:** espaço reservado a partir das 18h30.
- **Mistura:** 80% dos espaços planejados e 20% livres para tendência ou notícia, sem bagunçar o resto.

### 1.6 Melhores dias e horários
- **Semanas 1 a 3:** médias de mercado como ponto de partida.
- **Da 3ª semana em diante:** horários em que o público da Vero está online.
  - Instagram: Metricool, ferramenta `getBestTimeToPostByNetwork`, quando a sincronização do @veroconsorcios funcionar.
  - LinkedIn e blog: dados do CRM ou do GA4. [PENDENTE]
- **Revisão:** mensal.

### 1.7 Briefing das 7h (proposta da conversa por voz de 30/12; validar)
O usuário trabalha melhor de manhã cedo e quer concentrar as aprovações nesse horário.
- **Quando:** todo dia útil às 7h, numa mensagem só (pelo CRM, com aviso no WhatsApp). [PENDENTE: como o CRM avisa]
- **Três blocos:**
  1. as notícias do dia (trilha reativa);
  2. o que os blogs estão falando (monitor de blogs, seção 2.3), com o assunto do momento em destaque;
  3. a fila de aprovação: o post do blog e as notas da comunidade.
- **Depois da aprovação:** as notas da comunidade (grupo de WhatsApp) saem ao longo do dia, nos horários em que o grupo está mais ativo.
- **Exceção:** Selic e Focus seguem o fluxo urgente (seção 1.4) e chegam na hora.
- **Regra da casa (CLAUDE.md §4.2 e §4.3):** cada item da fila chega já auditado, com canal e horário. O "aprovar" do briefing vale só para os itens listados nele.

---

## 2. Biblioteca de pautas (rodada 1, aprovada em 2026-12-30)

Criada em `02-criacao/planejamento/biblioteca-de-pautas.md` com 17 pautas iniciais. Acréscimos do usuário nesta rodada:
- **Caixa de perguntas** (stories do Instagram ou outro lugar). As respostas saem em vídeo e em mensagem.
- **Inteligência de mercado como fonte fixa:** notícias, concorrentes, o que o público fala e tendências, separadas por frente: consórcio imobiliário, consórcio veicular, crédito e financiamento, mercado imobiliário. [PENDENTE: definir quem faz e quando. Sugestão: entra na rotina semanal de segunda pelo `analista-tendencias`, o que exige ajustar a tarefa agendada com o OK do usuário]

O texto da proposta aprovada segue abaixo.

**O que é:** o estoque de ideias que ainda não viraram conteúdo. O calendário puxa daqui toda semana. O que não entra fica guardado, em vez de se perder no WhatsApp.

**De onde entram as pautas:**
1. **Perguntas reais:** comentários, Direct, comunidade e as dúvidas que o comercial ouve, com a frase literal do cliente.
2. **Busca:** o que o público pesquisa no Google e no YouTube sobre consórcio. Vira pauta de blog e de reels.
3. **Radar e engenharia reversa:** o que viralizou no nicho, já com o molde (M-xx).
4. **Notícias e eventos fixos:** Selic, Focus e o que for aprovado na seção 1.2.
5. **Sazonalidade do consórcio:**
   - 13º salário e restituição do IR para dar lance;
   - FGTS no imobiliário [VERIFICAR regras];
   - planejamento de começo de ano.
6. **Continuações:** o que performou ganha parte 2 (ex.: Série Lances, partes 2 e 3).

**Ficha de cada pauta:**
- ID (P-###) e ideia em uma frase;
- origem e link;
- pilar e etapa do funil;
- canais e formato sugeridos;
- palavra-chave (se for blog);
- validade (perene ou perecível, com "vence em");
- nota de prioridade;
- status (ideia → aprovada → no calendário → publicada → arquivada);
- data de entrada e quem sugeriu.

**Como prioriza:** nota de 1 a 5 em três critérios. A pauta perecível fura a fila.
- **Demanda:** quanta gente quer saber.
- **Proximidade da venda:** leva a uma conversa sobre consórcio com a Vero?
- **Esforço:** quanto menor, maior a nota.

**Quem alimenta:**
- Qualquer pessoa do time pode registrar uma ideia, que entra como "ideia".
- Só o usuário e o Chefe aprovam.
- Os agentes sugerem pautas no Relatório de Handoff.

**Rotina:**
- Entrada a qualquer hora.
- Triagem semanal na validação do calendário (segunda).
- Limpeza mensal do que venceu ou repetiu.

**No CRM:** a biblioteca é a lista de itens com status "ideia". Quando entra no calendário, vira o item de conteúdo com o mesmo ID. Isso mostra depois quais fontes de pauta geram posts que trazem lead (ponto 5).

**Na agência:** arquivo vivo `02-criacao/planejamento/biblioteca-de-pautas.md`. O dono da escrita é o Chefe (registrado no CLAUDE.md §2.5). Os temas do radar entram depois da 1ª coleta, em janeiro.

### 2.1 Roadmap de iniciativas (aprovado para o roadmap em 2026-12-30: "Todas elas")

| # | Iniciativa | Quando | Liga com |
|---|---|---|---|
| 1 | Comparativo consórcio × financiamento com números reais (custo total dos dois lados) | já: série de aulas (P-005 a P-008) | YouTube, blog, reels |
| 2 | Resultado das assembleias (série mensal) | quando houver dados reais. Opção: resultado público dos grupos comercializados [validar] | P-015 |
| 3 | Histórias de clientes contemplados | quando houver o 1º caso real da Vero, com autorização por escrito | P-016 |
| 4 | Isca de lead: simulador ou planilha de planejamento entregue pelo WhatsApp, com link rastreável | depois do ponto 5 (rastreamento) | ponto 5 |
| 5 | Parcerias locais com corretores de imóveis e lojas de veículos de POA, com conteúdo feito junto (post em parceria) | [PENDENTE: lista de parceiros do usuário] | pilar 4 |
| 6 | Live mensal de dúvidas, que vira cortes | depois de definir o formato do YouTube | P-017, caixa de perguntas |

**Filtro de conformidade (vale para todas):**
- Nunca prometer contemplação nem prazo garantido.
- Valores sempre como exemplo ilustrativo.
- O comparativo com financiamento mostra também os custos do consórcio (taxa de administração, fundo de reserva, seguro, correção da carta). Sem isso, vira comparação enganosa (CDC e CONAR).

**Por que a contemplação espera:** a Vero é nova e ainda tem poucos clientes, então os itens 2 e 3 esperam casos reais (decisão do usuário em 30/12). Clientes dos escritórios antigos do usuário só entram com autorização por escrito e deixando claro que foram atendidos por ele antes da Vero, nunca como resultado da Vero [validar com o usuário].

### 2.2 YouTube (incluído em 2026-12-30; como montar: validar depois)
- **O que já existe:**
  - o canal da Vero já está ligado ao Metricool;
  - o `gestor-youtube` cuida de título, thumbnail, SEO e capítulos;
  - o radar já lê o YouTube (yt-dlp).
- **Dois formatos:**
  - **Shorts e microséries:** os mesmos verticais dos reels (ex.: Série Lances).
  - **Aulas:** educativas, mais longas e fáceis de achar na busca ("consórcio ou financiamento", "o que é CET"). Cada aula vira 3 ou 4 cortes para reels e Shorts e um artigo no blog (ponto 4).
- **Primeira série proposta: "Consórcio × financiamento"** (pautas P-005 a P-008):
  - a conta completa;
  - CET;
  - custos do financiamento imobiliário (MIP, DFI, correção pela TR ou IPCA, tarifas);
  - custos do financiamento de veículo.
- **A validar depois com o usuário:**
  - como gravar: ele na câmera, voz clonada com telas no visual do site em versão horizontal, ou avatar;
  - duração e frequência.
- **Nota:** na mensagem de 30/12 o usuário citou "SET" entre os custos. Foi entendido como CET (custo efetivo total). Se era o DFI, ele já está na P-007.

### 2.3 Blog (SEO) e monitor de blogs (requisitos do usuário em 30/12; montar depois)
- **Para que serve o blog:** SEO, aparecer no Google. Cada artigo mira uma palavra-chave. Proposta: organizar em títulos-mestre (a página principal de cada tema) com artigos menores ligados a ela [INFERIDO — validar o que o usuário chama de "títulos mestres"].
- **Monitor de blogs:**
  - **Fontes:** os 20 blogs da lista do usuário (seção 2.4).
  - **Em cada post novo:** título, data, tema e frente (imóvel, veículo, crédito, mercado).
  - **Assunto do momento:** quando vários blogs falam do mesmo tema na mesma janela, vira pauta perecível com prioridade. Em geral nasce de um movimento de mercado.
  - **Mapa de brechas:** o que cada blog fala e o que não fala (há quem fale mais de imóvel e quem fale mais de veículo).
  - **Coleta inicial:** ler os últimos posts de cada blog para ter o contexto geral: o que falar, como falar e os títulos-mestre.
  - **Como coletar** [proposta]: pelo RSS do blog quando houver (grátis); senão, leitura da página; Apify só dentro do orçamento semanal.
  - **Antes de construir:** ver o monitor de publicações que o usuário já fez (ele já tem um monitor de blogs), para não duplicar.
  - **Saída:** entra no briefing das 7h (seção 1.7) e na biblioteca de pautas (fonte 4).
- **Nada foi montado:** em 30/12 o usuário pediu só o desenho, para montar depois.

### 2.4 Fontes do monitor de blogs (lista do usuário, recebida em 30/12)
São 20 blogs (o da Canopus veio duas vezes na lista). O usuário liberou a coleta em 30/12 e ela foi feita no mesmo dia com `ferramentas/monitor_blogs.py`. A Servopa bloqueia leitura automática. O CRM já tem um leitor de RSS (guia Blog, ramo ainda fora do principal).

| # | Blog | Endereço | Tipo [INFERIDO — validar] |
|---|---|---|---|
| 1 | ABAC | https://blog.abac.org.br/ | associação do setor |
| 2 | Embracon | https://www.embracon.com.br/blog | administradora |
| 3 | Bom Consórcio | https://www.bomconsorcio.com.br/blog/ | a classificar |
| 4 | HS Consórcios | https://hsconsorcios.com.br/blog/ | administradora (com representantes; ver o mapa de players de 20/12) |
| 5 | Caixa Consórcio | https://www.caixaconsorcio.com.br/blog/ | administradora de banco |
| 6 | Consórcio Magalu | https://consorciomagalu.com.br/blog/ | administradora |
| 7 | Ademicon | https://www.ademicon.com.br/blog | administradora |
| 8 | Canopus | https://blog.consorciocanopus.com.br/ | administradora |
| 9 | Servopa | https://www.consorcioservopa.com.br/blog/ | administradora |
| 10 | Recon | https://consorciorecon.com.br/blog/ | administradora |
| 11 | Consórcio Solução | https://www.consorciosolucao.com.br/blog/ | a classificar |
| 12 | Consórcio Nacional Volkswagen | https://www.cnvw.com.br/blog | administradora de montadora |
| 13 | Inter | https://blog.inter.co/para-simplificar-a-vida/consorcios/ | banco (só a seção de consórcios) |
| 14 | DP Consórcios | https://www.dpconsorcios.com.br/blog | a classificar |
| 15 | Loja Corr Consórcios | https://lojacorrconsorcios.com.br/blog/ | a classificar |
| 16 | Rodobens | https://rodobens.com.br/blog/ | administradora |
| 17 | Fellipe Consórcios | https://fellipeconsorcios.com.br/blog/ | a classificar |
| 18 | Tramontana | https://blog.tramontanaconsorcios.com.br/ | a classificar |
| 19 | Klubi | https://www.klubi.com.br/blog/ | administradora digital |
| 20 | Blog do Consórcio | https://blogdoconsorcio.com.br/ | a classificar |

- **Leitura por tipo** [proposta]: as administradoras e a ABAC mostram a pauta do setor; os blogs de quem vende (representantes, corretoras e portais) mostram como quem atende fala com o cliente. A coleta inicial confirma o tipo, a frente principal (imóvel, veículo ou as duas) e o ritmo de publicação de cada blog.
- **Rodobens:** o link veio com `?internalTraffic=blog`; o monitor usa o endereço sem esse parâmetro.
- **Tramontana:** o teste de 23/11 não encontrou a empresa (`01-referencias/concorrentes/2026-11-23_tramontana-consorcios_teardown.md`, interrompido). Este blog é a primeira pista concreta; dá para retomar o teardown quando o usuário quiser.

---

## 3. Pilares de conteúdo (MVP aprovado em 2026-12-30)
Aprovado como MVP ("Fazem, vamos fazer nesse primeiro momento assim… vamos no primeiro no MVP nesse modelo assim"). Não é definitivo: muda com os dados e com a empresa.

| Pilar | O que entra | Para quê | Funil | Mistura do mês [validar com dados] | Canais principais |
|---|---|---|---|---|---|
| 1 · Entender o consórcio | como funciona: lances, assembleia, contemplação, carta, taxas; imobiliário e veicular; dúvidas e FAQ | alcance, salvamentos e lead mais qualificado para a reunião | topo | 35% | Instagram, Shorts, blog |
| 2 · Decidir com números | **aquisição:** consórcio × financiamento, × aluguel, × home equity, CET e custos que não aparecem. **Investimento:** alavancagem patrimonial, capital de giro, troca de frota. Quando o consórcio faz sentido e quando não | consideração | meio | 20% | YouTube (aulas), blog, carrossel, LinkedIn |
| 3 · Mercado e notícias | Selic, Focus, mercado imobiliário e de crédito, tendências (trilha reativa, inteligência de mercado, monitor de blogs) | autoridade e comunidade | topo | 15% | comunidade, LinkedIn, stories, blog |
| 4 · Quem está do seu lado | o consultor e a equipe, bastidores, o mercado de POA, respostas da caixa de perguntas, parcerias locais, autoridade técnica (Academy para colaboradores, parceiros e corretores, quando lançar); contemplados quando houver | confiança | meio | 20% | Instagram, LinkedIn, stories |
| 5 · Próximo passo | oportunidades: cartas contempladas de veículo e imóvel como chamariz, campanhas, simulação, isca, convite para o WhatsApp. Sem "tabelinha" de parcelas nos stories | lead | fundo | 10% | stories, Direct, comunidade |

- **Regra:** cada pauta da biblioteca tem um pilar, e o calendário da semana respeita a mistura, com tolerância. Depois de 4 semanas, a mistura é ajustada pelos dados de cada pilar (salvamentos, seguidores ganhos, leads).
- **Educação é o carro-chefe:** os pilares 1 e 2 somam 55% do mês, porque é a educação que qualifica o lead antes da reunião de venda.
- **Investimento:** essas pautas seguem a compliance de investimento da biblioteca (o consórcio não rende juros, e nenhum ganho é garantido).
- **Variante discutida por voz e guardada para depois:** educação 50%, comparação 20%, prova e bastidores 15%, oportunidades 15%, e um pilar próprio de "autoridade e Academy" quando o Academy lançar.
- **Ligação com o plano dos 10 mil:** a fase 2a (`estrategista-mensagens`: pilares e ângulos de crescimento) estava aguardando. Estes pilares viram o briefing dela, e o `diretor-copy` os transforma em linha editorial (Workflow J).

---

## 4. Reciclagem (aprovada em 30/12: "Quero, pode ser sim"; o formato abaixo veio da conversa por voz, validar)
- **Uma peça-mãe por semana:** uma aula do YouTube ou um artigo do blog, de preferência sobre o assunto do momento (monitor de blogs) ou sobre uma pauta forte da biblioteca.
- **Derivados de cada peça-mãe:**
  - 3 ou 4 cortes para reels e Shorts;
  - 1 carrossel com os números;
  - 1 nota curta para a comunidade, com o link;
  - 1 post no LinkedIn com o ponto de vista do consultor.
- **Ordem:** a peça-mãe sai primeiro, e os derivados se espalham pela semana para preencher o calendário. O que performar melhor volta para a biblioteca como continuação.
- **Na agência:** `multiplicador-conteudo` (skill `content-repurposing`, Workflow D), com o `editor-video` nos cortes, o `criador-criativos` no carrossel e o `gestor-youtube` na aula. Todos os derivados passam pelo `auditor-qualidade`.
- **No CRM:** cada derivado guarda o código da peça-mãe (campo "conteúdo-mãe"). Assim dá para somar o alcance e os leads que cada peça-mãe gerou.

---

## 5. Rastreamento post → lead (desenho registrado em 2026-12-30; montar depois)
O desenho completo está em `06-ciclo/planos/2026-12-30_central-de-conteudo_desenho_rastreamento-post-lead.md`:
- código por conteúdo;
- as 4 portas de entrada: link com UTM, WhatsApp com frase pronta, Direct com palavra-chave e anúncio;
- campos do lead no CRM;
- regra de atribuição;
- contas de CPL e CAC por post.

---

## Pendências
- **Do usuário:**
  - olhar a prévia do CRM (nada vai para produção sem o OK dele);
  - inventário das LPs e dos botões (página, botão, frase do WhatsApp), ver o desenho do rastreamento;
  - como funciona hoje a automação do Direct ("Engenharia de Vendas" e "Interação Social" no CRM) e o que é o "book";
  - dúvidas e FAQ que ele anotou;
  - autoridades de referência (tom e formato) que ele quer seguir;
  - Academy: quando lança, para quem (colaboradores, parceiros, corretores) e o curso para corretores;
  - lista de parceiros locais (corretores de imóveis e lojas de veículos).
- **A decidir juntos:**
  - como montar o YouTube (gravação, duração, frequência);
  - quem faz a inteligência de mercado e quando (sugestão: rotina de segunda);
  - modelos visuais do blog e das notícias;
  - campos do LinkedIn;
  - passo a passo do rastreamento de anúncios.
- **Técnico:**
  - como o CRM recebe os itens da agência e dispara a aprovação no WhatsApp;
  - grupo da comunidade: WhatsApp, dito por voz em 30/12 [confirmar];
  - horário oficial do Focus [VERIFICAR].
- **Proposta de atualização da marca, não aplicada** (só com o `[APROVAR]` do usuário):
  - `00-marca/produtos-e-ofertas.md` §8: "CRM: próprio, integrado a LinkedIn, Instagram, Meta Ads, comunidade e blog"; linhas de LinkedIn, WhatsApp/grupos e site/blog;
  - `00-marca/identidade-e-tom-de-voz.md` §3 e §7: consórcio como aquisição e como investimento; tom de autoridade técnica; logo azul e minimalista, com visual voltado a investimentos (paleta do site Liquid Glass V2).

## Pedidos de aprovação e execuções
| Data/hora | Ação | Aprovado pelo usuário? | Resultado |
|---|---|---|---|
| 2026-12-30 | Registrar o ponto 1 (calendário editorial, rodada 1) na agência | sim ("Do calendário sim… armazene isso pra gente colocar nessa agência") | este arquivo |
| 2026-12-30 | Fechar o ponto 2 e criar a biblioteca de pautas; levar as 6 iniciativas ao roadmap; incluir o YouTube como canal | sim ("Todas elas", "Pode ser, vamos fechar assim") | `02-criacao/planejamento/biblioteca-de-pautas.md` (17 pautas) e seções 2.1 e 2.2 |
| 2026-12-30 | Pilares de conteúdo como MVP; pautas de aquisição, investimento, cartas contempladas e Academy | sim ("Fazem, vamos fazer nesse primeiro momento assim… MVP"; "quero que tenha essas pautas") | seção 3; biblioteca v2 com a coluna de pilar e as pautas P-018 a P-024 |
| 2026-12-30 | Reciclagem, blog (SEO), monitor de blogs e briefing das 7h | sim para a reciclagem ("Quero, pode ser sim"); o resto é registro do desenho, nada montado | seções 1.7, 2.3 e 4 |
| 2026-12-30 | Fontes do monitor de blogs | lista enviada pelo usuário (20 blogs); coleta liberada por ele ("vou ir deixar você executar") e feita: US$ 0 | seção 2.4 |
| 2026-12-30 | Desenho do rastreamento post → lead | sim ("Sim, sim, desenha, pode desenhar") | `06-ciclo/planos/2026-12-30_central-de-conteudo_desenho_rastreamento-post-lead.md` |
| 2026-12-30 | Central de Conteúdo no CRM, só em prévia | sim, sem deploy ("Deixa em preview") | ramo `claude/central-de-conteudo`, sem deploy; 221 testes passam; prévia em https://claude.ai/artifact/SdMxH4UgZRQ4pNnotrLKeH |

## Próximos passos
1. **Próxima rodada:** CAC por post (o usuário pediu para depois do rastreamento), passo a passo do rastreamento de anúncios, os outros pontos que o usuário vai trazer e como montar o YouTube.
2. **Do usuário:** olhar a prévia do CRM, validar as pautas P-025 a P-032, inventário de LPs e botões, FAQ anotado e autoridades de referência.
3. **1ª triagem da biblioteca:** segunda, 04/01/2027, na validação do calendário com o usuário (mesmo dia do 1º Focus do ano).
4. **Sugestão de prazo para os modelos:** produzir e auditar os 3 modelos da Selic e o do Focus até 20/01/2027, uma semana antes do 1º Copom. Equipe: `diretor-marca` → `copywriter` ∥ `criador-criativos` → `auditor-qualidade`. Depende do OK do usuário.
5. **Monitoramento automático:** rotina agendada às segundas depois do Focus e às quartas de Copom depois das 18h30. Só depois dos modelos aprovados e da integração com o CRM, e com o OK do usuário.
6. **Quando o usuário liberar a produção:** briefing do `estrategista-mensagens` com os pilares MVP (fase 2a do plano dos 10 mil).
