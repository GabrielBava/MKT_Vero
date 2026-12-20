#!/usr/bin/env python3
"""
decupar_video.py · decupa um reel, short ou vídeo para a engenharia reversa.

Gera, a partir de um arquivo ou link direto de vídeo:
  - ficha técnica (duração, resolução, fps, se tem áudio)
  - cortes de cena com timestamp (detecção automática), cortes por minuto e duração média de plano
  - frames do gancho (0 a 3 s, a cada 0,5 s), frames de 1 em 1 s até 60 s e frames logo após cada corte
  - mosaicos: mosaico_gancho.jpg (0 a 3 s, 4 quadros por segundo) e mosaico_NN.jpg
    (1 quadro por segundo, 30 s por mosaico, leitura da esquerda para a direita, de cima para baixo)
  - transcrição com timestamps por palavra (faster-whisper, local, sem custo)
  - gancho falado (palavras ditas antes de 3,0 s), tempo até a primeira palavra e palavras por segundo
  - decupagem.json e decupagem.md na pasta de saída

Uso
  python3 ferramentas/decupar_video.py "<videoUrl do dataset do Apify>" --id conta_shortcode
  python3 ferramentas/decupar_video.py video.mp4 --id teste --modelo small
  python3 ferramentas/decupar_video.py "https://www.youtube.com/shorts/XXXX" --id canal_xxxx

Observações
  - Link de PÁGINA do Instagram (instagram.com/reel/...) não é vídeo: use o campo videoUrl
    que o Apify devolve (link do CDN, expira em algumas horas: decupe logo após coletar).
  - A mídia fica em 06-ciclo/dados-brutos/midia/ (ignorada pelo git). É material de estudo:
    não republique vídeos de terceiros.
  - Modelos do whisper: tiny (rápido, pior), base, small (padrão, bom em português), medium (lento).
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MIDIA = os.path.join(RAIZ, "06-ciclo", "dados-brutos", "midia")


def roda(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def baixa(fonte, destino):
    if os.path.exists(fonte):
        shutil.copy(fonte, destino)
        return
    if re.search(r"instagram\.com/(reel|p|tv)/", fonte):
        sys.exit("[ERRO] Isso é o link da página do Instagram, não do vídeo. Use o campo videoUrl do dataset do Apify.")
    if "youtube.com" in fonte or "youtu.be" in fonte:
        r = roda([sys.executable, "-m", "yt_dlp", "-f", "best[height<=720][ext=mp4]/best[ext=mp4]/best",
                  "-o", destino, "--no-playlist", "--quiet", fonte])
        if r.returncode != 0 or not os.path.exists(destino):
            sys.exit(f"[ERRO] yt-dlp não conseguiu baixar: {r.stderr[-400:]}")
        return
    req = urllib.request.Request(fonte, headers={"Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=120) as r, open(destino, "wb") as f:
        shutil.copyfileobj(r, f)


def sonda(video):
    r = roda(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", "-show_format", video])
    info = json.loads(r.stdout or "{}")
    v = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), {})
    tem_audio = any(s.get("codec_type") == "audio" for s in info.get("streams", []))
    fps = v.get("avg_frame_rate", "0/1")
    try:
        n, d = fps.split("/")
        fps = round(float(n) / float(d), 2) if float(d) else None
    except ValueError:
        fps = None
    return {"duracao_s": round(float(info.get("format", {}).get("duration", 0)), 2),
            "largura": v.get("width"), "altura": v.get("height"), "fps": fps, "tem_audio": tem_audio}


def cortes(video, limiar):
    r = roda(["ffmpeg", "-hide_banner", "-i", video, "-filter:v", f"select='gt(scene,{limiar})',showinfo",
              "-f", "null", "-"])
    return [round(float(t), 2) for t in re.findall(r"pts_time:([0-9.]+)", r.stderr)]


def frames(video, pasta, dur, lista_cortes):
    os.makedirs(pasta, exist_ok=True)
    marcas = [x / 2 for x in range(0, 7)]                       # 0 a 3 s, a cada 0,5 s
    marcas += list(range(4, int(min(dur, 60)) + 1))             # 1 em 1 s até 60 s
    marcas += list(range(62, int(min(dur, 180)) + 1, 2))        # 2 em 2 s até 3 min
    marcas += [c + 0.15 for c in lista_cortes]                  # logo após cada corte
    marcas = sorted({round(m, 1) for m in marcas if m < dur})[:90]
    saidas = []
    for t in marcas:
        arq = os.path.join(pasta, f"t{t:06.1f}.jpg")
        roda(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t), "-i", video,
              "-frames:v", "1", "-vf", "scale=360:-2", "-q:v", "4", arq])
        if os.path.exists(arq):
            saidas.append(os.path.relpath(arq, RAIZ))
    return saidas


def mosaicos(video, pasta, dur):
    gancho = os.path.join(pasta, "mosaico_gancho.jpg")
    roda(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-t", "3", "-i", video,
          "-vf", "fps=4,scale=240:-2,tile=4x3", "-frames:v", "1", "-q:v", "4", gancho])
    roda(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", video,
          "-vf", "fps=1,scale=200:-2,tile=6x5", "-q:v", "4", os.path.join(pasta, "mosaico_%02d.jpg")])
    return sorted(os.path.relpath(os.path.join(pasta, f), RAIZ) for f in os.listdir(pasta) if f.startswith("mosaico"))


def transcreve(video, pasta, modelo, idioma):
    wav = os.path.join(pasta, "audio.wav")
    roda(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
    if not os.path.exists(wav):
        return None
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return {"erro": "faster-whisper não instalado (pip install faster-whisper)"}
    import wave
    import numpy as np
    with wave.open(wav, "rb") as w:  # lê o PCM 16 kHz direto (evita incompatibilidades do PyAV)
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    segs, info = m.transcribe(audio, language=idioma, word_timestamps=True, vad_filter=True)
    segmentos, palavras = [], []
    for s in segs:
        segmentos.append({"ini": round(s.start, 2), "fim": round(s.end, 2), "texto": s.text.strip()})
        for w in (s.words or []):
            palavras.append({"ini": round(w.start, 2), "fim": round(w.end, 2), "p": w.word.strip()})
    return {"idioma": info.language, "segmentos": segmentos, "palavras": palavras}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fonte", help="arquivo local, videoUrl do CDN ou link do YouTube")
    ap.add_argument("--id", required=True, help="identificador curto: conta_shortcode")
    ap.add_argument("--saida", help="pasta de saída (padrão 06-ciclo/dados-brutos/midia/<id>)")
    ap.add_argument("--modelo", default="small")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--limiar-corte", type=float, default=0.3)
    ap.add_argument("--sem-transcricao", action="store_true")
    a = ap.parse_args()

    pasta = a.saida or os.path.join(MIDIA, re.sub(r"[^a-zA-Z0-9_-]", "-", a.id))
    os.makedirs(pasta, exist_ok=True)
    video = os.path.join(pasta, "video.mp4")
    if not os.path.exists(video):
        baixa(a.fonte, video)

    ficha = sonda(video)
    dur = ficha["duracao_s"] or 0
    lc = cortes(video, a.limiar_corte)
    planos = [b - a_ for a_, b in zip([0.0] + lc, lc + [dur]) if b > a_]
    edicao = {"cortes": lc, "n_cortes": len(lc),
              "cortes_por_minuto": round(len(lc) / (dur / 60), 1) if dur else None,
              "duracao_media_plano_s": round(sum(planos) / len(planos), 2) if planos else None,
              "cortes_nos_3s": len([c for c in lc if c < 3])}
    lista_frames = frames(video, os.path.join(pasta, "frames"), dur, lc)
    lista_mos = mosaicos(video, pasta, dur)

    fala = None
    if ficha["tem_audio"] and not a.sem_transcricao:
        fala = transcreve(video, pasta, a.modelo, a.idioma)
    falados = {}
    if fala and fala.get("palavras"):
        p = fala["palavras"]
        tempo_fala = sum(w["fim"] - w["ini"] for w in p) or 1
        falados = {"gancho_falado_0a3s": " ".join(w["p"] for w in p if w["ini"] < 3.0),
                   "tempo_ate_primeira_palavra_s": p[0]["ini"],
                   "palavras_total": len(p),
                   "palavras_por_segundo_de_fala": round(len(p) / tempo_fala, 2),
                   "fala_cobre_pct_do_video": round(100 * tempo_fala / dur, 1) if dur else None}

    resultado = {"id": a.id, "fonte": a.fonte if not os.path.exists(a.fonte) else os.path.basename(a.fonte),
                 "ficha": ficha, "edicao": edicao, "fala": falados,
                 "transcricao": (fala or {}).get("segmentos"), "frames": lista_frames, "mosaicos": lista_mos}
    with open(os.path.join(pasta, "decupagem.json"), "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=1)

    md = [f"# Decupagem técnica · {a.id}", "",
          f"- Duração: {ficha['duracao_s']} s · {ficha['largura']}x{ficha['altura']} · {ficha['fps']} fps · áudio: {'sim' if ficha['tem_audio'] else 'não'}",
          f"- Cortes: {edicao['n_cortes']} ({edicao['cortes_por_minuto']}/min) · plano médio: {edicao['duracao_media_plano_s']} s · cortes nos 3 primeiros s: {edicao['cortes_nos_3s']}",
          f"- Timestamps dos cortes: {', '.join(str(c) for c in lc) or 'nenhum detectado'}"]
    if falados:
        md += [f"- Gancho falado (0 a 3 s): \"{falados['gancho_falado_0a3s']}\"",
               f"- Primeira palavra em {falados['tempo_ate_primeira_palavra_s']} s · {falados['palavras_por_segundo_de_fala']} palavras/s · fala cobre {falados['fala_cobre_pct_do_video']}% do vídeo"]
    elif ficha["tem_audio"] and not a.sem_transcricao:
        md.append("- Fala: nenhuma fala detectada (vídeo só com música ou texto na tela?)")
    md += ["", "## Transcrição com tempo", ""]
    md += [f"- [{s['ini']:.1f}–{s['fim']:.1f}] {s['texto']}" for s in (fala or {}).get("segmentos") or []] or ["_sem fala_"]
    md += ["", "## Imagens para leitura visual", "",
           "- Mosaico do gancho (0 a 3 s, 4 quadros/s, esquerda→direita, cima→baixo): " + next((m for m in lista_mos if "gancho" in m), "—"),
           "- Mosaicos de 1 quadro/s (30 s cada): " + ", ".join(m for m in lista_mos if "gancho" not in m),
           f"- Frames individuais: {len(lista_frames)} em {os.path.relpath(os.path.join(pasta, 'frames'), RAIZ)}/ (nome = segundo)"]
    with open(os.path.join(pasta, "decupagem.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(json.dumps({"pasta": os.path.relpath(pasta, RAIZ), "duracao_s": dur, "cortes": len(lc),
                      "frames": len(lista_frames), "mosaicos": len(lista_mos),
                      "gancho_falado": falados.get("gancho_falado_0a3s")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
