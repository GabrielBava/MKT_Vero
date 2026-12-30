#!/usr/bin/env python3
"""Monta o pacote que o CRM importa na Central de Conteúdo.

Junta a coleta do monitor de blogs, a biblioteca de pautas, a agenda fixa e o quadro de tarefas em um JSON.
Dos blogs de terceiros vão só título, link, data, assunto, etiquetas, medidas e números públicos: nenhum texto ou imagem.
Entram também o ranking de mais vistos (blogs_mais_vistos.py) e os perfis do Instagram já mapeados (confiança alta ou média).

  python3 ferramentas/exportar_crm.py                    # usa os arquivos mais recentes
  python3 ferramentas/exportar_crm.py --saida pacote.json
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PILARES = {"1", "2", "3", "4", "5"}
STATUS_PAUTA = (("aprovada", "aprovada"), ("formato aprovado", "aprovada"), ("aguardando", "aguardando"), ("ideia", "ideia"))
STATUS_TAREFA = (("feito", "feito"), ("fazendo", "fazendo"))
COPOM_2027 = ["2027-01-27", "2027-03-17", "2027-04-28", "2027-06-16", "2027-08-04", "2027-09-22", "2027-10-27", "2027-12-08"]


def mais_recente(padrao):
    achados = sorted(RAIZ.glob(padrao))
    if not achados:
        sys.exit(f"Não achei {padrao}")
    return achados[-1]


# Texto livre "Canais e formato" da biblioteca → onde postar no CRM
DESTINOS = [(r"carross", "instagram", "Carrossel"), (r"reels", "instagram", "Reels"), (r"stor(y|ies)", "instagram", "Stories"), (r"blog", "blog", "Artigo"), (r"linkedin", "linkedin", "Texto"),
            (r"youtube", "youtube", "Vídeo"), (r"shorts", "youtube", "Shorts"), (r"\blive\b", "youtube", "Live"), (r"comunidade", "mercado", "Mensagem")]


def destinos(texto):
    return [{"canal": c, "formato": f} for r, c, f in DESTINOS if re.search(r, texto, re.I)]


def bases():
    """Post que serviu de base de cada pauta (tabela do ranking de mais vistos)."""
    texto = mais_recente("01-referencias/tendencias/*_blogs-mais-vistos.md").read_text("utf-8")
    nomes = {"blog.abac.org.br": "ABAC", "consorciomagalu.com.br": "Consórcio Magalu", "blog.tramontanaconsorcios.com.br": "Tramontana"}
    return {m[1]: (m[2], f"Blog · {nomes[m[2].split('/')[2]]}") for m in re.finditer(r"^\| \d+ \| (P-\d{3}) \|.*\[ver\]\((https://[^)]+)\) \|$", texto, re.M)}


def textos_prontos():
    """Rascunhos de 02-criacao/rascunhos/*_pecas_*.md: '## P-### | fonte | link', depois '### canal | formato' com '#### Título', '#### Arte' e '#### Texto'."""
    base, pecas = {}, {}
    for arq in sorted((RAIZ / "02-criacao/rascunhos").glob("*_pecas_*.md")):
        for bloco in re.split(r"^## (?=P-\d{3} \|)", arq.read_text("utf-8"), flags=re.M)[1:]:
            codigo, fonte, link = [x.strip() for x in bloco.split("\n", 1)[0].split("|")]
            base[codigo] = (link, fonte)
            pecas[codigo] = []
            for p in re.split(r"^### (?=(?:instagram|blog|mercado|linkedin|youtube) \| )", bloco, flags=re.M)[1:]:
                canal, formato = [x.strip() for x in p.split("\n", 1)[0].split("|")]
                partes = dict(re.findall(r"^#### (Título|Arte|Texto)\n(.*?)(?=^#### (?:Título|Arte|Texto)\n|\Z)", p, re.M | re.S))
                pecas[codigo].append({"canal": canal, "formato": formato, "titulo": partes.get("Título", "").strip(), "arte": partes.get("Arte", "").strip(), "texto": partes.get("Texto", "").strip()})
    return base, pecas


def celulas(linha):
    return [c.strip().replace("**", "") for c in linha.strip().strip("|").split("|")]


def pautas(texto):
    saida, base = [], bases()
    prontas, pecas = textos_prontos()
    base.update(prontas)
    for linha in texto.splitlines():
        if not re.match(r"\| P-\d{3} \|", linha):
            continue
        c = celulas(linha)
        if len(c) != 13:
            sys.exit(f"Linha com {len(c)} colunas (esperado 13): {linha[:80]}")
        nota = lambda v: int(v) if v.isdigit() else None
        situacao = c[12].lower()
        saida.append({
            "codigo": c[0], "titulo": c[1], "pilar": int(c[2]) if c[2] in PILARES else None, "origem": c[3], "frente": c[4],
            "funil": c[5], "formatos": c[6], "validade": c[7], "demanda": nota(c[8]), "valor": nota(c[9]), "facilidade": nota(c[10]),
            "situacao": next((s for t, s in STATUS_PAUTA if situacao.startswith(t)), "ideia"), "observacao": c[12],
            "destinos": destinos(c[6]), "base_url": base.get(c[0], ("", ""))[0], "base_fonte": base.get(c[0], ("", ""))[1],
            "pecas": pecas.get(c[0], []),
        })
    return saida


def tarefas(texto):
    saida = []
    for linha in texto.splitlines():
        if not re.match(r"\| [A-Z]\d+ \|", linha):
            continue
        c = celulas(linha)
        if len(c) == 4:  # "Aguardando você": ID, tarefa, prioridade, prazo
            item = {"codigo": c[0], "titulo": c[1], "prioridade": c[2], "situacao": "com_voce", "responsavel": "Você", "depende_de": "", "prazo": c[3], "creditos": ""}
        elif len(c) == 7:
            s = c[3].lower()
            item = {"codigo": c[0], "titulo": c[1], "prioridade": c[2], "situacao": next((v for t, v in STATUS_TAREFA if s.startswith(t)), "a_fazer"),
                    "responsavel": c[4], "depende_de": "" if c[5] == "-" else c[5], "prazo": "", "creditos": f"Claude: {c[6]}"}
        else:
            sys.exit(f"Linha do quadro com {len(c)} colunas: {linha[:80]}")
        m = re.match(r"(\w+)(?: \((.+)\))?", item["prioridade"])
        item["prioridade"], item["prazo"] = m[1].lower(), item["prazo"] or m[2] or ""
        saida.append(item)
    return saida


def agenda():
    """Eventos fixos aprovados na rodada 1: decisão do Copom e Boletim Focus (segundas até o fim de março)."""
    ev = [{"codigo": f"COPOM-{d}", "data": d, "hora": "18:30", "titulo": "Copom: decisão da Selic", "tipo": "evento", "canal": "comunidade, story, blog, LinkedIn", "pauta": "P-003"} for d in COPOM_2027]
    dia = dt.date(2027, 1, 4)
    while dia <= dt.date(2027, 3, 29):
        ev.append({"codigo": f"FOCUS-{dia}", "data": str(dia), "hora": "", "titulo": "Boletim Focus da semana", "tipo": "evento", "canal": "comunidade, story, LinkedIn", "pauta": "P-004"})
        dia += dt.timedelta(days=7)
    ev.append({"codigo": "PRAZO-MODELOS", "data": "2027-01-20", "hora": "", "titulo": "Prazo: modelos da Selic e do Focus aprovados", "tipo": "prazo", "canal": "", "pauta": "P-003"})
    ev.append({"codigo": "PRAZO-P-010", "data": "2027-01-31", "hora": "", "titulo": "Último dia da pauta de planejamento 2027", "tipo": "prazo", "canal": "blog, reels, carrossel", "pauta": "P-010"})
    return ev


def perfis():
    """Perfis do Instagram do mapa de players. Os de confiança baixa ficam fora até alguém conferir."""
    contas = json.loads(mais_recente("06-ciclo/dados-brutos/*_mapa-players_contas.json").read_text("utf-8"))
    return [{"canal": "instagram", "nome": f"@{c['conta'].lower()}", "url": f"https://www.instagram.com/{c['conta'].lower()}/", "tipo": re.sub(r"\s*\[.*?\]", "", c["tipo"]), "situacao": "aguardando"}
            for c in contas if c["confianca"] in ("alta", "media")]


def youtube():
    """Vídeos mais vistos das buscas (videos_youtube.py). Entram como destaque: não são o canal inteiro."""
    import monitor_blogs as m
    videos, canais = [], {}
    for v in json.loads(mais_recente("06-ciclo/dados-brutos/*_monitor-youtube_coleta.json").read_text("utf-8"))["videos"]:
        c = m.classifica({"url": v["url"], "titulo": v["titulo"], "descricao": "", "categorias": [], "tags": v["tags"], "subtitulos": [], "_simples": ""})
        videos.append({"canal": "youtube", "url": v["url"], "titulo": v["titulo"], "fonte": v["canal"], "data": v["data"], "hora": v["hora"], "formato": v["formato"], "legenda": v["descricao"], "tema": c["tema"], "frente": c["frente"],
                       "etiquetas": v["tags"] or list(dict.fromkeys(re.findall(r"#\w+", v["descricao"].lower()))), "visualizacoes": v["visualizacoes"], "curtidas": v["curtidas"], "comentarios": v["comentarios"], "destaque": True})
        canais[v["canal"]] = {"canal": "youtube", "nome": v["canal"], "url": v["canal_url"], "tipo": f"{v['inscritos']:,} inscritos".replace(",", ".") if v.get("inscritos") else None, "situacao": "ok"}
    return videos, list(canais.values())


def numeros(posts):
    """Soma views e comentários do ranking. Post antigo que não estava na coleta entra como destaque (fora das contas de momento)."""
    import monitor_blogs as m
    r = json.loads(mais_recente("06-ciclo/dados-brutos/*_blogs-mais-vistos.json").read_text("utf-8"))
    por_url = {m.canonica(p["url"]): p for p in posts}
    listas = [("ABAC", r["abac_todo_periodo"]), ("ABAC", r["comentados_abac"]["posts"]), ("Consórcio Magalu", r["comentados_magalu"]["posts"])]
    for fonte, lista in listas:
        for x in lista:
            u = m.canonica(x["url"])
            if u not in por_url:
                c = m.classifica({"url": x["url"], "titulo": x["titulo"], "descricao": "", "categorias": [], "tags": [], "subtitulos": [], "_simples": ""})
                por_url[u] = {"url": x["url"], "titulo": x["titulo"], "fonte": fonte, "data": x["data"], "tema": c["tema"], "frente": c["frente"], "etiquetas": [], "destaque": True}
                posts.append(por_url[u])
            for k in ("visualizacoes", "comentarios"):
                if x.get(k) is not None:
                    por_url[u][k] = x[k]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--coleta", type=Path)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args()
    coleta = json.loads((a.coleta or mais_recente("06-ciclo/dados-brutos/*_monitor-blogs_coleta.json")).read_text("utf-8"))
    cobertura = json.loads((RAIZ / "ferramentas/monitor-blogs/cobertura-vero.json").read_text("utf-8"))["temas"]
    temas = sorted({p["tema"] for p in coleta["posts"]})
    sobra = set(cobertura) - set(temas)
    if sobra:
        sys.exit(f"Temas da cobertura que não existem na coleta: {sorted(sobra)}")
    posts = []
    for p in coleta["posts"]:
        capa = p.get("capa") or {}
        posts.append({
            "hora": p.get("hora"), "url": p["url"], "titulo": p["titulo"], "fonte": p["fonte"], "data": p.get("data"), "tema": p["tema"], "frente": p.get("frente"),
            "etiquetas": (p.get("tags") or [])[:8], "palavras": p.get("palavras"), "comentarios": p.get("comentarios"),
            "capa_largura": capa.get("largura"), "capa_altura": capa.get("altura"),
        })
    numeros(posts)
    videos, canais = youtube()
    posts += videos
    pacote = {
        "formato": "vero-central-conteudo", "versao": 1, "gerado_em": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "coletado_em": str(coleta["gerado_em"]),
        "fontes": [{"nome": f["nome"], "url": f["url"], "tipo": f.get("tipo"), "situacao": f.get("status")} for f in coleta["fontes"]] + perfis() + canais,
        "temas": [{"nome": t, "cobertura": cobertura.get(t, "sim" if t not in ("outros", "institucional e campanhas", "investimentos em geral", "documentos e custos do veículo") else "nao_se_aplica")} for t in temas],
        "posts": posts,
        "pautas": pautas((RAIZ / "02-criacao/planejamento/biblioteca-de-pautas.md").read_text("utf-8")),
        "agenda": agenda(),
        "tarefas": tarefas(mais_recente("06-ciclo/planos/*central-de-conteudo_tarefas.md").read_text("utf-8")),
    }
    saida = a.saida or RAIZ / f"06-ciclo/dados-brutos/{dt.date.today()}_central-de-conteudo_pacote-crm.json"
    saida.write_text(json.dumps(pacote, ensure_ascii=False, separators=(",", ":")), "utf-8")
    print(f"{saida}: " + ", ".join(f"{len(pacote[k])} {k}" for k in ("fontes", "temas", "posts", "pautas", "agenda", "tarefas")) + f" · {saida.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
