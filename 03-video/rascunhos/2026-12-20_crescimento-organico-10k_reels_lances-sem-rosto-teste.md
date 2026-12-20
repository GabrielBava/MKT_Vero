---
titulo: Reels sem rosto — Série Lances, parte 1 (fixo, embutido, fidelidade) — teste de mecanismo
tipo: reels
campanha: crescimento-organico-10k
agente: editor-video
data: 2026-12-20
versao: v1
status: rascunho
canal: instagram
etapa-funil: topo
hipotese: n/a
fontes: [00-marca/identidade-e-tom-de-voz.md, 00-marca/icp-e-publico-alvo.md, 00-marca/produtos-e-ofertas.md, 00-marca/provas-e-ativos.md, 06-ciclo/diretrizes-vigentes.md, .claude/skills/hook-engineering/SKILL.md, .claude/skills/viral-reverse-engineering/SKILL.md (Parte D)]
auditoria: pendente
---

DEMONSTRAÇÃO — não publicar (00-marca incompleto)

## Base consultada
- `00-marca/identidade-e-tom-de-voz.md` está no template (v0): sem tom, vocabulário da marca, paleta ou compliance preenchidos. Usei apenas a lista base de clichês (§5.3) e as boas práticas da skill. [PENDENTE: tom de voz, paleta e fonte para o renderizador, tratamento (você/tu)].
- `06-ciclo/diretrizes-vigentes.md` sem dados: nenhuma diretriz de gancho aplicada.
- Promessa central da peça: entender, em 40 segundos, como funcionam 3 tipos de lance, sem achar que lance garante contemplação.
- Nível de consciência: consciente do problema/solução (já sabe o que é consórcio, quer entender lance).

## Ganchos (3 opções, skill hook-engineering)

| # | Gancho (fala) | Texto na tela | Visual do frame 1 | Motor | Nota (/25) |
|---|---|---|---|---|---|
| 1 | "Três tipos de lance no consórcio. E nenhum garante contemplação." | "3 lances. Nenhuma garantia." | Fundo escuro, o número 3 grande animando para entrar | Contraintuitivo + Especificidade | 21 (Interrupção 4, Curiosidade 4, Clareza 5, Credibilidade 5, Relevância 3) |
| 2 | "Dar lance com o próprio crédito deixa a sua carta menor." | "Lance embutido: o que ninguém explica" | Barra de crédito encolhendo | Curiosidade + Contraintuitivo | 19 (4, 4, 4, 4, 3) |
| 3 | "Fixo, embutido ou fidelidade: qual lance você entende?" | "Qual lance você entende?" | Três cartões lado a lado | Curiosidade (pergunta) | 15 (3, 3, 4, 3, 2) — eliminado: pergunta retórica genérica |

Escolhido (controle): **#1**. Motivo: abre com especificidade (três) e já cumpre a exigência de compliance (não garante contemplação) na primeira frase, sem soar como aviso legal. O #2 fica como desafiante (G2) para teste A/B futuro. Nota do "Teste do Clichê": sem saudação, sem "neste vídeo".

## Roteiro (JSON para o renderizador)

```json
{
  "titulo": "Os 3 lances do consórcio explicados",
  "texto_fala": "Três tipos de lance no consórcio. E nenhum garante contemplação. Primeiro, o lance fixo. O grupo define um percentual do crédito, por exemplo vinte por cento. Quem oferece esse valor concorre. Se mais de um oferecer, o regulamento desempata, geralmente por sorteio. Segundo, o lance embutido. Você usa parte do próprio crédito pra pagar o lance. Numa carta de duzentos mil, vinte e cinco por cento embutidos são cinquenta mil. Você recebe cento e cinquenta mil. O limite é da administradora. Terceiro, o lance fidelidade. Nem toda administradora tem, e a regra muda de uma pra outra. Em geral, olha seu histórico de pagamento. Confirme com a sua administradora. Segue o perfil pra ver a próxima parte. Série Lances, parte um.",
  "cenas": [
    {"tipo": "gancho", "inicio": "Três tipos de lance", "texto": "3 lances. Nenhuma garantia de contemplação.", "destaque": "Nenhuma garantia"},
    {"tipo": "topico", "inicio": "Primeiro, o lance fixo", "numero": "1/3", "texto": "LANCE FIXO", "sub": "Percentual definido pelo grupo"},
    {"tipo": "numero", "inicio": "por exemplo vinte", "valor": "20%", "texto": "do crédito, definido no regulamento", "nota": "Exemplo ilustrativo"},
    {"tipo": "alerta", "inicio": "Se mais de um oferecer", "texto": "Empate: o regulamento decide"},
    {"tipo": "topico", "inicio": "Segundo, o lance embutido", "numero": "2/3", "texto": "LANCE EMBUTIDO", "sub": "Usa parte do seu próprio crédito"},
    {"tipo": "barra", "inicio": "Numa carta de duzentos mil", "total": "Carta de R$ 200 mil", "parte_pct": 25, "parte_rotulo": "lance embutido (R$ 50 mil)", "resto_rotulo": "crédito que você recebe (R$ 150 mil)", "nota": "Exemplo ilustrativo", "divisao_inicio": "vinte e cinco", "resto_inicio": "Você recebe"},
    {"tipo": "alerta", "inicio": "O limite é da", "texto": "Limite definido pela administradora"},
    {"tipo": "topico", "inicio": "Terceiro, o lance fidelidade", "numero": "3/3", "texto": "LANCE FIDELIDADE", "sub": "Nem toda administradora oferece", "apoio": "Em geral, conta o histórico de pagamento", "apoio_inicio": "Em geral"},
    {"tipo": "alerta", "inicio": "Confirme com a sua", "texto": "Regra varia: confirme na administradora"},
    {"tipo": "cta", "inicio": "Segue o perfil pra ver", "texto": "Segue pra próxima parte", "sub": "Série Lances, parte 1"}
  ],
  "aviso_rodape": "Regras variam conforme a administradora e o grupo. Lance não garante contemplação.",
  "legenda_post": "Lance fixo, embutido e fidelidade: o que cada um é e como funciona. Valores do vídeo são exemplos ilustrativos; as regras variam conforme a administradora e o grupo, e lance não garante contemplação. Segue o perfil para ver a próxima parte da Série Lances.",
  "capa": "Os 3 lances do consórcio",
  "legenda_trocas": {"Três tipos": "3 tipos", "vinte por cento": "20%", "duzentos mil": "R$ 200 mil", "vinte e cinco por cento": "25%", "cinquenta mil": "R$ 50 mil", "cento e cinquenta mil": "R$ 150 mil", "parte um": "parte 1"}
}
```

Sincronia (Chefe, 2026-12-20): na cena "barra", `divisao_inicio` e `resto_inicio` marcam a palavra em que a barra se divide e em que aparece o crédito recebido. Só ajuste de render; texto não mudou.

Ajustes para o modelo Liquid Glass (Chefe, 2026-12-20): `legenda_trocas` mostra na legenda os números falados por extenso em algarismos (a fala não muda). No 3º tópico, `apoio` + `apoio_inicio` acrescentam na tela a linha "Em geral, conta o histórico de pagamento", que repete o que a narração diz nesse trecho. Os dois ajustes passam pela auditoria junto com a peça.

Contagem da fala: 119 palavras (alvo 95 a 120), cerca de 40 a 45 segundos em ritmo falado.

Conferência de "inicio": cada trecho é literal e único em `texto_fala` ("O limite é da" aparece uma vez; "por exemplo vinte" uma vez, distinto de "vinte e cinco por cento"). Atenção: o trecho "Segue o perfil pra ver" é único; "Confirme com a sua" é único.

Ponto de ajuste: o texto do gancho passou de 8 palavras? "3 lances. Nenhuma garantia de contemplação." = 6 palavras. OK. Alerta "Regra varia: confirme na administradora" = 5. OK.

## Notas de compliance (Lei 11.795/2008 e normas do BCB; skill Parte D)
- Nenhuma promessa ou insinuação de contemplação garantida ou rápida; "nenhum garante contemplação" está dito na 1ª frase, no rodapé e na legenda.
- Lance fixo: percentual tratado como definido pelo grupo/regulamento; empate pelo regulamento ("geralmente por sorteio"); 20% marcado "Exemplo ilustrativo".
- Lance embutido: mostrado que o crédito liberado fica menor (R$ 150 mil) e que existe limite da administradora; valores marcados "Exemplo ilustrativo". Não afirmei que 25% é permitido; é só exemplo.
- Lance fidelidade: tratado de forma genérica, sem regra exata, deixando claro que depende da administradora.
- Sem administradoras, concorrentes, taxas, prazos, índices de contemplação ou números da marca (não há provas cadastradas). Sem "sem juros", sem comparação com financiamento, sem venda de carta contemplada.
- Sem clichês da lista proibida, sem emojis, sem saudação, um único CTA (seguir o perfil).

## [VERIFICAR] para o dono confirmar
1. Regra exata do lance fidelidade na(s) administradora(s) com que a Vero trabalha (existe? critério: histórico de pagamento em dia, tempo de grupo?). Se a Vero não trabalha com ele, trocar o tópico 3.
2. Se lance embutido de 25% do crédito cabe no limite das administradoras parceiras (o exemplo é ilustrativo, mas melhor usar um percentual dentro do limite real).
3. Critério de desempate do lance fixo ("geralmente por sorteio") conforme o regulamento dos grupos.
4. Tratamento "você" vs "tu" e expressões gaúchas: [PENDENTE: tom de voz]. Fala atual usa "pra" e "você".
5. Aviso legal de rodapé: texto final conforme exigência da administradora [PENDENTE: disclaimers obrigatórios, identidade §8].
6. Voz clonada: confirmar que o dono autorizou o uso e que o áudio sai com pronúncia correta de "contemplação" e valores.

## Hipótese testada (proposta)
Se publicarmos um vídeo educativo sem rosto, com voz clonada e gancho de "três coisas, nenhuma garantia", então a retenção aos 3 s e a taxa de seguidores por visualização ficarão em nível comparável ao de vídeos com rosto, porque o público de consórcio valoriza clareza e conhecimento concreto mais do que a presença do apresentador. Leitura: retenção em 3 s, tempo médio assistido, salvamentos e seguidores ganhos. Sem base de comparação ainda (conta nova), então o resultado é só direcional.
