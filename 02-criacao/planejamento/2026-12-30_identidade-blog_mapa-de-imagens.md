---
titulo: Mapa de imagens do blog (medido no site no ar)
tipo: guia-de-estilo
campanha: identidade-blog
agente: chefe-de-marketing
data: 2026-12-30
versao: v1
status: interno
canal: site
etapa-funil: n/a
hipotese: n/a
fontes: [https://veroconsorciosbr.com.br/blog em 30/12/2026, telas de 1440 e 390 px]
auditoria: n/a
---
Hoje todas as capas são desenhos com ícone sobre azul-escuro, e o topo das categorias é um cartão branco, sem imagem.

| Peça | Onde aparece | Espaço medido | Arquivo a criar | Quantidade |
|---|---|---|---|---|
| Fundo da categoria | topo da página do tema | 1342×210 no computador | 2400×800, assunto à direita, lado esquerdo limpo para o título | 9 |
| Capa padrão do tema | post sem capa própria | igual à capa do post | 1600×900 | 9 |
| Capa do post | cartões, destaque, "mais vistos" e topo do post | 309×174, 590×332, 429×400, 121×81 e 1342×502 | 1600×900, sem texto, assunto no centro | 16 posts no ar |
| Capa de notícia | mesmos espaços da capa do post | idem | 1600×900, variação com cara de notícia | 1 modelo |
| Compartilhamento | WhatsApp, LinkedIn e Google | 1200×630 | 1200×630, com logo e título | 1 modelo |
| Capa de vídeo | faixa de vídeos da página inicial | 832×468 | 1280×720 | 4 no ar |

**Por que a capa vai sem texto:** a mesma imagem é cortada quase quadrada (429×400) e em faixa (1342×502). Texto na arte seria cortado, e o título já aparece ao lado.

**Temas:** Imóveis · Veículos e Pesados · Serviços · Investimento (consórcio como investimento) · Mercado de Consórcio · Educação Financeira · Planejamento Financeiro · Seguros e Proteção · Investimentos.

**Depende do site:** o topo da categoria não tem lugar para imagem; precisa de ajuste no código do blog. A capa do post já pode ser enviada pelo CRM (Blog › Posts › Capa).

## Situação em 30/12/2026
- **Figma** "VERO · Modelos de Conteúdo": https://www.figma.com/design/06ooiKc1DCbKfW2U5bOUv2 (conta Vero Consórcios, plano gratuito, até 20 leituras por mês; criar e editar não conta).
  - Página 1 · Instagram: Selic, Focus claro e escuro (prontos); pastas dos modelos 1 a 4 e ideias visuais (a montar).
  - Página 2 · Blog: 01 fundo das 9 categorias, 02 capa padrão das 9 categorias, 03 capas de 5 posts, 04 modelo padrão (feed, blog, compartilhamento).
  - Página 3 · Marca: vazia (a montar).
- **Blog**: fotos ligadas no código, ramo `claude/imagens-do-blog` do BlogVero. Auditoria: aprovado com ajustes menores (83). Publicação autorizada pelo usuário em 30/12 e enviada para o `main` do BlogVero (é dele que o servidor baixa); **fotos no ar, conferido em 31/12**. Correção do topo das categorias no celular incluída no `main` em 31/12 (99c7f47), autorizada pelo usuário; falta rodar `vero-blog atualizar` mais uma vez.
- Imagens geradas com IA do Figma (20 gerações, créditos do plano). Fonte Famels (títulos no manual) não existe no Figma: em uso Manrope e Figtree.
