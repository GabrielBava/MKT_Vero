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
fontes: [conversa por voz de 2026-12-29 (registro de voz, não verificado), mensagem do usuário de 2026-12-30, calendário do Copom 2027 (Banco Central, Comunicado nº 45.452, de 23/06/2026, via imprensa), 00-marca/, CLAUDE.md]
auditoria: n/a
---

# Central de Conteúdo no CRM (nome provisório, dá para trocar depois)

Documento vivo do desenho, feito em rodadas, ponto a ponto, com o usuário. Cada ponto entra aqui quando ele aprovar.

| Ponto | Tema | Situação |
|---|---|---|
| 1 | Calendário editorial | **rodada 1 aprovada em 2026-12-30** ("Do calendário sim… armazene isso") |
| 2 | Biblioteca de pautas | **rodada 1 aprovada em 2026-12-30** ("Pode ser, vamos fechar assim") · arquivo vivo em `02-criacao/planejamento/biblioteca-de-pautas.md` |
| 2b | Roadmap de iniciativas e YouTube | aprovado para o roadmap ("Todas elas") · como montar o YouTube: validar depois (seção 2.2) |
| 3 | Pilares de conteúdo | proposta em discussão (seção 3) |
| 4 | Reciclagem (um conteúdo vira vários) | a discutir |
| 5 | Rastreamento post → lead (UTM por post, custo, CAC por post) | o usuário já decidiu vincular; detalhar |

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

---

## 3. Pilares de conteúdo (PROPOSTA, aguardando o usuário)

| Pilar | O que entra | Para quê | Funil | Mistura do mês [INFERIDO — validar] | Canais principais |
|---|---|---|---|---|---|
| 1 · Entender o consórcio | como funciona: lances, assembleia, contemplação, carta, taxas; imobiliário e veicular | alcance e salvamentos (meta dos 10 mil seguidores) | topo | 35% | Instagram, Shorts, blog |
| 2 · Decidir com números | consórcio × financiamento, CET, custos que não aparecem, quando o consórcio faz sentido e quando não | consideração | meio | 20% | YouTube (aulas), blog, carrossel |
| 3 · Mercado e notícias | Selic, Focus, mercado imobiliário e de crédito, tendências (trilha reativa e inteligência de mercado) | autoridade e comunidade | topo | 15% | comunidade, LinkedIn, stories |
| 4 · Quem está do seu lado | o consultor, bastidores do atendimento, respostas da caixa de perguntas, parcerias locais; contemplados quando houver | confiança | meio | 20% | Instagram, LinkedIn, stories |
| 5 · Próximo passo | simulação, isca, convite para o Direct ou WhatsApp, condições | lead | fundo | 10% | stories, Direct, comunidade |

- **Regra:** cada pauta da biblioteca ganha um pilar, e o calendário da semana respeita a mistura, com tolerância. Depois de 4 semanas, a mistura é ajustada pelos dados de cada pilar (salvamentos, seguidores ganhos, leads).
- **Ligação com o plano dos 10 mil:** a fase 2a do plano (`estrategista-mensagens`: pilares e ângulos de crescimento) estava aguardando. Depois de aprovada, esta proposta vira o briefing dela, e o `diretor-copy` a transforma em linha editorial (Workflow J).

---

## Pendências
- Como montar o YouTube (gravação, duração, frequência), a validar com o usuário.
- Lista de parceiros locais (corretores de imóveis e lojas de veículos).
- Quem faz a inteligência de mercado e quando (sugestão: rotina de segunda).
- Modelos visuais do blog e das notícias.
- Campos do LinkedIn.
- Como o CRM recebe os itens da agência e dispara a aprovação no WhatsApp.
- Plataforma do grupo da comunidade (WhatsApp ou outra). [PENDENTE]
- Horário oficial do Focus. [VERIFICAR]
- Proposta de atualização da marca, não aplicada:
  - `00-marca/produtos-e-ofertas.md` §8: "CRM: próprio, integrado a LinkedIn, Instagram, Meta Ads, comunidade e blog";
  - linhas de LinkedIn, WhatsApp/grupos e site/blog;
  - só com o `[APROVAR]` do usuário.

## Pedidos de aprovação e execuções
| Data/hora | Ação | Aprovado pelo usuário? | Resultado |
|---|---|---|---|
| 2026-12-30 | Registrar o ponto 1 (calendário editorial, rodada 1) na agência | sim ("Do calendário sim… armazene isso pra gente colocar nessa agência") | este arquivo |
| 2026-12-30 | Fechar o ponto 2 e criar a biblioteca de pautas; levar as 6 iniciativas ao roadmap; incluir o YouTube como canal | sim ("Todas elas", "Pode ser, vamos fechar assim") | `02-criacao/planejamento/biblioteca-de-pautas.md` (17 pautas) e seções 2.1 e 2.2 |

## Próximos passos
1. **Agora:** validar o ponto 3 (pilares de conteúdo) com o usuário.
2. **Próximas rodadas:** pontos 4 e 5. Depois, como montar o YouTube.
3. **1ª triagem da biblioteca:** segunda, 04/01/2027, na validação do calendário com o usuário (mesmo dia do 1º Focus do ano).
4. **Sugestão de prazo para os modelos:** produzir e auditar os 3 modelos da Selic e o do Focus até 20/01/2027, uma semana antes do 1º Copom. Equipe: `diretor-marca` → `copywriter` ∥ `criador-criativos` → `auditor-qualidade`. Depende do OK do usuário.
5. **Monitoramento automático:** rotina agendada às segundas depois do Focus e às quartas de Copom depois das 18h30. Só depois dos modelos aprovados e da integração com o CRM, e com o OK do usuário.
