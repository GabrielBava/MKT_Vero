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

Proteções
  --teto-usd       limite de gasto por execução (maxTotalChargeUsd do Apify). Padrão 1.00.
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


def main():
    ap = argparse.ArgumentParser(description="Roda um Actor do Apify e salva o dataset em 06-ciclo/dados-brutos/.")
    ap.add_argument("actor", help="ex.: apify/instagram-reel-scraper")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--input", help="JSON de entrada do Actor")
    g.add_argument("--input-file", help="arquivo com o JSON de entrada")
    ap.add_argument("--slug", required=True, help="tema curto, sem acentos (ex.: concorrentes-poa)")
    ap.add_argument("--teto-usd", type=float, default=1.00, help="gasto máximo desta execução (padrão 1.00)")
    ap.add_argument("--max-itens", type=int, default=500)
    ap.add_argument("--espera-max", type=int, default=900, help="segundos máximos de espera (padrão 900)")
    ap.add_argument("--saida", default=SAIDA_PADRAO)
    ap.add_argument("--manter-comentaristas", action="store_true")
    a = ap.parse_args()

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

    custo = run.get("usageTotalUsd") or (run.get("stats") or {}).get("computeUnits")
    print(json.dumps({"arquivo": os.path.relpath(caminho, RAIZ), "itens": len(itens),
                      "status": status, "custo_usd": custo, "run_id": run_id}, ensure_ascii=False))


if __name__ == "__main__":
    main()
