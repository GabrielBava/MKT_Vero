---
name: viral-reverse-engineering
description: Radar de conteúdo orgânico e engenharia reversa de reels, shorts, vídeos, carrosséis e posts que mais performaram em um nicho. Coleta métricas públicas de Instagram, YouTube e busca do Google, ranqueia pelo múltiplo sobre a mediana da própria conta (não por view bruta), separa o que cada métrica alta indica (views, curtidas, comentários, compartilhamentos, salvamentos), decupa o vídeo quadro a quadro com transcrição e cortes, explica por que a peça engajou camada por camada e devolve moldes replicáveis adaptados à marca, sem copiar falas nem vídeos. Use sempre que for pesquisar o que está viralizando, mapear players e concorrentes por região, montar ranking de posts e reels, fazer swipe file, analisar por que um conteúdo teve engajamento ou transformar referências em pautas.
---

# Viral Reverse Engineering · Radar e Engenharia Reversa

Duas partes que trabalham juntas:

- **Parte A · Radar:** descobrir o que está funcionando no nicho, com números comparáveis.
- **Parte B · Engenharia reversa:** abrir cada vencedor, explicar por que funcionou e transformar em um molde que a marca pode gravar.

Princípio que governa tudo: **copie a fórmula, nunca o vídeo.** A estrutura, o tipo de gancho, o ritmo e a lógica do CTA podem ser reaproveitados. O roteiro, a voz, a edição e as imagens de terceiros não.

---

## Parte A · Radar

### A1. View bruta não é evidência: use o múltiplo

```
Múltiplo de views  = views do vídeo ÷ mediana de views dos últimos 20 a 30 vídeos da MESMA conta
Múltiplo de engaj. = (curtidas + comentários) ÷ mediana do mesmo indicador na conta (para fotos e carrosséis)
```

| Múltiplo | Leitura |
|---|---|
| ≥ 3x | **Sinal.** A peça fez algo diferente do normal da conta. Vai para a fila de engenharia reversa. |
| 1,5x a 3x | Observar. Pode ser tema bom, pode ser acaso. Só conta se o padrão se repetir. |
| < 1,5x | Dia normal da conta, por maior que seja o número. Não ensina nada. |

Sem pelo menos 5 posts com métrica na mesma conta, **não calcule múltiplo**: marque "amostra insuficiente".

### A2. Universo de contas (monte antes de coletar)

| Grupo | Quantas | Para quê |
|---|---|---|
| **Diretos locais** | 4 a 6 | Mesmo produto, mesma região (ex.: consórcio em Porto Alegre e região metropolitana). Mostram o que funciona para o público que a marca quer atingir. |
| **Diretos nacionais** | 4 a 6 | Mesmo nicho, outras praças: administradoras, representantes e criadores que falam de consórcio. Fonte principal de fórmulas. |
| **Adjacentes** | 3 a 4 | Mesmo público, outro assunto: finanças pessoais, mercado imobiliário local, carros, educação financeira. De onde vêm formatos que o nicho ainda não usa. |
| **Gigantes (só formato)** | 2 a 3 | Contas muito maiores. Use só para formato e edição, nunca para cadência ou tom. |

Prefira contas até 10 vezes o tamanho da marca para copiar fórmulas: o que funciona com 2 milhões de seguidores muitas vezes funciona porque são 2 milhões de seguidores.

### A3. Fontes e ferramentas (em ordem de preferência)

| Dado | Ferramenta | Observação |
|---|---|---|
| Reels e posts de contas do Instagram, com views, curtidas, comentários, compartilhamentos, duração, link do vídeo e transcrição | Apify `apify/instagram-reel-scraper` (reels), `apify/instagram-post-scraper` (carrosséis, fotos e vídeos do feed), `apify/instagram-profile-scraper` via `ferramentas/apify_run.py` | Token do Apify salvo como segredo de rede. Sempre com `--teto-usd`. |
| Reels por palavra-chave ou hashtag (descoberta de contas novas) | Apify `apify/instagram-hashtag-scraper` ou ator de busca de reels | Bom para achar players locais que ninguém citou. |
| Contas e posts que o Google indexa (ex.: "consórcio porto alegre instagram") | Apify `rag-web-browser` (MCP) ou WebSearch | Descoberta de perfis locais; não traz views. |
| Vídeos e Shorts do YouTube por termo, com views e duração | `python3 -m yt_dlp --flat-playlist -J --extractor-args "youtube:lang=pt" "ytsearch30:<termo>"` | Sem chave. Para a mediana do canal: `".../@canal/shorts"` com `--playlist-end 30`. |
| Demanda de busca e SEO (o que as pessoas perguntam) | WebSearch, `rag-web-browser`, sugestões do Google e do YouTube, Google Trends (região RS), Ahrefs/Keyword Planner se houver plano | Fonte de temas, títulos e palavras-chave para legenda e busca do Instagram. |
| Métricas da conta própria (alcance, salvamentos, compartilhamentos, seguidores por post) | Export do Instagram (Painel Profissional) ou API oficial da Meta / Supermetrics, se ativos | Salvamentos e alcance só existem na conta própria. |

Toda coleta é salva em `06-ciclo/dados-brutos/` com nome `AAAA-MM-DD_<fonte>_<tema>.json`, sem dados pessoais de quem comenta (o `apify_run.py` já anonimiza).

### A4. O que cada métrica alta indica

| Métrica alta (relativa) | Indica principalmente | Onde procurar a causa |
|---|---|---|
| **Views / múltiplo** | Gancho e tema seguraram os primeiros segundos e o algoritmo distribuiu para não seguidores | 0 a 3 s, tema, primeira cena, retenção |
| **Compartilhamentos por mil views** | Moeda social ou utilidade: "isso é a cara de fulano", "manda para quem vai comprar carro" | Identificação, humor, informação que alguém quer repassar |
| **Comentários por mil views** | Polêmica, pergunta aberta, opinião dividida ou **isca de palavra-chave** | Legenda e fala final. Se houver "comente QUERO", os comentários estão inflados e não medem interesse espontâneo |
| **Curtidas por mil views** | Identificação e emoção, concordância | Tom, história, situação reconhecível |
| **Salvamentos** (só conta própria) | Utilidade de referência: lista, passo a passo, simulação, checklist | Carrosséis e vídeos tutoriais |
| **Seguidores ganhos por post** (só conta própria) | A peça prometeu continuidade: série, perfil com tese clara | Bio, série, CTA de seguir com motivo |

### A5. Armadilhas da leitura

- **Post impulsionado:** views desproporcionais com poucos comentários e curtidas, ou marca "Patrocinado" ou "Parceria paga". Marque `[POSSÍVEL IMPULSIONAMENTO]` e não use como prova de orgânico.
- **Collab:** o mesmo post aparece em duas contas; atribua a quem criou.
- **Post recente:** menos de 3 dias ainda está crescendo; fica fora do ranking.
- **Fixados:** costumam ser antigos e enviesam a mediana; registre, mas não use como baseline.
- **Sorteios:** comentários e compartilhamentos comprados pela mecânica; não servem de referência de conteúdo.

### A6. Tamanho de amostra e confiança

- **≥ 30 vídeos de ≥ 5 contas:** dá para afirmar padrão (ex.: "a fórmula X aparece 5 vezes no terço superior e 0 no inferior").
- **10 a 29 vídeos:** indício. Escreva "indício" e não "padrão".
- **< 10 vídeos:** anedota. Não generalize.

### A7. Saída do radar

O ranking (gerado por `ferramentas/ranquear.py`) traz: contas e baselines, top por múltiplo, top por views absolutas, top por comentários e por compartilhamentos a cada mil views, top estáticos e carrosséis, e a **fila de engenharia reversa** (8 a 15 peças: os maiores múltiplos, mais os campeões de compartilhamento e comentário espontâneo).

---

## Parte B · Engenharia reversa de um vídeo (reel, short, vídeo)

### B1. Decupagem técnica (antes de opinar)

```bash
python3 ferramentas/decupar_video.py "<videoUrl do dataset>" --id <conta>_<shortcode>
```

Gera em `06-ciclo/dados-brutos/midia/<id>/`: transcrição com tempo por palavra, gancho falado de 0 a 3 s, cortes com timestamp, cortes por minuto, plano médio, mosaico do gancho (0 a 3 s, 4 quadros por segundo), mosaicos de 1 quadro por segundo e frames individuais. **Leia os mosaicos com a ferramenta Read** (são imagens) antes de descrever qualquer coisa visual. O link de vídeo do CDN expira em horas: decupe logo depois da coleta.

### B2. As 12 camadas da ficha

Para cada afirmação, marque `[OBSERVADO]` (está no vídeo, na transcrição ou nos números) ou `[INFERÊNCIA]` (é sua leitura).

1. **Ficha:** conta, seguidores, data, duração, views, curtidas, comentários, compartilhamentos, múltiplo, tipo de áudio, link.
2. **Gancho (0 a 3 s), em 4 canais:**
   - falado (texto exato da transcrição);
   - texto na tela (exato);
   - visual (o que o primeiro quadro mostra, se há movimento, rosto, objeto, contraste);
   - sonoro (música, efeito, silêncio).

   Classifique o motor pela skill `hook-engineering` e dê nota de 0 a 10 para cada um dos 4 canais.
3. **Promessa e tema:** o que o vídeo promete entregar, o nível de consciência do público que ele mira e a dor ou desejo ativado.
4. **Estrutura em blocos com tempo:** gancho → contexto → desenvolvimento (passos, lista, história) → virada → recompensa → CTA. Tabela com início, fim, função do bloco e o que é dito ou mostrado.
5. **Ritmo e edição:**
   - cortes por minuto;
   - plano médio;
   - mudanças de enquadramento;
   - zoom e cortes secos;
   - B-roll;
   - legendas dinâmicas (estilo, posição, palavras destacadas);
   - elementos gráficos.
6. **Mecanismos de retenção:**
   - lacuna aberta ("o terceiro é o pior");
   - contagem regressiva;
   - recompensa adiada;
   - interrupção de padrão a cada X segundos;
   - final que emenda no começo (loop);
   - pergunta respondida só no fim.
7. **Áudio:** voz (ritmo, energia, palavras por segundo), música (em alta ou original), efeitos, momento em que a música entra.
8. **Pessoa e cenário:**
   - quem fala e por que é crível (autoridade, igual ao público, cliente);
   - onde grava (carro, escritório, rua, obra, concessionária);
   - roupa e objetos de cena;
   - referências locais.
9. **Legenda:** primeira linha (o que aparece antes do "mais"), estrutura do corpo, palavras-chave de busca, hashtags, CTA da legenda.
10. **Por que engajou, métrica por métrica:** cruze a tabela A4 com o que você observou. Leia uma amostra dos comentários e classifique-os em perguntas, marcações de amigos, objeções, elogios e relatos pessoais. Eles explicam o comentário e o compartilhamento melhor do que qualquer teoria.
11. **Compliance:** o que no vídeo seria proibido ou arriscado para a marca (ver seção D). Ele pode ter viralizado justamente por prometer o que não se pode prometer, e isso não é replicável.
12. **Molde replicável e 3 versões para a marca:**
   - o esqueleto em slots, por exemplo `[GANCHO: erro comum + número] → [3 passos] → [virada com conta simples] → [CTA de seguir para a parte 2]`;
   - três roteiros curtos da marca nesse molde, com tema, gancho falado, texto na tela e CTA, usando dados e provas que existem em `00-marca/`, adaptados à região quando fizer sentido;
   - nenhuma frase copiada do original.

## Parte C · Engenharia reversa de carrossel e post estático

1. **Capa:** título exato, número de palavras, elemento visual, promessa, motor do gancho.
2. **Arquitetura:** número de slides, função de cada slide (problema, virada, passos, prova, resumo, CTA), densidade de texto, slide que gera salvamento (lista, tabela, simulação).
3. **Design:** paleta, tipografia, foto ou ilustração, consistência com a identidade da conta.
4. **Legenda e CTA:** igual à camada 9 de B2.
5. **Por que engajou** (métrica por métrica), **compliance** e **molde replicável**, com 2 versões para a marca no formato da skill `carousel-architect`.

## Parte D · Compliance do nicho de consórcios

Consórcio é regulado pelo Banco Central (Lei 11.795/2008 e normas do BCB). Antes de transformar qualquer referência em molde, retire:

- **Promessa de contemplação** em prazo certo ou "garantida". Contemplação depende de sorteio ou lance; não existe data garantida.
- **"Sem juros" sem contexto.** Consórcio não tem juros, mas tem taxa de administração, fundo de reserva e seguro (quando houver). Ao comparar com financiamento, mostre os custos do consórcio também.
- **Números de outra administradora** apresentados como se fossem da marca: taxas, prazos, índice de contemplação, número de clientes.
- **Venda de "carta contemplada"** sem a devida transparência sobre transferência e anuência da administradora.
- **Simulações** sem dizer que são ilustrativas e sem citar a base: valor do crédito, prazo, taxa e índice de reajuste.

Marque `[VERIFICAR com a administradora parceira]` qualquer regra específica do produto da marca.

## Parte E · Síntese de padrões (depois de 8 ou mais peças)

1. **Fórmulas que se repetem** no terço superior e não aparecem no inferior, com contagem e contas de origem.
2. **O que separa o topo do resto:**
   - tamanho do gancho;
   - tempo até a primeira palavra;
   - cortes por minuto;
   - duração;
   - quem fala;
   - formato;
   - onde fica o CTA.
3. **Temas com demanda:** o que se repete no radar de busca (Google e YouTube) e também nos vencedores do Instagram.
4. **Biblioteca de moldes:** 5 a 10 moldes numerados (M-01, M-02...), cada um com esqueleto, exemplo de origem (link), métrica que ele tende a mover e as versões da marca.
5. **Sem evidência suficiente:** o que ainda é palpite e qual coleta resolveria.

## Parte F · Conta própria: o que entrega e o que não entrega

### F1. Fontes, da mais completa para a mais simples

| Nível | Fonte | Traz |
|---|---|---|
| 1 | Metricool (conector) ou API oficial da Meta | alcance, % de não seguidores, views, tempo médio assistido, salvamentos, compartilhamentos, seguidores ganhos por post, cidades do público |
| 2 | Export manual do Painel Profissional ou do Meta Business Suite (CSV em `06-ciclo/dados-brutos/`) | o mesmo, sem automação |
| 3 | Dados públicos via Apify (o mesmo coletor dos concorrentes) | views, curtidas, comentários, compartilhamentos e duração; **sem** alcance, salvamentos e seguidores por post |

Declare no relatório qual nível foi usado. No nível 3, as linhas que dependem de dados privados ficam "não disponível".

### F2. Régua

Compare cada post com a **mediana da própria conta no mesmo formato** (reel com reel, carrossel com carrossel), nos últimos 30 posts. Use o mesmo múltiplo da Parte A:
- **≥ 1,5x:** entregou;
- **0,67x a 1,5x:** normal;
- **< 0,67x:** não entregou.

Posts com menos de 3 dias ficam fora.

### F3. Árvore de diagnóstico (por post que não entregou, ou que entregou só em parte)

| Sintoma | Causa mais provável | O que olhar | Ação |
|---|---|---|---|
| Views baixas (< 0,67x) | Gancho ou tema não seguraram os 3 primeiros segundos | Mosaico do gancho, primeira frase, texto na tela | Trocar o gancho por um molde M-xx com múltiplo alto |
| Views ok, tempo médio assistido < 40% da duração | Meio arrastado, promessa demorou a ser paga | Estrutura em blocos, cortes por minuto | Cortar introdução, antecipar o payoff, editar mais rápido |
| Views ok, poucos compartilhamentos e salvamentos | Sem utilidade nem identificação | Promessa e tema | Dar um número, uma simulação, uma lista, uma situação que a pessoa queira mandar para alguém |
| Alcance bom, poucos seguidores ganhos | Nada promete continuidade | CTA, bio, existência de série | Série numerada, CTA de seguir com motivo, bio com tese clara |
| Alcance quase todo em seguidores (% de não seguidores baixa) | Pouca descoberta | Tema, áudio, palavras-chave na legenda e no texto na tela | Temas com demanda do radar de busca, palavras-chave locais, áudio em alta |
| Muitos comentários, pouca venda ou DM | Isca de palavra-chave sem oferta clara, ou público errado | Comentários, cidade do público | Ajustar a oferta do Direct e o recorte geográfico |
| Público fora de Porto Alegre e região metropolitana | Tema genérico demais | Cidades do público (nível 1) | Referências locais (bairros, preços, situações da região) |

### F4. Saída

- **Placar do período:** posts por formato, mediana de views e de alcance, seguidores ganhos, % de não seguidores, top 3 e bottom 3.
- **Tabela por post:** data, formato, tema, gancho, múltiplo, métrica de destaque, diagnóstico (F3), ação.
- **O que fazer mais / o que parar de fazer:** no máximo 3 itens cada, com evidência.
- **Fila para o `engenheiro-reverso`:** top 3 (por que funcionou e como repetir) e bottom 3 (por que não funcionou, comparando com o molde vencedor mais parecido).

## Ética e limites

- Coleta automatizada por serviços de terceiros pode contrariar os termos de uso das plataformas. Mantenha volume baixo e focado (dezenas de contas, não milhares). Prefira a API oficial quando ela entregar o dado. Nunca use login ou senha da conta da marca para coletar.
- Vídeos baixados são material de estudo, ficam em `midia/` (fora do git) e nunca são republicados.
- Comentários servem para entender motivos; não copie nomes nem perfis de quem comentou para arquivos de conteúdo (LGPD).
- Toda referência cita conta e link de origem.
