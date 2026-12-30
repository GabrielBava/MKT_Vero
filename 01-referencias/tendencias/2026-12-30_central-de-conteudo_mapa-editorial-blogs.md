---
titulo: Mapa editorial dos 20 blogs de consórcio (1ª coleta do monitor)
tipo: relatorio
campanha: central-de-conteudo
agente: chefe-de-marketing
data: 2026-12-30
versao: v1
status: interno
canal: site
etapa-funil: n/a
hipotese: n/a
fontes: [06-ciclo/dados-brutos/2026-12-30_monitor-blogs_coleta.json, 06-ciclo/dados-brutos/2026-12-30_monitor-blogs_resumo.json, ferramentas/monitor_blogs.py, blog da Vero (20 posts)]
auditoria: n/a
---

# Mapa editorial dos 20 blogs

## Em 5 linhas
1. **506 posts lidos em 19 dos 20 blogs**, até 30 por blog, sem gastar Apify. A Servopa bloqueia leitura automática.
2. **O setor fala muito de dinheiro em geral e de comprar carro ou casa.** Planejamento financeiro é o assunto nº 1 (81 posts, 18 blogs).
3. **Fala pouco do que trava a decisão:** cancelamento (2 blogs), impostos (4), contrato e herança (6), golpes (6).
4. **Imóvel aparece mais que veículo:** 98 × 76 posts. Nos últimos 6 meses, 61 × 47.
5. **Post novo quase não recebe comentário; post antigo, sim (corrigido em 30/12):** entre os posts recentes da amostra, só 2 de 181 com contador têm comentário. No arquivo inteiro, a ABAC soma 5.893 comentários e o Magalu 1.502, concentrados em dúvidas de regra. Ver `2026-12-30_central-de-conteudo_blogs-mais-vistos.md`.

## Como ler os números
- A amostra são os posts mais recentes de cada blog, não o blog inteiro. Quem publica muito cobre semanas; quem publica pouco cobre anos.
- Assunto e frente são classificados por regras automáticas, conferidas por leitura dos títulos. Há erros pontuais: trate como ordem de grandeza.
- Não medimos acesso nem posição no Google. "Muito publicado" não quer dizer "muito lido".
- Rodobens: só endereço e data, pelo mapa do site. A data é a da última alteração.

## Quem publica, e quanto

| Blog | Lidos | Último post | Ritmo por semana | Do que mais fala | Observação |
|---|---|---|---|---|---|
| Klubi | 30 | 16/12/2026 | 7,3 | imóvel, celular | muitos posts sobre o próprio produto |
| Rodobens | 30 | 18/12/2026 | 6,5 | finanças, veículo | só pelo mapa do site |
| Embracon | 30 | 10/12/2026 | 4,7 | dúvidas práticas de contrato, parcela e veículo | cerca de 3 mil endereços no mapa do site; textos longos |
| Magalu | 30 | 23/12/2026 | 2,4 | pesados, finanças, obra | parte é produto de loja (monitor, lavadora) |
| ABAC | 30 | 29/12/2026 | 1,7 | dados do setor | melhor fonte para Mercado e notícias |
| Canopus | 30 | 17/12/2026 | 0,9 | finanças, contemplação | |
| Recon | 30 | 28/12/2026 | 0,9 | veículo, finanças | |
| DP Consórcios | 30 | 21/12/2026 | 0,9 | parcela, impostos, patrimônio | textos mais longos (mediana de 1.700 palavras) |
| Caixa | 30 | 25/11/2026 | 0,8 | finanças, parcela, imóvel | |
| Bom Consórcio | 30 | 26/10/2026 | 0,7 | venda de cota | nicho próprio: compra cotas de quem quer sair |
| Volkswagen | 30 | 29/12/2026 | ativo em dezembro | veículo, finanças | a amostra mistura destaques antigos |
| Fellipe | 22 | 09/09/2026 | parado há mais de 3 meses | imóvel, lances | |
| HS | 20 | 22/12/2026 | 0,2 | investimento | |
| Loja Corr | 22 | 10/11/2026 | 0,1 | campanhas, imóvel | |
| Ademicon | 30 | 30/04/2026 [VERIFICAR] | a conferir | finanças, imóvel | a página só mostra 12 posts; os demais vieram por links entre posts, então pode haver mais novos |
| Consórcio Solução | 9 | 23/06/2026 | n/a | comunicados de grupo | não é blog de conteúdo |
| Blog do Consórcio | 30 | 25/02/2025 | parado | geral | |
| Inter | 18 | 12/03/2024 | parado (categoria consórcios) | listas de carros | |
| Tramontana | 25 | 19/08/2020 | parado | depoimentos | |
| Servopa | 0 | sem leitura | sem leitura | lance (visto no buscador) | bloqueia leitura automática |

**Leitura:** 11 blogs publicaram em dezembro ou no fim de novembro. Vigiar de perto Embracon, ABAC, DP, Volkswagen, Canopus e Recon.

## O que é falado e o que não é

| Assunto principal | Posts | Blogs | A Vero já tem? |
|---|---|---|---|
| Planejamento e educação financeira | 81 | 18 | parcial (quanto da renda comprometer) |
| Comprar ou trocar veículo | 49 | 15 | parcial (FIPE e reajuste) |
| Como funciona o consórcio | 43 | 17 | sim |
| Comprar imóvel | 38 | 13 | sim |
| Mercado e indicadores | 27 | 7 | sim (Copom de dezembro) |
| Serviços e sonhos | 24 | 11 | sim (2 posts) |
| Parcelas, taxas e reajuste | 22 | 11 | sim (3 posts) |
| Contemplação e assembleia | 21 | 12 | **não tem post próprio** |
| Alavancagem, renda e patrimônio | 16 | 9 | sim (2 posts) |
| Pesados e agro | 16 | 9 | sim |
| Carta contemplada, ágio e venda de cota | 15 | 4 | parcial (compra; falta vender) |
| Construção e reforma | 14 | 10 | parcial |
| Consórcio × financiamento | 13 | 9 | sim |
| FGTS | 12 | 9 | sim |
| Carta de crédito: uso e documentos | 11 | 10 | parcial |
| Contrato, regras e herança | 10 | 6 | **não** |
| Consórcio para empresas | 10 | 7 | **não** |
| Crédito e dívidas | 10 | 6 | **não** |
| Lances | 10 | 8 | sim (2 posts) |
| Golpes | 7 | 6 | sim (2 posts) |
| Cancelamento e devolução | 6 | 2 | **não** |
| Impostos e reforma tributária | 6 | 4 | **não** |

## Assunto do momento (30/11 a 30/12)
- **Virar o ano e organizar 2027:** 20 posts em 6 blogs. Ex.: Recon, "Como organizar as finanças para 2027?" (28/12); ABAC, conteúdos para 2027 (22/12). Pauta P-010 já existe: **publicar até 31/01**.
- **Contrato e herança:** ainda pequeno: assunto principal em 2 blogs e citado em 4. Ex.: Volkswagen, "8 cláusulas para ler antes de assinar" (29/12); Embracon, cota no inventário (10/12).
- **Impostos:** DP, imposto sobre aluguel em 2027 (21/12); Volkswagen, IOF (28/12). Poucos blogs entraram: janela aberta.
- **Setor em 2027:** ABAC estima crescimento de 9,2% (02/12) e divulga os dados mensais no fim do mês.

## Títulos que o setor usa
- Tamanho mediano: 61 caracteres. Descrição: 146. Texto: 856 palavras.
- 28% são perguntas, 46% usam dois pontos ou travessão, 12% começam com "Como".
- 30% têm perguntas frequentes. O modelo da Vero já tem em todos os posts.

**Moldes de título** (nossos, a partir da estrutura):
1. `[Situação real]: o que acontece com [a cota, a parcela, a carta]?`
2. `[Opção A] ou [opção B]: a conta com os custos dos dois lados`
3. `[Documento ou regra]: [nº] pontos para conferir antes de [assinar, pagar]`
4. `Dá para [dúvida literal do cliente]?`
5. `[Indicador] em [mês]: o que muda para quem tem consórcio`

## Imagem: tamanho para o nosso blog
- **No setor:** o formato 3:2 domina (245 de 476 capas), seguido de 1,91:1 (104) e 16:9 (64). O tamanho mais comum é 1200×800.
- **No nosso blog:** os cards usam 16:9. No computador, o topo do post corta para 16:6; no celular volta a 16:9.

| Uso | Tamanho | Regra |
|---|---|---|
| Capa do post | **1600×900** (16:9), WebP ou JPEG, até 300 KB | rosto, objeto e texto na **faixa central de 1600×600**: o resto some no computador |
| Compartilhamento | 1200×630 | já é gerado por categoria pelo blog |

- Limite técnico do CRM: 3 MB por capa. Os 300 KB são recomendação de velocidade [proposta].
- Capa sem texto ou com até 5 palavras: o título já aparece ao lado [proposta para o `diretor-marca`].

## Hashtags e categorias
- 6 blogs usam tags em todos os posts lidos (ABAC, Canopus, Recon, Volkswagen, DP) ou em parte deles (Bom Consórcio). As mais comuns: consórcio, finanças, consórcio de imóveis, educação financeira, planejamento financeiro.
- A Canopus cola o mesmo bloco de hashtags em 27 posts, então ele não diz o assunto. No nosso, usar 3 a 5 tags específicas.

## O que fazer
1. Entrar pelas lacunas: P-025 a P-032 na biblioteca de pautas.
2. Publicar P-010 (planejamento 2027) em janeiro.
3. Não disputar "lista de carros mais baratos" nem produto de loja: atrai quem não busca consórcio [INFERÊNCIA].
4. Usar a ABAC como fonte fixa da frente de mercado.
5. Conteúdo de terceiros é referência: nenhum texto ou imagem é copiado.
