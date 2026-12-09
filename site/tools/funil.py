"""Melhorias de funil (dez/2026): botão de diagnóstico no topo, cases em grade, CSS v3 em todas as páginas.

HTML, payload do React e bundle JS mudam juntos para a hidratação bater.
Uso: python3 funil.py <pasta-do-site>
"""
import sys, re, json, html, pathlib
from html.parser import HTMLParser
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import flight

ROOT = pathlib.Path(sys.argv[1])
VER = '20261209'
VOID = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source'}
TAGRE = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9-]*)((?:"[^"]*"|\'[^\']*\'|[^>])*?)(/?)>|<!--.*?-->', re.S)
log = []

def element_end(h, start):
    depth = 0
    for t in TAGRE.finditer(h, start):
        if t.group(0).startswith('<!--') or t.group(2).lower() in VOID or t.group(4):
            continue
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return t.end()

class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ['root', {}, []]; self.stack = [self.root]
    def handle_starttag(self, tag, attrs):
        n = [tag, dict(attrs), []]
        self.stack[-1][2].append(n)
        if tag not in VOID:
            self.stack.append(n)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.stack[-1][0] != tag:
            self.stack.pop()
        self.stack.pop()
    def handle_data(self, d):
        if d.strip():
            self.stack[-1][2].append(re.sub(r'\s+', ' ', d))

ATTR = {'class': 'className', 'loading': 'loading', 'decoding': 'decoding'}
def to_flight(n):
    if isinstance(n, str):
        return n
    tag, attrs, kids = n
    props = {ATTR.get(k, k): v for k, v in attrs.items()}
    ch = [to_flight(k) for k in kids]
    if ch:
        props['children'] = ch[0] if len(ch) == 1 else ch
    return ['$', tag, None, props]

def to_html(n):
    if isinstance(n, str):
        return html.escape(n, quote=False).replace("'", '&#x27;').replace('"', '&quot;')
    tag, attrs, kids = n
    a = ''.join(f' {k}="{html.escape(v, quote=True)}"' for k, v in attrs.items())
    if tag in VOID:
        return f'<{tag}{a}/>'
    inner, prev = '', False
    for k in kids:
        s = isinstance(k, str)
        if s and prev:
            inner += '<!-- -->'
        inner += to_html(k); prev = s
    return f'<{tag}{a}>{inner}</{tag}>'

def tree(fragment):
    t = Tree(); t.feed(fragment); t.close()
    return [k for k in t.root[2] if not isinstance(k, str)][0]

# ------------------------------------------------------------------ 1) Botão de diagnóstico no topo
DIAG_JS_OLD = '(0,t.jsx)(n.v,{href:"#cases",variant:"secondary",size:"lg",arrow:"down",children:"Ver os projetos"})]})'
DIAG_JS_NEW = ('(0,t.jsx)(n.v,{href:"#cases",variant:"secondary",size:"lg",arrow:"down",children:"Ver os projetos"}),'
               '(0,t.jsxs)("a",{href:"/diagnostico/",className:"v3-diag","data-cta":"hero-diagnostico",'
               'onClick:()=>(0,m.u)("click_diagnostico",{location:"hero"}),'
               'children:[(0,t.jsx)("span",{className:"v3-diag-dot","aria-hidden":"true"}),'
               '"Diagn\\xf3stico gratuito de 20 minutos",'
               '(0,t.jsx)("span",{className:"v3-diag-arrow","aria-hidden":"true",children:"→"})]})]})')
DIAG_HTML = ('<a href="/diagnostico/" class="v3-diag" data-cta="hero-diagnostico">'
             '<span class="v3-diag-dot" aria-hidden="true"></span>Diagnóstico gratuito de 20 minutos'
             '<span class="v3-diag-arrow" aria-hidden="true">→</span></a>')
HERO_ANCHOR = 'Ver os projetos<span aria-hidden="true" class="Button_arrowDown__TDwVE">↓</span></a>'

for js in ROOT.glob('_next/static/chunks/app/page-*.js'):
    t = js.read_text(encoding='utf-8')
    if 'v3-diag' in t:
        continue
    if DIAG_JS_OLD in t:
        assert t.count(DIAG_JS_OLD) == 1
        js.write_text(t.replace(DIAG_JS_OLD, DIAG_JS_NEW), encoding='utf-8')
        log.append(f'topo: botão de diagnóstico no componente ({js.name})')

home = ROOT / 'index.html'
h = home.read_text(encoding='utf-8')
if 'v3-diag' not in h:
    assert h.count(HERO_ANCHOR) == 1
    h = h.replace(HERO_ANCHOR, HERO_ANCHOR + DIAG_HTML)
    log.append('topo: botão de diagnóstico no HTML')

# ------------------------------------------------------------------ 2) Cases em grade
CASES = [  # ordem e dados do bundle (716): título, categoria, capa
    ('inteligencia-operacional', 'Inteligência Operacional', 'VIRA DIGITAL', '/cases/sistemas/inteligencia-sla.webp', 1440, 900,
     'Painel de SLA com indicadores financeiros por meta, situação e evolução mensal.'),
    ('nexo', 'NEXO', 'VIRA DIGITAL', '/cases/nexo/nexo-capa.webp', 1600, 1000,
     'Marca NEXO ao lado de telas do aplicativo com plano do dia, agenda e finanças.'),
    ('wr-mobilidade', 'WR Mobilidade', 'VIRA WEB', '/cases/wr-mobilidade.webp', 1600, 1000,
     'Home do site da WR Mobilidade, com o título Mobilidade que acompanha você e os números da operação.'),
    ('amanda-terra', 'Amanda Terra Psicologia', 'VIRA WEB', '/cases/amanda-terra.webp', 1600, 1000,
     'Home do site da psicóloga Amanda Terra.'),
    ('camila-luz', 'Camila Luz Arquitetura & Interiores', 'VIRA WEB', '/cases/camila-luz.webp', 1600, 1000,
     'Home do site da Camila Luz Arquitetura & Interiores.'),
    ('thais-lucena', 'Thaís Lucena Psicologia', 'VIRA WEB', '/cases/thais-lucena.webp', 1600, 1000,
     'Home do site da psicóloga Thaís Lucena.'),
    ('thiago-borba', 'Thiago Borba', 'VIRA WEB', '/cases/thiago-borba.webp', 1600, 1000,
     'Home do portfólio de Thiago Borba.'),
]
for slug, *_ in CASES:
    assert (ROOT / 'cases' / slug / 'index.html').exists(), slug

# texto do próprio case (bundle 716): subtítulo + descrição
FEAT_DESC = ('Dados que viram decisão. Plataforma de inteligência operacional para um operador logístico com dezenas '
             'de contratos: SLA, financeiro, plano de ação e auditoria no mesmo ambiente.')
cards = []
for i, (slug, title, cat, src, w, hgt, alt) in enumerate(CASES):
    feat = ' v3-card-feat' if i == 0 else ''
    cards.append(
        f'<li class="v3-card{feat}"><a href="/cases/{slug}/" class="v3-card-link">'
        f'<span class="v3-card-img"><img src="{src}" alt="{html.escape(alt)}" width="{w}" height="{hgt}" loading="lazy" decoding="async"></span>'
        f'<span class="v3-card-body"><span class="v3-card-cat">{cat}</span><span class="v3-card-title">{html.escape(title)}</span>'
        + (f'<span class="v3-card-desc">{html.escape(FEAT_DESC)}</span>' if i == 0 else '') +
        f'<span class="v3-card-go" aria-hidden="true">Ver case →</span></span></a></li>')
GRID = tree('<ul class="v3-grid" aria-label="Projetos">' + ''.join(cards) + '</ul>')

if 'v3-grid' not in h:
    s = h.index('<div class="Cases_showcase__N6HJ1')
    e = element_end(h, s)
    h = h[:s] + to_html(GRID) + h[e:]
    log.append('cases: vitrine giratória trocada pela grade no HTML')

    txt = ROOT / 'index.txt'
    rows = flight.parse(txt.read_text(encoding='utf-8'))
    done = False
    for r in rows:
        if r[1] != 'J' or 'Cases_showcase' not in r[2]:
            continue
        o = json.loads(r[2])
        def walk(n):
            global done
            if isinstance(n, list) and len(n) == 4 and n[0] == '$' and isinstance(n[3], dict):
                if 'Cases_showcase' in str(n[3].get('className', '')):
                    done = True
                    return to_flight(GRID)
                if 'children' in n[3]:
                    n[3]['children'] = walk(n[3]['children'])
                return n
            if isinstance(n, list):
                return [walk(x) for x in n]
            return n
        o = walk(o)
        r[2] = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    assert done, 'vitrine não encontrada no payload'
    payload = flight.serialize(rows)
    txt.write_text(payload, encoding='utf-8')
    h = flight.to_html(h, payload)
    log.append('cases: grade no payload do React')

home.write_text(h, encoding='utf-8')

# ------------------------------------------------------------------ 3) CSS v3 em todas as páginas + versão
for f in ROOT.rglob('*.html'):
    if f.parent.name == 'diagnostico':
        continue
    t = f.read_text(encoding='utf-8')
    o = t
    if '/vira-v3.css' not in t and '/vira-stack.css' in t:
        t = t.replace('</head>', f'<link rel="stylesheet" href="/vira-v3.css?v={VER}"/></head>', 1)
    t = re.sub(r'(/vira-(?:stack|hud|v3)\.(?:css|js))\?v=[0-9a-z]+', r'\1?v=' + VER, t)
    if t != o:
        f.write_text(t, encoding='utf-8')
log.append(f'CSS v3 carregado em todas as páginas; versão {VER}')

print('\n'.join(log))
