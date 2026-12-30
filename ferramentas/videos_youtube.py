#!/usr/bin/env python3
"""Vídeos de consórcio mais vistos do YouTube para o monitor de posts (yt-dlp, sem chave, US$ 0).

Uso: python3 ferramentas/videos_youtube.py [--maximo 60]

Busca as dúvidas do público, junta os vídeos sobre consórcio e lê os números públicos dos mais vistos: views, curtidas,
comentários, data, horário, duração, tags e o começo da descrição. Não baixa vídeo. É uma amostra das buscas, não o canal inteiro.
Saída: 06-ciclo/dados-brutos/AAAA-MM-DD_monitor-youtube_coleta.json
"""
import argparse
import datetime as dt
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo

RAIZ = Path(__file__).resolve().parent.parent
BUSCAS = ['consórcio vale a pena', 'consórcio ou financiamento', 'como funciona consórcio', 'lance consórcio como ser contemplado', 'consórcio de imóveis', 'consórcio de carro',
          'carta de crédito contemplada', 'lance embutido', 'FGTS no consórcio', 'desistir do consórcio dinheiro de volta', 'consórcio como investimento', 'consórcio para empresas', 'consórcio imposto de renda']
TEMA = re.compile(r'cons[oó]rci|consorti|lance|carta de cr[eé]dito|letter of credit|contempla|\bbid', re.I)
# Só a busca vai em português (título original). No detalhe, o yt-dlp lê errado a data e os números abreviados em português ("4,36 mi" virava 436)
PT = ['--extractor-args', 'youtube:lang=pt']


def yt(*args, tempo=60):
    r = subprocess.run(['yt-dlp', '-J', '--no-warnings', *args], capture_output=True, text=True, timeout=tempo)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def tenta(f, x):
    try:
        return f(x)
    except (subprocess.TimeoutExpired, ValueError):
        return None


def detalhe(v):
    d = yt('--skip-download', '--ignore-no-formats-error', f"https://www.youtube.com/watch?v={v['id']}", tempo=45)
    if not d:
        return None
    quando = dt.datetime.fromtimestamp(d['timestamp'], ZoneInfo('America/Sao_Paulo')) if d.get('timestamp') else None
    dia = d.get('upload_date')
    seg = int(v.get('duration') or d.get('duration') or 0) or None
    return {'url': f"https://www.youtube.com/watch?v={d['id']}", 'titulo': v['title'], 'canal': d.get('channel'), 'canal_url': d.get('uploader_url') or d.get('channel_url'), 'inscritos': d.get('channel_follower_count'),
            'data': str(quando.date()) if quando else f'{dia[:4]}-{dia[4:6]}-{dia[6:]}' if dia else None, 'hora': quando.strftime('%H:%M') if quando else None, 'duracao_s': seg,
            'formato': 'Shorts' if '/shorts/' in (v.get('url') or '') else 'Vídeo', 'visualizacoes': d.get('view_count'), 'curtidas': d.get('like_count'), 'comentarios': d.get('comment_count'),
            'tags': (d.get('tags') or [])[:30], 'descricao': (d.get('description') or '')[:600]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--maximo', type=int, default=60)
    a = ap.parse_args()
    achados = {}
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(lambda q: tenta(lambda x: yt(*PT, '--flat-playlist', f'ytsearch25:{x}'), q), BUSCAS):
            for e in (r or {}).get('entries') or []:
                if TEMA.search(e.get('title') or '') and e.get('view_count'):
                    achados[e['id']] = e
        melhores = sorted(achados.values(), key=lambda e: -e['view_count'])[:a.maximo]
        videos = [v for v in ex.map(lambda v: tenta(detalhe, v), melhores) if v]
    saida = RAIZ / f'06-ciclo/dados-brutos/{dt.date.today()}_monitor-youtube_coleta.json'
    saida.write_text(json.dumps({'gerado_em': str(dt.date.today()), 'buscas': BUSCAS, 'encontrados': len(achados), 'videos': videos}, ensure_ascii=False, indent=1), 'utf-8')
    print(saida, f'{len(achados)} encontrados, {len(videos)} de {len(melhores)} lidos')


if __name__ == '__main__':
    main()
