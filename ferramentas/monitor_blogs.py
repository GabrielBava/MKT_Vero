#!/usr/bin/env python3
"""Monitor de blogs: coleta pública dos blogs de referência (sem Apify, sem login) e resumo editorial.

Uso:
  python3 ferramentas/monitor_blogs.py coletar                     # todos os blogs de ferramentas/monitor-blogs/fontes.json
  python3 ferramentas/monitor_blogs.py coletar --fonte abac,inter  # só alguns blogs (parte do nome); junta com a coleta do dia
  python3 ferramentas/monitor_blogs.py coletar --limite 30         # posts por blog (padrão 30)
  python3 ferramentas/monitor_blogs.py resumir                     # resumo da última coleta (temas, momento, lacunas, imagens)
  python3 ferramentas/monitor_blogs.py classificar                 # refaz tema e frente depois de ajustar temas.json
  python3 ferramentas/monitor_blogs.py novos                       # o que é novo na última coleta em relação à anterior

Como coleta (educada):
  1. respeita o robots.txt de cada site, espera 1 s entre os pedidos ao mesmo endereço e não contorna bloqueio contra robôs;
  2. usa o caminho mais leve que o site oferece: API do WordPress, RSS, sitemap ou a página do blog;
  3. guarda só os dados de cada post: título, descrição, data, capa (endereço e tamanho), imagens, categorias e tags,
     comentários (quando o site mostra), subtítulos, tamanho do texto, FAQ, chamadas para ação, tema e frente;
  4. o texto completo fica só na pasta local fora do git (06-ciclo/dados-brutos/midia/blogs), para estudo interno.
     Não republicar: conteúdo de terceiros é referência, nunca cópia.

Saída: 06-ciclo/dados-brutos/AAAA-MM-DD_monitor-blogs_coleta.json e ..._resumo.json
"""
import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import html
import json
import re
import statistics as st
import sys
import threading
import time
import unicodedata
from pathlib import Path
from urllib import robotparser
from urllib.parse import parse_qsl, urlencode, urljoin, urlparse, urlunparse

import requests
from bs4 import BeautifulSoup
from PIL import ImageFile

RAIZ = Path(__file__).resolve().parent.parent
PASTA_CFG = Path(__file__).resolve().parent / 'monitor-blogs'
SAIDA = RAIZ / '06-ciclo' / 'dados-brutos'
TEXTOS = SAIDA / 'midia' / 'blogs'
UA = 'Mozilla/5.0 (compatible; MonitorDeBlogs/1.0; leitura de conteudo publico)'
PAUSA = 1.0
HOJE = dt.date.today().isoformat()


# ---------------------------------------------------------------- acesso educado
class Site:
    """Sessão por endereço: robots.txt, pausa entre pedidos e trava (várias fontes podem usar a mesma CDN)."""

    _cache = {}
    _travas = collections.defaultdict(threading.Lock)
    _trava_cache = threading.Lock()

    @classmethod
    def de(cls, url):
        origem = '{0.scheme}://{0.netloc}'.format(urlparse(url))
        with cls._trava_cache:
            trava = cls._travas[origem]
        with trava:  # um site lento não segura a leitura dos outros
            if origem not in cls._cache:
                cls._cache[origem] = cls(origem)
            return cls._cache[origem]

    def __init__(self, origem):
        self.origem = origem
        self.s = requests.Session()
        self.s.headers.update({'User-Agent': UA, 'Accept-Language': 'pt-BR,pt;q=0.9'})
        self.trava = threading.Lock()
        self.ultimo = 0.0
        self.robots = robotparser.RobotFileParser()
        self.mapas = []
        try:
            r = self.s.get(origem + '/robots.txt', timeout=15)
            txt = r.text if r.status_code == 200 and '<html' not in r.text[:300].lower() else ''
        except requests.RequestException:
            txt = ''
        self.robots.parse(txt.splitlines())
        self.mapas = [l.split(':', 1)[1].strip() for l in txt.splitlines() if l.lower().startswith('sitemap:')]

    def permitido(self, url):
        return self.robots.can_fetch(UA, url)

    def get(self, url, **kw):
        if not self.permitido(url):
            raise PermissionError('o robots.txt do site não permite')
        with self.trava:
            espera = self.ultimo + PAUSA - time.time()
            if espera > 0:
                time.sleep(espera)
            try:
                return self.s.get(url, timeout=kw.pop('timeout', 25), **kw)
            finally:
                self.ultimo = time.time()


def buscar(url, **kw):
    return Site.de(url).get(url, **kw)


# ---------------------------------------------------------------- utilidades
def limpa(t):
    t = html.unescape(BeautifulSoup(t or '', 'lxml').get_text(' ')) if t and '<' in t else html.unescape(t or '')
    return re.sub(r'\s+', ' ', t).strip()


def simples(t):
    t = unicodedata.normalize('NFD', (t or '').lower())
    return ''.join(c for c in t if unicodedata.category(c) != 'Mn')


def canonica(u):
    p = urlparse(u)
    q = [(k, v) for k, v in parse_qsl(p.query) if not k.startswith('utm_') and k not in ('fbclid', 'gclid', 'internalTraffic')]
    return urlunparse((p.scheme, p.netloc.lower(), p.path.rstrip('/') or '/', '', urlencode(q), ''))


def data_iso(v):
    if not v:
        return None
    v = str(v).strip()
    try:
        return dt.datetime.fromisoformat(v.replace('Z', '+00:00')).date().isoformat()
    except ValueError:
        pass
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(v).date().isoformat()
    except (TypeError, ValueError):
        pass
    m = re.search(r'(\d{1,2})[/.](\d{1,2})[/.](20\d{2})', v)
    if m:
        return f'{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}'
    m = re.search(r'(20\d{2})-(\d{2})-(\d{2})', v)
    return m[0] if m else None


MESES = {m: i for i, m in enumerate(['janeiro', 'fevereiro', 'marco', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro'], 1)}


def data_no_texto(t):
    n = re.search(r'(?:publicad|postad|atualizad)\w*[^0-9]{0,20}(\d{1,2})/(\d{1,2})/(20\d{2})', simples(t))
    if n:
        return f'{n[3]}-{int(n[2]):02d}-{int(n[1]):02d}'
    m = re.search(r'(\d{1,2})o? de ([a-z]+)(?: de)? (20\d{2})', simples(t))
    if m and m[2] in MESES:
        return f'{m[3]}-{MESES[m[2]]:02d}-{int(m[1]):02d}'
    return None


# ---------------------------------------------------------------- achar os posts
def via_wordpress(fonte, limite):
    p = urlparse(fonte['url'])
    origem = f'{p.scheme}://{p.netloc}'
    bases = list(dict.fromkeys([origem, origem + p.path.rstrip('/')]))
    for base in bases:
        filtro = ''
        try:
            if fonte.get('categoria_wp'):
                c = buscar(f"{base}/wp-json/wp/v2/categories?slug={fonte['categoria_wp']}")
                cj = c.json() if c.status_code == 200 else []
                if not (isinstance(cj, list) and cj):
                    continue
                filtro = f"&categories={cj[0]['id']}"
            r = buscar(f'{base}/wp-json/wp/v2/posts?per_page={min(limite, 100)}&orderby=date&order=desc{filtro}&_embed=wp:featuredmedia,wp:term')
            if r.status_code != 200 or 'json' not in r.headers.get('content-type', ''):
                continue
            dados = r.json()
        except (requests.RequestException, ValueError, PermissionError):
            continue
        if isinstance(dados, list) and dados and isinstance(dados[0], dict) and dados[0].get('link'):
            total = int(r.headers.get('X-WP-Total') or 0) or None
            coment = {}
            try:
                ids = ','.join(str(x['id']) for x in dados)
                rc = buscar(f'{base}/wp-json/wp/v2/comments?per_page=100&post={ids}&_fields=id,post')
                if rc.status_code == 200:
                    coment = collections.Counter(c['post'] for c in rc.json())
                    coment = {x['id']: coment.get(x['id'], 0) for x in dados}
            except (requests.RequestException, ValueError, PermissionError):
                coment = {}
            return [de_wordpress(x, coment) for x in dados], total
    return None, None


def de_wordpress(x, coment):
    emb = x.get('_embedded') or {}
    midia = (emb.get('wp:featuredmedia') or [{}])[0] or {}
    det = midia.get('media_details') or {}
    termos = [t for g in (emb.get('wp:term') or []) for t in (g or []) if isinstance(t, dict)]
    yo = x.get('yoast_head_json') or {}
    og = (yo.get('og_image') or [{}])[0] if yo.get('og_image') else {}
    capa = {'url': midia.get('source_url') or og.get('url'), 'largura': det.get('width') or og.get('width'),
            'altura': det.get('height') or og.get('height')}
    return {
        'url': canonica(x['link']), 'titulo': limpa((x.get('title') or {}).get('rendered')),
        'seo_titulo': limpa(yo.get('title')) or None,
        'descricao': limpa(yo.get('description')) or limpa((x.get('excerpt') or {}).get('rendered')) or None,
        'data': data_iso(x.get('date')), 'hora': (x.get('date') or '')[11:16] or None, 'atualizado': data_iso(x.get('modified')),
        'categorias': [limpa(t['name']) for t in termos if t.get('taxonomy') == 'category'],
        'tags': [limpa(t['name']) for t in termos if t.get('taxonomy') == 'post_tag'],
        'capa': capa if capa['url'] else None, 'comentarios': coment.get(x.get('id')),
        '_html': (x.get('content') or {}).get('rendered') or '', 'via': 'wordpress',
    }


def acha_feeds(fonte, soup):
    base = fonte['url']
    achados = []
    if soup:
        for l in soup.find_all('link', rel=lambda v: v and 'alternate' in v):
            if re.search(r'rss|atom', l.get('type', ''), re.I) and l.get('href'):
                h = urljoin(base, l['href'])
                if not re.search(r'comment|coment', h):
                    achados.append(h)
    origem = '{0.scheme}://{0.netloc}'.format(urlparse(base))
    palpites = [base.rstrip('/') + s for s in ('/feed/', '/rss.xml', '/feed.xml')] + [origem + s for s in ('/feed/', '/blog/feed/', '/rss.xml')]
    return list(dict.fromkeys(achados + palpites))


def via_feed(fonte, soup, limite):
    for f in acha_feeds(fonte, soup)[:6]:
        try:
            r = buscar(f)
        except (requests.RequestException, PermissionError):
            continue
        if r.status_code != 200 or not re.search(r'<(rss|feed|rdf)', r.text[:2000], re.I):
            continue
        x = BeautifulSoup(r.content, 'xml')
        itens = x.find_all('item') or x.find_all('entry')
        posts = []
        for it in itens[:limite]:
            link = it.find('link')
            url = (link.get('href') if link and link.get('href') else (link.get_text(strip=True) if link else None))
            if not url:
                continue
            corpo = it.find('encoded') or it.find('content')
            desc = it.find('description') or it.find('summary')
            midia = it.find('content', attrs={'medium': 'image'}) or it.find('thumbnail') or it.find('enclosure')
            posts.append({
                'url': canonica(urljoin(f, url)), 'titulo': limpa(it.title.get_text() if it.title else ''),
                'descricao': limpa(desc.get_text())[:400] if desc else None,
                'data': data_iso((it.find('pubDate') or it.find('published') or it.find('date') or it.find('updated') or x.new_tag('x')).get_text()),
                'categorias': [limpa(c.get('term') or c.get_text()) for c in it.find_all('category')], 'tags': [],
                'capa': {'url': midia.get('url')} if midia is not None and midia.get('url') else None,
                'comentarios': int(c.get_text()) if (c := it.find('comments', attrs={})) and c.get_text(strip=True).isdigit() else None,
                '_html': corpo.get_text() if corpo else '', 'via': 'rss',
            })
        if posts:
            return posts, f
    return [], None


LIXO_URL = re.compile(r'/(categoria|category|tag|tags|autor|author|page|pagina|feed|wp-json|busca|search|sobre|contato|politica|termos|privacidade)(/|$)|\.(jpg|jpeg|png|webp|pdf|xml|css|js)$', re.I)


def eh_post(u, fonte):
    p, f = urlparse(u), urlparse(fonte['url'])
    if p.netloc.replace('www.', '') != f.netloc.replace('www.', ''):
        return False
    base = f.path.rstrip('/')
    cam = p.path.rstrip('/')
    if fonte.get('padrao_post'):
        return bool(re.search(fonte['padrao_post'], p.path)) and not LIXO_URL.search(p.path)
    if base and not cam.startswith(base + '/'):
        return False
    resto = cam[len(base):].strip('/')
    return bool(resto) and not LIXO_URL.search(p.path) and ('-' in resto.split('/')[-1] or len(resto) > 25)


def via_sitemap(fonte, limite):
    site = Site.de(fonte['url'])
    fila = list(dict.fromkeys(site.mapas + [site.origem + s for s in ('/sitemap.xml', '/sitemap_index.xml', '/wp-sitemap.xml')]))
    vistos, urls = set(), {}
    while fila and len(vistos) < 14:
        fila.sort(key=lambda u: 0 if re.search(r'post|blog|artigo|noticia', u) else 1)
        m = fila.pop(0)
        if m in vistos:
            continue
        vistos.add(m)
        try:
            r = buscar(m)
        except (requests.RequestException, PermissionError):
            continue
        if r.status_code != 200 or '<' not in r.text[:200]:
            continue
        x = BeautifulSoup(r.content, 'xml')
        for s in x.find_all('sitemap'):
            if s.loc and len(fila) < 60:
                fila.append(s.loc.get_text(strip=True))
        for u in x.find_all('url'):
            if u.loc:
                loc = canonica(u.loc.get_text(strip=True))
                if eh_post(loc, fonte):
                    urls[loc] = data_iso(u.lastmod.get_text()) if u.lastmod else None
    ordem = sorted(urls, key=lambda k: urls[k] or '', reverse=True)
    return [{'url': u, 'titulo': None, 'data': None, '_lastmod': urls[u], '_html': '', 'via': 'sitemap'} for u in ordem[:limite]], len(urls)


def via_lista_json(fonte, limite):
    """Blogs em Gatsby publicam a lista da página em /page-data/<caminho>/page-data.json (arquivo aberto)."""
    p = urlparse(fonte['url'])
    try:
        r = buscar(f"{p.scheme}://{p.netloc}/page-data/{p.path.strip('/') or 'index'}/page-data.json")
        d = r.json() if r.status_code == 200 and 'json' in r.headers.get('content-type', '') else None
    except (requests.RequestException, ValueError, PermissionError):
        return []
    listas, pilha = [], [d]
    while pilha:
        o = pilha.pop()
        if isinstance(o, dict):
            pilha.extend(o.values())
        elif isinstance(o, list) and o and isinstance(o[0], dict):
            if o[0].get('slug') and o[0].get('title'):
                listas.append(o)
            pilha.extend(o)
    itens = max(listas, key=len, default=[])
    posts = [{'url': canonica(urljoin(f'{p.scheme}://{p.netloc}/', str(i['slug']).strip('/') + '/')), 'titulo': limpa(i['title']),
              'descricao': limpa(i.get('introduction') or i.get('excerpt') or i.get('description')) or None,
              'data': data_iso(i.get('published_at') or i.get('date')), '_html': '', 'via': 'lista json'} for i in itens]
    return sorted(posts, key=lambda x: x['data'] or '', reverse=True)[:limite]


def via_listagem(fonte, soup, limite):
    achados = []
    paginas = [soup]
    base = fonte['url'].rstrip('/')
    for n in range(2, 5):
        if len(paginas) * 9 >= limite + 9:
            break
        for alvo in (f'{base}/page/{n}/', f'{base}?page={n}'):
            try:
                r = buscar(alvo)
            except (requests.RequestException, PermissionError):
                continue
            if r.status_code == 200:
                paginas.append(BeautifulSoup(r.text, 'lxml'))
                break
        else:
            break
    for sp in paginas:
        if sp is None:
            continue
        for a in sp.find_all('a', href=True):
            u = canonica(urljoin(fonte['url'], a['href']))
            if eh_post(u, fonte) and u not in achados:
                achados.append(u)
    return [{'url': u, 'titulo': None, 'data': None, '_html': '', 'via': 'pagina'} for u in achados[:limite]]


# ---------------------------------------------------------------- ler a página do post
def json_ld(soup):
    itens = []
    for s in soup.find_all('script', type='application/ld+json'):
        bruto = re.sub(r'//\s*<!\[CDATA\[|//\s*\]\]>|<!\[CDATA\[|\]\]>', '', s.string or s.get_text() or '')
        try:
            d = json.loads(bruto, strict=False)
        except (ValueError, TypeError):
            campos = {k: m[1] for k in ('headline', 'datePublished', 'dateModified', 'image') if (m := re.search(rf'"{k}"\s*:\s*"([^"]+)"', bruto))}
            d = {'@type': 'Article', **campos} if campos else None
        if d is None:
            continue
        pilha = d if isinstance(d, list) else [d]
        while pilha:
            i = pilha.pop()
            if isinstance(i, dict):
                itens.append(i)
                pilha.extend(i.get('@graph') or [])
    return itens


def dados_next(soup, slug):
    tag = soup.find('script', id='__NEXT_DATA__')
    try:
        pilha = [json.loads(tag.string)] if tag and tag.string else []
    except ValueError:
        return {}
    while pilha:
        o = pilha.pop(0)
        if isinstance(o, dict):
            if o.get('slug') == slug and o.get('title'):
                return o
            pilha.extend(v for v in o.values() if isinstance(v, (dict, list)))
        elif isinstance(o, list):
            pilha.extend(v for v in o if isinstance(v, (dict, list)))
    return {}


def valida(u):
    return u if u and isinstance(u, str) and '${' not in u and not u.startswith('data:') else None


def capa_no_texto(soup, base):
    """Primeira imagem de verdade depois do título (ignora logo, ícone e espaço reservado)."""
    h1 = soup.find('h1')
    for i in (h1.find_all_next('img') if h1 else soup.find_all('img')):
        u = valida(i.get('data-src') or i.get('data-lazy-src') or i.get('src'))
        if not u or re.search(r'\.svg|\.gif|logo|icon|avatar|pixel|placeholder', u, re.I):
            continue
        u = urljoin(base, u)
        q = dict(parse_qsl(urlparse(u).query))
        return urljoin(base, q['url']) if '/_next/image' in u and q.get('url') else u
    return None


def titulo_do_endereco(url):
    t = urlparse(url).path.rstrip('/').split('/')[-1].replace('-', ' ')
    return t[:1].upper() + t[1:]


def completa_com_pagina(post, fonte):
    r = buscar(post['url'])
    if r.status_code != 200:
        post['erro'] = f'http {r.status_code}'
        return post
    soup = BeautifulSoup(r.content, 'lxml')
    post['_links'] = [u for a in soup.find_all('a', href=True) if eh_post(u := canonica(urljoin(post['url'], a['href'])), fonte)]
    nx = dados_next(soup, urlparse(post['url']).path.rstrip('/').split('/')[-1])

    def meta(*nomes):
        for n in nomes:
            m = soup.find('meta', attrs={'property': n}) or soup.find('meta', attrs={'name': n})
            if m and m.get('content'):
                return m['content'].strip()
        return None

    ld = json_ld(soup)
    art = next((i for i in ld if re.search(r'Article|BlogPosting|NewsArticle', str(i.get('@type')))), {})
    h1 = soup.find('h1')
    og_t = re.sub(r'\s+[|–-]\s+[^|–-]{2,40}$', '', limpa(meta('og:title')))
    post['titulo'] = post.get('titulo') or limpa(nx.get('title')) or limpa(art.get('headline')) or (limpa(h1.get_text()) if h1 else None) or og_t or None
    post['seo_titulo'] = limpa(soup.title.get_text()) if soup.title else None
    post['descricao'] = post.get('descricao') or limpa(meta('description', 'og:description')) or None
    tempo = soup.find('time')
    post['data'] = (post.get('data') or data_iso(nx.get('published_on') or nx.get('published_at') or nx.get('publishedAt')) or data_iso(art.get('datePublished')) or data_iso(meta('article:published_time', 'date', 'publish-date'))
                    or (data_iso(tempo.get('datetime')) or data_no_texto(tempo.get_text()) if tempo else None))
    if not post['data']:
        post['data'] = data_no_texto(soup.body.get_text(' ')[:6000]) if soup.body else None
    post['atualizado'] = data_iso(art.get('dateModified') or meta('article:modified_time'))
    cats = post.get('categorias') or [limpa(c) for c in [(nx.get('category') or {}).get('title') if isinstance(nx.get('category'), dict) else None] if c]
    sec = art.get('articleSection') or meta('article:section')
    cats = cats or [limpa(c) for c in (sec if isinstance(sec, list) else [sec]) if c]
    post['categorias'] = cats
    chaves = art.get('keywords') or meta('keywords')
    tags = [limpa(t) for t in (chaves if isinstance(chaves, list) else str(chaves or '').split(','))]
    tags += [limpa(t.get('title') or t.get('name')) for t in (nx.get('tags') or []) if isinstance(t, dict)]
    tags += [m['content'] for m in soup.find_all('meta', property='article:tag') if m.get('content')]
    tags += [limpa(a.get_text()) for a in soup.find_all('a', rel=lambda v: v and 'tag' in v)]
    post['tags'] = list(dict.fromkeys([t for t in (post.get('tags') or []) + tags if t and len(t) < 60]))[:20]
    og = meta('og:image', 'og:image:url', 'twitter:image')
    img = art.get('image')
    img = img[0] if isinstance(img, list) and img else img
    img = img.get('url') if isinstance(img, dict) else img
    post['_capa_texto'] = capa_no_texto(soup, post['url'])
    url_capa = valida((post.get('capa') or {}).get('url')) or valida(nx.get('image')) or valida(og) or valida(img) or post['_capa_texto']
    if url_capa:
        post['capa'] = {'url': urljoin(post['url'], url_capa), 'largura': num(meta('og:image:width')), 'altura': num(meta('og:image:height'))}
    if post.get('comentarios') is None:
        cc = art.get('commentCount')
        if cc is not None and str(cc).isdigit():
            post['comentarios'] = int(cc)
        else:
            m = re.search(r'\b(\d{1,4})\s+coment[aá]rios?\b', soup.get_text(' '))
            post['comentarios'] = int(m[1]) if m else None
    post['_faq_ld'] = any('FAQPage' in str(i.get('@type')) for i in ld)
    if len(BeautifulSoup(post.get('_html') or '', 'lxml').get_text()) < 400:
        post['_html'] = str(corpo_principal(soup) or '')
    return post


def num(v):
    try:
        return int(float(v))
    except (TypeError, ValueError):
        return None


def corpo_principal(soup):
    for tag in soup.find_all(['script', 'style', 'nav', 'header', 'footer', 'aside', 'noscript', 'form']):
        tag.decompose()
    for tag in soup.select('[class*=cookie], [class*=newsletter], [class*=related], [class*=relacionad], [class*=veja-tambem], [id*=cookie]'):
        tag.decompose()

    def peso(x):
        return len(x.get_text(strip=True)) if x.name == 'p' else sum(len(p.get_text(strip=True)) for p in x.find_all('p'))

    bloco = soup.body
    while bloco is not None:
        filho = max(bloco.find_all(recursive=False), key=peso, default=None)
        if filho is None or filho.name in ('p', 'ul', 'ol', 'table') or peso(filho) < 0.7 * max(peso(bloco), 1):
            break
        bloco = filho
    return bloco


def analisa_corpo(post):
    soup = BeautifulSoup(post.pop('_html', '') or '', 'lxml')
    for t in soup.find_all(['script', 'style', 'nav', 'noscript']):
        t.decompose()
    subt = [limpa(h.get_text()) for h in soup.find_all(['h2', 'h3'])]
    post['subtitulos'] = [s for s in subt if 3 < len(s) < 160][:25]
    texto = re.sub(r'\s+', ' ', soup.get_text(' ')).strip()
    post['palavras'] = len(texto.split())
    imgs = [i for i in soup.find_all('img') if not (i.get('src') or '').startswith('data:') and (num(i.get('width')) or 999) > 60 and '.svg' not in (i.get('src') or '')]
    post['imagens_no_texto'] = len(imgs)
    tudo = simples(texto)
    links = ' '.join((a.get('href') or '') + ' ' + a.get_text(' ') for a in soup.find_all('a')).lower()
    post['faq'] = bool(post.pop('_faq_ld', False) or re.search(r'perguntas frequentes|duvidas frequentes|\bfaq\b', simples(' '.join(post['subtitulos']))))
    post['video'] = bool(soup.find('iframe', src=re.compile('youtu|vimeo', re.I)))
    ctas = []
    if re.search(r'wa\.me|whatsapp', links):
        ctas.append('whatsapp')
    if re.search(r'simul', links):
        ctas.append('simulador')
    if re.search(r'fale com|contato|especialista|consultor|solicite|quero', links):
        ctas.append('atendimento')
    if re.search(r'e-?book|baixe|download|planilha', links):
        ctas.append('material')
    post['chamadas'] = ctas
    post['_texto'] = texto
    post['_simples'] = tudo
    return post


# ---------------------------------------------------------------- tema e frente
REGRAS = json.loads((PASTA_CFG / 'temas.json').read_text('utf-8'))
REGRAS = {k: {n: [re.compile(p) for p in ps] for n, ps in v.items()} for k, v in REGRAS.items() if not k.startswith('_')}


def pontua(post, regras):
    """O título decide o assunto; descrição, tags, subtítulos e texto só completam (todo post do setor cita parcela, lance e carta)."""
    campos = [(simples(post.get('titulo')), 8), (simples(urlparse(post['url']).path.split('/')[-1].replace('-', ' ')), 3),
              (simples(post.get('descricao')), 2), (simples(' '.join((post.get('categorias') or []) + (post.get('tags') or []))), 1),
              (simples(' '.join(post.get('subtitulos') or [])), 1)]
    corpo = post.get('_simples') or ''
    mil = max(len(corpo.split()) / 1000, 0.3)
    pts = {}
    for nome, pads in regras.items():
        s = sum(w for txt, w in campos if txt and any(p.search(txt) for p in pads))
        s += min(sum(len(p.findall(corpo)) for p in pads) / mil / 6, 2) if corpo else 0
        if s >= 2.5:
            pts[nome] = round(s, 1)
    return dict(sorted(pts.items(), key=lambda kv: -kv[1]))


def classifica(post):
    fr, te = pontua(post, REGRAS['frentes']), pontua(post, REGRAS['temas'])
    post['frente'] = next(iter(fr), 'geral')
    post['frentes'] = list(fr)[:3]
    if not te and 'consorcio' in simples(post.get('titulo')):
        te = {'como funciona o consórcio': 0}
    post['tema'] = next(iter(te), 'outros')
    post['temas'] = list(te)[:3]
    return post


# ---------------------------------------------------------------- capas
def tamanho_webp(b):
    if b[:4] != b'RIFF' or b[8:12] != b'WEBP' or len(b) < 30:
        return None
    if b[12:16] == b'VP8X':
        return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
    if b[12:16] == b'VP8 ':
        return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    v = int.from_bytes(b[21:25], 'little')
    return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1


def mede_capa(capa):
    if not capa or not capa.get('url'):
        return capa
    if not (capa.get('largura') and capa.get('altura')):
        try:
            r = buscar(capa['url'], stream=True)
            leitor = ImageFile.Parser()
            lidos = 0
            for parte in r.iter_content(4096):
                if not lidos and (wh := tamanho_webp(parte)):
                    capa['largura'], capa['altura'], capa['formato'] = *wh, 'webp'
                    break
                leitor.feed(parte)
                lidos += len(parte)
                if leitor.image or lidos > 600_000:
                    break
            if leitor.image:
                capa['largura'], capa['altura'] = leitor.image.size
                capa['formato'] = (leitor.image.format or '').lower()
            if r.headers.get('content-length'):
                capa['peso_kb'] = round(int(r.headers['content-length']) / 1024)
            r.close()
        except Exception:  # noqa: BLE001 — capa que não abre não derruba a coleta
            pass
    if capa.get('largura') and capa.get('altura'):
        capa['proporcao'] = round(capa['largura'] / capa['altura'], 2)
    capa.setdefault('formato', Path(urlparse(capa['url']).path).suffix.lstrip('.').lower() or None)
    return capa


def arquivo_texto(fonte, url, dia):
    nome = re.sub(r'[^a-z0-9]+', '-', simples(urlparse(url).path.split('/')[-1] or 'post'))[:80] or 'post'
    return TEXTOS / dia / re.sub(r'[^a-z0-9]+', '-', simples(fonte)).strip('-') / f'{nome}.txt'


# ---------------------------------------------------------------- coleta de uma fonte
def coleta_fonte(fonte, limite):
    ini = time.time()
    res = {'nome': fonte['nome'], 'url': fonte['url'], 'tipo': fonte.get('tipo'), 'status': 'ok', 'via': None, 'posts_no_site': None}
    posts = []
    try:
        so_mapa = fonte.get('leitura') == 'mapa'
        posts, total = (None, None) if so_mapa else via_wordpress(fonte, limite)
        if so_mapa:
            posts, total = via_sitemap(fonte, limite)
            res.update(via='mapa do site (título pelo endereço)', posts_no_site=total)
        elif posts:
            res.update(via='api do wordpress', posts_no_site=total)
        else:
            r = buscar(fonte['url'])
            res['http'] = r.status_code
            if r.status_code in (403, 429, 503) and re.search(r'just a moment|cf-chl|captcha|attention required', r.text[:6000], re.I):
                raise PermissionError('o site bloqueia leitura automática (proteção contra robôs); ler à mão')
            soup = BeautifulSoup(r.content, 'lxml') if r.status_code == 200 else None
            posts = via_lista_json(fonte, limite) if soup is not None and soup.find(id='___gatsby') else []
            if posts:
                res['via'] = 'lista json do blog'
                total, mapa = len(posts), []
            else:
                posts, feed = via_feed(fonte, soup, limite)
                if posts:
                    res.update(via='rss', rss=feed)
                mapa, total = via_sitemap(fonte, limite)
            res['posts_no_site'] = total or None
            ja = {p['url'] for p in posts}
            novos = [p for p in mapa if p['url'] not in ja][:max(0, limite - len(posts))]
            if novos:
                res['via'] = (res['via'] + ' + sitemap') if res['via'] else 'sitemap'
                posts += novos
            if len(posts) < 5 and soup is not None:
                extra = [p for p in via_listagem(fonte, soup, limite) if p['url'] not in {x['url'] for x in posts}]
                if extra:
                    res['via'] = (res['via'] + ' + página') if res['via'] else 'página do blog'
                    posts += extra[:limite - len(posts)]
    except PermissionError as e:
        res.update(status='bloqueado', erro=str(e))
    except requests.RequestException as e:
        res.update(status='erro', erro=type(e).__name__)
    prontos, posts = [], posts or []
    for p in posts:
        try:
            if fonte.get('leitura') == 'mapa':
                p.update(titulo=titulo_do_endereco(p['url']), titulo_origem='endereço', descricao=None, capa=None, comentarios=None,
                         categorias=[titulo_do_endereco(p['url'].rsplit('/', 1)[0])], tags=[])
            elif p['via'] != 'wordpress':
                completa_com_pagina(p, fonte)
                if res['via'] == 'página do blog':  # a listagem mostra poucos: segue os posts ligados até o limite
                    ja = {x['url'] for x in posts}
                    for u in p.get('_links') or []:
                        if len(posts) < limite and u not in ja:
                            ja.add(u)
                            posts.append({'url': u, 'titulo': None, 'data': None, '_html': '', 'via': 'pagina'})
            p.pop('_links', None)
            if p.get('erro'):
                continue
            analisa_corpo(p)
            p['data'] = p.get('data') or p.pop('_lastmod', None)
            p.pop('_lastmod', None)
            classifica(p)
            txt = p.pop('_texto', '')
            if txt:
                arq = arquivo_texto(fonte['nome'], p['url'], HOJE)
                arq.parent.mkdir(parents=True, exist_ok=True)
                arq.write_text(f"{p['titulo']}\n{p['url']}\n\n{txt}", 'utf-8')
            p.pop('_simples', None)
            p['titulo_caracteres'] = len(p['titulo'] or '')
            p['descricao_caracteres'] = len(p['descricao'] or '')
            p['fonte'] = fonte['nome']
            prontos.append(p)
        except PermissionError:
            res['bloqueados_por_robots'] = res.get('bloqueados_por_robots', 0) + 1
        except Exception as e:  # noqa: BLE001 — um post com defeito não derruba a fonte
            res.setdefault('posts_com_erro', []).append(f"{p.get('url')}: {type(e).__name__}")
    # a mesma capa em vários posts é a imagem padrão do site: usa a primeira imagem do texto
    usos = collections.Counter((p.get('capa') or {}).get('url') for p in prontos)
    for p in prontos:
        alt = p.pop('_capa_texto', None)
        if p.get('capa') and usos[p['capa']['url']] >= 3 and len(prontos) >= 6:
            p['capa'] = {'url': alt} if alt and alt != p['capa']['url'] else {**p['capa'], 'padrao_do_site': True}
        p['capa'] = mede_capa(p.get('capa'))
    datas = sorted(p['data'] for p in prontos if p.get('data'))
    lim = (dt.date.today() - dt.timedelta(days=90)).isoformat()
    res.update(coletados=len(prontos), data_mais_recente=datas[-1] if datas else None, data_mais_antiga=datas[0] if datas else None,
               posts_ultimos_90_dias=sum(1 for d in datas if d >= lim), segundos=round(time.time() - ini))
    if res['status'] == 'ok' and not prontos:
        res['status'] = 'sem posts lidos'
    print(f"[{res['status']}] {fonte['nome']}: {len(prontos)} posts via {res['via']} em {res['segundos']}s", flush=True)
    return res, prontos


def coletar(args):
    fontes = json.loads((PASTA_CFG / 'fontes.json').read_text('utf-8'))['fontes']
    if args.fonte:
        pedidas = [simples(x.strip()) for x in args.fonte.split(',') if x.strip()]
        fontes = [f for f in fontes if any(x in simples(f['nome']) for x in pedidas)]
    resultados, posts = [], []
    with cf.ThreadPoolExecutor(max_workers=args.paralelo) as ex:
        for res, ps in ex.map(lambda f: coleta_fonte(f, args.limite), fontes):
            resultados.append(res)
            posts += ps
    saida = Path(args.saida) if args.saida else SAIDA / f'{HOJE}_monitor-blogs_coleta.json'
    if args.fonte and saida.exists():  # coleta parcial: troca só os blogs pedidos na coleta do dia
        antes = json.loads(saida.read_text('utf-8'))
        nomes = {r['nome'] for r in resultados}
        ordem = [f['nome'] for f in json.loads((PASTA_CFG / 'fontes.json').read_text('utf-8'))['fontes']]
        resultados = sorted([r for r in antes['fontes'] if r['nome'] not in nomes] + resultados, key=lambda r: ordem.index(r['nome']) if r['nome'] in ordem else 99)
        posts = [x for x in antes['posts'] if x['fonte'] not in nomes] + posts
    saida.write_text(json.dumps({'gerado_em': dt.datetime.now().isoformat(timespec='minutes'), 'limite_por_blog': args.limite,
                                 'fontes': resultados, 'posts': posts}, ensure_ascii=False, indent=1), 'utf-8')
    print(f'{len(posts)} posts de {len(resultados)} blogs em {saida}')


# ---------------------------------------------------------------- resumo editorial
def ultima(padrao, n=1):
    arqs = sorted(SAIDA.glob(padrao))
    return arqs[-n] if len(arqs) >= n else None


def por_semana(f):
    if not f.get('data_mais_antiga') or f['coletados'] < 2:
        return None
    dias = (dt.date.fromisoformat(f['data_mais_recente']) - dt.date.fromisoformat(f['data_mais_antiga'])).days
    return round((f['coletados'] - 1) / max(dias, 1) * 7, 1)


def resumir(args):
    arq = Path(args.coleta) if args.coleta else ultima('*_monitor-blogs_coleta.json')
    d = json.loads(arq.read_text('utf-8'))
    posts = d['posts']
    hoje = dt.date.fromisoformat(d['gerado_em'][:10])
    corte30, corte90 = (hoje - dt.timedelta(days=30)).isoformat(), (hoje - dt.timedelta(days=90)).isoformat()
    r = {'coleta': arq.name, 'posts': len(posts), 'blogs': len(d['fontes'])}

    r['temas'] = {t: {'posts': c, 'blogs': len({p['fonte'] for p in posts if p['tema'] == t})}
                  for t, c in collections.Counter(p['tema'] for p in posts).most_common()}
    r['frentes'] = collections.Counter(p['frente'] for p in posts).most_common()

    # Assunto do momento: tema presente em vários blogs nos últimos 30 dias, comparado com os 60 dias anteriores
    recentes = [p for p in posts if p.get('data') and p['data'] >= corte30]
    antes = [p for p in posts if p.get('data') and corte90 <= p['data'] < corte30]
    momento = []
    # só compara o ritmo nos blogs cuja amostra cobre os 90 dias inteiros (quem publica muito estoura o limite antes)
    completos = {f['nome'] for f in d['fontes'] if f.get('data_mais_antiga') and (f['data_mais_antiga'] <= corte90 or f['coletados'] < d['limite_por_blog'])}
    r['blogs_com_90_dias_na_amostra'] = sorted(completos)
    for t in {x for p in recentes for x in p['temas'][:2]}:
        rec = [p for p in recentes if t in p['temas'][:2]]
        ant = [p for p in antes if t in p['temas'][:2]]
        blogs = sorted({p['fonte'] for p in rec})
        if len(blogs) >= 3:
            ritmo, base = sum(p['fonte'] in completos for p in rec) / 30, sum(p['fonte'] in completos for p in ant) / 60
            momento.append({'tema': t, 'blogs': blogs, 'posts_30_dias': len(rec), 'posts_60_dias_antes': len(ant),
                            'aceleracao': round(ritmo / base, 2) if base else None,
                            'exemplos': [{'fonte': p['fonte'], 'titulo': p['titulo'], 'data': p['data'], 'url': p['url']} for p in sorted(rec, key=lambda p: p['data'], reverse=True)[:6]]})
    r['assuntos_do_momento'] = sorted(momento, key=lambda m: (-len(m['blogs']), -(m['aceleracao'] or 9)))

    # Cobertura: o que cada blog fala e o que não fala
    temas = list(r['temas'])
    r['cobertura'] = {f['nome']: {'posts': f['coletados'], 'ritmo_90_dias': f['posts_ultimos_90_dias'], 'ultimo_post': f['data_mais_recente'],
                                  'posts_por_semana': por_semana(f),
                                  'frentes': collections.Counter(p['frente'] for p in posts if p['fonte'] == f['nome']).most_common(4),
                                  'fala_de': [t for t, _ in collections.Counter(p['tema'] for p in posts if p['fonte'] == f['nome']).most_common(5)],
                                  'nao_fala_de': [t for t in temas if t != 'outros' and not any(t in p['temas'] for p in posts if p['fonte'] == f['nome'])]}
                      for f in d['fontes']}

    # Títulos: formato e tamanho
    tit = [p['titulo'] for p in posts if p.get('titulo')]
    padroes = {'pergunta (?)': r'\?$', 'começa com "como"': r'^como ', 'contém "o que é"': r'o que (e|sao)\b', 'lista com número': r'^\d+ |\b\d+ (dicas|passos|motivos|erros|formas|vantagens|coisas|razoes|maneiras)\b',
               'contém "vale a pena"': r'vale a pena', 'guia': r'\bguia\b', 'traz o ano': r'\b20\d\d\b', 'dois pontos ou travessão': r'[:–—-] ', 'comparativo (x, vs, ou)': r'\b(x|vs|versus|ou)\b'}
    r['titulos'] = {'total': len(tit), 'tamanho_mediano': round(st.median(len(t) for t in tit)) if tit else None,
                    'padroes': {k: f'{round(100 * sum(1 for t in tit if re.search(v, simples(t))) / max(len(tit), 1))}%' for k, v in padroes.items()}}
    desc = [p['descricao_caracteres'] for p in posts if p.get('descricao')]
    r['descricao_mediana'] = round(st.median(desc)) if desc else None
    corpo = [p['palavras'] for p in posts if p.get('palavras', 0) > 100]
    r['texto'] = {'palavras_mediana': round(st.median(corpo)) if corpo else None, 'com_faq': f"{round(100 * sum(p['faq'] for p in posts) / max(len(posts), 1))}%",
                  'com_video': f"{round(100 * sum(p['video'] for p in posts) / max(len(posts), 1))}%",
                  'chamadas': collections.Counter(c for p in posts for c in p['chamadas']).most_common(),
                  'imagens_no_texto_mediana': st.median([p['imagens_no_texto'] for p in posts]) if posts else None}
    r['comentarios'] = {'posts_com_numero': sum(1 for p in posts if p.get('comentarios') is not None), 'posts_comentados': sum(1 for p in posts if p.get('comentarios')),
                        'mais_comentados': [{'fonte': p['fonte'], 'titulo': p['titulo'], 'comentarios': p['comentarios'], 'url': p['url']} for p in sorted([p for p in posts if p.get('comentarios')], key=lambda p: -p['comentarios'])[:10]]}
    r['tags_mais_usadas'] = collections.Counter(simples(t) for p in posts for t in set(p.get('tags') or [])).most_common(30)

    capas = [p['capa'] for p in posts if p.get('capa') and p['capa'].get('largura')]
    r['imagens'] = {'capas_medidas': len(capas), 'tamanhos_mais_usados': collections.Counter(f"{c['largura']}x{c['altura']}" for c in capas).most_common(12),
                    'proporcoes': collections.Counter(min([(1.91, '1,91:1'), (1.78, '16:9'), (1.5, '3:2'), (1.33, '4:3'), (1.0, '1:1'), (0.8, '4:5')], key=lambda x: abs(x[0] - c['proporcao']))[1] for c in capas).most_common(),
                    'formatos': collections.Counter(c.get('formato') for c in capas).most_common(),
                    'por_blog': {f['nome']: (collections.Counter(f"{p['capa']['largura']}x{p['capa']['altura']}" for p in posts if p['fonte'] == f['nome'] and (p.get('capa') or {}).get('largura')).most_common(1) or [[None]])[0][0] for f in d['fontes']}}
    saida = SAIDA / arq.name.replace('_coleta', '_resumo')
    saida.write_text(json.dumps(r, ensure_ascii=False, indent=1), 'utf-8')
    print(json.dumps({k: v for k, v in r.items() if k not in ('cobertura', 'assuntos_do_momento', 'tags_mais_usadas')}, ensure_ascii=False, indent=1)[:6000])
    print(f'Resumo em {saida}')


def classificar(args):
    """Refaz tema e frente da última coleta depois de ajustar temas.json (usa os textos locais, sem acessar os sites)."""
    arq = Path(args.coleta) if args.coleta else ultima('*_monitor-blogs_coleta.json')
    d = json.loads(arq.read_text('utf-8'))
    dia, mudou = d['gerado_em'][:10], 0
    for p in d['posts']:
        t = arquivo_texto(p['fonte'], p['url'], dia)
        p['_simples'] = simples(t.read_text('utf-8').split('\n\n', 1)[-1]) if t.exists() else ''
        antes = p.get('tema')
        classifica(p)
        mudou += antes != p['tema']
        p.pop('_simples')
    arq.write_text(json.dumps(d, ensure_ascii=False, indent=1), 'utf-8')
    print(f'{mudou} de {len(d["posts"])} posts mudaram de tema')


def novos(args):
    atual, anterior = ultima('*_monitor-blogs_coleta.json'), ultima('*_monitor-blogs_coleta.json', 2)
    if not anterior:
        sys.exit('Só existe uma coleta: ainda não há com o que comparar.')
    antes = {p['url'] for p in json.loads(anterior.read_text('utf-8'))['posts']}
    lista = [p for p in json.loads(atual.read_text('utf-8'))['posts'] if p['url'] not in antes]
    for p in sorted(lista, key=lambda p: p.get('data') or '', reverse=True):
        print(f"{p.get('data')} · {p['fonte']} · [{p['frente']}] {p['titulo']} · {p['url']}")
    print(f'{len(lista)} posts novos desde {anterior.name}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='acao', required=True)
    c = sub.add_parser('coletar')
    c.add_argument('--fonte')
    c.add_argument('--limite', type=int, default=30)
    c.add_argument('--paralelo', type=int, default=20)
    c.add_argument('--saida')
    c.set_defaults(f=coletar)
    s = sub.add_parser('resumir')
    s.add_argument('--coleta')
    s.set_defaults(f=resumir)
    k = sub.add_parser('classificar')
    k.add_argument('--coleta')
    k.set_defaults(f=classificar)
    n = sub.add_parser('novos')
    n.set_defaults(f=novos)
    a = ap.parse_args()
    a.f(a)
