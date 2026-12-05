/* Despiece en vivo de MejoraPaginas: la web vieja se desmonta en 3D y se monta como web de móvil.
   Todo es DOM nítido (sin fotogramas) y se mueve solo con transform y opacity, según el scroll de #film. */
(function () {
  var root = document.getElementById('film-scene'); if (!root) return;
  var sec = document.getElementById('film');
  var NAVY='#1d3a7a',BLUE='#2445d4',INK='#141a2e',SOFT='#5b6478',LINE='#e3e7f2';
// [name, oldRect(x,y,w,h in old units), newRect(in phone units), oldHTML, newHTML, zAmp, rx, ry]
var E=[
 ['body',[0,0,1040,640],[-12,-12,364,724],
  `<div style="width:100%;height:100%;background:#f6f1df;border:3px solid #7d7462;box-sizing:border-box;box-shadow:0 30px 80px rgba(0,0,0,.45)"></div>`,
  `<div style="width:100%;height:100%;background:#0b0e18;border-radius:52px;box-shadow:0 40px 90px rgba(0,0,0,.55),inset 0 0 0 2px #2a3150"><div style="position:absolute;inset:12px;background:#fbfcff;border-radius:40px"></div><div style="position:absolute;left:50%;top:22px;width:90px;height:24px;margin-left:-45px;background:#0b0e18;border-radius:14px"></div></div>`,0,0,0],
 ['head',[0,0,1040,80],[0,52,340,58],
  `<div style="width:100%;height:100%;background:${NAVY};color:#f7f0d8;display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:700">Bienvenidos a la pagina web de Taller López</div>`,
  `<div style="width:100%;height:100%;display:flex;align-items:center;padding:0 20px;box-sizing:border-box;font-size:27px;font-weight:800;letter-spacing:-.02em">Taller López</div>`,420,18,-22],
 ['stripe',[0,80,1040,34],[0,0,340,44],
  `<div style="width:100%;height:100%;background:#e0b93d;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:700">*** OFERTAS *** Pagina en construccion *** Llamenos ***</div>`,
  `<div style="width:100%;height:100%;background:${BLUE};color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 18px;box-sizing:border-box;font-size:14px;font-weight:700;border-radius:40px 40px 0 0"><span>Abierto ahora, cierra a las 20:00</span></div>`,520,-26,14],
 ['menu',[16,130,200,300],[290,68,30,22],
  `<div style="width:100%;height:100%;font-size:21px;line-height:2.1;color:#2440a8;text-decoration:underline;border-right:2px dotted #7d7462">Inicio<br>Quienes somos<br>Servicios<br>Galeria<br>Contacto<br>Enlaces</div>`,
  `<div style="width:100%;height:100%;display:flex;flex-direction:column;justify-content:space-between"><i style="height:3px;background:${INK};border-radius:3px"></i><i style="height:3px;background:${INK};border-radius:3px"></i><i style="height:3px;background:${INK};border-radius:3px"></i></div>`,600,30,40],
 ['image',[240,130,520,220],[16,118,308,170],
  `<div style="width:100%;height:100%;background:#c9c6bd;border:3px inset #8c8575;box-sizing:border-box"></div>`,
  `<div style="width:100%;height:100%;padding:4px 4px 0;box-sizing:border-box"><div style="font-size:19px;line-height:1.35;color:${SOFT}">Mecánica, chapa y pintura con cita el mismo día.</div><div style="display:flex;gap:10px;margin-top:18px"><div style="flex:1;background:${BLUE};color:#fff;font-weight:700;font-size:17px;text-align:center;padding:14px 0;border-radius:14px">Llamar</div><div style="flex:1;box-shadow:inset 0 0 0 2px ${INK};font-weight:700;font-size:17px;text-align:center;padding:14px 0;border-radius:14px">Pedir cita</div></div></div>`,340,-18,-30],
 ['para',[240,368,520,90],[16,300,308,150],
  `<div style="width:100%;height:100%;font-size:19px;line-height:1.3">Somos una empresa con experiencia en el sector. Para cualquier consulta no dude en contactar con nosotros en horario de oficina.</div>`,
  `<div style="width:100%;height:100%;font-size:16px">${[['Revisión y mantenimiento','Cita online'],['Chapa y pintura','Presupuesto'],['Diagnosis','En el día']].map(r=>`<div style="display:flex;justify-content:space-between;padding:14px 2px;border-top:1px solid ${LINE}"><span>${r[0]}</span><span style="color:${SOFT};font-size:14px">${r[1]}</span></div>`).join('')}</div>`,460,24,26],
 ['hours',[240,470,520,30],[16,462,308,86],
  `<div style="width:100%;height:100%;font-size:19px"><b>Horario:</b> consultar.</div>`,
  `<div style="width:100%;height:100%;background:#eef1fa;border-radius:18px;padding:16px 18px;box-sizing:border-box"><div style="font-weight:800;font-size:19px">Horario</div><div style="color:${SOFT};font-size:15px;margin-top:4px">Lunes a sábado, de 9:00 a 20:00</div></div>`,300,-30,18],
 ['cita',[240,512,520,30],[16,568,236,58],
  `<div style="width:100%;height:100%;font-size:17px">Para pedir cita envienos un email a info@ejemplo.com</div>`,
  `<div style="width:100%;height:100%;background:#fff;border-radius:18px 18px 18px 6px;box-shadow:0 8px 24px rgba(20,26,46,.14);display:flex;align-items:center;padding:0 16px;box-sizing:border-box;font-size:15px;font-weight:600">¿Qué hora os va bien?</div>`,380,20,-16],
 ['foot',[240,598,520,26],[268,592,56,56],
  `<div style="width:100%;height:100%;font-size:13px;color:#6b6352">Copyright 2009 Taller López. Tel. 900 000 000. Visualizacion optima 1024x768.</div>`,
  `<div style="width:100%;height:100%;background:#25d366;border-radius:50%;display:grid;place-items:center;box-shadow:0 10px 24px rgba(0,0,0,.25)"><svg viewBox="0 0 24 24" width="30" height="30"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.4 2.6 1.6.3.2.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg></div>`,560,-34,-38],
];
  var SC=[[0,0],[-60,-150],[90,-230],[-320,-40],[260,-60],[-240,120],[300,160],[-160,250],[220,300]];
  var grp = document.createElement('div'); grp.className = 'fs-grp'; root.appendChild(grp);
  var nodes = E.map(function (e, i) {
    var el = document.createElement('div'); el.className = 'fs-el'; el.style.zIndex = i;
    var o = document.createElement('div'); o.className = 'fs-skin fs-old'; o.innerHTML = e[3];
    var n = document.createElement('div'); n.className = 'fs-skin fs-new'; n.innerHTML = e[4];
    o.style.width = e[1][2] + 'px'; o.style.height = e[1][3] + 'px';
    n.style.width = e[2][2] + 'px'; n.style.height = e[2][3] + 'px';
    el.appendChild(o); el.appendChild(n); grp.appendChild(el);
    return { el: el, o: o, n: n, e: e };
  });
  var W, H, mobile, so, sp, ox, oy, px, py;
  function measure() {
    W = root.clientWidth; H = root.clientHeight; mobile = H > W;
    if (mobile) {
      so = (W - 28) / 1040; ox = W / 2 - 520 * so; oy = H * 0.34 - 320 * so;
      sp = Math.min(0.72, (H * 0.54) / 724); px = W / 2 - 170 * sp; py = H * 0.39 - 362 * sp;
    } else {
      so = Math.min(1, (W * 0.58) / 1040, (H * 0.7) / 640); ox = W * 0.64 - 520 * so; oy = H * 0.53 - 320 * so;
      sp = Math.min(1, (H * 0.76) / 724); px = W * 0.7 - 170 * sp; py = H * 0.54 - 362 * sp;
    }
  }
  function cl(x) { return Math.max(0, Math.min(1, x)); }
  function ease(x) { return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }
  function eo(x) { return 1 - Math.pow(1 - x, 3); }
  function lerp(a, b, u) { return a + (b - a) * u; }
  function setT(t) {
    var u = ease(cl((t - .2) / .5));
    var ex = Math.sin(Math.PI * cl((t - .14) / .62));
    var fO = 1 - cl((u - .32) / .3), fN = cl((u - .42) / .3);
    var zk = mobile ? .45 : .8, k = (mobile ? .35 : .8) * ex;
    nodes.forEach(function (nd, i) {
      var e = nd.e;
      var x = lerp(ox + e[1][0] * so, px + e[2][0] * sp, u), y = lerp(oy + e[1][1] * so, py + e[2][1] * sp, u);
      var w = lerp(e[1][2] * so, e[2][2] * sp, u), h = lerp(e[1][3] * so, e[2][3] * sp, u);
      var cx = x + w / 2 + SC[i][0] * k, cy = y + h / 2 + SC[i][1] * k;
      nd.el.style.transform = 'translate3d(' + cx.toFixed(1) + 'px,' + cy.toFixed(1) + 'px,' + (e[5] * ex * zk).toFixed(1) + 'px) rotateX(' + (e[6] * ex).toFixed(2) + 'deg) rotateY(' + (e[7] * ex).toFixed(2) + 'deg)';
      nd.o.style.transform = 'translate(' + (-w / 2).toFixed(1) + 'px,' + (-h / 2).toFixed(1) + 'px) scale(' + (w / e[1][2]).toFixed(4) + ',' + (h / e[1][3]).toFixed(4) + ')';
      nd.n.style.transform = 'translate(' + (-w / 2).toFixed(1) + 'px,' + (-h / 2).toFixed(1) + 'px) scale(' + (w / e[2][2]).toFixed(4) + ',' + (h / e[2][3]).toFixed(4) + ')';
      nd.o.style.opacity = fO; nd.n.style.opacity = fN;
    });
    var a0 = 1 - eo(cl(t / .18)), a1 = ease(cl((t - .78) / .22));
    grp.style.transform = 'rotateX(' + (8 * a0 + 4 * a1).toFixed(2) + 'deg) rotateY(' + (-14 * a0 - 12 * a1).toFixed(2) + 'deg)';
  }
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches, last = -1, raf = 0;
  function prog() { var r = sec.getBoundingClientRect(), span = r.height - innerHeight; return span > 0 ? cl(-r.top / span) : 0; }
  function tick() { raf = 0; var t = still ? 1 : prog(); if (Math.abs(t - last) > 0.0005) { last = t; setT(t); } }
  function req() { if (!raf) raf = requestAnimationFrame(tick); }
  measure(); setT(still ? 1 : prog());
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', function () { measure(); last = -1; req(); });
  window.MPfilm = { setT: setT, measure: measure };
})();
