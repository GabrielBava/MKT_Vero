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
| 2 | Biblioteca de pautas | proposta em discussão (seção 2) |
| 3 | Pilares de conteúdo | a discutir |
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
- **Canais:** Instagram, LinkedIn, blog e comunidade (grupo de notícias). Cada canal tem modelo visual próprio:
  - Instagram: já existe, o Liquid Glass V2 (`ferramentas/modelos/reels-liquid-glass/`);
  - blog e notícias: [PENDENTE: modelos a criar].
- **Fluxo de status, igual para todos os canais:** pauta → roteiro → criação → aprovação → agendado → publicado → análise. A agência escreve no CRM, e o CRM publica.
- **Campos discutidos** [a validar]:
  - **Base comum:** título, canal, status, responsável, data de publicação, link da arte, métricas.
  - **Instagram:** formato (reels, carrossel, foto), gancho, legenda, hashtags, CTA e áudio. Métricas: alcance, salvamentos, compartilhamentos e seguidores ganhos.
  - **Blog:** palavra-chave principal e secundárias, título de SEO, meta descrição, URL, links internos e tempo de leitura. Métricas: visitas, posição no Google e leads.
  - **Notícias:** fonte com link, data da notícia, resumo, comentário sobre o impacto para quem tem ou vai fazer consórcio e ligação com um post ou artigo do blog.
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

## 2. Biblioteca de pautas (PROPOSTA da rodada 1, aguardando o usuário)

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

**Na agência, se aprovado:** um arquivo vivo `02-criacao/planejamento/biblioteca-de-pautas.md`. O dono da escrita é o Chefe, e ele já entra com o que temos:
- Série Lances, partes 2 e 3;
- modelos da Selic e do Focus;
- temas do radar.

---

## Pendências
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

## Próximos passos
1. **Agora:** validar o ponto 2 (biblioteca de pautas) com o usuário.
2. **Próximas rodadas:** pontos 3, 4 e 5.
3. **Sugestão de prazo para os modelos:** produzir e auditar os 3 modelos da Selic e o do Focus até 20/01/2027, uma semana antes do 1º Copom. Equipe: `diretor-marca` → `copywriter` ∥ `criador-criativos` → `auditor-qualidade`. Depende do OK do usuário.
4. **Monitoramento automático:** rotina agendada às segundas depois do Focus e às quartas de Copom depois das 18h30. Só depois dos modelos aprovados e da integração com o CRM, e com o OK do usuário.
