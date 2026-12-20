#!/usr/bin/env python3
"""
apify_run.py · roda um Actor do Apify e salva os itens em 06-ciclo/dados-brutos/.

Uso
  python3 ferramentas/apify_run.py apify/instagram-reel-scraper \
      --input '{"username": ["conta1", "conta2"], "resultsLimit": 30}' \
      --slug concorrentes-poa --teto-usd 1.50

  python3 ferramentas/apify_run.py streamers/youtube-scraper --input-file entrada.json --slug youtube-consorcio

Credencial
  Na nuvem do Claude Code, o token do Apify fica salvo como segredo de rede do
  ambiente e o proxy o injeta nas chamadas a api.apify.com: o script não precisa
  ver o token. Fora da nuvem, defina a variável APIFY_TOKEN.

Proteções (orçamento em ferramentas/config.json; mudar exige aprovação do usuário)
  - Nenhuma execução antes de "inicio_gastos", exceto com --teste (teto até US$ 0,10 por execução)
    e só dentro de um pacote "testes_liberados" aprovado pelo usuário (soma desde a data liberada).
  - Bloqueia se (gasto da semana ISO + teto desta execução) passar do "limite_semanal_usd".
  - Bloqueia se (uso do ciclo mensal do Apify + teto) passar do limite do plano menos a reserva.
  - Registra toda execução em 06-ciclo/dados-brutos/gastos-apify.csv com o custo real.
  --teto-usd       limite de gasto por execução (maxTotalChargeUsd do Apify). Padrão do config.
  --checar         só mostra o orçamento disponível e sai (não gasta nada).
  --max-itens      corta o dataset baixado (padrão 500).
  Anonimização     por padrão remove identificadores de quem comenta (LGPD). Use
                   --manter-comentaristas só se houver motivo documentado.

Saída
  06-ciclo/dados-brutos/AAAA-MM-DD_apify-<actor>_<slug>.json  (lista de itens)
  Imprime no fim: caminho do arquivo, nº de itens, status da execução e custo, se informado.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.apify.com/v2"
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SAIDA_PADRAO = os.path.join(RAIZ, "06-ciclo", "dados-brutos")
CONFIG = json.load(open(os.path.join(RAIZ, "ferramentas", "config.json"), encoding="utf-8"))["apify"]
REGISTRO = os.path.join(RAIZ, CONFIG["registro_gastos"])

# chaves de listas de comentários e campos que identificam quem comentou
CHAVES_COMENTARIOS = {"latestComments", "comments", "replies", "topComments", "commentsData"}
CAMPOS_PESSOAIS = re.compile(r"^(owner|author|user|profile|from).*", re.IGNORECASE)


def _req(method, path, body=None, params=None, timeout=120):
    url = API + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    token = os.environ.get("APIFY_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8")
            return json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")[:600]
        if e.code in (401, 403):
            sys.exit(f"[ERRO {e.code}] Apify recusou a credencial. Salve o token do Apify como segredo "
                     f"de rede do ambiente (host api.apify.com) ou defina APIFY_TOKEN. Detalhe: {msg}")
        sys.exit(f"[ERRO {e.code}] {method} {path}: {msg}")


def anonimizar(obj):
    """Remove identificadores de pessoas dentro de listas de comentários."""
    if isinstance(obj, list):
        return [anonimizar(x) for x in obj]
    if not isinstance(obj, dict):
        return obj
    novo = {}
    for k, v in obj.items():
        if k in CHAVES_COMENTARIOS and isinstance(v, list):
            limpos = []
            for c in v:
                if isinstance(c, dict):
                    c = {ck: anonimizar(cv) for ck, cv in c.items() if not CAMPOS_PESSOAIS.match(ck) and ck != "id"}
                limpos.append(c)
            novo[k] = limpos
        else:
            novo[k] = anonimizar(v)
    return novo


def semana_iso(d):
    a, w, _ = d.isocalendar()
    return f"{a}-W{w:02d}"


def gasto_de_testes_desde(desde):
    if not os.path.exists(REGISTRO):
        return 0.0
    import csv
    with open(REGISTRO, encoding="utf-8") as f:
        return sum(float(r["custo_usd"] or 0) for r in csv.DictReader(f)
                   if r["modo"] == "teste" and r["data"] >= desde)


def gasto_da_semana(semana):
    if not os.path.exists(REGISTRO):
        return 0.0
    import csv
    with open(REGISTRO, encoding="utf-8") as f:
        return sum(float(r["custo_usd"] or 0) for r in csv.DictReader(f) if r["semana_iso"] == semana)


def orcamento():
    lim = _req("GET", "/users/me/limits")["data"]
    hoje = dt.date.today()
    sem = semana_iso(hoje)
    plano = (lim.get("limits") or {}).get("maxMonthlyUsageUsd")
    usado = (lim.get("current") or {}).get("monthlyUsageUsd") or 0.0
    ciclo = lim.get("monthlyUsageCycle") or {}
    return {"hoje": hoje.isoformat(), "semana_iso": sem,
            "gasto_semana_usd": round(gasto_da_semana(sem), 4), "limite_semanal_usd": CONFIG["limite_semanal_usd"],
            "ciclo_apify": f"{(ciclo.get('startAt') or '')[:10]} a {(ciclo.get('endAt') or '')[:10]}",
            "usado_no_ciclo_usd": round(usado, 4), "limite_do_plano_usd": plano,
            "disponivel_no_ciclo_usd": round(plano - usado, 4) if plano is not None else None,
            "inicio_gastos": CONFIG["inicio_gastos"]}


def checa_orcamento(teto, teste):
    o = orcamento()
    motivos = []
    if teste:
        if teto > CONFIG["teto_maximo_teste_usd"]:
            motivos.append(f"modo teste aceita teto de até US$ {CONFIG['teto_maximo_teste_usd']:.2f}")
        lib = CONFIG.get("testes_liberados") or {}
        if o["hoje"] < CONFIG["inicio_gastos"]:
            if not lib or o["hoje"] < lib.get("desde", "9999"):
                motivos.append("nenhum pacote de testes liberado pelo usuário para hoje (config: testes_liberados)")
            else:
                ja = gasto_de_testes_desde(lib["desde"])
                o["testes_gastos_usd"], o["testes_total_usd"] = round(ja, 4), lib["total_usd"]
                if ja + teto > lib["total_usd"] + 1e-9:
                    motivos.append(f"testes desde {lib['desde']}: já gastou US$ {ja:.3f}; com este teto passaria "
                                   f"do total liberado de US$ {lib['total_usd']:.2f}")
    elif o["hoje"] < CONFIG["inicio_gastos"]:
        motivos.append(f"gastos só a partir de {CONFIG['inicio_gastos']} (use --teste para validação de até US$ {CONFIG['teto_maximo_teste_usd']:.2f})")
    if o["gasto_semana_usd"] + teto > CONFIG["limite_semanal_usd"] + 1e-9:
        motivos.append(f"semana {o['semana_iso']}: já gastou US$ {o['gasto_semana_usd']:.3f}; com este teto passaria de US$ {CONFIG['limite_semanal_usd']:.2f}")
    if o["disponivel_no_ciclo_usd"] is not None and teto > o["disponivel_no_ciclo_usd"] - CONFIG["reserva_minima_ciclo_usd"]:
        motivos.append(f"ciclo do Apify ({o['ciclo_apify']}): disponível US$ {o['disponivel_no_ciclo_usd']:.3f}, reserva mínima US$ {CONFIG['reserva_minima_ciclo_usd']:.2f}")
    return o, motivos


def custo_real(run_id):
    time.sleep(3)
    run = _req("GET", f"/actor-runs/{run_id}")["data"]
    custo = run.get("usageTotalUsd")
    if not custo:
        eventos = ((run.get("pricingInfo") or {}).get("pricingPerEvent") or {}).get("actorChargeEvents") or {}
        custo = sum(n * (eventos.get(ev, {}).get("eventPriceUsd") or 0)
                    for ev, n in (run.get("chargedEventCounts") or {}).items())
    return round(float(custo or 0), 4)


def registra(actor, slug, run_id, itens, custo, teto, modo):
    novo = not os.path.exists(REGISTRO)
    with open(REGISTRO, "a", encoding="utf-8") as f:
        if novo:
            f.write("data,semana_iso,actor,slug,run_id,itens,custo_usd,teto_usd,modo\n")
        hoje = dt.date.today()
        f.write(f"{hoje.isoformat()},{semana_iso(hoje)},{actor},{slug},{run_id},{itens},{custo},{teto:.2f},{modo}\n")


def main():
    ap = argparse.ArgumentParser(description="Roda um Actor do Apify e salva o dataset em 06-ciclo/dados-brutos/.")
    ap.add_argument("actor", nargs="?", help="ex.: apify/instagram-reel-scraper")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--input", help="JSON de entrada do Actor")
    g.add_argument("--input-file", help="arquivo com o JSON de entrada")
    ap.add_argument("--slug", help="tema curto, sem acentos (ex.: concorrentes-poa)")
    ap.add_argument("--teto-usd", type=float, default=CONFIG["teto_padrao_execucao_usd"],
                    help="gasto máximo desta execução (padrão do config)")
    ap.add_argument("--teste", action="store_true", help="execução de validação (teto até US$ 0,10, permitida antes do início)")
    ap.add_argument("--checar", action="store_true", help="só mostra o orçamento e sai")
    ap.add_argument("--max-itens", type=int, default=500)
    ap.add_argument("--espera-max", type=int, default=900, help="segundos máximos de espera (padrão 900)")
    ap.add_argument("--saida", default=SAIDA_PADRAO)
    ap.add_argument("--manter-comentaristas", action="store_true")
    a = ap.parse_args()

    orc, motivos = checa_orcamento(a.teto_usd, a.teste)
    if a.checar:
        print(json.dumps({**orc, "bloqueios_para_este_teto": motivos, "teto_testado_usd": a.teto_usd},
                         ensure_ascii=False, indent=1))
        return
    if not (a.actor and a.slug and (a.input or a.input_file)):
        ap.error("informe actor, --slug e --input ou --input-file")
    if motivos:
        sys.exit("[BLOQUEADO PELO ORÇAMENTO] " + " · ".join(motivos) +
                 ". Mudar limites exige aprovação do usuário (ferramentas/config.json).")

    entrada = json.loads(a.input) if a.input else json.load(open(a.input_file, encoding="utf-8"))
    actor_id = a.actor.replace("/", "~")

    run = _req("POST", f"/acts/{actor_id}/runs", body=entrada,
               params={"maxTotalChargeUsd": f"{a.teto_usd:.2f}"})["data"]
    run_id = run["id"]
    print(f"execução iniciada: {run_id} ({a.actor}) · teto US$ {a.teto_usd:.2f}", file=sys.stderr)

    inicio = time.time()
    status = run.get("status")
    while status in ("READY", "RUNNING"):
        if time.time() - inicio > a.espera_max:
            sys.exit(f"[TEMPO] execução {run_id} ainda em andamento após {a.espera_max}s. "
                     f"Busque depois: GET {API}/actor-runs/{run_id}")
        time.sleep(5)
        run = _req("GET", f"/actor-runs/{run_id}")["data"]
        status = run.get("status")

    if status != "SUCCEEDED":
        print(f"[AVISO] status final: {status}. O dataset pode estar parcial.", file=sys.stderr)

    itens = _req("GET", f"/datasets/{run['defaultDatasetId']}/items",
                 params={"clean": "true", "format": "json", "limit": a.max_itens}, timeout=300) or []
    if not a.manter_comentaristas:
        itens = anonimizar(itens)

    os.makedirs(a.saida, exist_ok=True)
    nome_actor = a.actor.split("/")[-1]
    hoje = dt.date.today().isoformat()
    caminho = os.path.join(a.saida, f"{hoje}_apify-{nome_actor}_{a.slug}.json")
    n = 2
    while os.path.exists(caminho):  # nunca sobrescreve
        caminho = os.path.join(a.saida, f"{hoje}_apify-{nome_actor}_{a.slug}_v{n}.json")
        n += 1
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(itens, f, ensure_ascii=False, indent=1)

    custo = custo_real(run_id)
    registra(a.actor, a.slug, run_id, len(itens), custo, a.teto_usd, "teste" if a.teste else "producao")
    print(json.dumps({"arquivo": os.path.relpath(caminho, RAIZ), "itens": len(itens),
                      "status": status, "custo_usd": custo, "run_id": run_id}, ensure_ascii=False))


if __name__ == "__main__":
    main()
