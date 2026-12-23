"""Adiciona o case Montserv (VIRA WEB) ao site inteiro, sem quebrar a hidratação.

- bundle 716: objeto do case + ordem (depois da WR)
- /cases/montserv/: clonada da página da WR, campo a campo (HTML + payload)
- /cases/: cartão no HTML (a lista é montada no cliente a partir do bundle)
- /web/: cartão nos relacionados (HTML + payload)
- Home: cartão destacado no fim da grade (HTML + payload)
Depois rodar seo.py (sitemap e llms.txt).

Uso: python3 add_case_montserv.py <pasta-do-site>
"""
import sys, re, json, html, pathlib, shutil, copy
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import flight
_src = (pathlib.Path(__file__).parent / 'funil.py').read_text(encoding='utf-8')
_ns = {}
_ns['__file__'] = str(pathlib.Path(__file__).parent / 'funil.py')
exec(compile(_src[:_src.index('# ------------------------------------------------------------------ 1)')].replace('ROOT = pathlib.Path(sys.argv[1])', ''), 'funil', 'exec'), _ns)
tree, to_flight, node_html, element_end = _ns['tree'], _ns['to_flight'], _ns['to_html'], _ns['element_end']

ROOT = pathlib.Path(sys.argv[1])
log = []

NEW = {
    "id": "case-montserv", "slug": "montserv", "title": "Montserv Engenharia",
    "titleLines": ["MONTSERV", "ENGENHARIA"],
    "category": "web", "categoryLabel": "VIRA WEB", "kind": "web",
    "subtitle": "Engenharia industrial com o tamanho que ela tem.",
    "description": ("Site de 6 páginas para uma empresa de engenharia e montagem industrial de João Pessoa: "
                    "cinco serviços com página própria, diagnóstico NR-12 e visita técnica pelo WhatsApp."),
    "context": ("A Montserv faz adequação de máquinas à NR-12, montagem eletromecânica, manutenção industrial, "
                "laudos e projetos, com obras executadas em cinco estados. O site antigo, feito numa plataforma "
                "de loja virtual, não mostrava o porte da operação nem explicava os serviços."),
    "challenge": ("Apresentar a Montserv como empresa de engenharia de porte para quem compra na indústria, sem "
                  "exagero: só números confirmados pelo responsável técnico e cada serviço explicado com escopo, "
                  "documentação e responsabilidade técnica."),
    "strategy": ("Azul-marinho como base e o vermelho da marca só para ação, com o logo original preservado e "
                 "vetorizado. Prova no lugar de adjetivo: fotos de obras reais, clientes industriais, CREA e ART "
                 "do responsável técnico e um mapa com os estados onde a empresa já executou obras."),
    "solution": ("Home com vídeo de obra, cinco páginas de serviço, autodiagnóstico NR-12, mapa de atuação, "
                 "galeria de obras, clientes e formulário que abre o WhatsApp com o pedido preenchido. Junto do "
                 "site, uma apresentação comercial e um modelo de relatório técnico na mesma identidade."),
    "architecture": ["Home com vídeo de obra em campo",
                     "Cinco páginas de serviço com escopo e perguntas frequentes",
                     "Autodiagnóstico NR-12 em poucas perguntas",
                     "Atuação, obras e clientes como prova",
                     "A empresa e contato com visita técnica"],
    "experience": ["Visita técnica e diagnóstico como as duas ações principais",
                   "Barra fixa no celular com Diagnóstico NR-12 e WhatsApp",
                   "Legendas que dizem o serviço e o que a foto mostra",
                   "Endereços do site antigo redirecionados, sem perder buscas"],
    "result": ["Site publicado no domínio próprio",
               "6 páginas com um sistema visual único",
               "Apresentação comercial e modelo de relatório na mesma marca"],
    "externalUrl": "https://www.montserv.eng.br/", "externalLabel": "montserv.eng.br",
    "coverImage": {"src": "/cases/montserv.webp",
                   "alt": "Home do site da Montserv, com o título Engenharia que coloca a indústria de pé sobre foto de içamento em obra."},
    "mobileImage": {"src": "/cases/montserv-mobile.webp", "alt": "Versão mobile do site da Montserv."},
}
OLD_SLUG = 'wr-mobilidade'

# ------------------------------------------------------------------ 1) bundle 716
js = next(ROOT.glob('_next/static/chunks/716-*.js'))
s = js.read_text(encoding='utf-8')
if 'case-montserv' not in s:
    def jsobj(d):
        return '{' + ','.join(f'{k}:{json.dumps(v, ensure_ascii=True)}' for k, v in d.items()) + ',isConceptual:!1}'
    i = s.index('{id:"case-wr-mobilidade"')
    j = s.index('{id:"case-', i + 10)
    s = s[:j] + jsobj(NEW) + ',' + s[j:]
    order_old = '"wr-mobilidade","gestao-facilities"'
    assert s.count(order_old) == 1
    s = s.replace(order_old, '"wr-mobilidade","montserv","gestao-facilities"')
    js.write_text(s, encoding='utf-8')
    log.append(f'bundle: case no array e na ordem ({js.name})')

# valores antigos (WR) lidos do próprio bundle, para trocar campo a campo
i = s.index('{id:"case-wr-mobilidade"'); j = s.index('{id:"case-', i + 10)
wr_src = s[i:j].rstrip(',')
wr_json = re.sub(r'([{,])([a-zA-Z]+):', r'\1"\2":', wr_src.replace(',isConceptual:!1', ''))
OLD = json.loads(re.sub(r'\\x([0-9a-fA-F]{2})', r'\\u00\1', wr_json))

pairs = []  # (antigo, novo) — strings inteiras
def collect(o, n):
    if isinstance(o, str):
        if o != n:
            pairs.append((o, n))
    elif isinstance(o, list):
        assert len(o) == len(n), (o, n)
        for a, b in zip(o, n):
            collect(a, b)
    elif isinstance(o, dict):
        for k in o:
            collect(o[k], n[k])
collect(OLD, NEW)
pairs.sort(key=lambda p: -len(p[0]))
SUBS = [('https://www.wrmobilidade.com.br/', NEW['externalUrl']), ('wrmobilidade.com.br', NEW['externalLabel']),
        ('/cases/wr-mobilidade', '/cases/montserv'), ('WR Mobilidade', NEW['title'])]

def swap_value(v):
    if isinstance(v, str):
        for a, b in pairs:
            if v == a:
                return b
        for a, b in SUBS:
            v = v.replace(a, b)
        return v
    if isinstance(v, list):
        return [swap_value(x) for x in v]
    if isinstance(v, dict):
        return {k: swap_value(x) for k, x in v.items()}
    return v

def escapes(t):
    return {html.escape(t, quote=False), html.escape(t, quote=True),
            html.escape(t, quote=True).replace('&#x27;', "'"), html.escape(t, quote=False).replace("'", '&#x27;')}

def swap_html(h):
    for a, b in pairs:
        if len(a) <= 3:
            continue
        for ea in escapes(a):
            h = h.replace(ea, html.escape(b, quote=True).replace('&#x27;', "'") if '="' in ea else html.escape(b, quote=False))
    h = h.replace('>WR<', '>MONTSERV<').replace('>MOBILIDADE<', '>ENGENHARIA<')
    for a, b in SUBS:
        h = h.replace(a, b)
    return h

def swap_flight(payload):
    rows = flight.parse(payload)
    for r in rows:
        if r[1] == 'J' and r[2][:1] in '[{"':
            try:
                o = json.loads(r[2])
            except ValueError:
                continue
            r[2] = json.dumps(swap_value(o), ensure_ascii=False, separators=(',', ':'))
        elif r[1] == 'T':
            r[2] = swap_value(r[2])
    return flight.serialize(rows)

# ------------------------------------------------------------------ 2) página /cases/montserv/
src, dst = ROOT / 'cases' / OLD_SLUG, ROOT / 'cases' / 'montserv'
if not dst.exists():
    dst.mkdir()
    payload = swap_flight((src / 'index.txt').read_text(encoding='utf-8'))
    (dst / 'index.txt').write_text(payload, encoding='utf-8')
    h = swap_html((src / 'index.html').read_text(encoding='utf-8'))
    h = flight.to_html(h, payload)
    (dst / 'index.html').write_text(h, encoding='utf-8')
    log.append('página /cases/montserv/ criada (clonada da WR, campo a campo)')

# ------------------------------------------------------------------ 3) cartão (CaseCard) clonado da WR
def card_html(h):
    k = h.index('src="/cases/wr-mobilidade.webp"')
    a = h.rindex('<article', 0, k)
    e = element_end(h, a)
    return a, e, swap_html(h[a:e])

cl = ROOT / 'cases' / 'index.html'
h = cl.read_text(encoding='utf-8')
if '/cases/montserv/' not in h:
    a, e, new = card_html(h)
    h = h[:e] + new + h[e:]
    cl.write_text(h, encoding='utf-8')
    log.append('/cases/: cartão no HTML')

web = ROOT / 'web'
h = (web / 'index.html').read_text(encoding='utf-8')
if '/cases/montserv/' not in h:
    a, e, new = card_html(h)
    h = h[:e] + new + h[e:]
    rows = flight.parse((web / 'index.txt').read_text(encoding='utf-8'))
    done = False
    for r in rows:
        if r[1] != 'J' or 'case-wr-mobilidade' not in r[2]:
            continue
        o = json.loads(r[2])
        def walk(n):
            global done
            if isinstance(n, list):
                out = []
                for x in n:
                    out.append(walk(x))
                    if (isinstance(x, list) and len(x) == 4 and x[0] == '$' and x[2] == 'case-wr-mobilidade'):
                        c = copy.deepcopy(x); c[2] = 'case-montserv'; c[3]['item'] = dict(NEW, isConceptual=False)
                        out.append(c); done = True
                return out
            if isinstance(n, dict):
                return {k: walk(v) for k, v in n.items()}
            return n
        r[2] = json.dumps(walk(o), ensure_ascii=False, separators=(',', ':'))
    assert done, 'cartão da WR não achado no payload da /web/'
    payload = flight.serialize(rows)
    (web / 'index.txt').write_text(payload, encoding='utf-8')
    (web / 'index.html').write_text(flight.to_html(h, payload), encoding='utf-8')
    log.append('/web/: cartão nos relacionados (HTML + payload)')

# ------------------------------------------------------------------ 4) Home: destaque no fim da grade
home = ROOT / 'index.html'
h = home.read_text(encoding='utf-8')
if '/cases/montserv/' not in h:
    LI = ('<li class="v3-card v3-card-feat v3-card-feat-alt"><a href="/cases/montserv/" class="v3-card-link">'
          '<span class="v3-card-img"><img src="/cases/montserv.webp" alt="' + html.escape(NEW['coverImage']['alt']) +
          '" width="1600" height="1000" loading="lazy" decoding="async"></span>'
          '<span class="v3-card-body"><span class="v3-card-cat">VIRA WEB</span>'
          '<span class="v3-card-title">Montserv Engenharia</span>'
          '<span class="v3-card-desc">' + html.escape(NEW['subtitle'] + ' ' + NEW['description']) + '</span>'
          '<span class="v3-card-go" aria-hidden="true">Ver case →</span></span></a></li>')
    node = tree(LI)
    gs = h.index('<ul class="v3-grid"')
    ge = element_end(h, gs)
    h = h[:ge - len('</ul>')] + node_html(node) + h[ge - len('</ul>'):]
    txt = ROOT / 'index.txt'
    rows = flight.parse(txt.read_text(encoding='utf-8'))
    done = False
    for r in rows:
        if r[1] != 'J' or 'v3-grid' not in r[2]:
            continue
        o = json.loads(r[2])
        def walk(n):
            global done
            if isinstance(n, list) and len(n) == 4 and n[0] == '$' and isinstance(n[3], dict):
                if n[3].get('className') == 'v3-grid':
                    n[3]['children'].append(to_flight(node)); done = True
                    return n
                if 'children' in n[3]:
                    n[3]['children'] = walk(n[3]['children'])
                return n
            if isinstance(n, list):
                return [walk(x) for x in n]
            return n
        r[2] = json.dumps(walk(o), ensure_ascii=False, separators=(',', ':'))
    assert done, 'grade não achada no payload da Home'
    payload = flight.serialize(rows)
    txt.write_text(payload, encoding='utf-8')
    home.write_text(flight.to_html(h, payload), encoding='utf-8')
    log.append('Home: cartão destacado da Montserv no fim da grade (HTML + payload)')

print('\n'.join(log))
