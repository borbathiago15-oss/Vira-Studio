"""Adiciona o case QualiBlocos (VIRA WEB) ao site inteiro, sem quebrar a hidratação.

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
    "id": "case-qualiblocos", "slug": "qualiblocos", "title": "QualiBlocos",
    "titleLines": ["QUALI", "BLOCOS"],
    "category": "web", "categoryLabel": "VIRA WEB", "kind": "web",
    "subtitle": "Do cálculo da parede ao pedido no WhatsApp.",
    "description": ("Site de 14 páginas para uma fábrica de blocos de concreto em Santa Rita (PB): uma página por "
                    "produto, calculadora de parede e orçamento montado no site e enviado pelo WhatsApp."),
    "context": ("A QualiBlocos é uma fábrica nova de blocos de concreto, canaletas e cobogós na Grande João Pessoa. "
                "Vende para quem constrói, da reforma pequena à construtora, e precisava de um canal que levasse o "
                "comprador do \u201cquanto eu preciso?\u201d até o pedido."),
    "challenge": ("Vender bloco sem mostrar preço e sem inventar prova. Como a empresa é nova, o site usa só "
                  "informação confirmada pela fábrica, e a confiança vem da clareza do produto e de um orçamento "
                  "fácil de pedir."),
    "strategy": ("Cor de concreto como base e o azul da marca só como destaque. O site responde às dúvidas de balcão "
                 "antes da compra: estrutural ou vedação, quantos blocos por metro quadrado, qual canaleta e por "
                 "que não há preço na página."),
    "solution": ("Uma página por produto com ficha técnica, calculadora que desconta portas e janelas e soma "
                 "canaletas e sobra para quebra, carrinho de orçamento que chega pronto ao WhatsApp da fábrica, "
                 "proposta para empresas em 3 etapas e consulta de entrega por CEP."),
    "architecture": ["Home com a linha de produtos e o contato da fábrica no topo",
                     "Uma página por produto: estrutural, vedação, canaletas e cobogós",
                     "Calculadora de parede, com modo muro",
                     "Página para construtoras, empreiteiras e depósitos",
                     "A empresa, qualidade e onde estamos"],
    "experience": ["Comparativo estrutural × vedação para evitar compra errada",
                   "Carrinho de orçamento: produto, quantidade e CEP em um pedido só",
                   "Barra fixa no celular com orçamento e WhatsApp",
                   "Perguntas de balcão respondidas antes da compra"],
    "result": ["Site publicado no domínio próprio",
               "14 páginas com um sistema visual único",
               "Pedido chega à fábrica pelo WhatsApp já com produto e quantidade"],
    "externalUrl": "https://qualiblocos.com.br/", "externalLabel": "qualiblocos.com.br",
    "coverImage": {"src": "/cases/qualiblocos.webp",
                   "alt": "Home do site da QualiBlocos, com o título Sua parede começa com bloco certo, preço fechado e entrega combinada."},
    "mobileImage": {"src": "/cases/qualiblocos-mobile.webp", "alt": "Versão mobile do site da QualiBlocos."},
}
OLD_SLUG = 'wr-mobilidade'

# ------------------------------------------------------------------ 1) bundle 716
js = next(ROOT.glob('_next/static/chunks/716-*.js'))
s = js.read_text(encoding='utf-8')
if 'case-qualiblocos' not in s:
    def jsobj(d):
        return '{' + ','.join(f'{k}:{json.dumps(v, ensure_ascii=True)}' for k, v in d.items()) + ',isConceptual:!1}'
    i = s.index('{id:"case-montserv"')
    j = s.index('{id:"case-', i + 10)
    s = s[:j] + jsobj(NEW) + ',' + s[j:]
    order_old = '"montserv","gestao-facilities"'
    assert s.count(order_old) == 1
    s = s.replace(order_old, '"montserv","qualiblocos","gestao-facilities"')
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
        ('/cases/wr-mobilidade', '/cases/qualiblocos'), ('WR Mobilidade', NEW['title'])]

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
    h = h.replace('>WR<', '>QUALI<').replace('>MOBILIDADE<', '>BLOCOS<')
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
src, dst = ROOT / 'cases' / OLD_SLUG, ROOT / 'cases' / 'qualiblocos'
if not dst.exists():
    dst.mkdir()
    payload = swap_flight((src / 'index.txt').read_text(encoding='utf-8'))
    (dst / 'index.txt').write_text(payload, encoding='utf-8')
    h = swap_html((src / 'index.html').read_text(encoding='utf-8'))
    h = flight.to_html(h, payload)
    (dst / 'index.html').write_text(h, encoding='utf-8')
    log.append('página /cases/qualiblocos/ criada (clonada da WR, campo a campo)')

# ------------------------------------------------------------------ 3) cartão (CaseCard) clonado da WR
def card_html(h):
    k = h.index('src="/cases/wr-mobilidade.webp"')
    a = h.rindex('<article', 0, k)
    new = swap_html(h[a:element_end(h, a)])
    k = h.index('src="/cases/montserv.webp"')
    a = h.rindex('<article', 0, k)
    return a, element_end(h, a), new

cl = ROOT / 'cases' / 'index.html'
h = cl.read_text(encoding='utf-8')
if '/cases/qualiblocos/' not in h:
    a, e, new = card_html(h)
    h = h[:e] + new + h[e:]
    cl.write_text(h, encoding='utf-8')
    log.append('/cases/: cartão no HTML')

web = ROOT / 'web'
h = (web / 'index.html').read_text(encoding='utf-8')
if '/cases/qualiblocos/' not in h:
    a, e, new = card_html(h)
    h = h[:e] + new + h[e:]
    rows = flight.parse((web / 'index.txt').read_text(encoding='utf-8'))
    done = False
    for r in rows:
        if r[1] != 'J' or 'case-montserv' not in r[2]:
            continue
        o = json.loads(r[2])
        def walk(n):
            global done
            if isinstance(n, list):
                out = []
                for x in n:
                    out.append(walk(x))
                    if (isinstance(x, list) and len(x) == 4 and x[0] == '$' and x[2] == 'case-montserv'):
                        c = copy.deepcopy(x); c[2] = 'case-qualiblocos'; c[3]['item'] = dict(NEW, isConceptual=False)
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
if '/cases/qualiblocos/' not in h:
    LI = ('<li class="v3-card v3-card-feat"><a href="/cases/qualiblocos/" class="v3-card-link">'
          '<span class="v3-card-img"><img src="/cases/qualiblocos.webp" alt="' + html.escape(NEW['coverImage']['alt']) +
          '" width="1600" height="1000" loading="lazy" decoding="async"></span>'
          '<span class="v3-card-body"><span class="v3-card-cat">VIRA WEB</span>'
          '<span class="v3-card-title">QualiBlocos</span>'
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
    log.append('Home: cartão destacado da QualiBlocos no fim da grade (HTML + payload)')

print('\n'.join(log))
