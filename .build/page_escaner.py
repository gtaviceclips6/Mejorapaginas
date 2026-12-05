# /escaner/ · Escáner MejoraPaginas gratuito. Página en pruebas (noindex, sin enlazar).
# El análisis es real: Google PageSpeed Insights (gratis) abre la web en un móvil y la mide.
# Solo se enseñan fallos que Google ha encontrado de verdad y mejoras que MejoraPaginas hace.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
BOTS = json.load(open(os.path.join(HERE, 'bots.json'), encoding='utf-8'))

CSS = '''<style>
/* Hallmark · shape: tool page (one input, a live lab, a report) · genre: atmospheric · theme: custom (MejoraPaginas system, night) · job: try (scan your site) · draw: none (combo-mejorapaginas)
 * hero: the address field in a night lab · nav: shared bar · footer: shared mast · imagery: the visitor's own site, captured live by Google · signature: robots taking the visitor's real page apart
 * waive 29: the shared bar is frosted on purpose
 * waive 62: the report is drawn by the scanner script, there is nothing to show without it
 * axes: dark/sans/cool · posture: expressive · contrast: pass · fold: pass · v2.0.0 */
:root { --sc0: #000; --sc1: oklch(47.1% 0.221 266.6 / 0.5); --sc2: oklch(47.1% 0.221 266.6 / 0.45); --sc3: oklch(30% 0.08 266); --sc4: oklch(10% 0.02 266); --sc5: oklch(36% 0.03 266); --sc6: oklch(30% 0.03 266); --sc7: oklch(40% 0.04 266); --sc8: oklch(76% 0.13 266 / 0.7); --sc9: oklch(13% 0.03 266 / 0.7); --sc10: oklch(70% 0.16 60 / 0.16); --sc11: oklch(70% 0.15 150 / 0.16); --sc12: oklch(76% 0.13 266 / 0.16); --sc13: oklch(40% 0.2 280); --sc14: oklch(100% 0 0 / 0.12); --sc15: oklch(100% 0 0 / 0.95); --sc16: oklch(20% 0.04 266); }
body.scan { background: var(--night); color: var(--night-ink); --bg: var(--night); --surface: var(--night-2); --surface-2: var(--night-3); --ink: var(--night-ink); --ink-2: var(--night-soft); --muted: var(--night-soft); --line: var(--night-line); --bar-bg: var(--bar-night); }
.lab-hero { position: relative; overflow: hidden; padding: clamp(48px, 8vw, 112px) 0 clamp(40px, 6vw, 80px); background: radial-gradient(ellipse 80% 60% at 50% 0%, var(--night-3), var(--night) 70%); }
.lab-hero::before { content: ""; position: absolute; inset: 0; background-image: linear-gradient(var(--night-line) 1px, transparent 1px), linear-gradient(90deg, var(--night-line) 1px, transparent 1px); background-size: 48px 48px; mask-image: radial-gradient(ellipse 70% 60% at 50% 30%, var(--sc0) 20%, transparent 75%); opacity: 0.5; pointer-events: none; }
.lab-hero .wrap { position: relative; display: grid; justify-items: center; text-align: center; gap: var(--s-5); }
.lab-hero h1 { font-size: clamp(2.8rem, 1.2rem + 5.6vw, 6.4rem); max-width: 14ch; }
.lab-hero h1 span { color: var(--night-accent); }
.lab-hero .lead { max-width: 44ch; color: var(--night-soft); text-align: center; }
.scan-form { display: flex; flex-wrap: wrap; justify-content: center; gap: var(--s-2); width: min(100%, 40rem); padding: 6px; border-radius: var(--r-pill); background: var(--night-2); border: 1px solid var(--night-line); box-shadow: 0 30px 80px -30px var(--sc1); }
.scan-form .input { flex: 1 1 16rem; min-height: 52px; border: 0; background: transparent; color: var(--night-ink); padding-inline: var(--s-5); font-size: 1.05rem; }
.scan-form .input::placeholder { color: var(--night-soft); }
.scan-form .input:focus-visible { outline: none; }
.scan-form:focus-within { border-color: var(--night-accent); }
.scan-form .btn { min-height: 52px; }
.no-web { background: none; border: 0; color: var(--night-soft); font: inherit; font-size: var(--t-sm); text-decoration: underline; text-underline-offset: 3px; cursor: pointer; min-height: 44px; }
@media (hover: hover) { .no-web:hover { color: var(--night-ink); } }
.hero-bots { display: flex; gap: var(--s-4); justify-content: center; margin-top: var(--s-4); }
.hero-bots svg { width: 74px; height: auto; overflow: visible; }
.hero-bots svg:nth-child(2) { transform: translateY(-10px); }
.checks { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--s-4); }
.checks .card { background: var(--night-2); border-color: var(--night-line); }
.checks h3 { font-size: 1.2rem; }
.checks p { color: var(--night-soft); margin-top: var(--s-2); }

/* ---------- el laboratorio ---------- */
.lab { padding: clamp(24px, 4vw, 48px) 0 clamp(48px, 7vw, 96px); }
.lab-box { position: relative; display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 0.75fr); gap: var(--s-5); padding: var(--s-5); border-radius: 28px; background: linear-gradient(180deg, var(--night-2), var(--night)); border: 1px solid var(--night-line); box-shadow: 0 40px 120px -40px var(--sc2); }
.stage { position: relative; height: clamp(460px, 56vw, 640px); border-radius: 20px; overflow: hidden; background: radial-gradient(ellipse 60% 50% at 50% 55%, var(--sc3), var(--night) 75%); perspective: 1400px; }
.stage::before { content: ""; position: absolute; left: -20%; right: -20%; bottom: -10%; height: 55%; background-image: linear-gradient(var(--night-line) 1px, transparent 1px), linear-gradient(90deg, var(--night-line) 1px, transparent 1px); background-size: 40px 40px; transform: rotateX(68deg); transform-origin: 50% 100%; opacity: 0.6; mask-image: linear-gradient(to top, var(--sc0), transparent); }
.dev { position: absolute; left: 50%; top: 50%; width: clamp(190px, 18vw, 240px); aspect-ratio: 412 / 823; transform: translate(-50%, -52%) rotateX(var(--dx, 0deg)) rotateY(var(--dy, 0deg)); transform-style: preserve-3d; transition: transform 900ms var(--ease); }
.dev-frame { position: absolute; inset: -10px; border-radius: 34px; background: var(--sc4); box-shadow: inset 0 0 0 2px var(--sc5), 0 50px 100px -30px var(--sc0); }
.dev-scr { position: absolute; inset: 0; border-radius: 26px; overflow: hidden; background: var(--night-3); }
.dev-scr .full { position: absolute; left: 0; top: 0; width: 100%; transform: translateY(var(--fy, 0px)); transition: transform 6s cubic-bezier(0.45, 0, 0.55, 1); }
.skel { position: absolute; inset: 0; padding: 18% 9% 0; display: grid; align-content: start; gap: 9px; }
.skel i { display: block; height: 10px; border-radius: 6px; background: linear-gradient(90deg, var(--sc6), var(--sc7), var(--sc6)); background-size: 200% 100%; animation: shim 1.4s linear infinite; }
.skel i.b { height: 90px; border-radius: 12px; } .skel i.s { width: 60%; } .skel i.m { width: 80%; }
@keyframes shim { to { background-position: -200% 0; } }
.laser { position: absolute; left: -6%; right: -6%; height: 2px; top: 0; background: var(--night-accent); box-shadow: 0 0 18px 4px var(--sc8); opacity: 0; z-index: 3; }
.lab.scanning .laser { opacity: 1; animation: laser 2.4s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate; }
@keyframes laser { from { transform: translateY(0); } to { transform: translateY(calc(var(--dev-h, 460px) - 2px)); } }
.slices { position: absolute; inset: 0; transform-style: preserve-3d; pointer-events: none; }
.slice { position: absolute; left: 0; width: 100%; background-repeat: no-repeat; background-size: 100% auto; border-radius: 6px; opacity: 0; transform-style: preserve-3d; transition: transform 1100ms var(--ease), opacity 300ms var(--ease), box-shadow 600ms var(--ease); }
.slice b { position: absolute; top: 50%; padding: 4px 10px; border-radius: 999px; background: var(--night-accent); color: var(--night); font: 600 0.75rem var(--text); white-space: nowrap; transform: translateY(-50%); opacity: 0; transition: opacity 400ms var(--ease) 700ms; }
.slice:nth-child(odd) b { left: calc(100% + 14px); } .slice:nth-child(even) b { right: calc(100% + 14px); }
.lab.exploded .slice { opacity: 1; box-shadow: 0 20px 40px -10px var(--sc0); }
.lab.exploded .slice b { opacity: 1; }
.lab.exploded .dev-scr .full, .lab.exploded .dev-scr .shot { opacity: 0.15; }
.lab.exploded .dev { --dx: 8deg; --dy: -22deg; }
.rb { position: absolute; width: clamp(54px, 6vw, 76px); z-index: 4; transition: transform 1400ms var(--ease); }
.rb svg { width: 100%; height: auto; overflow: visible; display: block; }
.rb .tool { position: absolute; width: 46%; right: -26%; top: 34%; stroke: var(--night-accent); fill: none; stroke-width: 3; stroke-linecap: round; }
.rb1 { left: 8%; bottom: 10%; } .rb2 { right: 8%; bottom: 14%; } .rb3 { left: 14%; top: 12%; } .rb4 { right: 13%; top: 10%; }
.lab.scanning .rb1 { animation: walk1 6s var(--ease) infinite alternate; }
.lab.scanning .rb2 { animation: walk2 7s var(--ease) infinite alternate; }
.lab.scanning .rb3 { animation: hover 3s ease-in-out infinite; }
.lab.scanning .rb4 { animation: hover 3.4s ease-in-out infinite reverse; }
@keyframes walk1 { to { transform: translate(clamp(40px, 8vw, 120px), -30px); } }
@keyframes walk2 { to { transform: translate(clamp(-120px, -8vw, -40px), -50px); } }
@keyframes hover { 50% { transform: translateY(-14px) rotate(-4deg); } }
.beam { position: absolute; height: 2px; background: linear-gradient(90deg, transparent, var(--night-accent)); transform-origin: 0 50%; opacity: 0; z-index: 2; }
.lab.scanning .beam { opacity: 0.7; animation: beam 1.2s ease-in-out infinite alternate; }
@keyframes beam { to { opacity: 0.2; } }
.stage-tag { position: absolute; left: var(--s-4); top: var(--s-4); z-index: 5; display: flex; gap: var(--s-2); align-items: center; padding: 6px 12px; border-radius: 999px; background: var(--sc9); border: 1px solid var(--night-line); font-size: 0.8rem; color: var(--night-soft); max-width: calc(100% - 32px); }
.stage-tag span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dot { width: 8px; height: 8px; flex-shrink: 0; border-radius: 50%; background: var(--night-accent); }
.lab.scanning .dot { animation: blink 1s infinite; }
@keyframes blink { 50% { opacity: 0.2; } }
.side { display: grid; grid-template-rows: auto auto 1fr; gap: var(--s-4); min-width: 0; }
.prog { display: grid; gap: var(--s-2); }
.prog-top { display: flex; justify-content: space-between; font-weight: 600; }
.prog-top b { font-variant-numeric: tabular-nums; color: var(--night-accent); }
.prog-bar { height: 6px; border-radius: 6px; background: var(--night-3); overflow: hidden; }
.prog-bar i { display: block; height: 100%; background: linear-gradient(90deg, var(--accent), var(--night-accent)); transform-origin: 0 50%; transform: scaleX(var(--pp, 0)); transition: transform 600ms var(--ease); }
.log { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-2); align-content: start; font-size: 0.92rem; }
.log li { display: grid; grid-template-columns: 22px 1fr; gap: var(--s-2); align-items: start; color: var(--night-soft); animation: pan-in 400ms var(--ease) both; }
.log li::before { content: ""; width: 14px; height: 14px; margin-top: 3px; border-radius: 50%; border: 2px solid var(--night-accent); border-right-color: transparent; animation: spin 0.8s linear infinite; }
.log li.ok { color: var(--night-ink); }
.log li.ok::before { border-color: var(--ok); background: var(--ok); animation: none; box-shadow: inset 0 0 0 3px var(--night-2); }
.log li.bad::before { border-color: var(--warn); background: var(--warn); animation: none; box-shadow: inset 0 0 0 3px var(--night-2); }
@keyframes spin { to { transform: rotate(360deg); } }
@keyframes pan-in { from { opacity: 0; transform: translateY(6px); } }
.rings { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: var(--s-2); }
.ring { display: grid; justify-items: center; gap: 6px; text-align: center; font-size: 0.78rem; color: var(--night-soft); }
.ring svg { width: 64px; height: 64px; transform: rotate(-90deg); }
.ring circle { fill: none; stroke-width: 3.4; }
.ring .bg { stroke: var(--night-3); }
.ring .fg { stroke: var(--c, var(--night-accent)); stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: calc(100 - var(--v, 0)); transition: stroke-dashoffset 1200ms var(--ease); }
.ring b { margin-top: -50px; height: 44px; font: 800 1.15rem var(--display); color: var(--night-ink); font-variant-numeric: tabular-nums; }

/* ---------- el informe ---------- */
.rep { display: grid; gap: clamp(40px, 6vw, 72px); padding-bottom: clamp(48px, 7vw, 96px); }
.rep-head { display: grid; gap: var(--s-4); max-width: 46rem; }
.rep-head h2 { font-size: var(--t-3xl); }
.rep-block { display: grid; grid-template-columns: minmax(0, 0.7fr) minmax(0, 1.3fr); gap: clamp(24px, 5vw, 72px); align-items: start; }
.rep-block > div:first-child { display: grid; gap: var(--s-3); position: sticky; top: calc(64px + var(--s-5)); }
.rep-block h3 { font-size: var(--t-2xl); }
.rep-block .cnt { font: 800 3.4rem/1 var(--display); color: var(--night-accent); letter-spacing: -0.04em; }
.items { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--s-2); }
.items li { display: grid; grid-template-columns: 36px minmax(0, 1fr) auto; gap: var(--s-4); align-items: center; padding: var(--s-4); border-radius: var(--r-md); background: var(--night-2); border: 1px solid var(--night-line); opacity: 0; transform: translateY(10px); transition: opacity 400ms var(--ease), transform 400ms var(--ease); }
.items li.in { opacity: 1; transform: none; }
.items .ic { width: 36px; height: 36px; border-radius: 50%; display: grid; place-items: center; font: 800 0.95rem var(--display); }
.items .bad .ic { background: var(--sc10); color: var(--warn); }
.items .add .ic { background: var(--sc11); color: var(--ok); }
.items .auto .ic { background: var(--sc12); color: var(--night-accent); }
.items b { display: block; font-weight: 600; }
.items small { display: block; color: var(--night-soft); margin-top: 2px; font-size: 0.9rem; line-height: 1.45; }
.items .fix { color: var(--night-ink); }
.items .fix::before { content: "Lo arreglamos: "; color: var(--ok); font-weight: 600; }
.items .pr { font-size: 0.85rem; color: var(--night-soft); white-space: nowrap; }
.items .pr.inc { color: var(--ok); font-weight: 600; }
.good { color: var(--night-soft); font-size: var(--t-sm); margin-top: var(--s-3); }
.total { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(24px, 5vw, 72px); align-items: center; padding: clamp(28px, 5vw, 56px); border-radius: 28px; background: linear-gradient(135deg, var(--accent), var(--sc13)); color: var(--accent-ink); }
.total .t-copy { display: grid; gap: var(--s-4); justify-items: start; }
.total h3 { font-size: var(--t-2xl); }
.total .big { font: 800 clamp(4.5rem, 3rem + 6vw, 8.5rem)/0.85 var(--display); letter-spacing: -0.06em; font-variant-numeric: tabular-nums; }
.total .big small { font: 500 var(--t-lg) var(--text); letter-spacing: 0; opacity: 0.85; }
.total p { opacity: 0.9; }
.total .old { text-decoration: line-through; opacity: 0.7; }
.total .ctas .btn-p { background: var(--accent-ink); color: var(--accent); }
.lead-f { display: grid; gap: var(--s-3); padding: var(--s-5); border-radius: var(--r-lg); background: var(--sc14); }
.lead-f .g2 { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: var(--s-3); }
.lead-f label { font-size: var(--t-sm); font-weight: 600; }
.lead-f .input { background: var(--sc15); color: var(--sc16); border: 0; }
.lead-f .btn { justify-self: start; background: var(--night); color: var(--night-ink); }
.lead-f .status { color: var(--accent-ink); }
.err-box { padding: var(--s-5); border-radius: var(--r-lg); background: var(--night-2); border: 1px solid var(--night-line); display: grid; gap: var(--s-3); }
.err-box b { font-size: 1.1rem; }
.err-box p { color: var(--night-soft); }
@media (max-width: 900px) {
  .scan-form { border-radius: 24px; padding: 8px; }
  .scan-form .btn { flex: 1 1 100%; }
  .lab-box, .rep-block, .total, .checks { grid-template-columns: minmax(0, 1fr); }
  .rep-block > div:first-child { position: static; }
  .stage { height: 520px; }
  .lead-f .g2 { grid-template-columns: minmax(0, 1fr); }
  .items li { grid-template-columns: 32px minmax(0, 1fr); }
  .items .pr { grid-column: 2; }
  .slice b { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  .lab.scanning .rb1, .lab.scanning .rb2, .lab.scanning .rb3, .lab.scanning .rb4, .lab.scanning .laser, .skel i, .log li, .log li::before, .lab.scanning .dot, .lab.scanning .beam { animation: none; }
  .slice, .dev, .dev-scr .full, .items li, .ring .fg, .rb, .prog-bar i { transition: none; }
}
</style>
'''

MAG = '<svg class="tool" viewBox="0 0 40 40" aria-hidden="true"><circle cx="16" cy="16" r="10"/><path d="M24 24l10 10"/></svg>'

def bot(name, cls, tool=False):
    svg = BOTS[name].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1)
    return f'<div class="rb {cls}" aria-hidden="true">{svg}{MAG if tool else ""}</div>'

def build(wr, head, header, footer, WA, bot_cards):
    h = head('Escáner MejoraPaginas gratis: qué mejorar en vuestra web',
             'Pegad la dirección de vuestra web y nuestros robots la analizan gratis: velocidad en el móvil, Google, botones y textos. Y os decimos qué mejoraríamos.',
             'https://mejorapaginas.com/escaner/', extra=CSS, robots='noindex,nofollow', gtag=True)
    hb = ''.join(BOTS[n].replace('<svg class="bot"', '<svg class="bot" focusable="false"', 1) for n in ('Robot Vigilante', 'Robot Asistente', 'Robot Informe'))
    page = h + '<body class="scan">\n' + header('', promo=True) + f'''<main>
<section class="lab-hero" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-bots" aria-hidden="true">{hb}</div>
    <h1 id="h1">Escáner <span>MejoraPaginas</span>.</h1>
    <p class="lead">Pegad vuestra web. Nuestros robots la abren, la desmontan y os dicen qué mejorar. Gratis.</p>
    <form class="scan-form" id="scan-form" novalidate>
      <label class="visually-hidden" for="scan-url">Dirección de vuestra web</label>
      <input class="input" id="scan-url" type="url" inputmode="url" autocomplete="url" placeholder="vuestronegocio.es" required>
      <button class="btn btn-p" type="submit" id="scan-go">Escanear gratis</button>
    </form>
    <button class="no-web" type="button" id="no-web">No tengo web todavía</button>
  </div>
</section>

<section class="sec" id="que-mira" aria-labelledby="h-mira">
  <div class="wrap">
    <h2 id="h-mira" class="visually-hidden">Qué mira el escáner</h2>
    <div class="checks">
      <div class="card rv"><h3>Velocidad en el móvil</h3><p>Abrimos vuestra web en un móvil y medimos cuánto tarda en verse.</p></div>
      <div class="card rv"><h3>Lo que lee Google</h3><p>Título, descripción, enlaces y todo lo que os ayuda a salir en las búsquedas.</p></div>
      <div class="card rv"><h3>Botones, letras e imágenes</h3><p>Si se lee bien, si se pulsa bien con el dedo y si las imágenes pesan demasiado.</p></div>
    </div>
  </div>
</section>

<section class="lab" id="lab" hidden aria-labelledby="h-lab">
  <div class="wrap">
    <h2 id="h-lab" class="visually-hidden">Escaneando vuestra web</h2>
    <div class="lab-box">
      <div class="stage" id="stage">
        <p class="stage-tag"><i class="dot"></i><span id="stage-url">vuestra web</span></p>
        {bot('Robot Vigilante', 'rb1', True)}{bot('Robot Asistente', 'rb2')}{bot('Robot Informe', 'rb3')}{bot('Robot Presupuestos', 'rb4', True)}
        <div class="dev" id="dev">
          <div class="dev-frame"></div>
          <div class="dev-scr" id="dev-scr">
            <div class="skel" aria-hidden="true"><i class="s"></i><i class="b"></i><i></i><i class="m"></i><i class="s"></i><i class="b"></i><i></i><i class="m"></i></div>
            <span class="laser" aria-hidden="true"></span>
          </div>
          <div class="slices" id="slices" aria-hidden="true"></div>
        </div>
      </div>
      <div class="side">
        <div class="prog" role="status" aria-live="polite"><div class="prog-top"><span id="prog-t">Abriendo vuestra web…</span><b id="prog-n">0 %</b></div><div class="prog-bar"><i id="prog-bar"></i></div></div>
        <div class="rings" id="rings" hidden></div>
        <ul class="log" id="log" aria-live="polite"></ul>
      </div>
    </div>
  </div>
</section>

<section class="rep wrap" id="rep" hidden aria-labelledby="h-rep">
  <div class="rep-head"><h2 id="h-rep">Lo que haríamos con vuestra web.</h2><p class="lead" id="rep-lead"></p></div>
  <div class="rep-block" id="blk-bad"><div><p class="cnt" id="n-bad">0</p><h3>Fallos que ha encontrado Google</h3><p class="muted">Medidos ahora mismo en un móvil. Todos los arreglamos con la web nueva.</p></div><div><ul class="items" id="l-bad"></ul><p class="good" id="good"></p></div></div>
  <div class="rep-block"><div><p class="cnt" id="n-add">0</p><h3>Lo que os añadimos</h3><p class="muted">Todo incluido en el precio de la web.</p></div><ul class="items" id="l-add"></ul></div>
  <div class="rep-block"><div><p class="cnt" id="n-auto">0</p><h3>Lo que os automatizamos</h3><p class="muted">Pequerobots: tareas que vuestra web hace sola cada día. Dos van gratis.</p></div><ul class="items" id="l-auto"></ul></div>
  <div class="total rv" id="total">
    <div class="t-copy">
      <h3>Todo esto, vuestra web nueva.</h3>
      <p class="big"><span id="t-num">300 €</span></p>
      <p id="t-promo" data-promo-block hidden>En diciembre, <b>249,99 €</b> en vez de <span class="old">300 €</span>.</p>
      <p>Un solo pago. Primero os enseñamos la demo gratis y solo pagáis si os gusta. Los Pequerobots de pago, desde 5 € al mes y el primer mes gratis.</p>
      <div class="ctas mt-5"><a class="btn btn-p" id="wa-scan" href="https://wa.me/34634045679" target="_blank" rel="noopener">{WA}Lo quiero por WhatsApp</a></div>
    </div>
    <form class="lead-f" id="lead-f" name="presupuesto" method="POST" action="https://mejorapaginas.netlify.app/gracias.html">
      <input type="hidden" name="form-name" value="presupuesto">
      <p class="hp"><label>No rellenar: <input name="empresa-web" tabindex="-1" autocomplete="off"></label></p>
      <input type="hidden" name="web_actual" id="lf-web"><input type="hidden" name="mensaje" id="lf-msg"><input type="hidden" name="necesita" value="Escáner: rehacer mi web">
      <p><b>O que os escribamos nosotros</b></p>
      <div class="g2">
        <div class="field"><label for="lf-name">Nombre</label><input class="input" id="lf-name" name="nombre" autocomplete="name" required maxlength="80"></div>
        <div class="field"><label for="lf-biz">Negocio</label><input class="input" id="lf-biz" name="negocio" autocomplete="organization" required maxlength="90"></div>
        <div class="field"><label for="lf-mail">Email</label><input class="input" id="lf-mail" name="email" type="email" autocomplete="email" required maxlength="120"></div>
        <div class="field"><label for="lf-tel">Teléfono</label><input class="input" id="lf-tel" name="telefono" type="tel" autocomplete="tel" maxlength="20"></div>
      </div>
      <button class="btn" type="submit">Quiero mi demo gratis</button>
      <span class="status" id="lf-status" role="status"></span>
    </form>
  </div>
  <p class="muted"><button class="no-web" type="button" id="again">Escanear otra web</button></p>
</section>
</main>
''' + footer() + '''<script>
(function () {
  var $ = function (s) { return document.querySelector(s); };
  var KEY = 'AIzaSyCqONsnYjrVE7eqY7B6CMDPh8qZE3hmyiA'; /* clave de Google PageSpeed opcional (restringida a mejorapaginas.com); sin ella también funciona */
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var lab = $('#lab'), rep = $('#rep'), log = $('#log'), scr = $('#dev-scr'), slices = $('#slices');
  var api = '', WA = '34634045679', busy = false, timers = [], lastErr = '';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function later(fn, ms) { var t = setTimeout(fn, still ? Math.min(ms, 60) : ms); timers.push(t); return t; }
  function track(ev, p) { try { if (window.posthog) posthog.capture(ev, p); } catch (x) {} if (window.gtag) gtag('event', ev, p); }

  /* ---------- lo que hacemos (solo cosas que entregamos) ---------- */
  var ADD = [
    ['Diseño pensado primero para el móvil', 'Se lee y se usa bien en cualquier pantalla.'],
    ['Botones de llamar, WhatsApp y cómo llegar', 'Siempre a mano, con un toque del pulgar.'],
    ['Formulario que llega a vuestro email', 'Las consultas y presupuestos, directos a vuestro correo.'],
    ['SEO básico para salir en Google', 'Título y descripción con vuestro servicio y vuestro pueblo.'],
    ['Revisión de vuestra ficha de Google', 'Horario, teléfono y web bien puestos.'],
    ['Publicada en vuestro dominio al día siguiente', 'Con candado de seguridad (https). El dominio y el correo siguen siendo vuestros.'],
    ['7 días para pedir cambios', 'Una ronda de ajustes sobre la web ya publicada.'],
    ['Demo gratis antes de pagar', 'La veis con vuestro negocio y solo pagáis si os gusta.']
  ];
  var AUTO = [
    ['Robot Respuesta', 'Contesta al momento a cada persona que os escribe desde la web.', 'Gratis'],
    ['Robot Informe', 'Cada mes os manda un resumen de cuánta gente os ha visitado y escrito.', 'Gratis'],
    ['Robot Citas', 'Vuestros clientes reservan día y hora, con confirmación y recordatorio.', '5 € al mes'],
    ['Robot Reseñas', 'Al día siguiente de cada cita, pide una reseña en Google.', '5 € al mes'],
    ['Robot Asistente', 'Responde a cualquier hora lo que más os preguntan.', '5 € al mes'],
    ['Robot Abierto', 'Dice si estáis abiertos ahora y a qué hora cerráis.', '5 € al mes'],
    ['Robot Vuelve', 'Avisa a vuestro cliente cuando toca volver.', '5 € al mes'],
    ['Robot Vigilante', 'Revisa vuestra web cada hora y os avisa si deja de funcionar.', '5 € al mes']
  ];
  /* fallos de Google -> cómo lo dice un negocio -> cómo lo arreglamos */
  var MAP = [
    ['largest-contentful-paint', function (a) { return ['Tarda ' + (a.displayValue || 'demasiado') + ' en verse en el móvil', 'web ligera, con imágenes optimizadas y carga rápida.']; }],
    ['viewport', 'No está adaptada al móvil|diseño pensado primero para el móvil.'],
    ['font-size', 'La letra es demasiado pequeña en el móvil|textos a un tamaño que se lee sin hacer zoom.'],
    ['tap-targets', 'Botones pequeños o demasiado juntos para el dedo|botones grandes para llamar y escribir por WhatsApp.'],
    ['target-size', 'Botones pequeños o demasiado juntos para el dedo|botones grandes para llamar y escribir por WhatsApp.'],
    ['document-title', 'No tiene un título bien puesto para Google|título con vuestro servicio y vuestro pueblo.'],
    ['meta-description', 'No tiene descripción para Google|descripción clara que invita a entrar.'],
    ['is-on-https', 'No es segura: el navegador no enseña el candado|publicada con candado (https).'],
    ['http-status-code', 'La página responde con un error|web nueva que carga sin errores.'],
    ['is-crawlable', 'Google tiene prohibido leer la página|dejamos que Google la lea y la muestre.'],
    ['crawlable-anchors', 'Hay enlaces que Google no puede seguir|enlaces normales que Google entiende.'],
    ['link-text', 'Enlaces poco claros, tipo «pinche aquí»|enlaces que dicen adónde llevan.'],
    ['image-alt', 'Imágenes sin descripción para Google|cada imagen descrita para Google y para quien no ve bien.'],
    ['color-contrast', 'Textos con poco contraste, cuestan de leer|colores que se leen bien de día y en la calle.'],
    ['heading-order', 'Títulos desordenados|títulos en orden, para personas y para Google.'],
    ['canonical', 'Dirección principal mal indicada a Google|dirección principal bien marcada.'],
    ['uses-optimized-images', 'Imágenes más pesadas de lo necesario|imágenes comprimidas sin perder calidad.'],
    ['modern-image-formats', 'Imágenes en formatos antiguos y pesados|imágenes en formatos modernos y ligeros.'],
    ['uses-responsive-images', 'Imágenes más grandes que la pantalla del móvil|cada imagen al tamaño justo.'],
    ['render-blocking-resources', 'Código que frena el arranque de la página|web ligera, sin código que bloquee.'],
    ['unused-javascript', 'Código que se descarga y no se usa|solo el código que hace falta.'],
    ['total-byte-weight', function (a) { return ['La página pesa mucho' + (a.displayValue ? ' (' + a.displayValue.replace('Total size was ', '') + ')' : ''), 'web ligera que gasta pocos datos.']; }],
    ['errors-in-console', 'La página tiene errores internos|web nueva revisada y sin errores.'],
    ['image-aspect-ratio', 'Imágenes deformadas|imágenes con sus proporciones reales.'],
    ['document-has-title', 'No tiene título|título con vuestro servicio y vuestro pueblo.']
  ];

  /* ---------- registro de pasos ---------- */
  var STEPS = ['Abriendo vuestra web en un móvil…', 'Midiendo cuánto tarda en verse…', 'Leyendo lo que ve Google…', 'Probando botones y textos con el dedo…', 'Revisando el peso de las imágenes…', 'Mirando la página de arriba abajo…', 'Comprobando el candado de seguridad…', 'Casi está: preparando el informe…'];
  function addLog(t, cls) { var li = document.createElement('li'); li.textContent = t; if (cls) li.className = cls; log.appendChild(li); while (log.children.length > 7) log.removeChild(log.firstChild); return li; }
  function setProg(p, t) { $('#prog-bar').style.setProperty('--pp', p); $('#prog-n').textContent = Math.round(p * 100) + ' %'; if (t) $('#prog-t').textContent = t; }

  function reset() {
    timers.forEach(clearTimeout); timers = [];
    log.innerHTML = ''; slices.innerHTML = ''; $('#rings').hidden = true; $('#rings').innerHTML = '';
    [].forEach.call(scr.querySelectorAll('.full, .shot'), function (e) { e.remove(); });
    scr.querySelector('.skel').hidden = false;
    lab.classList.remove('exploded', 'scanning'); rep.hidden = true;
    ['#l-bad', '#l-add', '#l-auto'].forEach(function (s) { $(s).innerHTML = ''; });
    setProg(0, 'Abriendo vuestra web…');
  }

  function norm(u) { u = (u || '').trim(); if (!u) return ''; if (!/^https?:\\/\\//i.test(u)) u = 'https://' + u; try { var x = new URL(u); if (!/\\./.test(x.hostname)) return ''; return x.href; } catch (e) { return ''; } }

  function start(url) {
    if (busy) return; busy = true; reset();
    lab.hidden = false; lab.classList.add('scanning');
    $('#stage-url').textContent = url ? url.replace(/^https?:\\/\\//, '').replace(/\\/$/, '') : 'vuestro negocio, sin web';
    var dev = $('#dev'); lab.style.setProperty('--dev-h', dev.offsetHeight + 'px');
    setTimeout(function () { lab.scrollIntoView({ behavior: still ? 'auto' : 'smooth', block: 'start' }); }, 40);
    var i = 0, prev = null, p = 0, done = false;
    (function tick() {
      if (done) return;
      if (prev) prev.className = 'ok';
      prev = addLog(STEPS[Math.min(i, STEPS.length - 1)]);
      p = Math.min(0.92, p + (0.92 - p) * 0.22); setProg(p);
      i++; later(tick, url ? 3200 : 1100);
    })();
    track('escaner_usado', { web: url || 'sin web' });
    var finish = function (data) {
      done = true; if (prev) prev.className = 'ok';
      busy = false;
      if (!url) return noWeb();
      if (!data) return failed(url);
      show(url, data);
    };
    if (!url) { later(function () { finish(null); }, 6000); return; }
    api = 'https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=' + encodeURIComponent(url) + '&strategy=mobile&locale=es&category=performance&category=seo&category=accessibility&category=best-practices' + (KEY ? '&key=' + KEY : '');
    var ctl = window.AbortController ? new AbortController() : null;
    var to = setTimeout(function () { if (ctl) ctl.abort(); }, 100000);
    var t0 = Date.now(), tries = 0;
    function end(lr, why) { clearTimeout(to); if (!lr) lastErr = why || ''; var wait = Math.max(0, (still ? 0 : 7000) - (Date.now() - t0)); later(function () { finish(lr); }, wait); }
    function go() {
      tries++;
      fetch(api, ctl ? { signal: ctl.signal } : {}).then(function (r) { return r.json().then(function (j) { return { s: r.status, j: j }; }); })
        .then(function (o) {
          if (o.j && o.j.lighthouseResult) return end(o.j.lighthouseResult);
          var why = (o.j && o.j.error && (o.j.error.status || o.j.error.code)) || o.s;
          if (KEY && (o.s === 403 || o.s === 400)) { KEY = ''; api = api.replace(/&key=[^&]*/, ''); return later(go, 300); }
          if (tries < 2 && (o.s === 429 || o.s >= 500)) return later(go, 2500);
          end(null, String(why));
        })
        .catch(function () { if (tries < 2) return later(go, 2500); end(null, 'red'); });
    }
    go();
  }

  /* ---------- la web desmontada ---------- */
  function showShot(lr) {
    var fp = lr.fullPageScreenshot && lr.fullPageScreenshot.screenshot;
    var fs = lr.audits && lr.audits['final-screenshot'] && lr.audits['final-screenshot'].details;
    var src = fs && fs.data;
    scr.querySelector('.skel').hidden = true;
    if (fp && fp.data) {
      var im = new Image(); im.className = 'full'; im.alt = ''; im.src = fp.data; scr.insertBefore(im, scr.firstChild);
      im.onload = function () { var d = im.offsetHeight - scr.clientHeight; if (d > 0 && !still) { requestAnimationFrame(function () { im.style.setProperty('--fy', -d + 'px'); }); later(function () { im.style.setProperty('--fy', '0px'); }, 6400); } };
    } else if (src) {
      var s2 = new Image(); s2.className = 'shot'; s2.alt = ''; s2.src = src; s2.style.width = '100%'; scr.insertBefore(s2, scr.firstChild);
    }
    return src || (fp && fp.data);
  }
  function explode(src) {
    if (!src) return;
    var names = ['Cabecera', 'Portada', 'Servicios', 'Contacto', 'Pie'], n = names.length, H = scr.clientHeight, h = H / n;
    names.forEach(function (nm, k) {
      var d = document.createElement('div'); d.className = 'slice';
      d.style.top = (k * h) + 'px'; d.style.height = (h - 2) + 'px';
      d.style.backgroundImage = 'url(' + src + ')'; d.style.backgroundPosition = '0 ' + (-k * h) + 'px'; d.style.backgroundSize = scr.clientWidth + 'px auto';
      d.innerHTML = '<b>' + nm + '</b>';
      slices.appendChild(d);
      later(function () { var side = k % 2 ? -1 : 1; d.style.transform = 'translate3d(' + (side * (18 + k * 4)) + 'px,' + ((k - 2) * 14) + 'px,' + (40 + k * 34) + 'px) rotateY(' + (side * 6) + 'deg)'; }, 60 + k * 120);
    });
    lab.classList.add('exploded');
  }
  function rings(cats) {
    var R = [['performance', 'Velocidad'], ['seo', 'Google'], ['accessibility', 'Se lee bien'], ['best-practices', 'Buenas prácticas']];
    var box = $('#rings'); box.hidden = false;
    box.innerHTML = R.map(function (r) {
      var c = cats[r[0]], v = c && typeof c.score === 'number' ? Math.round(c.score * 100) : null;
      var col = v === null ? 'var(--night-3)' : v >= 90 ? 'var(--ok)' : v >= 50 ? 'var(--warn)' : 'oklch(64% 0.2 25)';
      return '<div class="ring" style="--c:' + col + '"><svg viewBox="0 0 36 36" aria-hidden="true"><circle class="bg" cx="18" cy="18" r="15" pathLength="100"/><circle class="fg" data-v="' + (v || 0) + '" cx="18" cy="18" r="15" pathLength="100"/></svg><b>' + (v === null ? '–' : v) + '</b><span>' + r[1] + '</span></div>';
    }).join('');
    requestAnimationFrame(function () { requestAnimationFrame(function () { [].forEach.call(box.querySelectorAll('.fg'), function (c) { c.style.setProperty('--v', c.getAttribute('data-v')); }); }); });
  }

  /* ---------- el informe ---------- */
  function fill(list, rows, cls) {
    var ul = $(list);
    ul.innerHTML = rows.map(function (r) { return '<li class="' + cls + '"><span class="ic" aria-hidden="true">' + (cls === 'bad' ? '!' : cls === 'add' ? '+' : '•') + '</span><span><b>' + esc(r[0]) + '</b><small' + (cls === 'bad' ? ' class="fix"' : '') + '>' + esc(r[1]) + '</small></span>' + (r[2] ? '<span class="pr' + (r[2] === 'Incluido' || r[2] === 'Gratis' ? ' inc' : '') + '">' + esc(r[2]) + '</span>' : '') + '</li>'; }).join('');
    [].forEach.call(ul.children, function (li, k) { later(function () { li.classList.add('in'); }, 200 + k * (still ? 0 : 140)); });
  }
  function report(bad, passed, lead, url, scores) {
    rep.hidden = false;
    $('#rep-lead').textContent = lead;
    $('#blk-bad').hidden = !bad.length && passed === null;
    $('#n-bad').textContent = bad.length; fill('#l-bad', bad, 'bad');
    $('#good').textContent = passed ? passed + ' cosas que Google ha mirado ya están bien. Las mantenemos.' : '';
    $('#n-add').textContent = ADD.length; fill('#l-add', ADD.map(function (a) { return [a[0], a[1], 'Incluido']; }), 'add');
    $('#n-auto').textContent = AUTO.length; fill('#l-auto', AUTO, 'auto');
    var msg = 'Hola, he usado el escáner con ' + (url || 'mi negocio (no tengo web)') + (bad.length ? ' y me salen ' + bad.length + ' fallos' : '') + '. Quiero mi demo gratis.';
    $('#wa-scan').href = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
    $('#lf-web').value = url || 'No tengo web';
    $('#lf-msg').value = 'Escáner: ' + (scores || 'sin web') + (bad.length ? ' | Fallos: ' + bad.map(function (b) { return b[0]; }).join('; ') : '');
    later(function () { setProg(1, 'Informe listo'); lab.classList.remove('scanning'); }, 100);
    later(function () { rep.scrollIntoView({ behavior: still ? 'auto' : 'smooth', block: 'start' }); }, still ? 50 : 2600);
  }
  function show(url, lr) {
    var src = showShot(lr), cats = lr.categories || {}, au = lr.audits || {}, bad = [], seen = {}, passed = 0;
    rings(cats);
    MAP.forEach(function (m) {
      var a = au[m[0]]; if (!a || typeof a.score !== 'number') return;
      if (a.score >= 0.9) { passed++; return; }
      var t = typeof m[1] === 'function' ? m[1](a) : m[1].split('|');
      if (seen[t[0]]) return; seen[t[0]] = 1; bad.push([t[0], t[1]]);
    });
    bad.forEach(function (b, k) { later(function () { addLog(b[0], 'bad'); }, 300 + k * 250); });
    later(function () { explode(src); }, 1200);
    var sc = ['performance', 'seo', 'accessibility', 'best-practices'].map(function (k) { return k + ' ' + (cats[k] && typeof cats[k].score === 'number' ? Math.round(cats[k].score * 100) : '-'); }).join(', ');
    report(bad, passed, bad.length ? 'Google ha encontrado ' + bad.length + ' cosas que frenan vuestra web. Aquí está todo lo que arreglaríamos y añadiríamos.' : 'Vuestra web ya cumple lo básico que mira Google. Aun así, esto es lo que os añadiríamos.', url, sc);
    track('escaner_resultado', { web: url, fallos: bad.length, puntuaciones: sc });
  }
  function noWeb() {
    var bad = [['Quien os busca en Google no encuentra vuestra web', 'os hacemos una web propia en vuestro dominio.'], ['Sin un sitio donde ver vuestros servicios, horario y precios', 'todo explicado en una web clara.'], ['Para contactar solo os queda el teléfono', 'botones de WhatsApp, formulario y cómo llegar.']];
    $('#dev-scr .skel').hidden = false;
    report(bad, null, 'Sin web, os perdéis a quien os busca en internet. Esto es todo lo que os montaríamos.', '', '');
  }
  function failed(url) {
    addLog('Google no ha podido abrir vuestra web ahora mismo', 'bad');
    rep.hidden = false;
    $('#blk-bad').hidden = false; $('#n-bad').textContent = '?';
    $('#l-bad').innerHTML = '<li class="bad in"><span class="ic" aria-hidden="true">!</span><span><b>No hemos podido terminar el análisis</b><small>Puede que la web esté caída, tarde mucho o no deje entrar a Google. Si queréis, la revisamos nosotros a mano y os mandamos el informe gratis.</small></span></li>';
    $('#good').textContent = '';
    report([], null, 'El análisis automático no ha podido terminar. Esto es lo que os añadiríamos igualmente.', url, 'sin datos');
    $('#n-bad').textContent = '?';
    track('escaner_error', { web: url, motivo: lastErr });
  }

  $('#scan-form').addEventListener('submit', function (e) {
    e.preventDefault(); var i = $('#scan-url'), u = norm(i.value);
    if (!u) { i.setCustomValidity('Escribid una dirección, por ejemplo vuestronegocio.es'); i.reportValidity(); return; }
    i.setCustomValidity(''); start(u);
  });
  $('#scan-url').addEventListener('input', function () { this.setCustomValidity(''); });
  $('#no-web').addEventListener('click', function () { start(''); });
  $('#again').addEventListener('click', function () { reset(); lab.hidden = true; scrollTo({ top: 0, behavior: still ? 'auto' : 'smooth' }); setTimeout(function () { $('#scan-url').focus(); }, 400); });
  var q = new URLSearchParams(location.search).get('web'); if (q) { $('#scan-url').value = q; }

  /* formulario a Netlify, como el de la portada */
  var f = $('#lead-f');
  f.addEventListener('submit', function (e) {
    if (!window.fetch) return; e.preventDefault();
    if (!f.checkValidity()) { f.reportValidity(); return; }
    var st = $('#lf-status'), b = f.querySelector('button'); b.disabled = true; st.textContent = 'Enviando…';
    var fd = new FormData(f), lead = {}; fd.forEach(function (v, k) { if (k !== 'empresa-web' && k !== 'form-name') lead[k] = String(v).slice(0, 500); });
    fetch('https://mejorapaginas.netlify.app/', { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(fd).toString() })
      .then(function () { if (!fd.get('empresa-web')) { track('presupuesto_pedido', Object.assign({ donde: 'escaner' }, lead)); if (window.gtag) gtag('event', 'generate_lead', { form_name: 'escaner' }); } st.textContent = 'Recibido. Os escribimos con vuestra demo gratis.'; f.reset(); })
      .catch(function () { st.textContent = 'No se ha podido enviar. Probad otra vez o escribidnos por WhatsApp.'; })
      .then(function () { b.disabled = false; });
  });
  $('#wa-scan').addEventListener('click', function () { track('demo_gratis', { donde: 'escaner', web: $('#lf-web').value }); });
})();
</script>
</body>
</html>
'''
    wr('escaner/index.html', page)
