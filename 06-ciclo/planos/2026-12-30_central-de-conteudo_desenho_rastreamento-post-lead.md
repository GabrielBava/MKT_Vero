---
titulo: Desenho do rastreamento post → lead (Central de Conteúdo, ponto 5)
tipo: desenho
campanha: central-de-conteudo
agente: chefe-de-marketing
data: 2026-12-30
versao: v1
status: interno
canal: n/a
etapa-funil: n/a
hipotese: n/a
fontes: [conversa por voz de 2026-12-30 (registro automático, não conferido), mensagens do usuário de 2026-12-30, 06-ciclo/planos/2026-12-30_central-de-conteudo-crm_plano.md, 02-criacao/planejamento/biblioteca-de-pautas.md]
auditoria: n/a
---

# Rastreamento post → lead

**Situação:** desenho registrado a pedido do usuário ("Sim, sim, desenha, pode desenhar… depois a gente vai lapidando"). Nada foi montado no CRM. O conteúdo saiu da conversa por voz de 30/12, que é um registro automático sem conferência: validar com o usuário antes de montar.

**Objetivo:** todo lead nasce no CRM sabendo de qual conteúdo veio. Com isso dá para contar leads, reuniões e vendas por peça, por pilar e por peça-mãe. Na rodada do CAC, entra o custo de cada um.

## 0. O que o CRM e o blog já fazem (conferido no código em 30/12)
- **Domínio:** `veroconsorciosbr.com.br`. O blog fica em `/blog/<endereço do post>`.
- **As LPs já guardam** as 5 etiquetas UTM, o primeiro e o último toque, `gclid` e `fbclid`. O código da peça em `utm_content` já chega ao lead.
- **Palavra-chave no comentário → Direct → WhatsApp** já existe na Engenharia de Vendas.
- **Custo por campanha** (CPL, MQL, SQL e CAC) já existe.
- **O blog já usa um padrão próprio:** `utm_source=blog`, `utm_medium=post`, `utm_campaign=<endereço do post>`, `utm_content=cta`. Manter: o post é identificado pelo endereço, não pelo código P-###.
- **O que falta:** um relatório de leads e vendas **por peça** (hoje é por campanha) e o cadastro que liga o código à pauta.

## 1. Código de cada peça
- **Formato:** `P-###-<formato><nº>`. O `P-###` é o ID da pauta na biblioteca de pautas. Notícia urgente também ganha um `P-###` quando entra na biblioteca.
- **Formatos:** AU aula do YouTube · BL artigo do blog · RE reel · SH short · CA carrossel · ST story · LI post do LinkedIn · CO nota da comunidade.
- **Exemplo:** a aula P-005-AU1 (peça-mãe) gera os cortes P-005-RE1 a P-005-RE4, o carrossel P-005-CA1, a nota P-005-CO1 e o post P-005-LI1. Como todos começam com P-005, o campo "conteúdo-mãe" do CRM se preenche sozinho.
- **Quem dá o código:** o Chefe, quando a peça entra no calendário. O código vai no cabeçalho do arquivo da peça e no CRM.

## 2. As 4 portas de entrada

### Porta 1 · Link com UTM
**O que é UTM:** etiquetas que vão no fim do link e dizem de onde a pessoa veio. Quando ela chega na LP, o CRM lê as etiquetas e grava junto do lead.

| Etiqueta | O que diz | Exemplos |
|---|---|---|
| `utm_source` | a origem | instagram, youtube, linkedin, blog, comunidade |
| `utm_medium` | o lugar do link | bio, stories, descricao, artigo, nota, anuncio |
| `utm_campaign` | o tema ou a série | lances, consorcio-x-financiamento |
| `utm_content` | o código da peça | p-005-au1 |
| `utm_term` | opcional: a variação | versao-b |

- **Exemplo:** `https://<site-da-vero>/<lp>?utm_source=youtube&utm_medium=descricao&utm_campaign=consorcio-x-financiamento&utm_content=p-005-au1` [PENDENTE: endereços das LPs].
- **Padrão:** minúsculas, sem acento, hífen no lugar de espaço. Um gerador de links (planilha ou tela do CRM) monta o link a partir do código, para ninguém digitar etiqueta à mão [proposta].
- **Onde o link funciona por peça:**
  - YouTube (descrição), LinkedIn, blog e comunidade: o link é clicável em cada peça, então o rastreamento é por peça.
  - Instagram: a legenda de post e de reel não tem link clicável. O link vai nos stories (figurinha de link, uma por story) e na bio (um link por campanha ou por semana). Para reel e post do feed, a origem vem pela palavra-chave (porta 3) ou pela frase do WhatsApp (porta 2).
- **Na LP:** o formulário guarda as etiquetas em campos ocultos e manda tudo junto com o lead. Se a pessoa navegar pelo site antes de preencher, as etiquetas precisam continuar guardadas [PENDENTE: conferir como o site e o CRM fazem isso hoje].

### Porta 2 · WhatsApp com frase pronta (o canal oficial)
- **Fluxo, com o exemplo do usuário:**
  1. A pessoa entra na LP "Troca fácil com consórcio" (troca de veículo).
  2. Preenche a simulação.
  3. O botão abre o WhatsApp com a frase pronta, por exemplo "Quero saber mais sobre a minha simulação".
  4. A pessoa envia, e a conversa começa pela API oficial.
- **Como o CRM sabe a origem** (duas camadas):
  1. **Pelo número:** a simulação já criou o lead com telefone e etiquetas. Quando a mensagem chega do mesmo número, o CRM junta as duas coisas.
  2. **Pela frase:** se o número for outro, a frase diz de qual página e botão a pessoa veio. Por isso cada botão precisa de uma frase diferente (ex.: "…sobre a minha simulação de troca de veículo").
- **Inventário de páginas e botões** [PENDENTE: o usuário vai levantar; modelo abaixo]:

| Página (LP) | Endereço | Botão | Frase pronta | Código | Frente |
|---|---|---|---|---|---|
| Troca fácil com consórcio | [PENDENTE] | fim da simulação | "Quero saber mais sobre a minha simulação" [rascunho; o texto final passa pelo auditor] | LP-TROCA-01 [proposta] | veicular |

- **Janela de 24 horas da API oficial:**
  - A mensagem da pessoa abre uma janela de 24 horas. Dentro dela, a Vero responde com mensagens livres, sem custo.
  - Cada nova mensagem da pessoa reabre a janela.
  - Fora da janela, a Vero só inicia conversa com modelo de mensagem aprovado pela Meta, e o modelo de marketing é cobrado por envio [VERIFICAR a tabela atual da Meta para o Brasil].
- **Mensagem de marketing depois (material com link, reativação):**
  - aceite na simulação, separado e desmarcado, como "Aceito receber conteúdos da Vero pelo WhatsApp" (LGPD e regra da Meta). O CRM grava a data e o texto do aceite;
  - um jeito fácil de sair (ex.: responder SAIR);
  - modelo aprovado pela Meta e texto aprovado pelo `auditor-qualidade`;
  - na agência, `especialista-reativacao` e `social-seller` escrevem; o disparo só acontece com `[APROVAR]` do usuário.

### Porta 3 · Direct com palavra-chave, com dupla checagem no WhatsApp
- **Fluxo do usuário:**
  1. O post pede para comentar ou mandar no Direct uma palavra-chave (ex.: PATRIMÔNIO, ALAVANCAGEM).
  2. A automação do CRM responde no Direct (módulos "Engenharia de Vendas" e "Interação Social" [validar os nomes]).
  3. Se a pessoa não segue o perfil, a automação pede para seguir [proposta: com um botão "Já segui" para a conversa continuar].
  4. A automação confirma o número de contato.
  5. O book vai pelo WhatsApp. Se chegou, o número está confirmado (a dupla checagem) e a pessoa já está no canal oficial.
- **Origem:** o comentário é feito num post específico, então a automação sabe de qual post veio, mesmo que a palavra se repita. Palavra mandada direto no Direct, sem comentário, não diz o post: nesse caso, usar uma palavra por post ativo.
- **Ponto de atenção no passo 5** [proposta]:
  - Se a Vero mandar a primeira mensagem no WhatsApp, é envio iniciado pela empresa: precisa de modelo aprovado e de aceite, e é cobrado.
  - Alternativa sem custo: no Direct, mandar o link do WhatsApp com a frase pronta ("Quero receber o book de alavancagem"). A pessoa envia, a janela de 24 horas abre, o book sai sem custo e o número chega confirmado pelo próprio WhatsApp.
  - Dá para combinar: primeiro o link; se a pessoa não clicar em algumas horas, a Vero manda o modelo para o número informado (com aceite).
- **Suporte:** o WhatsApp tem uma mensagem padrão explicando como funciona o atendimento.
- **Na agência:** `social-seller` (skill social-dm-closing) escreve o fluxo, o `auditor-qualidade` audita e a ativação só acontece com `[APROVAR]`.

### Porta 4 · Anúncio (impulsionamento)
- Quando um post é impulsionado, o anúncio ganha um ID na Meta. O CRM puxa esse ID e o gasto, e liga o lead ao post e ao custo.
- **Anúncio que leva ao site:** as etiquetas UTM vão no link do anúncio, com o código da peça. [VERIFICAR: o Gerenciador de Anúncios aceita parâmetros de URL; conferir o impulsionamento pelo app]
- **Anúncio que leva ao WhatsApp:** a mensagem que chega pela API oficial traz os dados do anúncio de origem, inclusive o ID. Esse tipo de conversa também tem uma janela gratuita maior. [VERIFICAR as regras atuais e como o CRM lê esses dados]
- **Passo a passo completo** (nomes de campanha, UTMs no anúncio, leitura do gasto): próxima rodada, com o `gestor-trafego`.

## 3. Papel de cada canal (como o usuário descreveu)
| Canal | Papel |
|---|---|
| Instagram, YouTube, LinkedIn e blog | onde a pessoa conhece a Vero |
| Direct | porta de entrada; pouco usado para conversar |
| WhatsApp (API oficial) | canal oficial; todo material vai por ele |
| Ligação | atendimento e consultoria |
| E-mail | secundário; bom ter no cadastro |

## 4. Campos do lead no CRM [proposta]
- **Origem:** canal · porta de entrada (link, WhatsApp, Direct, anúncio) · peça de origem (1º toque) · peça de conversão (último toque antes de virar lead) · conteúdo-mãe (automático pelo prefixo P-###).
- **Detalhe da porta:** as 5 etiquetas UTM · página e botão · frase de entrada · palavra-chave · ID do anúncio.
- **Contato:** WhatsApp confirmado (sim/não e data) · aceite de conteúdo no WhatsApp (sim/não, data e texto do aceite) · e-mail (opcional).
- **Negócio:** frente (imóvel, veículo, empresa) · etapa (lead, reunião, proposta, venda) · valor da carta vendida.
- **Custo:** gasto do anúncio ligado ao lead (porta 4).
- **LGPD:** guardar só o necessário para atender e medir. Dados de lead não vão para os arquivos de conteúdo da agência (CLAUDE.md §4.4).

## 5. Regra de atribuição [proposta]
- Guardar os dois toques: o primeiro (o que trouxe a pessoa) e o último antes de virar lead (o que fez ela agir). Muitas vezes são a mesma peça.
- Relatório de conteúdo pelo 1º toque (que pauta e pilar atraem); relatório de conversão pelo último.
- Lead sem origem identificada entra como "sem origem", e o atendimento pergunta na primeira conversa como a pessoa conheceu a Vero.

## 6. O que fica para a rodada do CAC
- Com esses campos, o relatório já mostra leads, reuniões e vendas por peça, pauta, pilar e peça-mãe.
- CPL por post = custo ÷ leads; CAC por post = custo ÷ vendas. Falta decidir o custo do orgânico (produção, ferramentas e horas) e como dividir esse custo entre as peças.

## 7. Pendências
- **Do usuário:** inventário de LPs e botões · como funciona hoje a automação do Direct e o que é o book.
- **A decidir juntos:**
  - pedir para seguir trava a entrega ou não [sugestão: pedir, mas entregar mesmo assim depois de um segundo convite, para não perder o lead];
  - no passo 5 do Direct: link do WhatsApp, modelo pago ou os dois;
  - códigos das páginas (LP-…);
  - passo a passo do anúncio;
  - custo do orgânico no CAC.
- **A conferir:** regras e preços atuais da API do WhatsApp no Brasil · como o CRM lê o anúncio de origem.

## 8. Quem faz o quê na agência (quando for montar)
- `designer-paginas`: campos ocultos de UTM, aceite do WhatsApp e frases dos botões nas LPs.
- `social-seller`: fluxos de Direct e WhatsApp · `especialista-reativacao`: mensagens de reativação.
- `gestor-trafego`: padrão de UTMs e nomes dos anúncios.
- `analista-conversao` e `analista-dados`: funil e relatórios por peça.
- `auditor-qualidade`: toda mensagem e página antes de ir ao ar.
- Chefe: código das peças e o `[APROVAR]` antes de qualquer ativação.
