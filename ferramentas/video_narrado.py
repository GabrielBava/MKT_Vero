#!/usr/bin/env python3
"""
video_narrado.py · Reels sem rosto (1080x1920) a partir de roteiro + narração + tempo por palavra.

Entradas:
  --roteiro     arquivo .md do editor-video (usa o primeiro bloco ```json) ou um .json
  --audio       narração (WAV ou MP3), ex.: voz clonada gerada no HeyGen ou no ElevenLabs
  --timestamps  JSON com o tempo de cada palavra. Aceita:
                  {"palavras": [{"texto", "inicio", "fim"}]}            (formato da agência)
                  {"original_words": [{"text", "start_time", "end_time"}]} (resposta do HeyGen)
                  {"words": [{"text"|"word", "start", "end"}]}          (ElevenLabs / whisper)
Saídas:
  --saida       MP4 H.264 + AAC, 30 fps, pronto para Reels, TikTok e Shorts
  --capa        (opcional) PNG 1080x1920 com o texto de "capa" do roteiro
  --srt         (opcional) legendas em SRT
  --quadros     (opcional) "0,2.5,10" gera só esses quadros em PNG (para revisão) e não renderiza o vídeo

Formato do roteiro (campo "cenas"): cada cena tem "tipo" e "inicio", o trecho LITERAL da fala em que
ela entra. O script procura o trecho na lista de palavras, na ordem das cenas, e para com erro se não achar.
Tipos: gancho · topico · numero · barra · alerta · cta (campos de cada um em ferramentas/README.md).

Paleta: neutra de trabalho até a marca definir cores (00-marca/identidade-e-tom-de-voz.md §7).
Troque com --paleta arquivo.json ({"fundo_topo": [r,g,b], ...}).
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
import unicodedata
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
DIR_FONTES = Path("/usr/share/fonts/opentype/inter")

# [PENDENTE: cores da marca] paleta neutra de alto contraste
PALETA_PADRAO = {
    "fundo_topo": (13, 17, 23),
    "fundo_base": (24, 30, 39),
    "texto": (246, 245, 240),
    "texto_suave": (205, 210, 218),
    "cinza": (138, 147, 158),
    "destaque": (255, 207, 64),
    "alerta": (255, 112, 82),
    "cartao": (31, 38, 49),
    "trilho": (52, 60, 72),
}

# Áreas seguras do Reels: topo ~220 px e base ~420 px ficam sob a interface do app;
# a coluna direita (botões) começa por volta de y=1150.
Y_BARRA = 228
Y_HANDLE = 250
CENA_Y0, CENA_Y1 = 380, 1110
Y_LEGENDA = 1250
Y_AVISO = 1405
LARG = 880
X0 = (W - LARG) // 2

_cache_fontes = {}


def fonte(nome, tam):
    chave = (nome, int(tam))
    if chave not in _cache_fontes:
        _cache_fontes[chave] = ImageFont.truetype(str(DIR_FONTES / f"{nome}.otf"), int(tam))
    return _cache_fontes[chave]


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9%$]", "", s)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ease_out_back(x):
    x = min(max(x, 0.0), 1.0)
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ---------------------------------------------------------------- entradas

def ler_roteiro(caminho):
    txt = Path(caminho).read_text(encoding="utf-8")
    if caminho.endswith(".json"):
        return json.loads(txt)
    m = re.search(r"```json\s*(\{.*?\})\s*```", txt, re.S)
    if not m:
        sys.exit(f"ERRO: nenhum bloco ```json encontrado em {caminho}")
    return json.loads(m.group(1))


def ler_palavras(caminho):
    d = json.loads(Path(caminho).read_text(encoding="utf-8"))
    if "palavras" in d:
        return [(p["texto"], float(p["inicio"]), float(p["fim"])) for p in d["palavras"]]
    if "original_words" in d:
        return [(p["text"], float(p["start_time"]), float(p["end_time"])) for p in d["original_words"]]
    if "words" in d:
        return [(p.get("text") or p.get("word"), float(p["start"]), float(p["end"]))
                for p in d["words"] if (p.get("type", "word") == "word")]
    sys.exit("ERRO: formato de timestamps não reconhecido")


def duracao_audio(caminho):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", caminho], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def achar_trecho(pal_norm, trecho, desde):
    alvo = [norm(x) for x in trecho.split() if norm(x)]
    for i in range(desde, len(pal_norm) - len(alvo) + 1):
        if pal_norm[i:i + len(alvo)] == alvo:
            return i
    return -1


def montar_linha_do_tempo(cenas, palavras, dur_total):
    pal_norm = [norm(p[0]) for p in palavras]
    idx_ant = 0
    for n, c in enumerate(cenas, 1):
        i = achar_trecho(pal_norm, c["inicio"], idx_ant)
        if i < 0:
            sys.exit(f"ERRO: cena {n} ({c['tipo']}): o trecho de início \"{c['inicio']}\" não foi achado "
                     f"na fala depois da cena anterior. Corrija o roteiro ou os timestamps.")
        c["_idx"] = i
        c["_t0"] = 0.0 if n == 1 else max(0.0, palavras[i][1] - 0.08)
        idx_ant = i + 1
    for a, b in zip(cenas, cenas[1:]):
        a["_t1"] = b["_t0"]
        a["_idx_fim"] = b["_idx"]
    cenas[-1]["_t1"] = dur_total
    cenas[-1]["_idx_fim"] = len(palavras)
    return cenas


def tempo_de_trecho(cena, palavras, trecho, fracao_padrao):
    """Tempo local (s) em que um trecho é falado dentro da cena; senão, fração da duração."""
    if trecho:
        pal_norm = [norm(p[0]) for p in palavras]
        i = achar_trecho(pal_norm, trecho, cena["_idx"])
        if 0 <= i < cena["_idx_fim"]:
            return palavras[i][1] - cena["_t0"]
    return (cena["_t1"] - cena["_t0"]) * fracao_padrao


def blocos_de_legenda(palavras, texto_fala, max_pal=4, pausa=0.35):
    """Quebra a fala em frases (pontuação ou pausa) e cada frase em blocos equilibrados de até max_pal palavras."""
    tokens = texto_fala.split()
    usar_pont = len(tokens) == len(palavras) and all(norm(t) == norm(p[0]) for t, p in zip(tokens, palavras))
    if not usar_pont:
        print("aviso: texto_fala e timestamps não batem palavra a palavra; legendas sem pontuação")
        tokens = [p[0] for p in palavras]
    frases, atual = [], []
    for i, (tok, p) in enumerate(zip(tokens, palavras)):
        atual.append((tok, p[1], p[2]))
        prox = palavras[i + 1][1] if i + 1 < len(palavras) else None
        if tok[-1] in ".,!?;:" or prox is None or prox - p[2] > pausa:
            frases.append(atual)
            atual = []
    blocos = []
    for f in frases:
        n = math.ceil(len(f) / max_pal)
        tam = [len(f) // n + (1 if k < len(f) % n else 0) for k in range(n)]
        i = 0
        for t in tam:
            blocos.append(f[i:i + t])
            i += t
    return blocos


# ---------------------------------------------------------------- desenho

def quebrar(d, texto, fnt, larg):
    linhas, atual = [], ""
    for p in texto.split():
        teste = (atual + " " + p).strip()
        if not atual or d.textlength(teste, font=fnt) <= larg:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    return linhas


def ajustar(d, texto, nome, tam_max, larg, max_linhas, tam_min=40):
    tam = tam_max
    while tam > tam_min:
        f = fonte(nome, tam)
        linhas = quebrar(d, texto, f, larg)
        if len(linhas) <= max_linhas and max(d.textlength(l, font=f) for l in linhas) <= larg:
            return f, equilibrar(d, texto, f, larg, len(linhas))
        tam -= 4
    f = fonte(nome, tam_min)
    return f, quebrar(d, texto, f, larg)


def equilibrar(d, texto, fnt, larg, n_linhas):
    """Mesma quantidade de linhas, mas com larguras parecidas (evita palavra sozinha na linha)."""
    melhor = quebrar(d, texto, fnt, larg)
    if n_linhas < 2:
        return melhor
    alvo = larg
    while alvo > larg * 0.4:
        alvo -= 10
        tent = quebrar(d, texto, fnt, alvo)
        if len(tent) != n_linhas:
            break
        melhor = tent
    return melhor


def alt_linha(fnt):
    a, b = fnt.getmetrics()
    return a + b


def texto_centralizado(d, linhas, fnt, y, cor, entre=1.05, stroke=0, cor_stroke=(0, 0, 0)):
    lh = alt_linha(fnt) * entre
    for l in linhas:
        w = d.textlength(l, font=fnt)
        d.text(((W - w) / 2, y), l, font=fnt, fill=cor, stroke_width=stroke, stroke_fill=cor_stroke)
        y += lh
    return y


def pilula(d, texto, fnt, cx, y, cor_fundo, cor_texto, pad_x=28, pad_y=14, contorno=None):
    w = d.textlength(texto, font=fnt)
    a, b = fnt.getmetrics()
    h = a + b
    caixa = (cx - w / 2 - pad_x, y, cx + w / 2 + pad_x, y + h + 2 * pad_y)
    if contorno:
        d.rounded_rectangle(caixa, radius=(h + 2 * pad_y) / 2, outline=contorno, width=3)
    else:
        d.rounded_rectangle(caixa, radius=(h + 2 * pad_y) / 2, fill=cor_fundo)
    d.text((cx - w / 2, y + pad_y), texto, font=fnt, fill=cor_texto)
    return caixa[3]


def base_estatica(P, handle, aviso):
    y = np.linspace(0, 1, H)[:, None]
    topo, fundo = np.array(P["fundo_topo"], float), np.array(P["fundo_base"], float)
    img = (topo * (1 - y) + fundo * y)[:, None, :].repeat(W, axis=1)
    yy, xx = np.mgrid[0:H, 0:W]
    brilho = np.exp(-(((xx - W / 2) / 620) ** 2 + ((yy - 760) / 520) ** 2))[..., None]
    img = img * (1 - 0.10 * brilho) + np.array(P["destaque"], float) * 0.10 * brilho
    vinheta = 1 - 0.35 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)[..., None]
    img = np.clip(img * np.clip(vinheta, 0.6, 1), 0, 255).astype(np.uint8)
    base = Image.fromarray(img, "RGB")
    d = ImageDraw.Draw(base)
    if handle:
        d.text((X0, Y_HANDLE), handle, font=fonte("Inter-SemiBold", 34), fill=P["cinza"])
    if aviso:
        f = fonte("Inter-Medium", 30)
        texto_centralizado(d, quebrar(d, aviso, f, LARG - 40), f, Y_AVISO, P["cinza"], entre=1.15)
    return base


# ---------------------------------------------------------------- cenas

def cena_gancho(L, d, c, lt, dur, P, ctx):
    partes = re.split(r"(?<=[.!?])\s+", c["texto"], maxsplit=1)
    a, b = partes[0], (partes[1] if len(partes) > 1 else "")
    fa, la = ajustar(d, a, "InterDisplay-Black", 200, LARG, 2)
    fb, lb = ajustar(d, b, "InterDisplay-ExtraBold", 90, LARG, 3)
    h_total = len(la) * alt_linha(fa) + 40 + len(lb) * alt_linha(fb) * 1.08
    y = (CENA_Y0 + CENA_Y1) / 2 - h_total / 2
    y = texto_centralizado(d, la, fa, y, P["texto"]) + 40
    # destaque: as palavras de c["destaque"] ganham cor e um sublinhado que corre quando são faladas
    alvo = [norm(x) for x in c.get("destaque", "").split()]
    t_dest = ctx["t_destaque"]
    p = ease_out((lt - t_dest) / 0.35)
    lh = alt_linha(fb) * 1.08
    for linha in lb:
        pals = linha.split()
        larg_linha = d.textlength(linha, font=fb)
        x = (W - larg_linha) / 2
        for pal in pals:
            w = d.textlength(pal, font=fb)
            marcado = norm(pal) in alvo
            cor = P["destaque"] if (marcado and p > 0.25) else P["texto"]
            d.text((x, y), pal, font=fb, fill=cor)
            if marcado and p > 0:
                yb = y + alt_linha(fb) - 6
                d.rounded_rectangle((x, yb, x + (w + d.textlength(" ", font=fb)) * p, yb + 12),
                                    radius=6, fill=P["destaque"])
            x += w + d.textlength(" ", font=fb)
        y += lh


def cena_topico(L, d, c, lt, dur, P, ctx):
    f_tit, l_tit = ajustar(d, c["texto"], "InterDisplay-Black", 170, LARG, 2)
    f_sub, l_sub = ajustar(d, c.get("sub", ""), "Inter-SemiBold", 56, LARG - 40, 2)
    f_num = fonte("InterDisplay-Bold", 46)
    h = 90 + 40 + len(l_tit) * alt_linha(f_tit) * 0.98 + 30 + len(l_sub) * alt_linha(f_sub) * 1.1
    y = (CENA_Y0 + CENA_Y1) / 2 - h / 2
    pilula(d, c.get("numero", ""), f_num, W / 2, y, P["destaque"], P["fundo_topo"])
    y += 90 + 40
    y = texto_centralizado(d, l_tit, f_tit, y, P["texto"], entre=0.98) + 30
    texto_centralizado(d, l_sub, f_sub, y, P["texto_suave"], entre=1.1)


def cena_numero(L, d, c, lt, dur, P, ctx):
    m = re.match(r"^\s*([\d.,]+)(.*)$", c["valor"])
    if m:
        alvo = float(m.group(1).replace(".", "").replace(",", "."))
        atual = alvo * ease_out(lt / 0.6)
        valor = f"{int(round(atual))}{m.group(2)}"
    else:
        valor = c["valor"]
    f_val = fonte("InterDisplay-Black", 300)
    f_txt, l_txt = ajustar(d, c.get("texto", ""), "Inter-SemiBold", 58, LARG - 40, 2)
    f_nota = fonte("Inter-Medium", 36)
    h = alt_linha(f_val) + 10 + len(l_txt) * alt_linha(f_txt) * 1.1 + 50 + 70
    y = (CENA_Y0 + CENA_Y1) / 2 - h / 2 + 40
    w = d.textlength(c["valor"], font=f_val)  # largura do valor final, para não "dançar"
    d.text(((W - w) / 2, y), valor, font=f_val, fill=P["destaque"])
    y += alt_linha(f_val) + 10
    y = texto_centralizado(d, l_txt, f_txt, y, P["texto"], entre=1.1) + 50
    if c.get("nota"):
        pilula(d, c["nota"], f_nota, W / 2, y, None, P["cinza"], contorno=P["cinza"])


def icone_alerta(d, cx, cy, tam, P):
    r = tam / 2
    d.polygon([(cx, cy - r), (cx + r * 1.08, cy + r * 0.85), (cx - r * 1.08, cy + r * 0.85)], fill=P["alerta"])
    f = fonte("InterDisplay-Black", int(tam * 0.62))
    w = d.textlength("!", font=f)
    d.text((cx - w / 2, cy - r * 0.42), "!", font=f, fill=P["fundo_topo"])


def cena_alerta(L, d, c, lt, dur, P, ctx):
    pad, icone = 52, 120
    larg_txt = LARG - 2 * pad - icone - 36
    f, linhas = ajustar(d, c["texto"], "InterDisplay-Bold", 66, larg_txt, 3)
    h_txt = len(linhas) * alt_linha(f) * 1.08
    h = max(h_txt, icone) + 2 * pad
    y0 = (CENA_Y0 + CENA_Y1) / 2 - h / 2
    d.rounded_rectangle((X0, y0, X0 + LARG, y0 + h), radius=40, fill=P["cartao"], outline=P["alerta"], width=6)
    icone_alerta(d, X0 + pad + icone / 2, y0 + h / 2, icone, P)
    y = y0 + h / 2 - h_txt / 2
    for l in linhas:
        d.text((X0 + pad + icone + 36, y), l, font=f, fill=P["texto"])
        y += alt_linha(f) * 1.08


def cena_barra(L, d, c, lt, dur, P, ctx):
    f_tot, l_tot = ajustar(d, c.get("total", ""), "InterDisplay-ExtraBold", 76, LARG, 2)
    f_leg = fonte("Inter-SemiBold", 44)
    f_pct = fonte("InterDisplay-Black", 54)
    f_nota = fonte("Inter-Medium", 36)
    y = CENA_Y0 + 40
    y = texto_centralizado(d, l_tot, f_tot, y, P["texto"]) + 50
    bx0, bx1, bh = X0, X0 + LARG, 120
    cresc = ease_out(lt / 0.5)
    p_div = ease_out((lt - ctx["t_divisao"]) / 0.45)
    p_resto = ease_out((lt - ctx["t_resto"]) / 0.35)
    frac = c.get("parte_pct", 25) / 100
    xm = bx0 + LARG * frac
    if p_div <= 0:
        d.rounded_rectangle((bx0, y, bx0 + LARG * cresc, y + bh), radius=26, fill=P["destaque"])
    else:
        queda = 46 * p_div
        d.rounded_rectangle((bx0, y + queda, xm - 8 * p_div, y + bh + queda), radius=26, fill=P["alerta"])
        d.rounded_rectangle((xm + 8 * p_div, y, bx1, y + bh), radius=26, fill=P["destaque"])
        if p_div > 0.5:
            t1 = f"{int(round(frac * 100))}%"
            t2 = f"{int(round((1 - frac) * 100))}%"
            w1, w2 = d.textlength(t1, font=f_pct), d.textlength(t2, font=f_pct)
            yt = y + (bh - alt_linha(f_pct)) / 2
            d.text(((bx0 + xm) / 2 - w1 / 2, yt + queda), t1, font=f_pct, fill=P["fundo_topo"])
            d.text(((xm + bx1) / 2 - w2 / 2, yt), t2, font=f_pct, fill=P["fundo_topo"])
    y += bh + 46 + 60
    # legenda do gráfico
    for p_item, cor, rot in ((p_div, P["alerta"], c.get("parte_rotulo", "")),
                             (p_resto, P["destaque"], c.get("resto_rotulo", ""))):
        if p_item > 0:
            linhas = quebrar(d, rot, f_leg, LARG - 60)
            d.ellipse((bx0, y + 14, bx0 + 30, y + 44), fill=cor)
            yy = y
            for l in linhas:
                d.text((bx0 + 50, yy), l, font=f_leg, fill=P["texto"])
                yy += alt_linha(f_leg) * 1.08
            y = yy + 22
    if c.get("nota"):
        pilula(d, c["nota"], f_nota, W / 2, max(y + 20, CENA_Y1 - 70), None, P["cinza"], contorno=P["cinza"])


def cena_cta(L, d, c, lt, dur, P, ctx):
    f_tit, l_tit = ajustar(d, c["texto"], "InterDisplay-Black", 120, LARG, 3)
    f_sub = fonte("Inter-SemiBold", 52)
    f_bot = fonte("InterDisplay-Bold", 58)
    h = len(l_tit) * alt_linha(f_tit) + 30 + alt_linha(f_sub) + 70 + 110
    y = (CENA_Y0 + CENA_Y1) / 2 - h / 2
    y = texto_centralizado(d, l_tit, f_tit, y, P["texto"]) + 30
    y = texto_centralizado(d, [c.get("sub", "")], f_sub, y, P["texto_suave"]) + 70
    rotulo = "Seguir"
    w = d.textlength(rotulo, font=f_bot)
    caixa = (W / 2 - w / 2 - 70, y, W / 2 + w / 2 + 70, y + 110)
    fase = (lt % 1.0)
    if lt > 0.3:
        expande = 34 * ease_out(fase)
        alfa = int(200 * (1 - fase))
        d.rounded_rectangle((caixa[0] - expande, caixa[1] - expande, caixa[2] + expande, caixa[3] + expande),
                            radius=55 + expande, outline=P["destaque"] + (alfa,), width=6)
    d.rounded_rectangle(caixa, radius=55, fill=P["destaque"])
    d.text((W / 2 - w / 2, y + (110 - alt_linha(f_bot)) / 2), rotulo, font=f_bot, fill=P["fundo_topo"])


DESENHAR = {"gancho": cena_gancho, "topico": cena_topico, "numero": cena_numero,
            "alerta": cena_alerta, "barra": cena_barra, "cta": cena_cta}

ENTRADA = {  # (duração s, deslocamento x, deslocamento y, tremor)
    "gancho": (0.0, 0, 0, False),
    "topico": (0.28, 160, 0, False),
    "numero": (0.25, 0, 70, False),
    "alerta": (0.25, 0, 50, True),
    "barra": (0.25, 0, 60, False),
    "cta": (0.30, 0, 80, False),
}


def contexto_da_cena(c, palavras):
    ctx = {}
    if c["tipo"] == "gancho":
        alvo = c.get("destaque", "").split()
        trecho = c.get("destaque_inicio")
        if not trecho and alvo:  # tenta achar a 1ª palavra do destaque pela raiz (ex.: "Nenhuma" ~ "nenhum")
            raiz = norm(alvo[0])[:5]
            for i in range(c["_idx"], c["_idx_fim"]):
                if norm(palavras[i][0]).startswith(raiz):
                    trecho = palavras[i][0]
                    break
        ctx["t_destaque"] = tempo_de_trecho(c, palavras, trecho, 0.4)
    if c["tipo"] == "barra":
        ctx["t_divisao"] = tempo_de_trecho(c, palavras, c.get("divisao_inicio"), 0.33)
        ctx["t_resto"] = tempo_de_trecho(c, palavras, c.get("resto_inicio"), 0.70)
    return ctx


# ---------------------------------------------------------------- quadro

def desenhar_quadro(t, base, cenas, blocos, P, dur_total):
    img = base.copy()
    d = ImageDraw.Draw(img)
    # barra de progresso
    d.rounded_rectangle((X0, Y_BARRA, X0 + LARG, Y_BARRA + 8), radius=4, fill=P["trilho"])
    d.rounded_rectangle((X0, Y_BARRA, X0 + LARG * min(t / dur_total, 1), Y_BARRA + 8), radius=4, fill=P["destaque"])
    # cena atual
    atual = next((c for c in cenas if c["_t0"] <= t < c["_t1"]), cenas[-1])
    lt, dur = t - atual["_t0"], atual["_t1"] - atual["_t0"]
    # trilha "1/3 · LANCE FIXO" enquanto a cena explica o tópico corrente
    topico = None
    for c in cenas:
        if c["_t0"] > t:
            break
        if c["tipo"] == "topico":
            topico = c
        if c["tipo"] in ("cta", "gancho"):
            topico = None
    if topico is not None and atual is not topico:
        f = fonte("InterDisplay-Bold", 38)
        rot = f"{topico.get('numero', '')}  ·  {topico['texto']}".strip(" ·")
        w = d.textlength(rot, font=f)
        d.text(((W - w) / 2, CENA_Y0 - 70), rot, font=f, fill=P["cinza"])
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(camada)
    DESENHAR[atual["tipo"]](camada, dc, atual, lt, dur, P, atual["_ctx"])
    d_ent, dx_ent, dy_ent, tremor = ENTRADA[atual["tipo"]]
    if d_ent and lt < d_ent:
        e = ease_out(lt / d_ent)
        dx, dy = int(dx_ent * (1 - e)), int(dy_ent * (1 - e))
        if tremor:
            dx += int(12 * math.sin(lt * 70) * (1 - e))
        alfa = camada.getchannel("A").point(lambda a: int(a * e))
        camada.putalpha(alfa)
    else:
        dx = dy = 0
    img.paste(camada, (dx, dy), camada)
    # legenda dinâmica palavra a palavra
    bloco = None
    for i, b in enumerate(blocos):
        ini = b[0][1] - 0.05
        fim = blocos[i + 1][0][1] - 0.05 if i + 1 < len(blocos) else b[-1][2] + 0.6
        fim = min(fim, b[-1][2] + 0.5)
        if ini <= t < fim:
            bloco = b
            break
    if bloco:
        f = fonte("InterDisplay-ExtraBold", 70)
        esp = d.textlength(" ", font=f)
        textos = [x[0] for x in bloco]
        linhas, linha, larg = [], [], 0
        for k, tx in enumerate(textos):
            w = d.textlength(tx, font=f)
            if linha and larg + esp + w > 820:
                linhas.append(linha)
                linha, larg = [], 0
            linha.append(k)
            larg += (esp if larg else 0) + w
        if linha:
            linhas.append(linha)
        y = Y_LEGENDA - (len(linhas) * alt_linha(f)) / 2
        k_ativo = max((k for k, x in enumerate(bloco) if x[1] - 0.03 <= t), default=-1)
        for ln in linhas:
            larg_l = sum(d.textlength(textos[k], font=f) for k in ln) + esp * (len(ln) - 1)
            x = (W - larg_l) / 2
            for k in ln:
                tx = bloco[k][0]
                ativo = k == k_ativo
                d.text((x, y), tx, font=f, fill=P["destaque"] if ativo else P["texto"],
                       stroke_width=7, stroke_fill=(0, 0, 0))
                x += d.textlength(tx, font=f) + esp
            y += alt_linha(f)
    return img


# ---------------------------------------------------------------- áudio

def efeitos_e_mix(audio_in, cenas, dur_video, saida_wav, sr=44100):
    tmp = saida_wav + ".voz.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio_in, "-ac", "1", "-ar", str(sr), tmp], check=True)
    with wave.open(tmp) as wf:
        voz = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    Path(tmp).unlink()
    n = int(dur_video * sr)
    mix = np.zeros(n, np.float32)
    mix[:min(n, len(voz))] = voz[:n]
    rng = np.random.default_rng(7)

    def whoosh():
        k = int(0.22 * sr)
        ruido = rng.standard_normal(k).astype(np.float32)
        ruido = np.convolve(ruido, np.ones(12) / 12, mode="same")
        env = np.sin(np.linspace(0, math.pi, k)) ** 2
        return 0.10 * ruido * env

    def pop():
        k = int(0.09 * sr)
        tt = np.arange(k) / sr
        freq = 900 * np.exp(-tt * 12) + 300
        return 0.16 * np.sin(2 * math.pi * np.cumsum(freq) / sr) * np.exp(-tt * 40)

    for c in cenas[1:]:
        s = whoosh() if c["tipo"] in ("topico", "barra") else pop()
        i = int(max(0, c["_t0"] - 0.05) * sr)
        mix[i:i + len(s)] += s[:max(0, n - i)]
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(saida_wav, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


# ---------------------------------------------------------------- capa e srt

def gerar_capa(caminho, texto, base, P, sub=None):
    img = base.copy()
    d = ImageDraw.Draw(img)
    f, linhas = ajustar(d, texto, "InterDisplay-Black", 170, LARG, 4)
    h = len(linhas) * alt_linha(f) * 0.98
    y = 960 - h / 2  # centro do recorte 3:4 do grid do perfil
    texto_centralizado(d, linhas, f, y, P["texto"], entre=0.98)
    if sub:
        fs = fonte("Inter-SemiBold", 52)
        texto_centralizado(d, [sub], fs, y + h + 40, P["destaque"])
    img.save(caminho)


def fmt_srt(s):
    ms = int(round(s * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def gerar_srt(caminho, blocos):
    with open(caminho, "w", encoding="utf-8") as fh:
        for i, b in enumerate(blocos, 1):
            fh.write(f"{i}\n{fmt_srt(b[0][1])} --> {fmt_srt(b[-1][2])}\n{' '.join(x[0] for x in b)}\n\n")


# ---------------------------------------------------------------- principal

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--roteiro", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--timestamps", required=True)
    ap.add_argument("--saida", help="MP4 de saída")
    ap.add_argument("--capa", help="PNG da capa")
    ap.add_argument("--srt", help="arquivo SRT de legendas")
    ap.add_argument("--handle", default="", help="ex.: @veroconsorcios")
    ap.add_argument("--paleta", help="JSON com cores para sobrepor a paleta neutra")
    ap.add_argument("--quadros", help="tempos em segundos, separados por vírgula, para gerar PNGs de revisão")
    ap.add_argument("--dir-quadros", default=".", help="pasta dos PNGs de revisão")
    ap.add_argument("--sem-efeitos", action="store_true", help="não adiciona os efeitos sonoros de transição")
    a = ap.parse_args()

    P = dict(PALETA_PADRAO)
    if a.paleta:
        P.update({k: tuple(v) for k, v in json.loads(Path(a.paleta).read_text()).items()})
    rot = ler_roteiro(a.roteiro)
    palavras = ler_palavras(a.timestamps)
    dur_audio = duracao_audio(a.audio)
    dur_video = round(dur_audio + 0.35, 2)
    cenas = montar_linha_do_tempo(rot["cenas"], palavras, dur_video)
    for c in cenas:
        if c["tipo"] not in DESENHAR:
            sys.exit(f"ERRO: tipo de cena desconhecido: {c['tipo']}")
        c["_ctx"] = contexto_da_cena(c, palavras)
    blocos = blocos_de_legenda(palavras, rot.get("texto_fala", ""))
    base = base_estatica(P, a.handle, rot.get("aviso_rodape", ""))

    print(f"Áudio {dur_audio:.2f}s · vídeo {dur_video:.2f}s · {len(palavras)} palavras · {len(blocos)} blocos de legenda")
    for n, c in enumerate(cenas, 1):
        print(f"  cena {n:>2} {c['tipo']:<7} {c['_t0']:6.2f}s → {c['_t1']:6.2f}s  \"{c['inicio']}\"")

    if a.quadros:
        Path(a.dir_quadros).mkdir(parents=True, exist_ok=True)
        for t in [float(x) for x in a.quadros.split(",")]:
            p = Path(a.dir_quadros) / f"quadro_{t:06.2f}s.png"
            desenhar_quadro(t, base, cenas, blocos, P, dur_video).save(p)
            print("quadro:", p)
        return
    if a.capa:
        gerar_capa(a.capa, rot.get("capa") or rot.get("titulo", ""), base, P)
        print("capa:", a.capa)
    if a.srt:
        gerar_srt(a.srt, blocos)
        print("srt:", a.srt)
    if not a.saida:
        return

    with tempfile.TemporaryDirectory() as tmp:
        mix = str(Path(tmp) / "mix.wav")
        if a.sem_efeitos:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.audio, "-ac", "1", "-ar", "44100", mix], check=True)
        else:
            efeitos_e_mix(a.audio, cenas, dur_video, mix)
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
               "-r", str(FPS), "-i", "-", "-i", mix, "-map", "0:v", "-map", "1:a",
               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
               "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
               "-movflags", "+faststart", "-t", f"{dur_video:.2f}", a.saida]
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        total = int(math.ceil(dur_video * FPS))
        for k in range(total):
            proc.stdin.write(desenhar_quadro(k / FPS, base, cenas, blocos, P, dur_video).tobytes())
            if k % (FPS * 5) == 0:
                print(f"  {k / FPS:5.1f}s / {dur_video:.1f}s", flush=True)
        proc.stdin.close()
        if proc.wait() != 0:
            sys.exit("ERRO: ffmpeg falhou")
    print("vídeo:", a.saida)


if __name__ == "__main__":
    main()
