#!/usr/bin/env python3
"""
video_liquid_glass.py · Reel sem rosto no padrão visual "Liquid Glass V2" da Vero (os mesmos tokens do site):
fundo do hero animado, nav de vidro com o logo e as partes da série, card de vidro que muda de forma a cada cena,
legenda palavra a palavra com a pílula do botão do site e aviso de compliance fixo.

Lê o mesmo roteiro JSON do video_narrado.py (cenas gancho, topico, numero, alerta, barra, cta) e os tempos por
palavra da narração (ElevenLabs, HeyGen ou o formato da agência). O visual fica em
ferramentas/modelos/reels-liquid-glass/ (reel.html + render.js, renderizados pelo Chromium do Playwright).

Uso
  python3 ferramentas/video_liquid_glass.py \
      --roteiro 03-video/rascunhos/<roteiro>.md \
      --audio 03-video/rascunhos/midia/<voz>.mp3 \
      --timestamps 03-video/rascunhos/midia/<tempos>.json \
      --saida 03-video/rascunhos/midia/<nome>.mp4 \
      --capa 03-video/rascunhos/midia/<nome>_capa.jpg \
      --srt 03-video/rascunhos/midia/<nome>.srt \
      --handle @veroconsorcios --ritmo 1.08

  Revisão rápida (só PNGs):  --quadros 0.5,4,9.2 --dir-quadros <pasta>

Campos opcionais do roteiro (além dos do video_narrado.py)
  "serie": "Série Lances · parte 1"      rótulo da série (padrão: o "sub" da cena cta)
  "partes": ["Fixo", "Embutido", "Fidelidade"]   nomes no seletor da nav (padrão: tirados dos tópicos)
  "legenda_trocas": {"vinte por cento": "20%"}   como mostrar números falados por extenso na legenda
  cena topico: "apoio" + "apoio_inicio"  linha extra com 12 meses marcados, quando a fala chega no trecho
  cena alerta: "rotulo" (padrão "Atenção")

--ritmo acelera a voz sem mudar o tom (atempo do ffmpeg) e ajusta todos os tempos. 1.08 = 8% mais rápido.
"""
import argparse
import copy
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from video_narrado import (achar_trecho, contexto_da_cena, duracao_audio, fmt_srt, ler_palavras,  # noqa: E402
                           ler_roteiro, montar_linha_do_tempo, norm, tempo_de_trecho)

MODELO = Path(__file__).resolve().parent / "modelos" / "reels-liquid-glass"
TIPOS = {"gancho", "topico", "numero", "alerta", "barra", "cta"}
NUMERAIS = {"um", "uma", "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze",
            "quinze", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa", "cem",
            "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos", "mil"}


# ---------------------------------------------------------------- áudio

def preparar_voz(audio, ritmo, saida_wav, sr=44100):
    filtros = ["-af", f"atempo={ritmo:.4f}"] if abs(ritmo - 1) > 1e-3 else []
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio, *filtros, "-ac", "1", "-ar", str(sr), saida_wav], check=True)


def sons(sr=44100):
    rng = np.random.default_rng(7)

    def env(k, ataque=0.004, queda=30.0):
        tt = np.arange(k) / sr
        return np.minimum(1, tt / ataque) * np.exp(-tt * queda), tt

    def whoosh():
        k = int(0.32 * sr)
        r = rng.standard_normal(k).astype(np.float32)
        r = np.convolve(r, np.ones(9) / 9, mode="same") - np.convolve(r, np.ones(60) / 60, mode="same")
        e = np.sin(np.linspace(0, math.pi, k)) ** 3
        return 0.11 * r * e

    def pop():
        k = int(0.11 * sr)
        e, tt = env(k, queda=34)
        f = 620 * np.exp(-tt * 18) + 240
        return 0.12 * np.sin(2 * math.pi * np.cumsum(f) / sr) * e

    def tick():
        k = int(0.045 * sr)
        e, tt = env(k, 0.001, 95)
        return 0.055 * (np.sin(2 * math.pi * 2350 * tt) + 0.4 * np.sin(2 * math.pi * 4700 * tt)) * e

    def chime():
        k = int(0.55 * sr)
        e, tt = env(k, 0.005, 7)
        return 0.045 * (np.sin(2 * math.pi * 880 * tt) + 0.6 * np.sin(2 * math.pi * 1318.5 * tt)) * e

    def clique():
        k = int(0.03 * sr)
        e, _ = env(k, 0.0005, 160)
        r = rng.standard_normal(k).astype(np.float32)
        return 0.09 * (r - np.convolve(r, np.ones(6) / 6, mode="same")) * e

    return {"whoosh": whoosh, "pop": pop, "tick": tick, "chime": chime, "clique": clique}


def mixar(voz_wav, eventos, dur_video, saida_wav, sr=44100):
    with wave.open(voz_wav) as wf:
        voz = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    n = int(dur_video * sr)
    mix = np.zeros(n, np.float32)
    mix[:min(n, len(voz))] = voz[:n]
    gerar = sons(sr)
    for t, nome in eventos:
        s = gerar[nome]()
        i = int(max(0.0, t) * sr)
        if i < n:
            mix[i:i + len(s)] += s[:n - i]
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(saida_wav, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


# ---------------------------------------------------------------- legenda

def itens_de_fala(texto_fala, palavras, trocas):
    """Junta tokens do texto (com pontuação) e tempos; aplica as trocas de números por extenso."""
    tokens = texto_fala.split()
    if not (len(tokens) == len(palavras) and all(norm(a) == norm(b[0]) for a, b in zip(tokens, palavras))):
        print("aviso: texto_fala e timestamps não batem palavra a palavra; legenda sem pontuação")
        tokens = [p[0] for p in palavras]
    regras = sorted(((k.split(), v) for k, v in (trocas or {}).items()), key=lambda r: -len(r[0]))
    out, i = [], 0
    while i < len(tokens):
        for alvo, novo in regras:
            n = len(alvo)
            if [norm(x) for x in tokens[i:i + n]] == [norm(x) for x in alvo]:
                pont = re.search(r"[.,;:!?…]*$", tokens[i + n - 1]).group(0)
                out.append((novo + pont, palavras[i][1], palavras[i + n - 1][2]))
                i += n
                break
        else:
            out.append((tokens[i], palavras[i][1], palavras[i][2]))
            i += 1
    return out


def blocos_de_legenda(itens, max_pal=4, max_chars=24, pausa=0.35):
    frases, atual = [], []
    for k, (tok, a, b) in enumerate(itens):
        atual.append((tok, a, b))
        prox = itens[k + 1][1] if k + 1 < len(itens) else None
        if tok[-1] in ".,!?;:" or prox is None or prox - b > pausa:
            frases.append(atual)
            atual = []
    blocos = []
    for f in frases:
        n = math.ceil(len(f) / max_pal)
        while True:
            tam = [len(f) // n + (1 if k < len(f) % n else 0) for k in range(n)]
            partes, i = [], 0
            for t in tam:
                partes.append(f[i:i + t])
                i += t
            if n >= len(f) or max(len(" ".join(x[0] for x in p)) for p in partes) <= max_chars:
                break
            n += 1
        blocos.extend(partes)
    limpa = lambda s: re.sub(r"[.,;:]+$", "", s)  # legenda sem ponto final; mantém ? e !
    return [{"p": [{"t": limpa(x[0]), "i": round(x[1], 3), "f": round(x[2], 3)} for x in b]} for b in blocos]


def gerar_srt(caminho, blocos):
    with open(caminho, "w", encoding="utf-8") as fh:
        for i, b in enumerate(blocos, 1):
            fh.write(f"{i}\n{fmt_srt(b['p'][0]['i'])} --> {fmt_srt(b['p'][-1]['f'])}\n{' '.join(w['t'] for w in b['p'])}\n\n")


# ---------------------------------------------------------------- dados para o modelo

def primeiro_numeral(c, palavras):
    for i in range(c["_idx"], c["_idx_fim"]):
        w = norm(palavras[i][0])
        if w in NUMERAIS or re.search(r"\d", w):
            return palavras[i][1] - c["_t0"]
    return 0.15


def montar_dados(rot, cenas, palavras, itens, dur_video, fps, handle):
    topicos = [c for c in cenas if c["tipo"] == "topico"]
    partes = rot.get("partes")
    if not partes:
        ws = [c["texto"].lower().split() for c in topicos]
        corta = len(ws) > 1 and all(len(w) > 1 and w[0] == ws[0][0] for w in ws)
        partes = [" ".join(w[1:] if corta else w).capitalize() for w in ws]
    cta = next((c for c in cenas if c["tipo"] == "cta"), {})
    serie = rot.get("serie") or re.sub(r",\s*", " · ", cta.get("sub", "")) or rot.get("titulo", "")

    out, parte, titulo_parte, eventos = [], 0, "", []
    for k, c in enumerate(cenas):
        ctx, x = c["_ctx"], {}
        if c["tipo"] == "topico":
            n = int(str(c.get("numero", "0/0")).split("/")[0] or 0)
            tot = str(c.get("numero", "0/0")).split("/")[-1]
            parte = n
            w = c["texto"].lower().split()
            titulo_parte = (w[0].capitalize() + " " + " ".join(w[1:])).strip()
            x["rotulo_parte"] = f"Tipo {n} de {tot}" if n else ""
            if c.get("apoio"):
                x["apoio_t"] = round(tempo_de_trecho(c, palavras, c.get("apoio_inicio"), 0.6), 3)
                eventos.append((c["_t0"] + x["apoio_t"], "tick"))
        elif c["tipo"] in ("gancho", "cta"):
            parte = 0
        if c["tipo"] in ("numero", "barra"):
            x["titulo_parte"] = titulo_parte
        if c["tipo"] == "gancho":
            x["destaque_t"] = round(ctx.get("t_destaque", 2.0), 3)
            lim = max(0.6, x["destaque_t"] - 0.25)
            x["chips_t"] = [round(min(v, lim - (2 - j) * 0.12), 3) for j, v in enumerate((0.8, 1.0, 1.2))]
            x["h1_t"] = [-0.6, 0.12, 0.4]  # o número já aparece nítido no 1º quadro
            eventos += [(c["_t0"] + v, "tick") for v in x["chips_t"]] + [(c["_t0"] + x["destaque_t"], "pop")]
        if c["tipo"] == "numero":
            x["conta_t"] = round(max(0.0, primeiro_numeral(c, palavras) - 0.12), 3)
            eventos.append((c["_t0"] + x["conta_t"], "tick"))
        if c["tipo"] == "barra":
            x["divisao_t"] = round(ctx["t_divisao"], 3)
            x["resto_t"] = round(ctx["t_resto"], 3)
            eventos += [(c["_t0"] + x["divisao_t"], "tick"), (c["_t0"] + x["resto_t"], "chime")]
        if c["tipo"] == "cta":
            x["toque_t"] = 1.1
            eventos.append((c["_t0"] + 1.1, "clique"))
        if k > 0:
            eventos.append((c["_t0"] - 0.06, "whoosh" if c["tipo"] == "topico" else "pop"))
        limpo = {kk: v for kk, v in c.items() if not kk.startswith("_")}
        if c["tipo"] == "numero":
            m = re.search(r"\d+", str(c.get("valor", "")))
            limpo["pct"] = int(m.group(0)) if m else 0
        limpo.update({"t0": round(c["_t0"], 3), "t1": round(c["_t1"], 3), "parte": parte, "_x": x})
        out.append(limpo)

    dados = {"duracao": round(dur_video, 3), "fps": fps, "handle": handle, "serie": serie, "partes": partes,
             "aviso": rot.get("aviso_rodape", ""), "capa": rot.get("capa") or rot.get("titulo", ""),
             "cenas": out, "legendas": blocos_de_legenda(itens)}
    return dados, sorted(eventos)


def node_render(dados_json, *extra):
    if not shutil.which("node"):
        sys.exit("ERRO: Node.js não encontrado (o render usa o Playwright do Node)")
    r = subprocess.run(["node", str(MODELO / "render.js"), "--dados", dados_json, *extra])
    if r.returncode != 0:
        sys.exit("ERRO: o render.js falhou")


# ---------------------------------------------------------------- principal

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--roteiro", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--timestamps", required=True)
    ap.add_argument("--saida", help="MP4 final")
    ap.add_argument("--capa", help="PNG da capa (1080x1920)")
    ap.add_argument("--srt", help="legendas em SRT")
    ap.add_argument("--handle", default="@veroconsorcios")
    ap.add_argument("--ritmo", type=float, default=1.0, help="acelera a voz (ex.: 1.08) sem mudar o tom")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--workers", type=int, default=3, help="navegadores renderizando em paralelo")
    ap.add_argument("--quadros", help="tempos (s) separados por vírgula: só gera PNGs de revisão")
    ap.add_argument("--dir-quadros", default=".")
    ap.add_argument("--sem-efeitos", action="store_true", help="sem os efeitos sonoros das transições")
    ap.add_argument("--salvar-dados", help="guarda o JSON entregue ao modelo (para depurar)")
    a = ap.parse_args()

    rot = ler_roteiro(a.roteiro)
    for c in rot["cenas"]:
        if c["tipo"] not in TIPOS:
            sys.exit(f"ERRO: tipo de cena desconhecido: {c['tipo']}")

    with tempfile.TemporaryDirectory() as tmp:
        voz = str(Path(tmp) / "voz.wav")
        preparar_voz(a.audio, a.ritmo, voz)
        palavras = [(w, i / a.ritmo, f / a.ritmo) for w, i, f in ler_palavras(a.timestamps)]
        dur_audio = duracao_audio(voz)
        dur_video = round(dur_audio + 0.5, 2)
        cenas = montar_linha_do_tempo(copy.deepcopy(rot["cenas"]), palavras, dur_video)
        for c in cenas:
            c["_ctx"] = contexto_da_cena(c, palavras)
        itens = itens_de_fala(rot.get("texto_fala", ""), palavras, rot.get("legenda_trocas"))
        dados, eventos = montar_dados(rot, cenas, palavras, itens, dur_video, a.fps, a.handle)
        dj = str(Path(tmp) / "dados.json")
        Path(dj).write_text(json.dumps(dados, ensure_ascii=False), encoding="utf-8")
        if a.salvar_dados:
            Path(a.salvar_dados).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(dj, a.salvar_dados)

        print(f"Voz {dur_audio:.2f}s (ritmo {a.ritmo}) · vídeo {dur_video:.2f}s · {len(palavras)} palavras · "
              f"{len(dados['legendas'])} blocos de legenda · partes {dados['partes']}")
        for n, c in enumerate(dados["cenas"], 1):
            print(f"  cena {n:>2} {c['tipo']:<7} {c['t0']:6.2f}s → {c['t1']:6.2f}s  parte {c['parte']}  \"{c['inicio']}\"")

        if a.quadros:
            node_render(dj, "--quadros", a.quadros, "--dir", a.dir_quadros)
            return
        if a.capa:
            if a.capa.lower().endswith((".jpg", ".jpeg")):  # JPEG: arquivo 8x menor que o PNG (o grão comprime mal)
                from PIL import Image
                png = str(Path(tmp) / "capa.png")
                node_render(dj, "--capa", png)
                Image.open(png).convert("RGB").save(a.capa, quality=92, subsampling=0, optimize=True)
                print("capa:", a.capa)
            else:
                node_render(dj, "--capa", a.capa)
        if a.srt:
            gerar_srt(a.srt, dados["legendas"])
            print("srt:", a.srt)
        if not a.saida:
            return
        mudo = str(Path(tmp) / "mudo.mp4")
        node_render(dj, "--saida", mudo, "--workers", str(a.workers), "--fps", str(a.fps))
        mix = str(Path(tmp) / "mix.wav")
        mixar(voz, [] if a.sem_efeitos else eventos, dur_video, mix)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mudo, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", "-t", f"{dur_video:.2f}", a.saida], check=True)
    print("vídeo:", a.saida)


if __name__ == "__main__":
    main()
