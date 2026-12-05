# /oferta/ · página de aterrizaje para anuncios (trato de tú, como la anterior) y /gracias.html
CSS = '''<style>
/* Hallmark · shape: ad landing page · genre: editorial · theme: custom (MejoraPaginas system) · job: try (free demo by WhatsApp) · draw: none (combo-mejorapaginas)
 * hero: the offer with three real phones · nav: a slim bar with the phone number · footer: shared mast · imagery: real screenshots of the example sites · signature: the December price crossing out the old one
 * waive 29: the shared bar is frosted on purpose
 * axes: light/sans/cool · posture: restrained · contrast: pass · fold: pass · v2.0.0 */
.of-hero { padding: clamp(40px, 7vw, 96px) 0 0; overflow: hidden; }
.of-hero .wrap { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(32px, 5vw, 80px); align-items: end; }
.of-hero h1 { font-size: clamp(2.8rem, 1.3rem + 5.2vw, 6.2rem); }
.of-hero .lead { margin-top: var(--s-5); }
.of-box { margin-top: var(--s-6); padding: var(--s-5); border-radius: var(--r-lg); background: var(--surface); border: 1px solid var(--line); max-width: 34rem; }
.of-box p { font: 800 1.2rem/1.2 var(--display); }
.pills { display: flex; flex-wrap: wrap; gap: var(--s-2); margin-top: var(--s-5); list-style: none; padding: 0; }
.pills li { padding: var(--s-2) var(--s-4); border-radius: var(--r-pill); background: var(--ok-soft); color: var(--ok); font-weight: 600; font-size: var(--t-sm); }
.phones { position: relative; height: clamp(380px, 46vw, 620px); }
.phones .ph { position: absolute; bottom: -12%; width: clamp(170px, 17vw, 250px); aspect-ratio: 340 / 700; border-radius: 15% / 7.3%; background: var(--night); box-shadow: 0 40px 80px -24px var(--shadow-2), inset 0 0 0 2px var(--night-3); }
.phones .ph-scr { position: absolute; inset: 1.8% 3.6%; border-radius: 12% / 5.8%; overflow: hidden; }
.phones .ph-scr img { width: 100%; }
.phones .a { left: 4%; transform: rotate(-6deg); } .phones .b { left: 33%; bottom: -4%; z-index: 2; } .phones .c { left: 62%; transform: rotate(6deg); }
.price-box { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(32px, 6vw, 96px); align-items: center; }
.price-old { color: var(--muted); text-decoration: line-through; font-size: var(--t-lg); }
.price-tag { display: inline-block; padding: var(--s-1) var(--s-3); border-radius: var(--r-pill); background: var(--accent); color: var(--accent-ink); font-weight: 600; font-size: var(--t-sm); }
.price-amt { font: 800 clamp(5rem, 3rem + 8vw, 10rem)/0.85 var(--display); letter-spacing: -0.06em; font-variant-numeric: tabular-nums; margin-top: var(--s-3); }
.price-amt small { font: 500 var(--t-lg) var(--text); letter-spacing: 0; color: var(--muted); }
.chk { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-3); }
.chk li { display: flex; gap: var(--s-3); align-items: center; font-weight: 500; }
.chk svg { width: 22px; height: 22px; flex-shrink: 0; stroke: var(--ok); fill: none; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
.x3 { display: grid; grid-template-columns: auto 1fr; gap: var(--s-5); align-items: center; max-width: 52rem; }
.x3 b { font: 800 clamp(4rem, 3rem + 4vw, 7rem)/0.9 var(--display); color: var(--accent); letter-spacing: -0.05em; }
.st3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); list-style: none; padding: 0; margin: 0; counter-reset: s; }
.st3 li { counter-increment: s; }
.st3 li::before { content: counter(s); display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--accent); color: var(--accent-ink); font: 800 1.1rem var(--display); margin-bottom: var(--s-4); }
.st3 p { color: var(--muted); margin-top: var(--s-2); }
.exs { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--s-4); }
.exs a { text-decoration: none; display: grid; gap: var(--s-3); }
.exs .shot { aspect-ratio: 9 / 14; border-radius: var(--r-md); overflow: hidden; border: 1px solid var(--line); box-shadow: 0 20px 40px -24px var(--shadow-2); }
.exs .shot img { width: 100%; }
.exs b { font-weight: 600; }
.faq-grid { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.end { text-align: center; display: grid; justify-items: center; gap: var(--s-5); }
.end .d24-wrap { width: min(100%, 34rem); text-align: left; padding: var(--s-5); border-radius: var(--r-lg); background: var(--night-2); border: 1px solid var(--night-line); --surface: var(--night-3); --ink: var(--night-ink); --line: var(--night-line); --muted: var(--night-soft); }
@media (max-width: 900px) {
  .of-hero .wrap, .price-box, .faq-grid { grid-template-columns: minmax(0, 1fr); }
  .st3 { grid-template-columns: minmax(0, 1fr); }
  .exs { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .phones { height: 380px; }
  .phones .ph { width: 160px; }
}
</style>
'''
CHK = '<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg>'

def build(wr, head, header, footer, WA, bot_cards):
    h = head('Web nueva para tu negocio en 24 h: 360 € · MejoraPaginas',
             'Te enseñamos gratis cómo quedaría la web de tu negocio y, si te gusta, la publicamos al día siguiente del pago. 360 € + IVA, precio cerrado.',
             'https://mejorapaginas.com/', extra=CSS, robots='noindex,follow', gancho=True)
    wa_of = 'https://wa.me/34634045679?text=Hola%2C%20vengo%20de%20vuestra%20web%20y%20quiero%20la%20oferta%20de%20diciembre%3A%20mi%20web%20por%20288%20%E2%82%AC%20%2B%20IVA.'
    page = h + '<body data-aviso>\n' + header('', promo=True) + f'''<main>
<section class="of-hero" aria-labelledby="h1">
  <div class="wrap">
    <div class="rv">
      <h1 id="h1">Tu negocio con web nueva mañana mismo.</h1>
      <p class="lead">Te enseñamos gratis cómo quedaría. Si te gusta, mañana publicada.</p>
      <div class="of-box"><p>Tu demo gratis en 24 h</p><div data-demo24="oferta"></div></div>
      <ul class="pills"><li>Sin compromiso</li><li>Precio cerrado</li><li>Lista en 1 día</li></ul>
    </div>
    <div class="phones rv" aria-hidden="true">
      <div class="ph a"><div class="ph-scr"><img src="/img/shots/clinica-dental-m.webp" alt="" width="585" height="4605"></div></div>
      <div class="ph b"><div class="ph-scr"><img src="/img/shots/taller-mecanico-m.webp" alt="" width="585" height="5080"></div></div>
      <div class="ph c"><div class="ph-scr"><img src="/img/shots/peluqueria-m.webp" alt="" width="585" height="4639"></div></div>
    </div>
  </div>
</section>

<section class="sec night" id="precio" aria-labelledby="h-pr">
  <div class="wrap price-box">
    <div class="rv">
      <h2 id="h-pr">Un precio cerrado, sin sorpresas.</h2>
      <p class="lead mt-3">Sin cuotas obligatorias ni letra pequeña.</p>
      <p class="mt-5"><span class="price-tag" id="ptag">-20 % en diciembre</span> <span class="price-old" id="pold">360 € + IVA</span></p>
      <p class="price-amt" id="pamt">288 €<small> + IVA</small></p>
    </div>
    <div class="rv">
      <ul class="chk"><li>{CHK}Web completa pensada para el móvil</li><li>{CHK}Botones de llamar, WhatsApp y cómo llegar</li><li>{CHK}Publicada al día siguiente del pago</li><li>{CHK}7 días para pedir cambios</li><li>{CHK}2 Pequerobots gratis para siempre</li></ul>
      <div class="ctas mt-5"><a class="btn btn-p" id="wa-oferta" data-promo="oferta" href="{wa_of}" target="_blank" rel="noopener">{WA}Pedir por WhatsApp</a></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="h-pv">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-pv">Primero la ves, luego decides.</h2><p class="lead">Te preparamos una demo con el nombre, los servicios y los datos de tu negocio. Si no te convence, no pagas nada y no hay más.</p></div>
  </div>
</section>

<section class="sec" aria-labelledby="h-as">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-as">Así de fácil.</h2></div>
    <ol class="st3">
      <li class="card rv"><h3>Nos dices tu negocio</h3><p>Por WhatsApp, con el nombre y el pueblo basta.</p></li>
      <li class="card rv"><h3>Te mandamos la demo</h3><p>En menos de 24 h ves cómo quedaría tu web, gratis.</p></li>
      <li class="card rv"><h3>Mañana, publicada</h3><p>Si te gusta, la publicamos al día siguiente del pago.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="h-ex">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-ex">Webs como esta.</h2><p class="lead">Ejemplos de lo que hacemos. Toca uno para verlo entero.</p></div>
    <div class="exs">
      <a class="rv" href="/ejemplos/taller-mecanico/"><div class="shot"><img src="/img/shots/taller-mecanico-m.webp" alt="" width="585" height="5080" loading="lazy"></div><b>Taller mecánico</b></a>
      <a class="rv" href="/ejemplos/clinica-dental/"><div class="shot"><img src="/img/shots/clinica-dental-m.webp" alt="" width="585" height="4605" loading="lazy"></div><b>Clínica dental</b></a>
      <a class="rv" href="/ejemplos/peluqueria/"><div class="shot"><img src="/img/shots/peluqueria-m.webp" alt="" width="585" height="4639" loading="lazy"></div><b>Peluquería</b></a>
      <a class="rv" href="/ejemplos/panaderia/"><div class="shot"><img src="/img/shots/panaderia-m.webp" alt="" width="585" height="4639" loading="lazy"></div><b>Panadería</b></a>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="h-faq">
  <div class="wrap faq-grid">
    <h2 id="h-faq" class="rv">Preguntas rápidas.</h2>
    <div class="faq rv">
      <details><summary>¿La demo cuesta algo?</summary><p>No. Es gratis y sin compromiso. Solo pagas si quieres la web.</p></details>
      <details><summary>¿Y si ya tengo web?</summary><p>La rehacemos entera y la ponemos en tu mismo dominio.</p></details>
      <details><summary>¿Hay que pagar todos los meses?</summary><p>No. Pagas la web una vez. El mantenimiento y los Pequerobots son opcionales.</p></details>
      <details><summary>¿Qué tengo que hacer yo?</summary><p>Casi nada: decirnos tu negocio, revisar la demo y, si te gusta, darnos acceso al dominio.</p></details>
    </div>
  </div>
</section>

<section class="sec night" aria-labelledby="h-end">
  <div class="wrap end">
    <h2 id="h-end" class="rv">¿Vemos cómo quedaría la tuya?</h2>
    <p class="lead rv">Escribe el nombre de tu negocio y te la mandamos por WhatsApp.</p>
    <div class="d24-wrap rv"><div data-demo24="oferta-final"></div></div>
    <p class="rv"><a class="btn-link" href="tel:+34634045679">O llama al 634 045 679</a></p>
  </div>
</section>
</main>
''' + footer() + '''<script>
(function(){
  var fin=new Date('2027-01-01T00:00:00+01:00');
  if(new Date()>=fin){
    var t=document.getElementById('ptag');if(t)t.remove();var o=document.getElementById('pold');if(o)o.remove();
    document.getElementById('pamt').innerHTML='360 €<small> + IVA</small>';
    var w=document.getElementById('wa-oferta');w.href='https://wa.me/34634045679?text='+encodeURIComponent('Hola, vengo de vuestra web y quiero información para hacer la web de mi negocio.');w.removeAttribute('data-promo');
  }
})();
</script>
</body>
</html>
'''
    wr('oferta/index.html', page)

    g = head('Gracias · MejoraPaginas', 'Recibido.', 'https://mejorapaginas.com/gracias.html', robots='noindex', og=False,
             extra='<style>/* Hallmark · shape: thank-you page · genre: editorial · theme: custom (MejoraPaginas system) · job: try · draw: none\n * hero: one message · nav: shared bar · footer: none · imagery: none · signature: none\n * axes: light/sans/cool · posture: restrained · contrast: pass · fold: pass · v2.0.0 */\n.ty { min-height: 70svh; display: grid; place-items: center; text-align: center; padding: var(--s-9) var(--gut); }\n.ty > div { display: grid; gap: var(--s-5); justify-items: center; }</style>\n')
    gp = g + '<body>\n' + header('', promo=False) + '''<main class="ty"><div>
  <h1 id="t">Recibido. Gracias.</h1>
  <p class="lead" id="p">Os escribiremos por email con un boceto de vuestra web nueva y el presupuesto.</p>
  <a class="btn btn-p" href="/">Volver a MejoraPaginas</a>
</div></main>
<script>if(location.search.indexOf("o=1")>-1){document.getElementById("t").textContent="Gracias por vuestra opinión.";document.getElementById("p").textContent="La revisamos y la publicaremos en la web en unos días."}</script>
</body>
</html>
'''
    wr('gracias.html', gp)
