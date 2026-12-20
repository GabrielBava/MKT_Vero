---
titulo: Mecanismo da agência · conexões, indicadores, produção e publicação de vídeos e posts
tipo: plano
campanha: crescimento-organico-10k
agente: chefe-de-marketing
data: 2026-12-20
status: interno
---

## 1. Mapa de conexões (o que busca cada indicador)

| Indicador | Fonte | Conexão | Estado em 20/12 | O que o usuário precisa fazer |
|---|---|---|---|---|
| Reels e posts dos concorrentes: views, curtidas, comentários, compartilhamentos, duração, transcrição, vídeo | Instagram público | Apify (chave na API) | ✔ funcionando | nada |
| Vídeos e Shorts do nicho: views, títulos, canais | YouTube público | yt-dlp (local) | ✔ funcionando | nada |
| O que as pessoas perguntam e pesquisam | Google | WebSearch | ✔ funcionando | nada |
| Seus posts, dados públicos: views, curtidas, comentários | Instagram público | Apify | ✔ (a partir de 04/01) | informar o @ |
| **Seus posts, dados privados:** alcance, % de não seguidores, salvamentos, compartilhamentos, seguidores ganhos por post, tempo assistido, cidades do público, melhores horários | Instagram da marca | **Metricool** (conector) | ⚠ conexão iniciada, não concluída | concluir em claude.ai → Conectores; no Metricool, vincular o Instagram **profissional**; depois adicionar o conector à tarefa agendada |
| Volume de busca por palavra-chave (números) | Google Ads / Ahrefs | Supermetrics ou Ahrefs pagos | ✘ (sem plano) | nada por enquanto: usamos perguntas e sugestões do Google, sem volume |
| Troca de arquivos (vídeos brutos e finais) | Google Drive | conector Google Drive | ✔ conectado | criar a pasta "VERO · Agência" e dizer o nome |
| Voz clonada | ElevenLabs (voz do Consultor Vero) | conector ElevenLabs + chave de API como segredo de rede | ✔ conectado em 2026-12-20 | `ferramentas/narrar_elevenlabs.py` gera a narração com tempo por palavra |
| Avatar em vídeo | HeyGen ou similar | chave de API (não há conector no diretório) | ✘ | decidir se vai usar (seção 4) |

## 2. Como nasce e é publicado um REEL

| Etapa | Quem | O que acontece | Onde fica |
|---|---|---|---|
| 1. Evidência | `analista-tendencias` | radar mostra o que viralizou no nicho e na região | `01-referencias/tendencias/` |
| 2. Molde | `engenheiro-reverso` | explica por que funcionou e gera o molde M-xx | `01-referencias/engenharia-reversa/` |
| 3. Pauta | `diretor-conteudo` | escolhe tema + molde + gancho para a semana | `03-video/planejamento/` |
| 4. Roteiro | `editor-video` | roteiro com fala, texto na tela, cortes, B-roll e legenda | `03-video/rascunhos/` |
| 5. Auditoria | `auditor-qualidade` | tom da marca, compliance de consórcio, CTA único | `06-ciclo/auditorias/` → `03-video/aprovados/` |
| 6. Gravação | **você** (ou avatar, seção 4) | grava em lote, de preferência com teleprompter | celular → pasta do Google Drive |
| 7. Edição | **sem rosto:** automática pela agência com `ferramentas/video_narrado.py` (voz clonada, texto sincronizado com a fala, legenda palavra a palavra, aviso legal, capa; testado em 2026-12-20) · **com rosto:** você no CapCut seguindo o roteiro (cortar silêncios e legendas automáticas do próprio CapCut) | — | `03-video/rascunhos/midia/` (fora do git) ou Google Drive |
| 8. Publicação | você posta pelo app, **ou** o Chefe agenda no Metricool depois do seu `[APROVAR]` do lote | — | Instagram |
| 9. Medição | `analista-dados` | 7 dias depois, o post entra na auditoria de conteúdo: entregou ou não, e por quê | `06-ciclo/relatorios/` |

## 3. Como nasce e é publicado um CARROSSEL

1. **Pauta:** o `diretor-copy` monta a pauta a partir do molde e da pergunta do público que veio do radar de busca.
2. **Textos:** o `copywriter` escreve de 7 a 10 slides, com no máximo 15 palavras por slide.
3. **Direção de arte:** o `criador-criativos` define a direção visual, slide a slide.
4. **Artes:** há dois caminhos:
   - **(a)** a agência gera os PNGs de 1080x1350 a partir de um modelo HTML com as cores e fontes da marca. Funciona no ambiente, mas precisa do guia visual da marca.
   - **(b)** você ou um designer monta no Canva seguindo a direção de arte.
5. **Auditoria:** o `auditor-qualidade` revisa a peça. Depois a publicação e a medição seguem igual ao reel.

## 4. Voz e avatar com IA (opção para escalar a produção)

| Item | Ferramenta | Como entra | Observações |
|---|---|---|---|
| Sua voz | **ElevenLabs (em uso)**: voz clonada do agente "Consultor Vero Consórcios" (`qygb11ioNi58ktgX62ge`), modelo eleven_v3 · HeyGen como alternativa (voz "Gabriel Bavaresco") | a agência gera a narração dos roteiros sem rosto e renderiza o vídeo localmente no visual Liquid Glass do site (`ferramentas/video_liquid_glass.py`) | ElevenLabs conectado em 2026-12-20 (plano Starter, 30 mil caracteres por mês; ~730 por reel de 45 s). HeyGen conectado (plano Free) |
| Seu avatar | HeyGen: avatar "Gabriel Bavaresco" com 8 visuais já criado | vídeo com seu rosto falando o roteiro (`create_video_from_avatar`) | plano Free: 3 vídeos por mês; cada um só com o seu OK |
| Edição fina | CapCut (manual, opcional) | ajustes finos em vídeos com rosto ou trilha do app | não tem conector nem API; a agência entrega o roteiro e o SRT das legendas |
| Rótulo | Instagram | conteúdo realista gerado por IA deve receber o rótulo de IA do Instagram | obrigatório pelas regras da Meta |

**Recomendação:**
- **Consórcio é produto de confiança.** Comece com você real nos vídeos de gancho, autoridade e prova.
- **Teste o avatar e a voz** em formatos de escala: "dúvida do dia", notícia rápida, narração de carrossel.
- **Hipótese registrada em 2026-12-20:** H-004 (vídeo sem rosto com voz clonada nos formatos de processo e regra). O avatar fica para uma hipótese própria, se o usuário quiser testar.

## 5. Onde entra a sua aprovação neste mecanismo

- **Não precisa:** etapas 1 a 5 (pesquisa, moldes, pautas, roteiros, auditoria).
- **Você valida:** pautas da semana (segunda-feira).
- **Precisa `[APROVAR]`:**
  - agendar ou publicar pelo Metricool (um pedido por lote, com a lista de posts e horários);
  - gerar voz ou avatar com custo;
  - qualquer gasto acima do orçamento.
