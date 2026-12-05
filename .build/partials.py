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

NAV = [('/#ejemplos', 'Ejemplos', 'ejemplos'), ('/#precio', 'Precio', 'precio'), ('/planes/', 'Pequerobots', 'planes'), ('/red/', 'La Red', 'red'), ('/#preguntas', 'Preguntas', 'preguntas')]

def header(active='', promo=True):
    links = ''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a></li>' for h, t, k in NAV)
    p = (f'<div class="promo" data-promo-block hidden>Diciembre: vuestra web por <s>360 €</s> <b>288 € + IVA</b> hasta el 31. '
         f'<a data-promo="banner" href="https://wa.me/{WA_NUM}?text=Hola%2C%20quiero%20la%20oferta%20de%20diciembre%3A%20mi%20web%20con%20un%2020%20%25%20de%20descuento%20%28288%20%E2%82%AC%20%2B%20IVA%20en%20vez%20de%20360%20%E2%82%AC%29." target="_blank" rel="noopener">Pedirlo por WhatsApp</a></div>\n') if promo else ''
    return f'''{p}<header class="bar">
  <div class="bar-in">
    <a class="word" href="/" aria-label="MejoraPaginas, portada">Mejora<span>Paginas</span></a>
    <nav aria-label="Secciones"><ul class="nav-links">{links}</ul></nav>
    <a class="btn btn-p btn-sm" href="/#presupuesto">Pedir demo gratis</a>
    <button class="menu-btn" type="button" aria-label="Menú" aria-expanded="false"><svg viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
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
