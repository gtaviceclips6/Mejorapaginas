# /ejemplos/* · las cuatro webs de muestra, rehechas con el combo (datos por sector + hallmark + Emil + mobile-native).
# Negocios inventados (lo dice la franja). Cada una con una estructura distinta. Los robots del taller funcionan de verdad.

SVG = {
 'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 21l1.6-4.7A9 9 0 1 1 8 20z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 1c-1-.5-2-1.5-2.5-2.5l1-1-1-2z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'check': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>',
}

BASE = '''
*,*::before,*::after{box-sizing:border-box}
html,body{overflow-x:clip}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.6 var(--body);-webkit-font-smoothing:antialiased;-webkit-tap-highlight-color:transparent}
img,svg{display:block;max-width:100%}
h1,h2,h3{margin:0;font-family:var(--head);font-weight:var(--hw);line-height:1.02;letter-spacing:var(--ht);text-wrap:balance;overflow-wrap:break-word;min-width:0}
p{margin:0}
a{color:inherit}
.wrap{width:min(100% - 2*var(--g),1200px);margin-inline:auto}
:root{--g:clamp(20px,4vw,48px);--e:cubic-bezier(.16,1,.3,1)}
.demo-bar{background:var(--ink);color:var(--bg);font-size:.85rem;text-align:center;padding:9px var(--g)}
.demo-bar a{color:inherit;font-weight:600}
.nav{position:sticky;top:0;z-index:50;background:color-mix(in oklab,var(--bg) 82%,transparent);backdrop-filter:blur(16px) saturate(1.5);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;gap:20px;min-height:68px}
.logo{font:var(--hw) 1.2rem/1 var(--head);letter-spacing:-.02em;text-decoration:none;margin-right:auto;display:flex;align-items:center;gap:10px}
.logo i{width:30px;height:30px;border-radius:9px;background:var(--brand);display:grid;place-items:center;color:var(--on);font:800 .9rem var(--head);font-style:normal}
.nav nav{display:flex;gap:4px}
.nav nav a{text-decoration:none;font-size:.95rem;padding:10px 14px;border-radius:999px;color:var(--soft);transition:background-color .2s var(--e),color .2s var(--e)}
@media (hover:hover){.nav nav a:hover{background:var(--tint);color:var(--ink)}}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 24px;border-radius:var(--br);border:0;font:600 1rem var(--body);text-decoration:none;cursor:pointer;transition:transform .12s var(--e),background-color .2s var(--e),box-shadow .2s var(--e)}
.btn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.btn:active{transform:scale(.97)}
.b1{background:var(--brand);color:var(--on);box-shadow:0 12px 30px -12px var(--brand)}
.b2{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line2)}
@media (hover:hover){.b1:hover{box-shadow:0 16px 40px -12px var(--brand)}.b2:hover{background:var(--tint)}}
.btn-sm{min-height:44px;padding:0 18px;font-size:.95rem}
:focus-visible{outline:3px solid var(--brand);outline-offset:3px}
.open{justify-self:start;display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:999px;font-size:.9rem;font-weight:600;background:var(--tint);color:var(--ink)}
.open i{width:9px;height:9px;border-radius:50%;background:#9aa3b2}
.open.on i{background:#16a34a;box-shadow:0 0 0 4px color-mix(in oklab,#16a34a 22%,transparent);animation:pulse 2s ease-in-out infinite}
@keyframes pulse{50%{box-shadow:0 0 0 8px color-mix(in oklab,#16a34a 0%,transparent)}}
section{padding:clamp(72px,10vw,128px) 0}
.sh{display:grid;gap:14px;max-width:44rem;margin-bottom:clamp(36px,5vw,56px)}
.sh h2{font-size:clamp(2.2rem,1.4rem + 3vw,4rem)}
.sh p{color:var(--soft);font-size:1.15rem}
.rv{opacity:1}
.js .rv{opacity:0;transform:translateY(22px);transition:opacity .8s var(--e),transform .8s var(--e)}
.js .rv.in{opacity:1;transform:none}
.why-l{list-style:none;margin:0;padding:0;display:grid;gap:0}
.why-l li{display:grid;grid-template-columns:auto 1fr;gap:clamp(16px,3vw,40px);align-items:baseline;padding:clamp(20px,3vw,32px) 0;border-top:1px solid var(--line)}
.why-l li:last-child{border-bottom:1px solid var(--line)}
.why-l b{font:var(--hw) clamp(1rem,.9rem + .4vw,1.2rem)/1 var(--head);color:var(--brand);font-variant-numeric:tabular-nums}
.why-l span{font:var(--hw) clamp(1.5rem,1rem + 2.2vw,2.6rem)/1.1 var(--head);letter-spacing:var(--ht)}
.ct{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.info{display:grid;gap:12px}
.info>a,.info>div:not(.sh){display:grid;grid-template-columns:48px 1fr;gap:16px;align-items:center;padding:16px;border-radius:var(--cr);background:var(--card);border:1px solid var(--line);text-decoration:none;transition:transform .2s var(--e),border-color .2s var(--e)}
@media (hover:hover){.info a:hover{transform:translateY(-2px);border-color:var(--brand)}}
.info svg{width:48px;height:48px;padding:12px;border-radius:14px;background:var(--tint);fill:none;stroke:var(--brand);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.info small{display:block;color:var(--soft);font-size:.85rem}
.info b{font-weight:600}
form.f{display:grid;gap:12px;padding:clamp(20px,3vw,32px);border-radius:var(--cr);background:var(--card);border:1px solid var(--line);box-shadow:0 30px 60px -40px rgba(0,0,0,.35)}
form.f h3{font-size:1.6rem;margin-bottom:6px}
form.f label{display:grid;gap:6px;font-size:.9rem;font-weight:600}
form.f input,form.f textarea{font:400 16px var(--body);color:var(--ink);background:var(--bg);border:1.5px solid var(--line);border-radius:12px;padding:14px;width:100%;transition:border-color .2s var(--e)}
form.f input:focus,form.f textarea:focus{outline:none;border-color:var(--brand)}
form.f textarea{min-height:110px;resize:vertical}
.okm{font-weight:600;color:var(--brand);min-height:1.4em}
footer{padding:48px 0 110px;border-top:1px solid var(--line);color:var(--soft);font-size:.95rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:12px 24px;justify-content:space-between}
.fab{position:fixed;right:18px;bottom:18px;z-index:60;width:60px;height:60px;border-radius:50%;background:#25d366;display:grid;place-items:center;box-shadow:0 14px 30px -8px rgba(0,0,0,.35);transition:transform .2s var(--e)}
.fab svg{width:30px;height:30px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.fab:active{transform:scale(.94)}
.callbar{display:none}
@media (max-width:860px){
 .nav nav{display:none}
 .ct{grid-template-columns:minmax(0,1fr)}
 .callbar{display:grid;grid-template-columns:1fr 1fr;gap:8px;position:fixed;left:8px;right:84px;bottom:18px;z-index:59}
 .callbar .btn{min-height:56px;padding:0 12px}
}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}}
'''

def page(e):
    s = e['slug']
    tabs = ''.join(f'<li class="svc rv"><b>{str(i+1).zfill(2)}</b><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(e['svc']))
    why = ''.join(f'<li class="rv"><b>{str(i+1).zfill(2)}</b><span>{w}</span></li>' for i, w in enumerate(e['why']))
    cita = ''
    if s == 'taller-mecanico':
        cita = '''<section id="cita" class="cita"><div class="wrap"><div class="sh rv"><h2>Cita y presupuesto, sin llamar.</h2><p>Funciona de verdad: son Pequerobots. Al pedir cita, el taller recibe un aviso y tú la confirmación.</p></div><div class="cg"><div id="robot-citas"></div><div id="robot-presupuestos"></div></div></div></section>'''
    robots = '<script src="/robots/robots.js" data-site="demo-taller" data-color="#dc2626" defer></script>' if s == 'taller-mecanico' else ''
    form_attr = ' data-robot="contacto"' if s == 'taller-mecanico' else ''
    hours_js = repr(e['hours'])
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e['title']}</title>
<meta name="description" content="{e['desc']}">
<meta name="robots" content="noindex,follow">
<meta name="theme-color" content="{e['theme']}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%232445d4'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{e['fonts']}&display=swap" rel="stylesheet">
<style>
/* Hallmark · shape: {e['shape']} · genre: editorial · theme: custom (sector palette from combo data) · job: book/call · draw: none (combo-mejorapaginas, example site)
 * hero: {e['hero_note']} · nav: sticky bar with call · footer: one line · imagery: own SVG illustration · signature: {e['sig']}
 * waive 46a: invented business, labelled in the demo bar
 * axes: {e['axes']} · posture: expressive · contrast: pass · fold: pass · v2.0.0 */
:root{{{e['tokens']}}}
{BASE}
{e['css']}
</style>
</head><body>
<div class="demo-bar">Ejemplo de web hecho por MejoraPaginas · Negocio inventado · <a href="/#presupuesto">Pide la demo de tu negocio</a></div>
<header class="nav"><div class="wrap"><a class="logo" href="#top"><i>{e['mono']}</i>{e['name']}</a><nav aria-label="Secciones"><a href="#servicios">Servicios</a><a href="#por-que">Por qué nosotros</a><a href="#contacto">Contacto</a></nav><a class="btn b1 btn-sm" href="tel:+34900000000">{SVG['phone']}Llamar</a></div></header>
<main id="top">
{e['hero']}
<section id="servicios" class="svcs"><div class="wrap"><div class="sh rv"><h2>{e['svc_h']}</h2><p>{e['svc_p']}</p></div><ol class="svc-l">{tabs}</ol></div></section>
<section id="por-que" class="why"><div class="wrap"><div class="sh rv"><h2>Por qué elegirnos.</h2></div><ul class="why-l">{why}</ul></div></section>
{cita}
<section id="contacto" class="contact"><div class="wrap ct">
  <div class="info rv"><div class="sh"><h2>Ven a vernos.</h2><p><span class="open" data-open><i></i><span>Horario</span></span></p></div>
    <div>{SVG['pin']}<span><small>Dirección</small><b>Calle de ejemplo, 1 · {e['town']}</b></span></div>
    <a href="tel:+34900000000">{SVG['phone']}<span><small>Teléfono y WhatsApp</small><b>900 000 000 (de ejemplo)</b></span></a>
    <a href="mailto:hola@ejemplo.es">{SVG['mail']}<span><small>Email</small><b>hola@ejemplo.es</b></span></a>
    <div>{SVG['clock']}<span><small>Horario</small><b>{e['hours_txt']}</b></span></div>
  </div>
  <form class="f rv" id="f"{form_attr}><h3>Escríbenos</h3>
    <label>Nombre<input name="nombre" autocomplete="name" required></label>
    <label>Teléfono<input name="telefono" type="tel" autocomplete="tel" required></label>
    <label>Email (opcional)<input name="email" type="email" autocomplete="email"></label>
    <label>¿En qué podemos ayudarte?<textarea name="mensaje"></textarea></label>
    <button class="btn b1" type="submit">Enviar</button><p class="okm" id="ok" role="status"></p>
  </form>
</div></section>
</main>
<footer><div class="wrap"><span>{e['name']} · {e['town']}</span><span>Ejemplo de web hecho por <a href="/">MejoraPaginas</a></span></div></footer>
<div class="callbar"><a class="btn b1" href="tel:+34900000000">{SVG['phone']}Llamar</a><a class="btn b2" href="#{'cita' if s == 'taller-mecanico' else 'contacto'}">{e['cta2']}</a></div>
<a class="fab" href="#contacto" aria-label="WhatsApp">{SVG['wa']}</a>
<script>
document.documentElement.classList.add('js');
(function(){{
  var H={hours_js};
  function st(){{var n=new Date(),d=n.getDay(),t=n.getHours()+n.getMinutes()/60,r=H[d]||[];for(var i=0;i<r.length;i++)if(t>=r[i][0]&&t<r[i][1])return 'Abierto ahora · cierra a las '+fmt(r[i][1]);for(var k=1;k<8;k++){{var dd=(d+k-1)%7,rr=H[dd]||[];if(k===1){{for(var j=0;j<rr.length;j++)if(rr[j][0]>t)return 'Cerrado · abre hoy a las '+fmt(rr[j][0]);}}else if(rr.length)return 'Cerrado · abre '+(k===2?'mañana':['el domingo','el lunes','el martes','el miércoles','el jueves','el viernes','el sábado'][dd])+' a las '+fmt(rr[0][0]);}}return 'Cerrado';}}
  function fmt(h){{var m=Math.round((h%1)*60);return Math.floor(h)+':'+(m<10?'0':'')+m;}}
  document.querySelectorAll('[data-open]').forEach(function(el){{var t=st();el.classList.toggle('on',t.indexOf('Abierto')===0);el.querySelector('span').textContent=t;}});
  if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');io.unobserve(x.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});document.querySelectorAll('.rv').forEach(function(el,i){{el.style.transitionDelay=(i%4)*60+'ms';io.observe(el);}});}}else document.querySelectorAll('.rv').forEach(function(el){{el.classList.add('in');}});
  {'' if s == 'taller-mecanico' else "document.getElementById('f').addEventListener('submit',function(e){e.preventDefault();document.getElementById('ok').textContent='Mensaje enviado (ejemplo)';this.reset()});"}
  {e.get('js','')}
}})();
</script>
<script src="/ph.js" defer></script>
{robots}
</body></html>
'''

# ---------------- las cuatro webs ----------------
E = []

# 1 · TALLER: oscuro e industrial, rueda que gira y seguimiento del coche por WhatsApp
E.append(dict(slug='taller-mecanico', name='Talleres Ribera Motor', mono='R', town='Alzira', theme='#0f172a',
  title='Taller mecánico en Alzira · Ejemplo de web · MejoraPaginas',
  desc='Ejemplo de web para taller mecánico en Alzira hecho por MejoraPaginas. Negocio inventado para mostrar el estilo de nuestras webs.',
  fonts='family=Archivo:wght@500;700;800;900&family=Inter:wght@400;500;600',
  shape='split hero over a dark workshop', hero_note='dark split, the headline left and a live repair tracker right', sig='the repair tracker that advances like the WhatsApp updates', axes='dark/sans/cool',
  tokens='--bg:#0b1120;--ink:#f1f5f9;--soft:#94a3b8;--line:#1e293b;--line2:#334155;--card:#111a2e;--tint:#16213a;--brand:#dc2626;--on:#fff;--head:"Archivo",system-ui,sans-serif;--body:"Inter",system-ui,sans-serif;--hw:900;--ht:-.035em;--br:14px;--cr:20px',
  svc_h='Todo lo que necesita tu coche.', svc_p='Mecánica general, neumáticos, revisiones y pre-ITV. Presupuesto antes de tocar nada.',
  svc=[('Mecánica general', 'Frenos, embrague, distribución y diagnosis.'), ('Pre-ITV y revisiones', 'Lo dejamos listo para pasar la ITV a la primera.'), ('Neumáticos', 'Montaje, equilibrado y alineación.'), ('Cambio de aceite', 'Aceite y filtros adecuados para tu coche.')],
  why=['Presupuesto cerrado antes de empezar', 'Te avisamos por WhatsApp cuando esté listo', 'Más de 20 años arreglando coches en la Ribera'],
  hours={1: [[8, 13.5], [15.5, 19]], 2: [[8, 13.5], [15.5, 19]], 3: [[8, 13.5], [15.5, 19]], 4: [[8, 13.5], [15.5, 19]], 5: [[8, 13.5], [15.5, 19]]},
  hours_txt='Lunes a viernes 8:00–13:30 y 15:30–19:00', cta2='Pedir cita',
  hero='''<section class="hero"><div class="wrap hg">
  <div class="hc"><p class="open" data-open><i></i><span>Horario</span></p><h1>Tu coche, en manos de mecánicos de confianza.</h1><p class="lead">Taller en Alzira. Presupuesto cerrado antes de tocar nada y aviso por WhatsApp cuando esté listo.</p><div class="row"><a class="btn b1" href="tel:+34900000000">''' + SVG['phone'] + '''Llamar ahora</a><a class="btn b2" href="#cita">Pedir cita</a></div></div>
  <div class="trk rv" aria-label="Así te avisamos de cómo va tu coche">
    <svg class="wheel" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92" class="tyre"/><circle cx="100" cy="100" r="58" class="rim"/><g class="spokes"><path d="M100 46v108M46 100h108M62 62l76 76M138 62l-76 76"/></g><circle cx="100" cy="100" r="16" class="hub"/></svg>
    <div class="trk-card"><p class="trk-h">Seat Ibiza · 1234 ABC</p><ol class="steps"><li>Recibido en el taller</li><li>Diagnóstico hecho</li><li>Reparando</li><li>Listo para recoger</li></ol><p class="trk-wa">''' + SVG['wa'] + '''<span>Te lo contamos por WhatsApp</span></p></div>
  </div>
</div></section>''',
  css='''
.hero{padding:clamp(48px,8vw,110px) 0 clamp(64px,9vw,120px);background:radial-gradient(ellipse 60% 70% at 80% 30%,#1e293b,transparent 70%),linear-gradient(#0b1120,#0b1120);position:relative;overflow:hidden}
.hero::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(-45deg,transparent 0 22px,rgba(255,255,255,.018) 22px 23px);pointer-events:none}
.hg{position:relative;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(32px,5vw,72px);align-items:center}
.hc{display:grid;gap:22px;justify-items:start}
.hero h1{font-size:clamp(2.8rem,1.4rem + 5vw,5.6rem);text-transform:none}
.lead{font-size:1.2rem;color:var(--soft);max-width:34rem}
.row{display:flex;flex-wrap:wrap;gap:12px}
.trk{position:relative;display:grid;place-items:center;min-height:440px}
.wheel{position:absolute;width:min(110%,480px);opacity:.55;animation:spin 14s linear infinite}
.wheel .tyre{fill:none;stroke:#334155;stroke-width:22}
.wheel .rim{fill:none;stroke:#64748b;stroke-width:6}
.wheel .spokes path{stroke:#94a3b8;stroke-width:8;stroke-linecap:round}
.wheel .hub{fill:var(--brand)}
@keyframes spin{to{transform:rotate(360deg)}}
.trk-card{position:relative;width:min(100%,330px);padding:22px;border-radius:22px;background:rgba(17,26,46,.82);border:1px solid #334155;backdrop-filter:blur(14px);box-shadow:0 40px 80px -30px #000;display:grid;gap:14px}
.trk-h{font:800 1.05rem var(--head);letter-spacing:-.01em}
.steps{list-style:none;margin:0;padding:0;display:grid;gap:10px;counter-reset:s}
.steps li{counter-increment:s;display:grid;grid-template-columns:28px 1fr;gap:12px;align-items:center;color:var(--soft);font-size:.95rem;transition:color .4s var(--e)}
.steps li::before{content:counter(s);width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font:700 .8rem var(--body);background:#1e293b;color:var(--soft);transition:background-color .4s var(--e),color .4s var(--e)}
.steps li.done{color:var(--ink)}.steps li.done::before{content:"✓";background:#16a34a;color:#fff}
.steps li.now{color:var(--ink);font-weight:600}.steps li.now::before{background:var(--brand);color:#fff}
.trk-wa{display:flex;gap:10px;align-items:center;font-size:.9rem;color:#4ade80}
.trk-wa svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2}
.svc-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.svc{display:grid;grid-template-columns:auto 1fr;gap:20px;padding:clamp(22px,3vw,34px);border-radius:var(--cr);background:var(--card);border:1px solid var(--line);transition:border-color .25s var(--e),transform .25s var(--e)}
@media (hover:hover){.svc:hover{border-color:var(--brand);transform:translateY(-3px)}}
.svc b{font:900 2.4rem/1 var(--head);color:var(--brand)}
.svc h3{font-size:1.6rem;margin-bottom:6px}.svc p{color:var(--soft)}
.why{background:#0f172a}
.cita{background:#0f172a;border-top:1px solid var(--line)}
.cg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.cg .mprb{color:#0f1b33}
@media (max-width:860px){.hg,.cg{grid-template-columns:minmax(0,1fr)}.trk{min-height:360px}.svc-l{grid-template-columns:minmax(0,1fr)}}
''',
  js='''var li=[].slice.call(document.querySelectorAll('.steps li')),k=0;function tick(){li.forEach(function(x,i){x.className=i<k?'done':i===k?'now':'';});k=(k+1)%(li.length+1);}tick();if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(tick,1800);'''))

# 2 · CLÍNICA: clara y aérea, sonrisa de cristal y cita de valoración
E.append(dict(slug='clinica-dental', name='Clínica Dental Sonrisa Clara', mono='S', town='Gandia', theme='#f0f9ff',
  title='Clínica dental en Gandia · Ejemplo de web · MejoraPaginas',
  desc='Ejemplo de web para clínica dental en Gandia hecho por MejoraPaginas. Negocio inventado para mostrar el estilo de nuestras webs.',
  fonts='family=Figtree:wght@400;500;600;700;800',
  shape='centered airy hero with a glass tooth', hero_note='centered light, a glass tooth breathing behind the headline', sig='the glass tooth and the first-visit card', axes='light/sans/cool',
  tokens='--bg:#f6fbff;--ink:#0c3a5c;--soft:#4b6b82;--line:#d6ecf8;--line2:#a9d6f0;--card:#fff;--tint:#e6f4fd;--brand:#0284c7;--on:#fff;--head:"Figtree",system-ui,sans-serif;--body:"Figtree",system-ui,sans-serif;--hw:800;--ht:-.04em;--br:999px;--cr:26px',
  svc_h='Cuidamos toda tu boca.', svc_p='Odontología general, ortodoncia invisible e implantes en Gandia.',
  svc=[('Odontología general', 'Revisiones, empastes y limpiezas.'), ('Estética dental', 'Blanqueamiento y carillas.'), ('Implantes', 'Recupera piezas con un resultado natural.'), ('Odontopediatría', 'Cuidamos la boca de los más pequeños.')],
  why=['Te explicamos cada tratamiento antes de empezar', 'Cita por teléfono o WhatsApp', 'Más de 10 años cuidando sonrisas en Gandia'],
  hours={1: [[9.5, 14], [16, 20.5]], 2: [[9.5, 14], [16, 20.5]], 3: [[9.5, 14], [16, 20.5]], 4: [[9.5, 14], [16, 20.5]], 5: [[9.5, 15]]},
  hours_txt='Lunes a jueves 9:30–14:00 y 16:00–20:30 · Viernes 9:30–15:00', cta2='Pedir cita',
  hero='''<section class="hero"><div class="wrap hc">
  <div class="tooth" aria-hidden="true"><svg viewBox="0 0 200 220"><defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#dff1fd"/><stop offset="1" stop-color="#9fd3f3"/></linearGradient></defs><path d="M100 30c-22-18-70-16-74 26-3 32 12 48 18 82 5 30 8 60 22 60 16 0 14-40 34-40s18 40 34 40c14 0 17-30 22-60 6-34 21-50 18-82-4-42-52-44-74-26z" fill="url(#tg)" stroke="#bfe3f8" stroke-width="2"/><path d="M58 52c10-10 28-10 38 0" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none" opacity=".9"/></svg></div>
  <p class="open" data-open><i></i><span>Horario</span></p>
  <h1>Una sonrisa sana, sin miedo al dentista.</h1>
  <p class="lead">Clínica dental en Gandia. Primera visita para valorar tu caso y explicarte cada paso.</p>
  <div class="row"><a class="btn b1" href="#contacto">Pedir cita de valoración</a><a class="btn b2" href="tel:+34900000000">''' + SVG['phone'] + '''Llamar</a></div>
</div></section>''',
  css='''
.hero{padding:clamp(56px,9vw,120px) 0 clamp(72px,10vw,130px);text-align:center;position:relative;overflow:hidden;background:radial-gradient(ellipse 50% 60% at 50% 40%,#dff1fd,transparent 70%)}
.hc{display:grid;justify-items:center;gap:22px;position:relative}
.hc .open{justify-self:center}
.tooth{width:clamp(120px,16vw,180px);animation:breathe 6s ease-in-out infinite;filter:drop-shadow(0 30px 40px rgba(2,132,199,.25))}
@keyframes breathe{50%{transform:translateY(-10px) rotate(-3deg)}}
.hero h1{font-size:clamp(2.8rem,1.4rem + 5.4vw,6rem);max-width:14ch}
.lead{font-size:1.2rem;color:var(--soft);max-width:34rem}
.row{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.svc-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.svc{display:grid;gap:18px;align-content:start;padding:28px;border-radius:var(--cr);background:var(--card);border:1px solid var(--line);box-shadow:0 20px 40px -30px rgba(2,132,199,.35);transition:transform .3s var(--e),box-shadow .3s var(--e)}
@media (hover:hover){.svc:hover{transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(2,132,199,.5)}}
.svc b{width:48px;height:48px;border-radius:50%;display:grid;place-items:center;background:var(--tint);color:var(--brand);font:800 1rem var(--head)}
.svc h3{font-size:1.4rem;margin-bottom:6px}.svc p{color:var(--soft)}
.why{background:#fff}
@media (max-width:960px){.svc-l{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.svc-l{grid-template-columns:minmax(0,1fr)}}
'''))

# 3 · PELUQUERÍA: editorial, negro y rosa, titular en serifa y lista numerada grande
E.append(dict(slug='peluqueria', name='Estudio Malva Peluqueros', mono='M', town='Paterna', theme='#16101a',
  title='Peluquería en Paterna · Ejemplo de web · MejoraPaginas',
  desc='Ejemplo de web para peluquería en Paterna hecho por MejoraPaginas. Negocio inventado para mostrar el estilo de nuestras webs.',
  fonts='family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600',
  shape='editorial poster with a giant serif and flowing lines', hero_note='a giant serif headline over drawn hair waves', sig='the hair waves drawing themselves', axes='dark/serif/warm',
  tokens='--bg:#16101a;--ink:#fbf2f6;--soft:#c9b3c0;--line:#2e2230;--line2:#4a3a4c;--card:#1f1723;--tint:#2a1f2e;--brand:#f472b6;--on:#16101a;--head:"Fraunces",Georgia,serif;--body:"Inter",system-ui,sans-serif;--hw:400;--ht:-.035em;--br:999px;--cr:24px',
  svc_h='Lo que hacemos.', svc_p='Peluquería de mujer y hombre en Paterna. Te asesoramos antes de cada cambio.',
  svc=[('Corte y peinado', 'Corte adaptado a tu cara y a tu día a día.'), ('Color y mechas', 'Balayage, mechas y cobertura de canas.'), ('Tratamientos', 'Hidratación y alisado para un pelo sano.'), ('Novias y eventos', 'Recogidos y peinados para días especiales.')],
  why=['Asesoramiento antes de cada cambio', 'Cita por WhatsApp en un minuto', 'Más de 15 años peinando en Paterna'],
  hours={2: [[9.5, 19.5]], 3: [[9.5, 19.5]], 4: [[9.5, 19.5]], 5: [[9.5, 19.5]], 6: [[9, 14]]},
  hours_txt='Martes a viernes 9:30–19:30 · Sábados 9:00–14:00', cta2='Reservar',
  hero='''<section class="hero"><svg class="waves" viewBox="0 0 1200 600" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M-50 420C200 300 300 520 520 400S860 180 1250 300"/><path pathLength="1" d="M-50 470C220 340 320 560 540 440S880 220 1250 340"/><path pathLength="1" d="M-50 520C240 380 340 600 560 480S900 260 1250 380"/></svg><div class="wrap hc">
  <p class="open" data-open><i></i><span>Horario</span></p>
  <h1>Cortes y color que te sientan de verdad.</h1>
  <div class="hb"><p class="lead">Estudio de peluquería en Paterna. Primero hablamos, luego cortamos.</p><div class="row"><a class="btn b1" href="#contacto">Reservar cita</a><a class="btn b2" href="tel:+34900000000">''' + SVG['phone'] + '''Llamar</a></div></div>
</div></section>''',
  css='''
.hero{position:relative;overflow:hidden;padding:clamp(56px,9vw,120px) 0 clamp(80px,11vw,150px);background:radial-gradient(ellipse 70% 60% at 85% 20%,#3b1d34,transparent 65%)}
.waves{position:absolute;inset:auto 0 0 0;width:100%;height:70%;opacity:.7}
.waves path{fill:none;stroke:var(--brand);stroke-width:1.5;stroke-dasharray:1;stroke-dashoffset:1;animation:draw 3.2s var(--e) forwards}
.waves path:nth-child(2){animation-delay:.25s;opacity:.6}.waves path:nth-child(3){animation-delay:.5s;opacity:.35}
@keyframes draw{to{stroke-dashoffset:0}}
.hc{position:relative;display:grid;gap:28px}
.hero h1{font-size:clamp(3.2rem,1.2rem + 7.4vw,8.4rem);line-height:.95;max-width:12ch;font-variation-settings:"opsz" 144}
.hb{display:flex;flex-wrap:wrap;gap:24px 48px;align-items:end;justify-content:space-between}
.lead{font-size:1.2rem;color:var(--soft);max-width:28rem}
.row{display:flex;flex-wrap:wrap;gap:12px}
.svc-l{list-style:none;margin:0;padding:0;display:grid}
.svc{display:grid;grid-template-columns:90px 1fr;gap:24px;align-items:baseline;padding:clamp(22px,3vw,36px) 0;border-top:1px solid var(--line);transition:padding-left .4s var(--e)}
.svc:last-child{border-bottom:1px solid var(--line)}
.svc b{font:400 1.1rem var(--body);color:var(--brand)}
.svc h3{font-size:clamp(2rem,1.2rem + 3vw,3.6rem);transition:color .3s var(--e)}
.svc p{color:var(--soft);margin-top:8px}
@media (hover:hover){.svc:hover h3{color:var(--brand)}}
.why-l span{font-family:var(--head);font-weight:400}
@media (max-width:640px){.svc{grid-template-columns:44px 1fr}}
'''))

# 4 · PANADERÍA: cálida, crema y marrón, horno con vapor y lo que sale hoy del horno
E.append(dict(slug='panaderia', name='Forn de la Plaça', mono='F', town='Sueca', theme='#fdf6e7',
  title='Panadería y pastelería en Sueca · Ejemplo de web · MejoraPaginas',
  desc='Ejemplo de web para panadería y pastelería en Sueca hecho por MejoraPaginas. Negocio inventado para mostrar el estilo de nuestras webs.',
  fonts='family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600',
  shape='warm split with an oven illustration and a running ticker', hero_note='cream split, a loaf with rising steam', sig='the steam over the loaf and the ticker of today\'s bakes', axes='light/serif/warm',
  tokens='--bg:#fdf6e7;--ink:#3f2412;--soft:#7a5a43;--line:#efdcb8;--line2:#d9b98a;--card:#fffaf0;--tint:#f8ead0;--brand:#92400e;--on:#fff;--head:"Fraunces",Georgia,serif;--body:"Inter",system-ui,sans-serif;--hw:800;--ht:-.03em;--br:16px;--cr:28px',
  svc_h='Del horno a tu mesa.', svc_p='Panadería y pastelería artesana en Sueca. Encarga tus tartas y cocas para cualquier celebración.',
  svc=[('Pan artesano', 'Masa madre y fermentación lenta.'), ('Tartas por encargo', 'Para cumpleaños, comuniones y bodas.'), ('Almuerzos', 'Bocadillos y café para empezar el día.'), ('Dulces de temporada', 'Monas, rosquilletas y cocas tradicionales.')],
  why=['Encargos por WhatsApp sin esperas', 'Horario siempre actualizado', 'Más de 30 años horneando en Sueca'],
  hours={0: [[7.5, 14]], 1: [[7, 14], [17, 20.5]], 2: [[7, 14], [17, 20.5]], 3: [[7, 14], [17, 20.5]], 4: [[7, 14], [17, 20.5]], 5: [[7, 14], [17, 20.5]], 6: [[7, 14], [17, 20.5]]},
  hours_txt='Lunes a sábado 7:00–14:00 y 17:00–20:30 · Domingos 7:30–14:00', cta2='Encargar',
  hero='''<section class="hero"><div class="wrap hg">
  <div class="hc"><p class="open" data-open><i></i><span>Horario</span></p><h1>Pan de horno de leña, cada mañana.</h1><p class="lead">Forn artesano en Sueca. Encarga tus tartas y cocas por WhatsApp y pásate a recogerlas.</p><div class="row"><a class="btn b1" href="#contacto">Hacer un encargo</a><a class="btn b2" href="tel:+34900000000">''' + SVG['phone'] + '''Llamar</a></div></div>
  <div class="oven rv" aria-hidden="true"><svg viewBox="0 0 320 260"><g class="steam"><path d="M110 70c-12-16 12-24 0-42"/><path d="M160 64c-12-16 12-24 0-42"/><path d="M210 70c-12-16 12-24 0-42"/></g><ellipse cx="160" cy="205" rx="130" ry="18" fill="#efdcb8"/><path d="M40 190c0-60 54-100 120-100s120 40 120 100c0 12-10 18-22 18H62c-12 0-22-6-22-18z" fill="#c2702d"/><path d="M60 182c0-48 46-80 100-80s100 32 100 80" fill="#d98b42"/><path d="M100 120c10 16 10 40 0 60M150 108c10 18 10 50 0 72M200 112c10 16 10 44 0 64" stroke="#f3c383" stroke-width="7" stroke-linecap="round" fill="none"/></svg></div>
</div>
<div class="tick" aria-label="Hoy en el horno"><div class="tick-in"><span>Hoy en el horno</span><span>Pan de masa madre</span><span>Coca de llanda</span><span>Rosquilletas</span><span>Croissants</span><span>Pan de pueblo</span><span>Hoy en el horno</span><span>Pan de masa madre</span><span>Coca de llanda</span><span>Rosquilletas</span><span>Croissants</span><span>Pan de pueblo</span></div></div>
</section>''',
  css='''
.hero{padding:clamp(48px,8vw,104px) 0 0;background:radial-gradient(ellipse 50% 60% at 80% 40%,#f8e2b8,transparent 70%);overflow:hidden}
.hg{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(24px,5vw,64px);align-items:center;padding-bottom:clamp(48px,7vw,88px)}
.hc{display:grid;gap:22px;justify-items:start}
.hero h1{font-size:clamp(2.8rem,1.3rem + 5.4vw,6.2rem);font-variation-settings:"opsz" 144}
.lead{font-size:1.2rem;color:var(--soft);max-width:32rem}
.row{display:flex;flex-wrap:wrap;gap:12px}
.oven svg{width:100%;max-width:440px;margin-inline:auto;filter:drop-shadow(0 30px 30px rgba(146,64,14,.18))}
.steam path{fill:none;stroke:#c9a27a;stroke-width:5;stroke-linecap:round;opacity:0;animation:steam 3.6s ease-in-out infinite}
.steam path:nth-child(2){animation-delay:1.2s}.steam path:nth-child(3){animation-delay:2.4s}
@keyframes steam{0%{opacity:0;transform:translateY(14px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-18px)}}
.tick{border-block:1px solid var(--line);background:var(--brand);color:#fff7e8;overflow:hidden;white-space:nowrap}
.tick-in{display:inline-flex;gap:48px;padding:16px 0;animation:marq 26s linear infinite;font:800 1.2rem var(--head)}
.tick-in span::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:#f3c383;margin-right:16px;vertical-align:middle}
@keyframes marq{to{transform:translateX(-50%)}}
.svc-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.svc{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:start;padding:30px;border-radius:var(--cr);background:var(--card);border:1px solid var(--line);transition:transform .3s var(--e),box-shadow .3s var(--e)}
@media (hover:hover){.svc:hover{transform:rotate(-.6deg) translateY(-4px);box-shadow:0 30px 50px -30px rgba(146,64,14,.4)}}
.svc b{font:800 1.8rem/1 var(--head);color:var(--brand)}
.svc h3{font-size:1.7rem;margin-bottom:6px}.svc p{color:var(--soft)}
.why{background:var(--tint)}
@media (max-width:860px){.hg{grid-template-columns:minmax(0,1fr)}.oven svg{max-width:300px}.svc-l{grid-template-columns:minmax(0,1fr)}}
'''))

def build(wr, head, header, footer, WA, bot_cards):
    for e in E:
        wr(f"ejemplos/{e['slug']}/index.html", page(e))
