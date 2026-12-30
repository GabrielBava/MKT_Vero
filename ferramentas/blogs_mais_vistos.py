#!/usr/bin/env python3
"""Mais vistos e mais comentados dos blogs acompanhados (só o que cada site mostra em público; US$ 0).

Uso: python3 ferramentas/blogs_mais_vistos.py

Sinais usados:
  - visualizações: o blog da ABAC publica o contador de cada post (todo o período e últimos 30 dias);
  - comentários: contagem por post no arquivo inteiro do Magalu e da ABAC (só o número do post, sem nome nem texto de quem comentou);
  - listas "mais vistos/lidos" (Tramontana, Ademicon): só a ordem, sem número.
Números de sites diferentes não se comparam entre si. Mesmas regras do monitor: robots.txt, 1 s entre pedidos, sem contornar bloqueio.
Saída: 06-ciclo/dados-brutos/AAAA-MM-DD_blogs-mais-vistos.json
"""
import collections
import json
import re
from concurrent.futures import ThreadPoolExecutor

import monitor_blogs as m
from bs4 import BeautifulSoup

ABAC, MAGALU = 'https://blog.abac.org.br', 'https://consorciomagalu.com.br'
LISTAS = {'Tramontana': 'https://blog.tramontanaconsorcios.com.br/', 'Ademicon': 'https://www.ademicon.com.br/blog'}


def ler(url):
    r = m.buscar(url)
    r.raise_for_status()
    return r


def item(x, **extra):
    return {'titulo': m.limpa(x['title']['rendered']), 'data': x['date'][:10], 'url': x['link'], **extra}


def vistos(periodo, limite):
    d = ler(f'{ABAC}/wp-json/wordpress-popular-posts/v1/popular-posts?range={periodo}&limit={limite}').json()
    return [item(x, visualizacoes=int(x['pageviews'])) for x in d]


def comentados(base, limite=40):
    c, pagina, total = collections.Counter(), 1, 1
    while pagina <= total:
        r = ler(f'{base}/wp-json/wp/v2/comments?per_page=100&page={pagina}&_fields=post')
        total = int(r.headers.get('X-WP-TotalPages', 1))
        c.update(x['post'] for x in r.json())
        pagina += 1
    ids = [i for i, _ in c.most_common(limite)]
    posts = {x['id']: x for x in ler(f"{base}/wp-json/wp/v2/posts?include={','.join(map(str, ids))}&per_page=100&_fields=id,title,link,date").json()}
    return {'comentarios_lidos': sum(c.values()), 'posts': [item(posts[i], comentarios=c[i]) for i in ids if i in posts]}


def lista(nome):
    s = BeautifulSoup(ler(LISTAS[nome]).text, 'lxml')
    alvo = next(t for t in s.find_all(string=re.compile(r'mais (lid|vist)', re.I)) if t.parent.name not in ('script', 'style')).parent
    links = []
    while alvo is not None and len(links) < 3:
        alvo = alvo.parent
        links = [a for a in alvo.find_all('a', href=True) if len(m.limpa(a.get_text(' '))) > 18] if alvo else []
    return [{'posicao': i, 'titulo': m.limpa(a.get_text(' ')), 'url': m.urljoin(LISTAS[nome], a['href'])} for i, a in enumerate(links[:5], 1)]


def main():
    tarefas = {'abac_todo_periodo': (vistos, 'all', 100), 'abac_30_dias': (vistos, 'last30days', 50),
               'comentados_abac': (comentados, ABAC), 'comentados_magalu': (comentados, MAGALU),
               **{f'lista_{n.lower()}': (lista, n) for n in LISTAS}}
    saida = {'gerado_em': m.HOJE, 'falhas': {}}
    with ThreadPoolExecutor(6) as ex:
        fut = {k: ex.submit(t[0], *t[1:]) for k, t in tarefas.items()}
        for k, f in fut.items():
            try:
                saida[k] = f.result()
            except Exception as e:  # uma fonte fora do ar não derruba as outras
                saida['falhas'][k] = repr(e)[:200]
    arq = m.SAIDA / f'{m.HOJE}_blogs-mais-vistos.json'
    arq.write_text(json.dumps(saida, ensure_ascii=False, indent=1), 'utf-8')
    print(arq, {k: (len(v['posts']) if isinstance(v, dict) and 'posts' in v else len(v)) for k, v in saida.items() if k != 'gerado_em'}, saida['falhas'])


if __name__ == '__main__':
    main()
