# /diseno-web/ y sus 32 páginas de zona y sector: mismo contenido SEO, sistema nuevo.
# Lee los originales guardados en .build/zonas-src/ (no cambian), así se puede reconstruir siempre.
import os, re, glob, html as H
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = '''<style>
/* Hallmark · shape: local landing (zone or sector) · genre: editorial · theme: custom (MejoraPaginas system) · job: try (free demo) · draw: none (combo-mejorapaginas)
 * hero: the place in the headline, three real example phones · nav: shared bar · footer: shared mast · imagery: real screenshots of the example sites · signature: the price set huge on the night band
 * waive 29: the shared bar is frosted on purpose
 * axes: light/sans/cool · posture: restrained · contrast: pass · fold: pass · v2.0.0 */
.zh { padding: clamp(32px, 6vw, 88px) 0 0; overflow: hidden; }
.zh .wrap { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr); gap: clamp(32px, 5vw, 72px); align-items: end; }
.zh .txt { padding-bottom: clamp(32px, 6vw, 96px); }
.zh h1 { font-size: clamp(2.6rem, 1.2rem + 4.6vw, 5.4rem); }
.zh h1 em { font-style: normal; color: var(--accent); }
.zh .lead { margin-top: var(--s-5); }
.zh .ctas { margin-top: var(--s-6); }
.crumbs { font-size: var(--t-sm); color: var(--muted); margin-bottom: var(--s-5); }
.crumbs a { color: inherit; }
.fan { position: relative; height: clamp(360px, 40vw, 560px); }
.fan .ph { position: absolute; bottom: -14%; width: clamp(150px, 15vw, 220px); aspect-ratio: 340 / 700; border-radius: 15% / 7.3%; background: var(--night); box-shadow: 0 40px 80px -24px var(--shadow-2), inset 0 0 0 2px var(--night-3); }
.fan .ph-scr { position: absolute; inset: 1.8% 3.6%; border-radius: 12% / 5.8%; overflow: hidden; }
.fan .ph-scr img { width: 100%; }
.fan .a { left: 2%; transform: rotate(-7deg); } .fan .b { left: 31%; bottom: -5%; z-index: 2; } .fan .c { left: 60%; transform: rotate(7deg); }
.why { display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.why .body p { font-size: var(--t-lg); line-height: 1.55; }
.kinds { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); margin-top: clamp(40px, 6vw, 72px); }
.kinds .card h3 { font-size: 1.25rem; letter-spacing: -0.02em; }
.kinds .card h3 a { color: inherit; text-decoration: none; }
@media (hover: hover) { .kinds .card h3 a:hover { color: var(--accent); } }
.kinds .card p { color: var(--muted); margin-top: var(--s-2); }
.st4 { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--s-4); list-style: none; padding: 0; margin: 0; counter-reset: s; }
.st4 li { counter-increment: s; padding-top: var(--s-5); border-top: 2px solid var(--line); }
.st4 li::before { content: counter(s); display: block; font: 800 3.4rem/1 var(--display); color: var(--accent); letter-spacing: -0.04em; margin-bottom: var(--s-4); }
.st4 h3 { font-size: 1.2rem; letter-spacing: -0.02em; }
.st4 p { color: var(--muted); margin-top: var(--s-2); }
.pz { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(32px, 6vw, 96px); align-items: center; }
.pz .amt { color: var(--ink); font: 800 clamp(5rem, 3rem + 8vw, 10rem)/0.85 var(--display); letter-spacing: -0.06em; font-variant-numeric: tabular-nums; }
.pz .amt small { font: 500 var(--t-lg) var(--text); letter-spacing: 0; color: var(--muted); }
.pz p { font-size: var(--t-lg); line-height: 1.55; color: var(--muted); }
.pz .ctas { margin-top: var(--s-6); }
.chips { display: flex; flex-wrap: wrap; gap: var(--s-2); list-style: none; margin: 0; padding: 0; }
.chips a { display: inline-flex; align-items: center; min-height: 44px; padding: 0 var(--s-4); border-radius: var(--r-pill); background: var(--surface); border: 1px solid var(--line); color: var(--ink); text-decoration: none; font-weight: 500; transition: border-color 200ms cubic-bezier(0.16, 1, 0.3, 1), color 200ms cubic-bezier(0.16, 1, 0.3, 1); }
@media (hover: hover) { .chips a:hover { border-color: var(--accent); color: var(--accent); } }
.chips a:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.chips + h2 { margin-top: clamp(48px, 7vw, 88px); }
.dir h2 { margin-bottom: var(--s-6); }
.faq-grid { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.end { text-align: center; display: grid; justify-items: center; gap: var(--s-5); }
.end .d24-wrap { width: min(100%, 34rem); text-align: left; padding: var(--s-5); border-radius: var(--r-lg); background: var(--night-2); border: 1px solid var(--night-line); --surface: var(--night-3); --ink: var(--night-ink); --line: var(--night-line); --muted: var(--night-soft); }
@media (max-width: 900px) {
  .zh .wrap, .why, .pz, .faq-grid { grid-template-columns: minmax(0, 1fr); }
  .zh .txt { padding-bottom: 0; }
  .kinds { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
  .st4 { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }
  .fan { height: 340px; max-width: 420px; margin-inline: auto; width: 100%; }
  .fan .ph { width: 150px; }
}
@media (max-width: 520px) {
  .kinds, .st4 { grid-template-columns: minmax(0, 1fr); }
}
</style>
'''
SHOTS = {'taller-mecanico': 5080, 'clinica-dental': 4605, 'peluqueria': 4639, 'panaderia': 4639}
LEAD = {'talleres': 'taller-mecanico', 'clinicas-dentales': 'clinica-dental', 'peluquerias': 'peluqueria', 'restaurantes': 'panaderia'}

def phone(cls, name, lazy=False):
    return (f'<div class="ph {cls}"><div class="ph-scr"><img src="/img/shots/{name}-m.webp" alt="" width="585" '
            f'height="{SHOTS[name]}"{" loading=\"lazy\"" if lazy else ""}></div></div>')

def fan(slug):
    order = ['clinica-dental', 'taller-mecanico', 'peluqueria', 'panaderia']
    lead = LEAD.get(slug)
    if lead:
        order.remove(lead); order.insert(1, lead)
    return '<div class="fan" aria-hidden="true">' + phone('a', order[0]) + phone('b', order[1]) + phone('c', order[2]) + '</div>'

def inner(t):
    return t.decode_contents().strip() if t else ''

def chips(p):
    return '<ul class="chips">' + ''.join(f'<li><a href="{a["href"]}">{a.get_text()}</a></li>' for a in p.find_all('a')) + '</ul>'

def convert(src, slug, head, header, footer, WA):
    s = BeautifulSoup(src, 'html.parser')
    title = s.title.get_text()
    desc = s.find('meta', attrs={'name': 'description'})['content']
    canon = s.find('link', rel='canonical')['href']
    ld = ''.join(str(x) for x in s.find_all('script', type='application/ld+json'))
    secs = s.main.find_all('section', recursive=False)
    hero = secs[0]
    h1 = hero.h1
    for m in h1.find_all('mark'): m.unwrap()
    lede = hero.find(class_='lede')
    for m in lede.find_all('mark'): m.unwrap()
    is_index = slug == '_index'
    crumbs = '' if is_index else '<p class="crumbs"><a href="/diseno-web/">Zonas y sectores</a></p>'
    ctas = '' if is_index else (f'<div class="ctas"><a class="btn btn-p" href="/#presupuesto">Pedir demo gratis</a>'
                                 f'<a class="btn btn-s" href="#precio">Qué incluye</a></div>')
    out = [f'''<section class="zh" aria-labelledby="h1">
  <div class="wrap">
    <div class="txt rv">{crumbs}<h1 id="h1">{inner(h1)}</h1><p class="lead">{inner(lede)}</p>{ctas}</div>
    {fan(slug)}
  </div>
</section>''']
    n = 0
    for sec in secs[1:]:
        n += 1
        sid = f'h-s{n}'
        if sec.find(class_='price'):
            pr = sec.find(class_='price')
            ps = [p for p in pr.find_all('p', recursive=False) if not p.find('a') and 'eyebrow' not in (p.get('class') or [])]
            out.append(f'''<section class="sec night" id="precio" aria-labelledby="{sid}">
  <div class="wrap pz">
    <div class="rv"><h2 id="{sid}" class="vh">Precio cerrado</h2><p class="amt">360 €<small> + IVA</small></p></div>
    <div class="rv">{''.join(f'<p>{inner(p)}</p>' for p in ps)}<div class="ctas"><a class="btn btn-p" href="/#presupuesto">Pedir mi demo gratis</a></div></div>
  </div>
</section>''')
            continue
        h2s = sec.find_all('h2')
        if sec.find('details'):
            q = ''.join(f'<details><summary>{inner(d.summary)}</summary><p>{inner(d.p)}</p></details>' for d in sec.find_all('details'))
            out.append(f'''<section class="sec" id="preguntas" aria-labelledby="{sid}">
  <div class="wrap faq-grid"><h2 id="{sid}" class="rv">{inner(h2s[0])}</h2><div class="faq rv">{q}</div></div>
</section>''')
            continue
        cards = sec.find_all(class_='card')
        if cards and re.match(r'\d\s*·', cards[0].h3.get_text()):
            li = ''.join(f'<li class="rv"><h3>{re.sub(r"^\d\s*·\s*", "", c.h3.get_text())}</h3><p>{inner(c.p)}</p></li>' for c in cards)
            out.append(f'''<section class="sec" aria-labelledby="{sid}">
  <div class="wrap"><div class="sec-head rv"><h2 id="{sid}">{inner(h2s[0])}</h2></div><ol class="st4">{li}</ol></div>
</section>''')
            continue
        if sec.find(class_='links'):
            body = ''
            for i, h in enumerate(h2s):
                hid = sid if i == 0 else f'{sid}-{i}'
                p = h.find_next_sibling('p', class_='links')
                body += f'<h2 id="{hid}" class="rv">{inner(h)}</h2>{chips(p)}'
            extra = sec.find_all('p', class_=False)
            body += ''.join(f'<p class="lead mt-5">{inner(p)}</p>' for p in extra if not p.find_parent(class_='links'))
            out.append(f'''<section class="sec dir" aria-labelledby="{sid}">
  <div class="wrap">{body}</div>
</section>''')
            continue
        # sección de texto (por qué) con o sin tarjetas de tipos de negocio
        ps = [p for p in sec.find_all('p', recursive=False)]
        k = ''
        if cards:
            for c in cards:
                a = c.h3.find('a')
                if a and a.get('style'): del a['style']
            k = '<div class="kinds">' + ''.join(f'<div class="card rv"><h3>{inner(c.h3)}</h3><p>{inner(c.p)[:1].upper() + inner(c.p)[1:]}.</p></div>' for c in cards) + '</div>'
        out.append(f'''<section class="sec" aria-labelledby="{sid}">
  <div class="wrap"><div class="why"><h2 id="{sid}" class="rv">{inner(h2s[0]) if h2s else ''}</h2><div class="body rv">{''.join(f'<p>{inner(p)}</p>' for p in ps)}</div></div>{k}</div>
</section>''')
    out.append(f'''<section class="sec night" aria-labelledby="h-end">
  <div class="wrap end">
    <h2 id="h-end" class="rv">¿Vemos cómo quedaría la vuestra?</h2>
    <p class="lead rv">Escribid el nombre de vuestro negocio y os la mandamos por WhatsApp en menos de 24 h.</p>
    <div class="d24-wrap rv"><div data-demo24="zona-{slug.strip('_')}"></div></div>
  </div>
</section>''')
    page = head(title, desc, canon, extra=CSS + ld + '\n', gancho=True) + '<body>\n' + header('') + '<main>\n' + '\n\n'.join(out) + '\n</main>\n' + footer() + '</body>\n</html>\n'
    return page

def build(wr, head, header, footer, WA, bot_cards):
    for f in sorted(glob.glob(os.path.join(HERE, 'zonas-src', '*.html'))):
        slug = os.path.basename(f)[:-5]
        path = 'diseno-web/index.html' if slug == '_index' else f'diseno-web/{slug}/index.html'
        wr(path, convert(open(f, encoding='utf-8').read(), slug, head, header, footer, WA))
