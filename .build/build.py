# Genera las páginas de mejorapaginas.com a partir de las plantillas de esta carpeta.
# Uso: python3 .build/build.py   (desde la raíz del repositorio)
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from partials import head, header, footer, WA_SVG

def rd(n): return open(os.path.join(HERE, n), encoding='utf-8').read()
def _ver(m):
    import hashlib
    f = os.path.join(ROOT, m.group(2).lstrip('/'))
    v = hashlib.md5(open(f, 'rb').read()).hexdigest()[:8] if os.path.exists(f) else '1'
    return m.group(1) + m.group(2) + '?v=' + v + '"'

def wr(path, s):
    import re as _r
    s = _r.sub(r'((?:href|src)=")(/(?:assets/[^"?]+\.(?:css|js)|img/shots/[^"?]+\.webp|gancho\.js|ph\.js))"', _ver, s)
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s); print('escrito', path)

BOTS = json.load(open(os.path.join(HERE, 'bots.json'), encoding='utf-8'))
BOT_DESC = {
    'Robot Abierto': 'Dice arriba de la web si estáis abiertos y a qué hora cerráis, con festivos y vacaciones.',
    'Robot Citas': 'Vuestros clientes reservan día y hora. A ellos les llega la confirmación y un recordatorio.',
    'Robot Reseñas': 'Al día siguiente de cada cita, pide una reseña en Google con el enlace directo.',
    'Robot Asistente': 'Responde al momento, a cualquier hora, lo que más os preguntan.',
    'Robot Vuelve': 'Avisa a vuestro cliente cuando toca volver, con un enlace para pedir cita.',
    'Robot Vigilante': 'Revisa vuestra web cada hora y os avisa si deja de funcionar.',
}
def bot_cards(names=None):
    out = []
    for n, d in BOT_DESC.items():
        svg = BOTS[n].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1)
        out.append(f'<article class="bot-card">{svg}<h3>{n.replace("Robot ", "")}</h3><p>{d}</p><p class="price">5 € al mes</p></article>')
    return '\n      '.join(out)

EXAMPLES = [
    ('taller-mecanico', 'Taller mecánico', 'Talleres Ribera Motor', 'Cita, pre-ITV y WhatsApp', 6575),
    ('clinica-dental', 'Clínica dental', 'Clínica Dental Sonrisa Clara', 'Tratamientos claros y cita', 6036),
    ('peluqueria', 'Peluquería', 'Estudio Malva Peluqueros', 'Servicios y reserva por WhatsApp', 5276),
    ('panaderia', 'Panadería', 'Forn de la Plaça', 'Encargos y horario siempre al día', 5816),
]
def example_cards():
    out = []
    for slug, sector, name, line, h in EXAMPLES:
        out.append(f'''<article class="ex-card">
        <div class="ph"><div class="ph-scr"><img src="/img/shots/{slug}-m.webp" alt="Web de ejemplo de {name}, {sector.lower()}" width="585" height="{h}" loading="lazy" decoding="async"></div></div>
        <div><h3>{sector}</h3><p>{name}: {line.lower()}.</p></div>
        <a class="btn-link" href="/ejemplos/{slug}/">Abrir el ejemplo</a>
      </article>''')
    return '\n      '.join(out)

def example_tabs():
    tabs = ''.join(f'<button type="button" role="tab">{sec}</button>' for slug, sec, name, line, h in EXAMPLES)
    panels = []
    for slug, sec, name, line, h in EXAMPLES:
        panels.append(f'''<div class="ex-panel" role="tabpanel">
        <div class="ex-vis">
          <div class="ex-desk"><img src="/img/shots/{slug}-d.webp" alt="" width="1440" height="900" loading="lazy" decoding="async"></div>
          <div class="ph ex-ph"><div class="ph-scr"><img class="scrolly" src="/img/shots/{slug}-m.webp" alt="Web de ejemplo de {name}, {sec.lower()}, en el móvil" width="585" height="{h}" loading="lazy" decoding="async"></div></div>
        </div>
        <div class="ex-info">
          <h3>{name}</h3>
          <p>{sec}: {line[0].lower() + line[1:]}.</p>
          <div class="ctas"><a class="btn btn-p" href="/ejemplos/{slug}/">Abrir el ejemplo</a><a class="btn btn-s" href="#presupuesto">Quiero una así</a></div>
        </div>
      </div>''')
    return tabs, '\n      '.join(panels)

def bot_svgs(s):
    import re as _re
    return _re.sub(r'\{\{BOT:([^}]+)\}\}', lambda m: BOTS[m.group(1)].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1), s)

def build_home():
    t = rd('home.html')
    h = head('Diseño de páginas web para negocios: 360 € · MejoraPaginas',
             'Diseño de páginas web para negocios en Valencia y toda España: web nueva o renovada por 360 €, publicada al día siguiente del pago. Demo gratis antes de pagar.',
             'https://mejorapaginas.com/',
             extra='<link rel="stylesheet" href="/assets/home.css">\n' + rd('jsonld.html') + '\n',
             engine=True, gancho=True)
    t = (t.replace('{{HEAD}}', h).replace('{{HEADER}}', header()).replace('{{FOOTER}}', footer())
          .replace('{{BOTS}}', bot_cards()).replace('{{EX_TABS}}', example_tabs()[0]).replace('{{EX_PANELS}}', example_tabs()[1])
          .replace('{{SVC}}', rd('svc.js')).replace('{{WA}}', WA_SVG))
    wr('index.html', bot_svgs(t))

if __name__ == '__main__':
    which = sys.argv[1:] or ['home']
    if 'home' in which: build_home()
    for w in which:
        if w != 'home':
            mod = __import__('page_' + w); mod.build(wr, head, header, footer, WA_SVG, bot_cards)
