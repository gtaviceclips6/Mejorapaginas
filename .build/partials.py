# Piezas comunes de mejorapaginas.com: cabecera, pie y <head>. Las usan build.py y las páginas generadas.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ZONAS = json.load(open(os.path.join(HERE, 'zonas.json'), encoding='utf-8'))
WA_NUM = '34634045679'
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.4 2.6 1.6.3.2.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%232445d4'/%3E%3Cpath d='M9 22V10l7 7 7-7v12' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E"

def head(title, desc, canonical, extra='', robots=None, og=True, engine=False, gancho=False, gtag=True):
    r = f'<meta name="robots" content="{robots}">\n' if robots else ''
    ogt = (f'<meta property="og:type" content="website"><meta property="og:site_name" content="MejoraPaginas"><meta property="og:locale" content="es_ES">\n'
           f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canonical}"><meta name="twitter:card" content="summary">\n') if og else ''
    eng = '<link rel="stylesheet" href="/assets/scrollcraft.css">\n' if engine else ''
    gt = ('<script async src="https://www.googletagmanager.com/gtag/js?id=G-NR6P39ZSTB"></script>\n'
          "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-NR6P39ZSTB');</script>\n") if gtag else ''
    g = '<script src="/gancho.js" defer></script>\n' if gancho else ''
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{r}{ogt}<meta name="theme-color" content="#f7f8fc">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
{eng}<link rel="stylesheet" href="/assets/mp.css">
{extra}<script>document.documentElement.classList.add('js');</script>
{gt}<script src="/ph.js" defer></script>
{g}<script src="/assets/mp.js" defer></script>
</head>
'''

IC = {
 'phone': '<path d="M8 3h8a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M11 18h2"/>',
 'list': '<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6h.01M4 12h.01M4 18h.01"/>',
 'tag': '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><path d="M8 8h.01"/>',
 'map': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 'bot': '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>',
 'cart': '<path d="M4 5h2l2 11h10l2-8H7"/><circle cx="10" cy="20" r="1"/><circle cx="17" cy="20" r="1"/>',
 'play': '<circle cx="12" cy="12" r="9"/><path d="M10 9l5 3-5 3z"/>',
 'steps': '<path d="M4 18h5v-5h5V8h6"/>',
 'help': '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.7.3-1 .8-1 1.7M12 17h.01"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'net': '<circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><circle cx="5" cy="19" r="2"/><circle cx="19" cy="19" r="2"/><path d="M7 7l3 3M17 7l-3 3M7 17l3-3M17 17l-3-3"/>',
}
MENU = [
 ('webs', 'Webs', [('/#ejemplos', 'phone', 'Ejemplos', 'Cuatro webs de muestra'), ('/#servicios', 'list', 'Qué incluye', 'Buscad por necesidad o negocio'), ('/#precio', 'tag', 'Precio', '360 € + IVA, cerrado'), ('/diseno-web/', 'map', 'Zonas y sectores', 'Vuestro pueblo o vuestro gremio')]),
 ('planes', 'Pequerobots', [('/planes/', 'bot', 'Los 12 robots', 'Qué hace cada uno'), ('/planes/#pedir', 'cart', 'Elegir robots', 'Desde 5 € al mes'), ('/ejemplos/taller-mecanico/#cita', 'play', 'Verlos trabajar', 'En una web de ejemplo')]),
 ('red', 'La Red', None),
 ('ayuda', 'Ayuda', [('/#como', 'steps', 'Cómo funciona', 'De la demo a la web publicada'), ('/#preguntas', 'help', 'Preguntas', 'Las dudas de siempre'), ('https://wa.me/34634045679?text=Hola%2C%20tengo%20una%20duda%20sobre%20mi%20web', 'chat', 'Escribidnos', 'WhatsApp, 634 045 679')]),
]
NAV = [('/#ejemplos', 'Ejemplos', 'ejemplos'), ('/#precio', 'Precio', 'precio'), ('/planes/', 'Pequerobots', 'planes'), ('/red/', 'La Red', 'red'), ('/#preguntas', 'Preguntas', 'preguntas')]

def _ic(k):
    return f'<svg class="mi-ic" viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'

def header(active='', promo=True):
    items = []
    for key, label, sub in MENU:
        cur = ' aria-current="page"' if key == active else ''
        if not sub:
            items.append(f'<li class="nv-i"><a class="nv-top" href="/red/"{cur}>{label}</a></li>')
            continue
        links = ''.join(
            f'<li><a class="mi" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if h.startswith("http") else ""}>{_ic(ic)}<span><b>{t}</b><small>{d}</small></span></a></li>'
            for h, ic, t, d in sub)
        items.append(f'<li class="nv-i has-sub"><button class="nv-top" type="button" aria-expanded="false" aria-controls="sub-{key}"{" data-current" if key == active else ""}>{label}<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
                     f'<div class="sub" id="sub-{key}"><ul>{links}</ul></div></li>')
    p = (f'<div class="promo" data-promo-block hidden>Diciembre: vuestra web por <s>360 €</s> <b>288 € + IVA</b> hasta el 31. '
         f'<a data-promo="banner" href="https://wa.me/{WA_NUM}?text=Hola%2C%20quiero%20la%20oferta%20de%20diciembre%3A%20mi%20web%20con%20un%2020%20%25%20de%20descuento%20%28288%20%E2%82%AC%20%2B%20IVA%20en%20vez%20de%20360%20%E2%82%AC%29." target="_blank" rel="noopener">Pedirlo por WhatsApp</a></div>\n') if promo else ''
    return f'''{p}<header class="bar">
  <div class="bar-in">
    <a class="word" href="/" aria-label="MejoraPaginas, portada">Mejora<span>Paginas</span></a>
    <nav class="nv" aria-label="Menú principal"><ul class="nav-links">{''.join(items)}</ul></nav>
    <a class="btn btn-p btn-sm" href="/#presupuesto">Pedir demo gratis</a>
    <button class="menu-btn" type="button" aria-label="Abrir el menú" aria-expanded="false"><span class="mb-l"></span><span class="mb-l"></span></button>
  </div>
</header>
'''

def footer():
    pueblos = [z for z in ZONAS if not any(s in z[0] for s in ('restaurantes', 'clinicas', 'talleres', 'peluquerias', 'reformas', 'inmobiliarias', 'gestorias', 'academias'))]
    sectores = [z for z in ZONAS if z not in pueblos]
    pz = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in pueblos)
    sz = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in sectores)
    return f'''<footer class="foot">
  <div class="wrap">
    <p class="foot-big" aria-hidden="true">Mejora<span>Paginas</span></p>
    <div class="foot-grid">
      <div>
        <p class="lead">Webs para negocios de toda España, desde Valencia. 360 € + IVA, publicada al día siguiente del pago.</p>
        <div class="ctas foot-cta"><a class="btn btn-p" href="https://wa.me/{WA_NUM}?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20una%20web%20para%20mi%20negocio" target="_blank" rel="noopener">{WA_SVG}634 045 679</a></div>
      </div>
      <div><h3 class="fh">MejoraPaginas</h3><ul><li><a href="/#ejemplos">Ejemplos</a></li><li><a href="/#precio">Precio</a></li><li><a href="/planes/">Pequerobots</a></li><li><a href="/red/">La Red</a></li><li><a href="/oferta/">Oferta</a></li><li><a href="/#presupuesto">Pedir presupuesto</a></li></ul></div>
      <div><h3 class="fh">Por sector</h3><ul>{sz}</ul></div>
      <div><h3 class="fh">Por zona</h3><ul class="foot-zones">{pz}</ul></div>
    </div>
    <div class="foot-base"><span>© <span data-year>2026</span> MejoraPaginas</span><span>El dominio y el correo siempre a vuestro nombre.</span></div>
  </div>
</footer>
'''
