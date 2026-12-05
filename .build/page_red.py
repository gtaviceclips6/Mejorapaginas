# /red/ · Red MejoraPaginas (oculta a buscadores hasta que Nacho la apruebe)
CSS = '''<style>
/* Hallmark · shape: membership page (La Red) · genre: editorial · theme: custom (MejoraPaginas system) · job: join · draw: none (combo-mejorapaginas)
 * hero: night stage with the network drawing itself · nav: shared bar · footer: shared mast · imagery: none (a drawn network diagram) · signature: the network lines draw in when the page opens
 * waive 29: the shared bar is frosted on purpose
 * axes: light/sans/cool · posture: restrained, with a night hero · contrast: pass · fold: pass · v2.0.0 */
.rd-hero { padding: clamp(64px, 9vw, 128px) 0 clamp(56px, 7vw, 96px); overflow: hidden; }
.rd-hero .wrap { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr); gap: clamp(32px, 6vw, 96px); align-items: center; }
.rd-hero h1 { font-size: clamp(2.8rem, 1.4rem + 5vw, 6rem); }
.rd-hero .lead { margin-top: var(--s-5); }
.rd-hero .ctas { margin-top: var(--s-6); }
.rd-free { margin-top: var(--s-4); color: var(--night-accent); font-weight: 600; font-size: var(--t-sm); }
.net-map { width: 100%; height: auto; }
.net-map .ln { stroke: var(--night-soft); stroke-width: 1.5; fill: none; stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 1800ms var(--ease); }
.net-map.in .ln, html:not(.js) .net-map .ln { stroke-dashoffset: 0; }
.net-map .nd { fill: var(--night-2); stroke: var(--night-soft); stroke-width: 2; }
.net-map .hub { fill: var(--accent); }
.net-map text { font: 600 14px var(--text); fill: var(--night-ink); }
.net-map .hub-t { fill: var(--accent-ink); font: 800 17px var(--display); }
.steps3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); list-style: none; padding: 0; margin: 0; counter-reset: s; }
.steps3 li { counter-increment: s; }
.steps3 li::before { content: counter(s); display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: var(--accent); color: var(--accent-ink); font: 800 1.1rem var(--display); margin-bottom: var(--s-4); }
.steps3 p, .ex3 p, .rules p { color: var(--muted); margin-top: var(--s-2); font-size: var(--t-sm); }
.ex3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); }
.ex3 .card { display: flex; gap: var(--s-4); align-items: flex-start; }
.ex3 svg { flex-shrink: 0; width: 32px; height: 32px; stroke: var(--accent); fill: none; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }
.ex3 h3, .rules h3 { font-size: 1.2rem; }
.prices { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-4); max-width: 860px; }
.pc { display: flex; flex-direction: column; gap: var(--s-3); }
.pc.free { border: 2px solid var(--ok); }
.pc.top { border: 2px solid var(--accent); }
.pc .tagline { font-size: 0.8rem; font-weight: 600; color: var(--accent); }
.pc.free .tagline { color: var(--ok); }
.pc .big { font: 800 clamp(2.8rem, 2rem + 2.4vw, 4rem)/1 var(--display); letter-spacing: -0.04em; font-variant-numeric: tabular-nums; }
.pc .big small { font: 500 1rem var(--text); letter-spacing: 0; color: var(--muted); }
.pc ul { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-2); color: var(--muted); }
.pc li.no { opacity: 0.7; }
.pc .btn { margin-top: auto; }
.note { margin-top: var(--s-5); color: var(--muted); max-width: 70ch; }
.rules { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-4); max-width: 920px; }
.faq-grid { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.join { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.join-form { display: grid; gap: var(--s-4); }
.g2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-4); }
.plans-pick { border: 0; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-2); }
.plans-pick legend { font-size: var(--t-sm); font-weight: 600; margin-bottom: var(--s-2); }
.opt { display: flex; gap: var(--s-3); align-items: center; min-height: 48px; padding: 0 var(--s-4); border-radius: var(--r-sm); border: 1.5px solid var(--line); cursor: pointer; font-size: 0.95rem; }
.opt:has(input:checked) { border-color: var(--night-accent); background: var(--accent-soft); }
.opt input { width: 20px; height: 20px; flex-shrink: 0; accent-color: var(--accent); }
.form-foot { display: flex; flex-wrap: wrap; gap: var(--s-4); align-items: center; }
@media (prefers-reduced-motion: reduce) { .net-map .ln { transition: none; stroke-dashoffset: 0; } }
@media (max-width: 900px) {
  .rd-hero .wrap, .faq-grid, .join { grid-template-columns: minmax(0, 1fr); }
  .steps3, .ex3, .prices, .rules, .g2, .plans-pick { grid-template-columns: minmax(0, 1fr); }
}
</style>
'''
ICONS = [
 ('Imprenta', 'Tarjetas, carteles y rótulos.', '<path d="M6 9V3h12v6M6 18H4v-7h16v7h-2M7 14h10v7H7z"/>'),
 ('Reformas', 'Pintura y obra del local.', '<path d="M3 21h18M5 21V10l7-6 7 6v11M10 21v-6h4v6"/>'),
 ('Informática', 'Equipos, redes y soporte.', '<path d="M4 4h16v12H4zM8 20h8M12 16v4"/>'),
 ('Gestoría', 'Fiscal, laboral y contable.', '<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h7"/>'),
 ('Hostelería', 'Comidas de empresa y catering.', '<path d="M7 3v8a3 3 0 0 0 6 0V3M10 3v18M17 3c-2 2-2 6 0 8v10"/>'),
 ('Webs y robots', 'Lo nuestro, de MejoraPaginas.', '<path d="M4 7h16v13H4zM9 7V4h6v3M4 12h16"/>'),
]
CHK = '<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path d="M5 12l5 5 9-10" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def build(wr, head, header, footer, WA, bot_cards):
    ex = ''.join(f'<div class="card rv"><svg aria-hidden="true" viewBox="0 0 24 24">{p}</svg><div><h3>{t}</h3><p>{d}</p></div></div>' for t, d, p in ICONS)
    h = head('Red MejoraPaginas: negocios que se compran a precio coste',
             'Entrad gratis en la Red MejoraPaginas, ofreced vuestro producto estrella a precio coste y conseguid a precio coste los productos y servicios de los demás socios.',
             'https://mejorapaginas.com/red/', extra=CSS, robots='noindex,nofollow')
    page = h + '<body>\n' + header('red') + f'''<main>
<section class="rd-hero night" aria-labelledby="h1">
  <div class="wrap">
    <div class="rv">
      <h1 id="h1">Negocios que se compran a precio coste.</h1>
      <p class="lead">Vuestro producto estrella a precio coste para los socios, y lo suyo para vosotros.</p>
      <div class="ctas"><a class="btn btn-p" href="#unirse">Unirme gratis</a><a class="btn btn-s" href="#planes">Ver planes</a></div>
      <p class="rd-free">Entrar en la red es gratis.</p>
    </div>
    <svg class="net-map rv" viewBox="0 0 520 420" role="img" aria-label="Negocios conectados en una red">
      <path class="ln" pathLength="1" d="M260 210 L90 80 M260 210 L430 80 M260 210 L70 300 M260 210 L450 300 M260 210 L260 380 M90 80 L430 80 M70 300 L260 380 L450 300 M90 80 L70 300 M430 80 L450 300"/>
      <g><circle class="nd" cx="90" cy="80" r="30"/><text x="90" y="130" text-anchor="middle">Imprenta</text></g>
      <g><circle class="nd" cx="430" cy="80" r="30"/><text x="430" y="130" text-anchor="middle">Reformas</text></g>
      <g><circle class="nd" cx="70" cy="300" r="30"/><text x="70" y="350" text-anchor="middle">Gestoría</text></g>
      <g><circle class="nd" cx="450" cy="300" r="30"/><text x="450" y="350" text-anchor="middle">Taller</text></g>
      <g><circle class="nd" cx="260" cy="380" r="30"/><text x="306" y="386" text-anchor="start">Hostelería</text></g>
      <circle class="hub" cx="260" cy="210" r="56"/><text class="hub-t" x="260" y="216" text-anchor="middle">La Red</text>
    </svg>
  </div>
</section>

<section class="sec" aria-labelledby="h-fn">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-fn">Así funciona la red.</h2></div>
    <ol class="steps3">
      <li class="card rv"><h3>Entráis gratis</h3><p>Os dais de alta y elegís vuestro producto o servicio estrella.</p></li>
      <li class="card rv"><h3>Lo ofrecéis a precio coste</h3><p>Los demás socios os lo compran sin margen y os conocen.</p></li>
      <li class="card rv"><h3>Compráis a precio coste</h3><p>Ahorráis en lo que vuestro negocio necesita cada mes.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="h-bus">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-bus">Lo que buscamos en la red.</h2><p class="lead">El catálogo crece con cada negocio que entra.</p></div>
    <div class="ex3">{ex}</div>
  </div>
</section>

<section id="planes" class="sec" aria-labelledby="h-pl">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-pl">Dos planes, el primero gratis.</h2></div>
    <div class="prices">
      <div class="card pc free rv"><p class="tagline">Para empezar</p><h3>Socio gratis</h3><p class="big">0 €<small> al mes</small></p>
        <ul><li>Aparecéis en la red con vuestro producto</li><li>Veis todo el catálogo</li><li>2 compras a precio coste al mes</li><li class="no">Sin mantenimiento ni Pequerobots</li></ul>
        <a class="btn btn-s" href="#unirse" data-plan="gratis">Unirme gratis</a></div>
      <div class="card pc top rv"><p class="tagline">El más completo</p><h3>Socio Potencia</h3><p class="big">29 €<small> al mes + IVA</small></p>
        <ul><li>Compras a precio coste sin límite</li><li>Mantenimiento de vuestra web</li><li>3 Pequerobots a elegir</li><li>Vuestro producto, destacado</li></ul>
        <a class="btn btn-p" href="#unirse" data-plan="potencia">Ser Socio Potencia</a></div>
    </div>
    <p class="note rv">¿Aún no tenéis web? Os la hacemos por 360 € + IVA, con 2 Pequerobots gratis. Sin permanencia en ningún plan.</p>
  </div>
</section>

<section class="sec" aria-labelledby="h-no">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-no">Normas de la red.</h2></div>
    <div class="rules">
      <div class="card rv"><h3>Todos aportan</h3><p>Sin un producto a precio coste no se puede comprar en la red.</p></div>
      <div class="card rv"><h3>Precio coste de verdad</h3><p>Sin margen. El IVA y el envío van aparte.</p></div>
      <div class="card rv"><h3>Para vuestro negocio</h3><p>Lo que compráis no se revende.</p></div>
      <div class="card rv"><h3>Cada uno pone sus límites</h3><p>Unidades al mes y zona de servicio.</p></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="h-faq">
  <div class="wrap faq-grid">
    <h2 id="h-faq" class="rv">Preguntas frecuentes.</h2>
    <div class="faq rv">
      <details><summary>¿Por qué iba a vender a precio coste?</summary><p>Porque ganáis clientes nuevos y ahorráis en todo lo que compráis a los demás socios.</p></details>
      <details><summary>¿De verdad es gratis entrar?</summary><p>Sí. Con el plan gratis aparecéis en la red y hacéis hasta 2 compras al mes.</p></details>
      <details><summary>Acabamos de crear la empresa, ¿podemos entrar?</summary><p>Sí, y es cuando más os sirve: proveedores y clientes desde el primer día.</p></details>
    </div>
  </div>
</section>

<section id="unirse" class="sec night" aria-labelledby="h-un">
  <div class="wrap join">
    <div class="rv"><h2 id="h-un">Unirme a la Red MejoraPaginas.</h2><p class="lead">Os escribimos para daros de alta. Entrar es gratis.</p></div>
    <form id="r-form" class="card join-form rv">
      <div class="g2">
        <div class="field"><label for="f-n">Vuestro nombre</label><input id="f-n" name="nombre" required autocomplete="name"></div>
        <div class="field"><label for="f-b">Nombre del negocio</label><input id="f-b" name="negocio" required autocomplete="organization"></div>
        <div class="field"><label for="f-e">Email</label><input id="f-e" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="f-t">Teléfono</label><input id="f-t" name="telefono" type="tel" inputmode="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-s">Sector</label><input id="f-s" name="sector" placeholder="Imprenta, reformas, peluquería…" required></div>
        <div class="field"><label for="f-p">Pueblo o ciudad</label><input id="f-p" name="pueblo" required autocomplete="address-level2"></div>
      </div>
      <div class="field"><label for="f-pr">¿Qué ofreceríais a precio coste?</label><textarea id="f-pr" name="producto" rows="3" required placeholder="Tarjetas de visita, revisión del coche…"></textarea></div>
      <div class="field"><label for="f-w">Vuestra web, si tenéis</label><input id="f-w" name="web" inputmode="url" autocomplete="url" placeholder="www.vuestronegocio.es"></div>
      <fieldset class="plans-pick"><legend>Plan</legend><label class="opt"><input type="radio" name="plan" value="gratis" checked> Socio gratis, 0 €</label><label class="opt"><input type="radio" name="plan" value="potencia"> Socio Potencia, 29 € al mes + IVA</label></fieldset>
      <label class="opt"><input type="checkbox" name="normas" required> Acepto las normas de la red y que me contactéis para darme de alta.</label>
      <input class="hp" name="empresa-web" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="form-foot"><button class="btn btn-p" type="submit">Enviar solicitud</button><p class="status" id="r-st" role="status"></p></div>
    </form>
  </div>
</section>
</main>
''' + footer() + '''<script>
(function(){var f=document.getElementById('r-form');if(!f)return;
[].forEach.call(document.querySelectorAll('[data-plan]'),function(a){a.addEventListener('click',function(){var r=f.querySelector('input[name=plan][value='+a.getAttribute('data-plan')+']');if(r)r.checked=true})});
f.addEventListener('submit',function(e){e.preventDefault();var st=document.getElementById('r-st');
  if(f.elements['empresa-web'].value){st.className='status ok';st.textContent='Recibido.';return}
  function v(n,m){return (f.elements[n].value||'').trim().slice(0,m||200)}
  var plan=(f.querySelector('input[name=plan]:checked')||{}).value||'gratis';
  var d={nombre:v('nombre'),negocio:v('negocio'),email:v('email'),telefono:v('telefono',40),sector:v('sector'),pueblo:v('pueblo'),producto:v('producto',1000),web_actual:v('web'),plan:plan};
  if(!window.posthog){st.className='status err';st.textContent='No se ha podido enviar. Escribidnos por WhatsApp al 634 045 679, por favor.';return}
  posthog.capture('red_solicitud',d);if(window.gtag)gtag('event','generate_lead',{form_name:'red'});
  st.className='status ok';st.textContent='¡Recibido! Os escribimos muy pronto para daros de alta en la red.';f.reset()});
})();
</script>
</body>
</html>
'''
    wr('red/index.html', page)
