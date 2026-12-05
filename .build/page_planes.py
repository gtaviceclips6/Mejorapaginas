# /planes/ · Pequerobots MejoraTrabajos
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
BOTS = json.load(open(os.path.join(HERE, 'bots.json'), encoding='utf-8'))
LIST = [
 ('Robot Respuesta', 'respuesta', True, 'Contesta al momento a cada persona que escribe por la web: «Recibido, os llamamos hoy», con vuestro horario y teléfono.'),
 ('Robot Informe', 'informe', True, 'Cada mes os manda un resumen sencillo de lo que os ha traído la web: visitas, personas que pulsaron Llamar o WhatsApp, y mensajes.'),
 ('Robot Citas', 'citas', False, 'Vuestros clientes reservan día y hora en la web. A vosotros os llega la cita y a ellos la confirmación y un recordatorio el día antes.'),
 ('Robot Reseñas', 'resenas', False, 'Al día siguiente de cada cita, pide al cliente una reseña en Google con el enlace directo. Más estrellas sin acordaros vosotros.'),
 ('Robot Presupuestos', 'presupuestos', False, 'Un formulario hecho para vuestro sector (reparaciones, encargos, tartas…) que os llega ordenado, con copia para el cliente.'),
 ('Robot Asistente', 'asistente', False, 'Una burbuja en la web que responde al momento, a cualquier hora, lo que más os preguntan: horario, servicios, precios orientativos y cómo llegar.'),
 ('Robot Calendario', 'festivos', False, 'Cambia la web solo: avisos de festivos, horario de verano, «cerrado por vacaciones» y ofertas de temporada.'),
 ('Robot Agenda', 'contactos', False, 'Vuestro panel en el móvil con todas las citas, mensajes y presupuestos, y cada mañana un email con lo que tenéis ese día. Ningún cliente se pierde.'),
 ('Robot Vuelve', 'vuelve', False, 'Cuando toca volver (la revisión del coche, la limpieza dental, el siguiente corte), avisa a vuestro cliente con un enlace para pedir cita.'),
 ('Robot Huecos', 'huecos', False, 'Si hoy o mañana os quedan huecos libres, la web lo anuncia: «Mañana quedan 3 huecos libres». Menos agendas vacías.'),
 ('Robot Abierto', 'abierto', False, 'Arriba de la web, siempre al día: «Abierto ahora, cierra a las 14:00» o «Cerrado, abrimos mañana a las 9:00», con festivos y vacaciones.'),
 ('Robot Vigilante', 'vigilante', False, 'Revisa vuestra web cada hora y os avisa al momento si deja de funcionar, para arreglarla antes de que la note nadie.'),
]
CSS = '''<style>
/* Hallmark · shape: product page (Pequerobots) · genre: playful · theme: custom (MejoraPaginas system) · job: buy (monthly robots) · draw: none (combo-mejorapaginas)
 * hero: night stage with three robots at work · nav: shared bar · footer: shared mast · imagery: the brand's own robot characters · signature: the price adds itself up as robots are ticked
 * waive 80: the Pequerobots are the brand's own drawn characters
 * waive 48: the robot drawings carry their own fills, as drawn
 * waive 29: the shared bar is frosted on purpose
 * axes: light/sans/cool · posture: restrained, with a night hero · contrast: pass · fold: pass · v2.0.0 */
.pq-hero { padding: clamp(64px, 9vw, 128px) 0 clamp(56px, 7vw, 96px); overflow: hidden; }
.pq-hero .wrap { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr); gap: clamp(32px, 6vw, 96px); align-items: center; }
.pq-hero h1 { font-size: clamp(2.8rem, 1.4rem + 5vw, 6rem); }
.pq-hero .lead { margin-top: var(--s-5); }
.pq-hero .ctas { margin-top: var(--s-6); }
.trio { display: flex; justify-content: center; align-items: flex-end; gap: var(--s-2); }
.trio svg { width: 30%; max-width: 170px; height: auto; overflow: visible; }
.trio svg:nth-child(2) { width: 38%; max-width: 220px; }
.pq-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); }
.pq { display: grid; grid-template-columns: 88px 1fr; gap: var(--s-4); align-items: start; background: var(--surface); border: 1px solid var(--line); border-radius: var(--r-lg); padding: var(--s-5); }
.pq.free { border: 2px solid var(--ok); }
.pq svg { width: 88px; height: auto; overflow: visible; }
.pq h3 { font-size: 1.25rem; }
.pq p { color: var(--muted); font-size: var(--t-sm); margin-top: var(--s-2); }
.pq .pr { display: inline-block; margin-top: var(--s-2); font-size: 0.8rem; font-weight: 600; padding: var(--s-1) var(--s-3); border-radius: var(--r-pill); background: var(--accent-soft); color: var(--accent); }
.pq.free .pr { background: var(--ok-soft); color: var(--ok); }
.try-live { margin-top: var(--s-6); padding: var(--s-5); border-radius: var(--r-lg); background: var(--accent-soft); display: flex; flex-wrap: wrap; gap: var(--s-4); align-items: center; justify-content: space-between; }
.try-live p { font-weight: 600; }
.packs { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--s-4); align-items: stretch; }
.pack { display: flex; flex-direction: column; gap: var(--s-3); }
.pack.top { border: 2px solid var(--accent); }
.pack .big { font: 800 clamp(2.6rem, 2rem + 2vw, 3.6rem)/1 var(--display); letter-spacing: -0.04em; font-variant-numeric: tabular-nums; }
.pack .big small { font: 500 1rem var(--text); letter-spacing: 0; color: var(--muted); }
.pack ul { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-2); color: var(--muted); font-size: var(--t-sm); }
.pack .btn { margin-top: auto; }
.pack .tagline { font-size: 0.8rem; font-weight: 600; color: var(--accent); }
.note { margin-top: var(--s-5); color: var(--muted); max-width: 70ch; }
.order { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: clamp(32px, 6vw, 96px); align-items: start; }
.order-form { display: grid; gap: var(--s-4); }
.g2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-4); }
.cks { border: 0; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--s-2); }
.cks legend { font-size: var(--t-sm); font-weight: 600; margin-bottom: var(--s-2); }
.ck { display: flex; gap: var(--s-3); align-items: center; min-height: 48px; padding: 0 var(--s-4); border-radius: var(--r-sm); border: 1.5px solid var(--line); background: var(--surface); font-size: 0.95rem; cursor: pointer; }
.ck:has(input:checked) { border-color: var(--accent); background: var(--accent-soft); }
.ck.fr { border-color: var(--ok); background: var(--ok-soft); color: var(--ok); cursor: default; }
.ck input { width: 20px; height: 20px; flex-shrink: 0; accent-color: var(--accent); }
.sum { font-weight: 600; padding: var(--s-4); border-radius: var(--r-sm); background: var(--surface-2); }
.form-foot { display: flex; flex-wrap: wrap; gap: var(--s-4); align-items: center; }
@media (max-width: 900px) {
  .pq-hero .wrap, .order { grid-template-columns: minmax(0, 1fr); }
  .pq-grid, .packs { grid-template-columns: minmax(0, 1fr); }
  .cks, .g2 { grid-template-columns: minmax(0, 1fr); }
}
@media (min-width: 901px) and (max-width: 1200px) { .pq-grid, .packs { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
</style>
'''

def build(wr, head, header, footer, WA, bot_cards):
    cards = []
    for name, key, free, desc in LIST:
        svg = BOTS[name].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1)
        pr = 'Gratis con vuestra web' if free else '5 € al mes'
        cards.append(f'<article class="pq{" free" if free else ""} rv">{svg}<div><h3>{name}</h3><span class="pr">{pr}</span><p>{desc}</p></div></article>')
    checks = ''.join(
        (f'<label class="ck fr"><input type="checkbox" name="auto" value="{k}" checked disabled> {n}, gratis</label>' if f
         else f'<label class="ck"><input type="checkbox" name="auto" value="{k}"> {n}</label>') for n, k, f, d in LIST)
    trio = ''.join(BOTS[n].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1) for n in ('Robot Citas', 'Robot Abierto', 'Robot Reseñas'))
    h = head('Pequerobots MejoraTrabajos: pequeños robots que trabajan en vuestra web · MejoraPaginas',
             'Pequerobots MejoraTrabajos: robots que trabajan solos en la web de vuestro negocio (citas, reseñas, presupuestos, asistente). 5 € al mes cada uno, 3 por 12 € y 5 por 15 €.',
             'https://mejorapaginas.com/planes/', extra=CSS, robots='noindex,follow')
    page = h + '<body>\n' + header('planes') + f'''<main>
<section class="pq-hero night" aria-labelledby="h1">
  <div class="wrap">
    <div class="rv">
      <h1 id="h1">Robots que trabajan en vuestra web.</h1>
      <p class="lead">Cada uno hace una tarea, solo y todos los días. Los montamos nosotros.</p>
      <div class="ctas"><a class="btn btn-p" href="#pedir">Elegir robots</a><a class="btn btn-s" href="/ejemplos/taller-mecanico/#cita">Verlos trabajar</a></div>
    </div>
    <div class="trio rv" aria-hidden="true">{trio}</div>
  </div>
</section>

<section class="sec" aria-labelledby="h-los">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-los">Doce robots. Dos, gratis.</h2><p class="lead">El Robot Respuesta y el Robot Informe van gratis con toda web de MejoraPaginas. El resto, 5 € al mes cada uno.</p></div>
    <div class="pq-grid">{"".join(cards)}</div>
    <div class="try-live rv"><p>¿Queréis verlos trabajar? Pedid una cita, un presupuesto o preguntad al asistente en nuestra web de ejemplo.</p><a class="btn btn-p" href="/ejemplos/taller-mecanico/#cita">Probarlos en vivo</a></div>
  </div>
</section>

<section class="sec" aria-labelledby="h-pre">
  <div class="wrap">
    <div class="sec-head rv"><h2 id="h-pre">Precios al mes.</h2></div>
    <div class="packs">
      <div class="card pack rv"><h3>1 robot</h3><p class="big">5 €<small> al mes</small></p><ul><li>El que queráis</li><li>Primer mes gratis</li></ul><a class="btn btn-s" href="#pedir" data-pack="1">Elegir</a></div>
      <div class="card pack rv"><h3>Pack 3 robots</h3><p class="big">12 €<small> al mes</small></p><ul><li>3 robots a elegir</li><li>Primer mes gratis</li></ul><a class="btn btn-s" href="#pedir" data-pack="3">Elegir</a></div>
      <div class="card pack top rv"><p class="tagline">El más elegido</p><h3>Pack 5 robots</h3><p class="big">15 €<small> al mes</small></p><ul><li>5 robots a elegir</li><li>Sale a 3 € cada robot</li><li>Primer mes gratis</li></ul><a class="btn btn-p" href="#pedir" data-pack="5">Elegir</a></div>
      <div class="card pack rv"><h3>Mantenimiento</h3><p class="big">15 €<small> al mes</small></p><ul><li>Cambios de horarios, textos, fotos y precios</li><li>Lo hacemos nosotros</li></ul><a class="btn btn-s" href="#pedir" data-pack="mant">Elegir</a></div>
    </div>
    <p class="note rv">Precios + IVA. Sin permanencia: podéis quitar un robot cuando queráis.</p>
  </div>
</section>

<section id="pedir" class="sec night" aria-labelledby="h-pedir">
  <div class="wrap order">
    <div class="rv"><h2 id="h-pedir">Elegid vuestros robots.</h2><p class="lead mt-4">Os escribimos en el día para ponerlos a trabajar. El primer mes de los robots, gratis.</p></div>
    <form id="a-form" class="card order-form rv">
      <div class="g2">
        <div class="field"><label for="a-n">Vuestro nombre</label><input id="a-n" name="nombre" required autocomplete="name"></div>
        <div class="field"><label for="a-b">Nombre del negocio</label><input id="a-b" name="negocio" required autocomplete="organization"></div>
        <div class="field"><label for="a-e">Email</label><input id="a-e" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="a-t">Teléfono</label><input id="a-t" name="telefono" type="tel" inputmode="tel" autocomplete="tel"></div>
      </div>
      <fieldset class="cks"><legend>¿Qué robots queréis?</legend>{checks}</fieldset>
      <label class="ck"><input type="checkbox" name="mant" value="1"> Además, quiero el mantenimiento (15 € al mes)</label>
      <p class="sum" id="a-sum" aria-live="polite">Elegid los robots y os decimos el precio.</p>
      <div class="field"><label for="a-m">¿Alguna tarea más que os gustaría que hiciera un robot?</label><textarea id="a-m" name="mensaje" rows="3" placeholder="Contadnos qué os quita más tiempo"></textarea></div>
      <input class="hp" name="empresa-web" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="form-foot"><button class="btn btn-p" type="submit">Enviar</button><p class="status" id="a-st" role="status"></p></div>
    </form>
  </div>
</section>
</main>
''' + footer() + '''<script>
(function(){var f=document.getElementById('a-form');if(!f)return;
function paid(){return [].slice.call(f.querySelectorAll('input[name=auto]:checked:not(:disabled)')).map(function(i){return i.value})}
function price(n){return n>=5?15+5*(n-5):n>=3?Math.min(12+5*(n-3),15):5*n}
function upd(){var n=paid().length,p=price(n)+(f.elements.mant.checked?15:0),s=document.getElementById('a-sum');
  s.textContent=n||f.elements.mant.checked?(n+(n===1?' robot':' robots')+(f.elements.mant.checked?' y mantenimiento':'')+': '+p+' € al mes + IVA'+(n?'. El primer mes de los robots, gratis.':'.')):'Elegid los robots y os decimos el precio.'}
f.addEventListener('change',upd);
[].forEach.call(document.querySelectorAll('[data-pack]'),function(a){a.addEventListener('click',function(){if(a.getAttribute('data-pack')==='mant'){f.elements.mant.checked=true;upd()}})});
f.addEventListener('submit',function(e){e.preventDefault();var st=document.getElementById('a-st');
  if(f.elements['empresa-web'].value){st.className='status ok';st.textContent='Recibido.';return}
  var autos=paid();if(!autos.length&&!f.elements.mant.checked&&!f.elements.mensaje.value.trim()){st.className='status err';st.textContent='Elegid al menos un robot o contadnos qué necesitáis.';return}
  var n=autos.length,d={nombre:f.elements.nombre.value.trim().slice(0,200),negocio:f.elements.negocio.value.trim().slice(0,200),email:f.elements.email.value.trim().slice(0,200),telefono:f.elements.telefono.value.trim().slice(0,40),plan:f.elements.mant.checked?'mant':'',autos:autos.join(','),precio:price(n)+(f.elements.mant.checked?15:0),mensaje:f.elements.mensaje.value.trim().slice(0,1000)};
  if(!window.posthog){st.className='status err';st.textContent='No se ha podido enviar. Escribidnos por WhatsApp al 634 045 679, por favor.';return}
  posthog.capture('automatizaciones_pedidas',d);if(window.gtag)gtag('event','generate_lead',{form_name:'robots'});
  st.className='status ok';st.textContent='¡Recibido! Os escribimos muy pronto para poner vuestros robots a trabajar.';f.reset();upd()});
})();
</script>
</body>
</html>
'''
    wr('planes/index.html', page)
