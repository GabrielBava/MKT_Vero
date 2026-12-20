#!/usr/bin/env python3
"""
narrar_elevenlabs.py · Gera a narração de um roteiro com uma voz do ElevenLabs e salva o tempo de cada palavra.

Uso
  python3 ferramentas/narrar_elevenlabs.py \
      --roteiro 03-video/rascunhos/<roteiro>.md \
      --voz qygb11ioNi58ktgX62ge \
      --saida-audio 03-video/rascunhos/midia/<nome>_voz-elevenlabs.mp3 \
      --saida-tempos 03-video/rascunhos/midia/<nome>_timestamps-elevenlabs.json \
      --slug lances-parte1

  O texto falado é o campo "texto_fala" do bloco ```json do roteiro (ou use --texto "...").
  Modelo padrão: eleven_v3 (o mesmo motor expressivo do agente "Consultor Vero Consórcios").
  Sem --estabilidade etc., a API usa os ajustes salvos na voz. No eleven_v3 a estabilidade
  aceita 0.0 (criativo), 0.5 (natural) ou 1.0 (robusto).

Credencial
  A chave do ElevenLabs fica salva como segredo de rede do ambiente para api.elevenlabs.io
  (cabeçalho xi-api-key). O proxy injeta a chave: o script não a vê e manda um valor provisório.
  Fora da nuvem, defina ELEVENLABS_API_KEY.

Saídas
  - áudio MP3 (44,1 kHz, 128 kbps)
  - JSON {"palavras": [{"texto", "inicio", "fim"}], ...} no formato que o video_narrado.py e o
    video_liquid_glass.py leem
  - uma linha em 06-ciclo/dados-brutos/gastos-elevenlabs.csv (caracteres gastos do plano)

Vozes da Vero (2026-12-20): "Gabriel Bavaresco" qygb11ioNi58ktgX62ge (clonada; é a voz do agente
"Consultor Vero Consórcios").
"""
import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
REGISTRO = RAIZ / "06-ciclo" / "dados-brutos" / "gastos-elevenlabs.csv"
API = "https://api.elevenlabs.io/v1/text-to-speech/{voz}/with-timestamps?output_format=mp3_44100_128"


def texto_do_roteiro(caminho):
    txt = Path(caminho).read_text(encoding="utf-8")
    if caminho.endswith(".json"):
        return json.loads(txt)["texto_fala"]
    m = re.search(r"```json\s*(\{.*?\})\s*```", txt, re.S)
    if not m:
        sys.exit(f"ERRO: nenhum bloco ```json em {caminho}")
    return json.loads(m.group(1))["texto_fala"]


def palavras_do_alinhamento(al):
    """Junta o alinhamento por caractere em palavras. O tempo de cada palavra vai da primeira à última
    letra ou dígito: pontuação e espaço carregam a pausa e ficam de fora, para a pausa aparecer como
    intervalo entre palavras."""
    chars = al["characters"]
    ini = al["character_start_times_seconds"]
    fim = al["character_end_times_seconds"]
    palavras, atual, t0, t1 = [], "", None, None

    def fecha():
        if atual and t0 is not None and not re.fullmatch(r"\[[^\]]*\]", atual):
            texto = atual.strip(".,;:!?\"'()…")  # etiquetas do eleven_v3, ex.: [confident], ficam de fora
            if texto:
                palavras.append({"texto": texto, "inicio": round(t0, 3), "fim": round(t1, 3)})

    for c, a, b in zip(chars, ini, fim):
        if c.isspace():
            fecha()
            atual, t0, t1 = "", None, None
            continue
        atual += c
        if c.isalnum():
            if t0 is None:
                t0 = a
            t1 = b
    fecha()
    return palavras


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--roteiro")
    ap.add_argument("--texto")
    ap.add_argument("--voz", required=True)
    ap.add_argument("--modelo", default="eleven_v3")
    ap.add_argument("--idioma", default="pt")
    ap.add_argument("--estabilidade", type=float, help="eleven_v3 aceita só 0.0, 0.5 ou 1.0")
    ap.add_argument("--similaridade", type=float)
    ap.add_argument("--estilo", type=float)
    ap.add_argument("--velocidade", type=float)
    ap.add_argument("--saida-audio", required=True)
    ap.add_argument("--saida-tempos", required=True)
    ap.add_argument("--slug", default="sem-slug")
    a = ap.parse_args()

    texto = a.texto or (texto_do_roteiro(a.roteiro) if a.roteiro else None)
    if not texto:
        sys.exit("ERRO: informe --roteiro ou --texto")
    ajustes = {k: v for k, v in (("stability", a.estabilidade), ("similarity_boost", a.similaridade),
                                 ("style", a.estilo), ("speed", a.velocidade)) if v is not None}
    corpo = {"text": texto, "model_id": a.modelo, "language_code": a.idioma}
    if ajustes:
        corpo["voice_settings"] = ajustes
    req = urllib.request.Request(API.format(voz=a.voz), data=json.dumps(corpo).encode(), method="POST",
                                 headers={"Content-Type": "application/json",
                                          "xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "proxy-injected")})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            resp = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"ERRO HTTP {e.code}: {e.read().decode(errors='replace')[:500]}")

    Path(a.saida_audio).parent.mkdir(parents=True, exist_ok=True)
    Path(a.saida_audio).write_bytes(base64.b64decode(resp["audio_base64"]))
    al = resp.get("alignment") or resp.get("normalized_alignment")
    palavras = palavras_do_alinhamento(al)
    dur = max(p["fim"] for p in palavras) if palavras else 0
    saida = {"fonte": "ElevenLabs text-to-speech/with-timestamps", "voice_id": a.voz, "modelo": a.modelo,
             "voice_settings": corpo.get("voice_settings", "padrão da voz"), "caracteres": len(texto),
             "duracao_fala_s": round(dur, 3), "palavras": palavras,
             "alinhamento_caracteres": al}
    Path(a.saida_tempos).write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")

    novo = not REGISTRO.exists()
    with open(REGISTRO, "a", encoding="utf-8") as f:
        if novo:
            f.write("data,slug,voz,modelo,caracteres,arquivo\n")
        f.write(f"{dt.date.today().isoformat()},{a.slug},{a.voz},{a.modelo},{len(texto)},{a.saida_audio}\n")
    print(json.dumps({"audio": a.saida_audio, "tempos": a.saida_tempos, "palavras": len(palavras),
                      "fala_s": round(dur, 2), "caracteres": len(texto)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
