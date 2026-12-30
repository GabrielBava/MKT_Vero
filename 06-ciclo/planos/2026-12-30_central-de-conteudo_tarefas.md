---
titulo: Quadro de tarefas da Central de Conteúdo
tipo: plano
campanha: central-de-conteudo
agente: chefe-de-marketing
data: 2026-12-30
versao: v1
status: interno
---

# Quadro de tarefas

**Créditos:** "Claude" é o uso do seu plano (baixo, médio ou alto: estimativa, não vejo o consumo exato). Apify, ElevenLabs e HeyGen: **zero** em tudo desta rodada.

## Aguardando você

| ID | Tarefa | Prioridade | Prazo |
|---|---|---|---|
| V1 | Importar o pacote da agência no CRM (Monitor de Posts › Importar) e testar a leitura com um site de notícias | Urgente | agora |
| V2 | Confirmar se a prévia e a produção do CRM usam bancos separados na Vercel | Urgente | antes de ligar o deploy do ramo |
| V3 | Decidir se os repositórios MKT_Vero e CRM continuam públicos | Urgente | agora |
| V4 | Validar as pautas novas (P-025 a P-046) e a fila de 17 posts do blog | Alta | 04/01 |
| V5 | Lista de LPs, botões e o que é o "book" | Alta | antes do rastreamento |
| V6 | FAQ que você anotou, autoridades de referência e regras das administradoras | Normal | janeiro |
| V7 | Conectar o Figma em claude.ai/customize/connectors (os modelos do Drive já chegaram) | Alta | agora |
| V9 | Passar os @ do Instagram e os perfis do LinkedIn para o monitor | Alta | antes de 04/01, quando a coleta do Instagram pode começar |
| V10 | Passar os links dos sites de notícias de mercado para a leitura | Alta | janeiro |
| V8 | Dizer se posso escrever os 5 primeiros posts da fila do blog, como rascunho | Alta | próxima conversa (manhã) |

## Eu executo

| ID | Tarefa | Prioridade | Status | Quem | Depende de | Claude |
|---|---|---|---|---|---|---|
| A1 | Coletar os 20 blogs | Urgente | **Feito** (19 de 20) | Chefe | - | médio |
| A2 | Mapa editorial: temas, lacunas, momento, títulos, imagens | Urgente | **Feito** | Chefe | A1 | médio |
| B1 | CRM: Central de Conteúdo (monitor, lacunas, pautas, calendário, tarefas), no ar em produção desde 30/12 | Urgente | **Feito** | Chefe | A2 | alto |
| C1 | Post de blog P-010, planejamento 2027 (perecível até 31/01) | Urgente | A fazer | copywriter → auditor-qualidade | - | médio |
| C2 | Modelos da Selic e do Focus | Alta (20/01) | A fazer | diretor-marca → copywriter → auditor | - | médio |
| C3 | Primeiros 3 posts das lacunas, no modelo do nosso blog | Alta | A fazer | copywriter → auditor | V4 | médio |
| C6 | Transformar os modelos de post em padrões editáveis, fiéis ao original (Figma, a pedido do usuário) | Alta | A fazer | diretor-marca → criador-criativos | V7 | médio |
| C7 | Imagens do blog: fundo dos 9 temas, capa padrão, capa de post, notícia, compartilhamento e vídeo | Alta | A fazer | diretor-marca → criador-criativos | V7 | médio |
| C4 | Padrão visual da capa 1600×900 | Alta | A fazer | diretor-marca | A2 | baixo |
| A3 | Monitor toda segunda, avisando só o que é novo | Alta | A fazer, com o seu OK | Chefe | A1 | baixo por semana |
| D1 | Relatório de lead por peça (o CRM já guarda o código) | Alta | A fazer | Chefe | V5 | médio |
| D2 | CAC por post | Normal | Próxima conversa | Chefe | D1 | baixo |
| C5 | YouTube: estrutura do canal e 1ª aula | Normal | A fazer | diretor-conteudo | - | médio |
| A4 | Servopa: leitura manual quando valer a pena | Baixa | A fazer | - | - | baixo |

## Onde está
- Prévia do CRM (privada): https://claude.ai/artifact/SdMxH4UgZRQ4pNnotrLKeH
- Código: ramo `claude/central-de-conteudo` do CRM, já no principal (`main`).
- Pacote para importar no CRM: `ferramentas/exportar_crm.py`.

## Trava
Nada vai para a produção do CRM, para o blog ou para as redes sem o seu "APROVAR".

## Validação da prévia com o usuário (30/12, manhã)

- **Monitor de posts** (não só blogs): 4 canais, Blogs, Instagram, LinkedIn e YouTube. Cada post mostra origem, fonte (blog, @ ou nome do perfil) e abre direto na página original. Painel **Indicadores** ao lado.
- **Pautas** são o brainstorm: escolher onde postar e em que formato (vários) e a situação. **Produzir** divide em uma peça por canal. Exemplo pronto: P-047 (fechamento de novembro, ABAC) em blog, carrossel e mensagem da comunidade.
- **Notas** de 1 a 5 em botões, com "i" de explicação; observação logo abaixo.
- **Blog › Posts:** aprovado como está. Ajustes quando houver a primeira postagem. Depois, colocar o blog no ar e ligar ao CRM.
- **Aguardando o usuário:** lista de @ do Instagram e perfis do LinkedIn. Instagram: coleta a partir de 04/01, até US$ 2 por semana. LinkedIn: sem leitura automática definida; por ora, incluir post pelo link.
- **Fontes em um lugar só:** a tela **Integração de conteúdo** (dentro de Blog) substitui "Blogs parceiros" no menu e reúne sites de notícia, blogs e perfis, incluídos à mão, com o assunto de cada um. Mercado fica só com as notícias.
- **Assuntos:** 90% consórcio agora. Seguros, planejamento financeiro e investimentos já existem como tema, para mais adiante.
- **Fontes em massa:** planilha modelo em `06-ciclo/planos/modelo-fontes-de-conteudo.xlsx` (tipo, link ou @, assunto), para sites de notícia, blogs e perfis. O usuário vai tirar algumas fontes atuais; na prévia já dá para marcar várias e excluir.
- **Títulos** da Central e do Blog com iniciais maiúsculas (Calendário Editorial, Monitor de Posts).

## Execuções em produção

| Data/hora | Ação | Aprovado pelo usuário? | Resultado |
|---|---|---|---|
| 30/12/2026, manhã | Deploy do CRM: Central de Conteúdo e guia Blog (`db86711` → `92a0ac5`, no `main`) | Sim ("já pode subir para o CRM, sobe um deploy de produção") | Concluído. `/api/saude` responde ok na versão nova. Ensaio antes, em Postgres descartável: 119 → 130 tabelas, nada perdido. Volta: `db86711` |
