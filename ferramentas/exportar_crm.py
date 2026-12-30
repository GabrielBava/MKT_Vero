#!/usr/bin/env python3
"""Monta o pacote que o CRM importa na Central de Conteúdo.

Junta a coleta do monitor de blogs, a biblioteca de pautas, a agenda fixa e o quadro de tarefas em um JSON.
Dos blogs de terceiros vão só título, link, data, assunto, etiquetas e medidas: nenhum texto ou imagem.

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


def celulas(linha):
    return [c.strip().replace("**", "") for c in linha.strip().strip("|").split("|")]


def pautas(texto):
    saida = []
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
            "url": p["url"], "titulo": p["titulo"], "fonte": p["fonte"], "data": p.get("data"), "tema": p["tema"], "frente": p.get("frente"),
            "etiquetas": (p.get("tags") or [])[:8], "palavras": p.get("palavras"), "comentarios": p.get("comentarios"),
            "capa_largura": capa.get("largura"), "capa_altura": capa.get("altura"),
        })
    pacote = {
        "formato": "vero-central-conteudo", "versao": 1, "gerado_em": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "coletado_em": str(coleta["gerado_em"]),
        "fontes": [{"nome": f["nome"], "url": f["url"], "tipo": f.get("tipo"), "situacao": f.get("status")} for f in coleta["fontes"]],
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
