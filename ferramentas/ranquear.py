#!/usr/bin/env python3
"""
ranquear.py · normaliza e ranqueia posts e vídeos coletados (Instagram, YouTube)
pelo quanto cada um superou a PRÓPRIA conta, e monta a fila de engenharia reversa.

Ideia central: view bruta não é evidência. Um perfil de 2 milhões de seguidores
com 400 mil views teve um dia comum; um perfil de 4 mil com 400 mil achou algo
copiável. Por isso o ranking principal é o MÚLTIPLO = views ÷ mediana de views
da própria conta (≥ 3x = sinal · 1,5x a 3x = observar · < 1,5x = dia normal).

Entradas aceitas (uma ou várias, misturadas):
  - JSON do Apify: instagram-scraper, instagram-reel-scraper, hashtag/search de reels,
    streamers/youtube-scraper
  - JSON do yt-dlp (-J, com "entries") ou lista de entradas
  - CSV/TSV manual com colunas: conta, url, tipo, data, views, likes, comentarios,
    compartilhamentos, duracao, legenda, seguidores

Uso
  python3 ferramentas/ranquear.py 06-ciclo/dados-brutos/2026-12-21_apify-*.json \
      --perfis 06-ciclo/dados-brutos/2026-12-21_apify-instagram-profile-scraper_poa.json \
      --md 01-referencias/tendencias/2026-12-21_consorcio_ranking-instagram.md \
      --csv 06-ciclo/dados-brutos/2026-12-21_ranking_consorcio.csv \
      --fila 06-ciclo/dados-brutos/2026-12-21_fila-engenharia-reversa.json --top 15
"""

import argparse
import csv
import datetime as dt
import json
import os
import re
import statistics
import sys

REDE = {"instagram": "IG", "youtube": "YT"}
MIN_AMOSTRA = 5  # posts com métrica por conta para o múltiplo valer
ISCA_COMENTARIO = re.compile(
    r"(coment[ae]\s+(a\s+palavra\s+)?[\"“'«]?[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,})|(comenta\s+\"?eu\s+quero)|(digite\s+\w+\s+nos\s+coment)",
    re.IGNORECASE)


def pega(d, *chaves):
    for ch in chaves:
        cur = d
        for parte in ch.split("."):
            if isinstance(cur, dict) and parte in cur:
                cur = cur[parte]
            else:
                cur = None
                break
        if cur not in (None, "", []):
            return cur
    return None


def num(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().lower().replace(".", "").replace(",", ".")
    mult = 1
    if s.endswith("mil"):
        mult, s = 1_000, s[:-3]
    elif s.endswith("k"):
        mult, s = 1_000, s[:-1]
    elif s.endswith("mi") or s.endswith("m"):
        mult, s = 1_000_000, s.rstrip("i").rstrip("m")
    try:
        return float(s) * mult
    except ValueError:
        return None


def duracao(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v)
    partes = str(v).split(":")
    try:
        seg = 0.0
        for p in partes:
            seg = seg * 60 + float(p)
        return seg
    except ValueError:
        return None


def data(v):
    if v in (None, ""):
        return None
    if isinstance(v, (int, float)):
        return dt.datetime.utcfromtimestamp(v).date()
    s = str(v)
    if re.fullmatch(r"\d{8}", s):
        return dt.date(int(s[:4]), int(s[4:6]), int(s[6:]))
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def normaliza(item, origem):
    url = pega(item, "url", "webpage_url", "postUrl", "inputUrl")
    yt = "youtube.com" in str(url or "") or "youtu.be" in str(url or "") or item.get("channelName") or item.get("ie_key") == "Youtube"
    plataforma = "youtube" if yt else "instagram"
    conta = pega(item, "ownerUsername", "username", "user.username", "owner.username",
                 "channelName", "channel", "uploader")
    tipo_bruto = str(pega(item, "productType", "type", "media_type", "tipo") or "").lower()
    dur = duracao(pega(item, "videoDuration", "duration", "video_duration", "duracao"))
    if plataforma == "youtube":
        tipo = "short" if ("shorts" in str(url) or tipo_bruto == "shorts" or (dur and dur <= 180)) else "video"
    elif tipo_bruto in ("clips", "reel", "video", "2") or pega(item, "videoPlayCount", "videoViewCount", "play_count"):
        tipo = "reel"
    elif tipo_bruto in ("sidecar", "carousel", "carousel_album", "8", "carrossel"):
        tipo = "carrossel"
    else:
        tipo = "foto"
    legenda = pega(item, "caption", "caption.text", "title", "legenda") or ""
    if isinstance(legenda, dict):
        legenda = legenda.get("text", "")
    return {
        "plataforma": plataforma,
        "conta": (str(conta).lstrip("@") if conta else "?"),
        "url": url,
        "video_url": pega(item, "videoUrl", "video_url", "videoUrlHd"),
        "tipo": tipo,
        "data": data(pega(item, "timestamp", "date", "upload_date", "taken_at", "data")),
        "views": num(pega(item, "videoPlayCount", "playsCount", "play_count", "videoViewCount",
                          "viewCount", "view_count", "views")),
        "likes": num(pega(item, "likesCount", "like_count", "likes")),
        "comentarios": num(pega(item, "commentsCount", "comment_count", "comentarios")),
        "compartilhamentos": num(pega(item, "sharesCount", "reshare_count", "share_count", "compartilhamentos")),
        "duracao_s": dur,
        "seguidores": num(pega(item, "followersCount", "numberOfSubscribers", "channel_follower_count",
                               "user.follower_count", "seguidores")),
        "legenda": " ".join(str(legenda).split())[:400],
        "transcricao": pega(item, "transcript", "transcription") or "",
        "fixado": bool(pega(item, "isPinned", "pinned")),
        "origem": os.path.basename(origem),
    }


def carrega(caminho):
    if caminho.endswith((".csv", ".tsv")):
        with open(caminho, encoding="utf-8") as f:
            dial = "\t" if caminho.endswith(".tsv") else ","
            return list(csv.DictReader(f, delimiter=dial))
    d = json.load(open(caminho, encoding="utf-8"))
    if isinstance(d, dict):
        d = d.get("entries") or d.get("items") or d.get("data") or [d]
    return d


def mediana(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def fmt(v, casas=0):
    if v is None:
        return "—"
    if casas == 0:
        return f"{v:,.0f}".replace(",", ".")
    return f"{v:.{casas}f}".replace(".", ",")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivos", nargs="+")
    ap.add_argument("--perfis", nargs="*", default=[], help="JSON(s) de perfis com seguidores (opcional)")
    ap.add_argument("--min-idade-dias", type=int, default=3, help="ignora posts mais novos que isso (ainda crescendo)")
    ap.add_argument("--desde", help="AAAA-MM-DD: só posts a partir desta data")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--md")
    ap.add_argument("--csv")
    ap.add_argument("--fila")
    a = ap.parse_args()

    itens, vistos = [], set()
    for arq in a.arquivos:
        for it in carrega(arq):
            if not isinstance(it, dict):
                continue
            n = normaliza(it, arq)
            # o mesmo reel pode vir do reel-scraper (/reel/<código>) e do post-scraper (/p/<código>)
            m = re.search(r"instagram\.com/(?:[^/]+/)?(?:p|reel|reels|tv)/([^/?#]+)", str(n["url"] or ""))
            chave = ("ig", m.group(1)) if m else (n["url"] or id(it))
            if chave in vistos:
                continue
            vistos.add(chave)
            itens.append(n)

    seguidores = {}
    for arq in a.perfis:
        for p in carrega(arq):
            u = pega(p, "username", "ownerUsername", "channelName")
            f = num(pega(p, "followersCount", "numberOfSubscribers", "seguidores"))
            if u and f:
                seguidores[str(u).lstrip("@")] = f
    for it in itens:
        if it["seguidores"] is None and it["conta"] in seguidores:
            it["seguidores"] = seguidores[it["conta"]]

    hoje = dt.date.today()
    desde = dt.date.fromisoformat(a.desde) if a.desde else None
    excluidos_novos = [i for i in itens if i["data"] and (hoje - i["data"]).days < a.min_idade_dias]
    itens = [i for i in itens if i not in excluidos_novos and not (desde and i["data"] and i["data"] < desde)]

    # baseline por conta
    contas = {}
    for it in itens:
        contas.setdefault((it["plataforma"], it["conta"]), []).append(it)
    resumo = []
    for (plat, conta), lst in contas.items():
        videos = [i for i in lst if i["tipo"] in ("reel", "short", "video") and i["views"] is not None]
        med_v = mediana([i["views"] for i in videos]) if len(videos) >= MIN_AMOSTRA else None
        engaj = [(i["likes"] or 0) + (i["comentarios"] or 0) for i in lst if i["likes"] is not None]
        med_e = mediana(engaj) if len(engaj) >= MIN_AMOSTRA else None
        datas = sorted(i["data"] for i in lst if i["data"])
        semanas = max(((datas[-1] - datas[0]).days / 7) if len(datas) > 1 else 0, 1)
        segs = next((i["seguidores"] for i in lst if i["seguidores"]), None)
        mix = {}
        for i in lst:
            mix[i["tipo"]] = mix.get(i["tipo"], 0) + 1
        for i in lst:
            i["multiplo"] = (i["views"] / med_v) if (med_v and i["views"] is not None) else None
            e = (i["likes"] or 0) + (i["comentarios"] or 0) if i["likes"] is not None else None
            i["multiplo_engaj"] = (e / med_e) if (med_e and e is not None and med_e > 0) else None
            v = i["views"]
            i["coment_por_mil"] = (i["comentarios"] / v * 1000) if (v and i["comentarios"] is not None) else None
            i["likes_por_mil"] = (i["likes"] / v * 1000) if (v and i["likes"] is not None) else None
            i["shares_por_mil"] = (i["compartilhamentos"] / v * 1000) if (v and i["compartilhamentos"] is not None) else None
            i["er_seguidor_pct"] = (e / i["seguidores"] * 100) if (e is not None and i["seguidores"]) else None
            i["isca_comentario"] = bool(ISCA_COMENTARIO.search(i["legenda"] or ""))
        resumo.append({"plataforma": plat, "conta": conta, "posts": len(lst), "seguidores": segs,
                       "posts_semana": len(lst) / semanas if len(datas) > 1 else None,
                       "mediana_views": med_v, "mediana_engaj": med_e,
                       "mix": ", ".join(f"{k} {v}" for k, v in sorted(mix.items(), key=lambda x: -x[1])),
                       "amostra_ok": med_v is not None or med_e is not None})
    resumo.sort(key=lambda r: -(r["mediana_views"] or r["mediana_engaj"] or 0))

    def top(chave, filtro, n=a.top):
        lst = [i for i in itens if filtro(i) and i.get(chave) is not None]
        return sorted(lst, key=lambda i: -i[chave])[:n]

    eh_video = lambda i: i["tipo"] in ("reel", "short", "video")
    eh_estatico = lambda i: i["tipo"] in ("foto", "carrossel")
    rk_multiplo = top("multiplo", eh_video)
    rk_views = top("views", eh_video)
    rk_coment = top("coment_por_mil", lambda i: eh_video(i) and (i["views"] or 0) >= 1000)
    rk_shares = top("shares_por_mil", lambda i: eh_video(i) and (i["views"] or 0) >= 1000)
    rk_estatico = top("multiplo_engaj", eh_estatico)

    fila, ja = [], set()
    for grupo in (rk_multiplo[:8], rk_estatico[:4], rk_shares[:3], rk_coment[:3]):
        for i in grupo:
            if i["url"] in ja:
                continue
            ja.add(i["url"])
            fila.append(i)

    def linha(i):
        return (f"| {REDE[i['plataforma']]} | @{i['conta']} | {i['tipo']} | {i['data'] or '—'} | "
                f"{fmt(i['views'])} | {fmt(i['likes'])} | {fmt(i['comentarios'])} | {fmt(i['compartilhamentos'])} | "
                f"{fmt(i['multiplo'], 1)}x | {fmt(i['multiplo_engaj'], 1)}x | {'sim' if i['isca_comentario'] else ''} | "
                f"[link]({i['url']}) |")

    cab = ("| Rede | Conta | Tipo | Data | Views | Likes | Coment. | Compart. | Múltiplo views | Múltiplo engaj. | Isca de comentário | Link |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|")
    out = []
    out.append(f"## Amostra\n- Itens analisados: {len(itens)} · contas: {len(resumo)} · "
               f"excluídos por serem recentes (< {a.min_idade_dias} dias): {len(excluidos_novos)}")
    sem = [r["conta"] for r in resumo if not r["amostra_ok"]]
    if sem:
        out.append(f"- Contas sem amostra mínima ({MIN_AMOSTRA} posts com métrica), sem múltiplo: {', '.join('@'+c for c in sem)}")
    out.append("- Leitura do múltiplo: ≥ 3x = sinal · 1,5x a 3x = observar · < 1,5x = dia normal da conta")
    out.append("- Isca de comentário = a legenda pede palavra-chave; comentários desse post estão inflados e não medem interesse espontâneo.\n")
    out.append("## Contas\n| Rede | Conta | Seguidores | Posts na amostra | Posts/semana | Mediana views (vídeo) | Mediana likes+coment. | Mix de formatos |\n|---|---|---|---|---|---|---|---|")
    for r in resumo:
        out.append(f"| {REDE[r['plataforma']]} | @{r['conta']} | {fmt(r['seguidores'])} | {r['posts']} | {fmt(r['posts_semana'], 1)} | "
                   f"{fmt(r['mediana_views'])} | {fmt(r['mediana_engaj'])} | {r['mix']} |")
    for titulo, rk in (("Top vídeos por múltiplo (superaram a própria conta)", rk_multiplo),
                       ("Top vídeos por views absolutas", rk_views),
                       ("Top vídeos por comentários a cada mil views (mín. 1.000 views)", rk_coment),
                       ("Top vídeos por compartilhamentos a cada mil views", rk_shares),
                       ("Top posts estáticos e carrosséis por múltiplo de engajamento", rk_estatico)):
        out.append(f"\n## {titulo}\n")
        out.append(cab + "\n" + "\n".join(linha(i) for i in rk) if rk else "_sem dados suficientes_")
    out.append("\n## Fila sugerida para engenharia reversa\n")
    for n, i in enumerate(fila, 1):
        out.append(f"{n}. @{i['conta']} · {i['tipo']} · múltiplo {fmt(i['multiplo'], 1)}x · {fmt(i['views'])} views · "
                   f"{'vídeo baixável' if i['video_url'] else 'sem link de vídeo'} · {i['url']}")
    texto = "\n".join(out)

    if a.md:
        os.makedirs(os.path.dirname(a.md) or ".", exist_ok=True)
        with open(a.md, "w", encoding="utf-8") as f:
            f.write(texto + "\n")
    else:
        print(texto)
    if a.csv:
        campos = list(itens[0].keys()) if itens else []
        with open(a.csv, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=campos)
            w.writeheader()
            for i in itens:
                w.writerow(i)
    if a.fila:
        with open(a.fila, "w", encoding="utf-8") as f:
            json.dump([{k: (str(v) if isinstance(v, dt.date) else v) for k, v in i.items()} for i in fila],
                      f, ensure_ascii=False, indent=1)
    print(json.dumps({"itens": len(itens), "contas": len(resumo), "fila": len(fila)}), file=sys.stderr)


if __name__ == "__main__":
    main()
