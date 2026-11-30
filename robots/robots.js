/*! Pequerobots MejoraTrabajos · MejoraPaginas
   Uso en la web del cliente:
   <script src="https://mejorapaginas.com/robots/robots.js" data-site="ID-DEL-NEGOCIO" data-color="#2445d4" defer></script>
   - Citas:        <div id="robot-citas"></div>
   - Presupuestos: <div id="robot-presupuestos"></div>
   - Contacto:     <form data-robot="contacto"> con campos nombre, email, telefono, mensaje
   El Asistente y el Calendario aparecen solos si el negocio los tiene. */
(function () {
  "use strict";
  var API = "https://dhodxjhmxgnpaoseauvr.supabase.co/functions/v1/robots";
  var me = document.currentScript || document.querySelector('script[src*="robots.js"][data-site]');
  if (!me) return;
  var SITE = me.getAttribute("data-site") || "";
  var COLOR = me.getAttribute("data-color") || "#2445d4";
  if (!/^[a-z0-9-]{2,60}$/.test(SITE)) return;

  var CSS = ".mprb,.mprb *{box-sizing:border-box;font-family:inherit}" +
    ".mprb{--c:" + COLOR + ";color:#0f1b33;line-height:1.45}" +
    ".mprb-box{background:#fff;border:1px solid #e1e6f2;border-radius:18px;padding:18px;display:grid;gap:12px;box-shadow:0 10px 30px #0f1b330d}" +
    ".mprb-box h3{margin:0;font-size:19px}.mprb-note{font-size:13px;color:#55607a;margin:0}" +
    ".mprb label{display:grid;gap:5px;font-weight:600;font-size:14px}" +
    ".mprb input,.mprb select,.mprb textarea{font:inherit;font-weight:400;padding:11px 12px;border:1.5px solid #dfe4ee;border-radius:12px;background:#fff;width:100%;color:inherit}" +
    ".mprb input:focus,.mprb select:focus,.mprb textarea:focus{outline:2px solid var(--c);border-color:transparent}" +
    ".mprb-g2{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:560px){.mprb-g2{grid-template-columns:1fr}}" +
    ".mprb-btn{background:var(--c);color:#fff;border:0;border-radius:12px;padding:13px 18px;font:inherit;font-weight:700;cursor:pointer}" +
    ".mprb-btn[disabled]{opacity:.6;cursor:default}" +
    ".mprb-days{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;scroll-snap-type:x mandatory}" +
    ".mprb-day{flex:none;scroll-snap-align:start;border:1.5px solid #dfe4ee;background:#fff;border-radius:12px;padding:8px 10px;min-width:64px;text-align:center;cursor:pointer;font:inherit}" +
    ".mprb-day b{display:block;font-size:18px}.mprb-day small{font-size:12px;color:#55607a;text-transform:capitalize}" +
    ".mprb-day.on,.mprb-time.on{background:var(--c);border-color:var(--c);color:#fff}.mprb-day.on small{color:#fff}" +
    ".mprb-times{display:grid;grid-template-columns:repeat(auto-fill,minmax(74px,1fr));gap:8px}" +
    ".mprb-time{border:1.5px solid #dfe4ee;background:#fff;border-radius:10px;padding:9px 4px;cursor:pointer;font:inherit;font-weight:600}" +
    ".mprb-st{font-weight:700;margin:0;min-height:1.2em}.mprb-st.ok{color:#1f8a5b}.mprb-st.err{color:#b4541b}" +
    ".mprb-done{background:#1f8a5b12;border:1.5px solid #1f8a5b55;border-radius:14px;padding:16px}" +
    ".mprb-hp{position:absolute!important;left:-9999px!important;height:0;width:0;opacity:0}" +
    ".mprb-banner{position:relative;z-index:50;background:var(--c);color:#fff;font-weight:600;font-size:14.5px;padding:10px 44px 10px 16px;text-align:center}" +
    ".mprb-banner button{position:absolute;right:8px;top:50%;transform:translateY(-50%);background:transparent;border:0;color:#fff;font-size:22px;cursor:pointer;line-height:1}" +
    ".mprb-fab{position:fixed;left:16px;bottom:16px;z-index:9998;width:60px;height:60px;border-radius:50%;border:0;background:var(--c);box-shadow:0 10px 26px #0005;cursor:pointer;display:grid;place-items:center;padding:0}" +
    ".mprb-fab svg{width:44px;height:44px}.mprb-fab .mprb-bob{animation:mprbBob 2.6s ease-in-out infinite}" +
    ".mprb-chat{position:fixed;left:16px;bottom:88px;z-index:9999;width:min(360px,calc(100vw - 32px));max-height:min(540px,calc(100vh - 120px));background:#fff;border-radius:20px;box-shadow:0 24px 60px #0f1b3340;display:none;flex-direction:column;overflow:hidden}" +
    ".mprb-chat.open{display:flex}.mprb-head{background:var(--c);color:#fff;padding:14px 16px;display:flex;align-items:center;gap:10px}" +
    ".mprb-head b{flex:1}.mprb-head button{background:transparent;border:0;color:#fff;font-size:24px;cursor:pointer;line-height:1}" +
    ".mprb-log{padding:14px;overflow-y:auto;display:flex;flex-direction:column;gap:8px;flex:1}" +
    ".mprb-msg{max-width:85%;padding:10px 12px;border-radius:14px;font-size:14.5px;white-space:pre-line}" +
    ".mprb-bot{background:#f1f4fa;align-self:flex-start;border-bottom-left-radius:4px}.mprb-me{background:var(--c);color:#fff;align-self:flex-end;border-bottom-right-radius:4px}" +
    ".mprb-msg a{color:inherit;font-weight:700}" +
    ".mprb-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 10px}" +
    ".mprb-chip{border:1.5px solid var(--c);color:var(--c);background:#fff;border-radius:20px;padding:6px 10px;font:inherit;font-size:13px;font-weight:600;cursor:pointer}" +
    ".mprb-in{display:flex;gap:8px;padding:10px;border-top:1px solid #eef1f7}.mprb-in input{flex:1}.mprb-in button{padding:10px 14px}" +
    ".mprb-open{display:flex;justify-content:center;align-items:center;gap:8px;background:#fff;border-bottom:1px solid #e1e6f2;font-size:14px;font-weight:600;padding:7px 12px;position:relative;z-index:49}" +
    ".mprb-open i{width:9px;height:9px;border-radius:50%;background:#1f8a5b;box-shadow:0 0 0 4px #1f8a5b22;animation:mprbPulse 2s ease-in-out infinite}.mprb-open.off i{background:#c43b3b;box-shadow:0 0 0 4px #c43b3b22;animation:none}" +
    ".mprb-open.soon i{background:#d9a400;box-shadow:0 0 0 4px #d9a40022}.mprb-badge{display:inline-flex;align-items:center;gap:7px;font-weight:700}" +
    ".mprb-toast{position:fixed;left:50%;bottom:18px;transform:translate(-50%,140%);z-index:9997;background:#0f1b33;color:#fff;border-radius:16px;padding:10px 10px 10px 16px;display:flex;align-items:center;gap:10px;box-shadow:0 14px 36px #0007;width:max-content;max-width:calc(100vw - 170px);transition:transform .45s cubic-bezier(.2,.9,.3,1.2);font-size:14px}" +
    ".mprb-toast.in{transform:translate(-50%,0)}.mprb-toast b{color:#7ef0ff}.mprb-toast .mprb-btn{padding:8px 12px;font-size:13.5px;white-space:nowrap}.mprb-toast .x{background:transparent;border:0;color:#fff;opacity:.7;font-size:20px;cursor:pointer;padding:0 4px}" +
    "@media(max-width:520px){.mprb-toast{max-width:calc(100vw - 32px);bottom:86px}}" +
    "@keyframes mprbPulse{50%{box-shadow:0 0 0 7px #1f8a5b11}}" +
    "@keyframes mprbBob{50%{transform:translateY(-3px)}}@media(prefers-reduced-motion:reduce){.mprb *{animation:none!important}}";

  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function norm(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); }
  function ymd(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function getJSON(q) { return fetch(API + "?" + q).then(function (r) { return r.json(); }); }
  function post(body) {
    body.site = SITE; body.page = location.href.slice(0, 300);
    return fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { j.status = r.status; return j; }); });
  }
  function track(ev, p) { try { if (window.posthog && posthog.capture) posthog.capture(ev, Object.assign({ robot_site: SITE }, p || {})); } catch (e) {} }

  var BOT = '<svg viewBox="0 0 64 64" aria-hidden="true"><g class="mprb-bob"><line x1="32" y1="10" x2="32" y2="4" stroke="#fff" stroke-width="3" stroke-linecap="round"/><circle cx="32" cy="4" r="3" fill="#fff"/><rect x="12" y="10" width="40" height="30" rx="11" fill="#fff"/><rect x="17" y="16" width="30" height="18" rx="7" fill="#0f1b33"/><rect x="23" y="21" width="5" height="8" rx="2.5" fill="#7ef0ff"/><rect x="36" y="21" width="5" height="8" rx="2.5" fill="#7ef0ff"/><rect x="18" y="43" width="28" height="17" rx="7" fill="#fff" opacity=".92"/></g></svg>';

  // ---------- campos comunes ----------
  function contactFields() {
    return '<div class="mprb-g2"><label>Nombre<input name="name" required autocomplete="name"></label><label>Teléfono<input name="phone" type="tel" autocomplete="tel"></label></div>' +
      '<label>Email<input name="email" type="email" autocomplete="email" placeholder="Para enviaros la confirmación"></label>' +
      '<input class="mprb-hp" name="hp" tabindex="-1" autocomplete="off" aria-hidden="true">';
  }
  function val(f, n) { var x = f.elements[n]; return x ? String(x.value || "").trim() : ""; }

  // ---------- Robot Citas ----------
  function citas(cfg) {
    var box = document.getElementById("robot-citas") || document.querySelector("[data-robot-citas]");
    if (!box || !cfg.citas) return;
    var c = cfg.citas, sel = { d: "", t: "" };
    var wrap = el("div", { "class": "mprb" });
    wrap.innerHTML = '<form class="mprb-box" novalidate><h3>Pedid cita</h3><p class="mprb-note">Elegid día y hora. Os llegará la confirmación por email y un recordatorio el día antes.</p>' +
      (c.servicios && c.servicios.length ? '<label>¿Para qué es?<select name="servicio">' + c.servicios.map(function (s) { return "<option>" + esc(s) + "</option>"; }).join("") + "</select></label>" : "") +
      '<div class="mprb-days" role="listbox" aria-label="Día"></div><div class="mprb-times" aria-label="Hora"></div>' +
      contactFields() + '<label>Comentario (opcional)<textarea name="message" rows="2"></textarea></label>' +
      '<button class="mprb-btn" type="submit">Confirmar cita</button><p class="mprb-st" role="status"></p></form>';
    box.appendChild(wrap);
    var f = wrap.querySelector("form"), days = wrap.querySelector(".mprb-days"), times = wrap.querySelector(".mprb-times"), st = wrap.querySelector(".mprb-st");
    var today = new Date(), shown = 0;
    for (var i = 0; i < (c.diasVista || 30) && shown < 21; i++) {
      var d = new Date(today.getFullYear(), today.getMonth(), today.getDate() + i);
      if (c.dias.indexOf(d.getDay()) < 0) continue;
      shown++;
      var b = el("button", { type: "button", "class": "mprb-day", "data-d": ymd(d) },
        "<small>" + d.toLocaleDateString("es-ES", { weekday: "short" }) + "</small><b>" + d.getDate() + "</b><small>" + d.toLocaleDateString("es-ES", { month: "short" }) + "</small>");
      days.appendChild(b);
    }
    function loadDay(dstr, btn) {
      sel.d = dstr; sel.t = "";
      [].forEach.call(days.children, function (x) { x.classList.toggle("on", x === btn); });
      times.innerHTML = '<p class="mprb-note">Buscando huecos…</p>';
      getJSON("a=slots&site=" + SITE + "&date=" + dstr).then(function (j) {
        if (!j.slots || !j.slots.length) { times.innerHTML = '<p class="mprb-note">Este día no quedan huecos. Probad otro.</p>'; return; }
        times.innerHTML = "";
        j.slots.forEach(function (t) {
          var tb = el("button", { type: "button", "class": "mprb-time" }, esc(t));
          tb.onclick = function () { sel.t = t; [].forEach.call(times.children, function (x) { x.classList.toggle("on", x === tb); }); };
          times.appendChild(tb);
        });
      }).catch(function () { times.innerHTML = '<p class="mprb-note">No se han podido cargar los huecos. Llamadnos, por favor.</p>'; });
    }
    days.addEventListener("click", function (e) { var b = e.target.closest(".mprb-day"); if (b) loadDay(b.getAttribute("data-d"), b); });
    if (days.firstChild) loadDay(days.firstChild.getAttribute("data-d"), days.firstChild);
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!sel.d || !sel.t) { st.className = "mprb-st err"; st.textContent = "Elegid un día y una hora."; return; }
      if (!val(f, "name") || (!val(f, "phone") && !val(f, "email"))) { st.className = "mprb-st err"; st.textContent = "Escribid vuestro nombre y un teléfono o email."; return; }
      var btn = f.querySelector(".mprb-btn"); btn.disabled = true; st.className = "mprb-st"; st.textContent = "Reservando…";
      post({ kind: "cita", date: sel.d, time: sel.t, name: val(f, "name"), phone: val(f, "phone"), email: val(f, "email"), message: val(f, "message"), hp: val(f, "hp"), fields: f.elements.servicio ? { Servicio: f.elements.servicio.value } : undefined })
        .then(function (j) {
          if (j.ok) {
            track("robot_cita");
            var dd = new Date(sel.d + "T12:00:00");
            wrap.innerHTML = '<div class="mprb-box"><div class="mprb-done"><h3>¡Cita confirmada!</h3><p style="margin:8px 0 0">' + esc(dd.toLocaleDateString("es-ES", { weekday: "long", day: "numeric", month: "long" })) + " a las <b>" + esc(sel.t) + "</b>." + (val(f, "email") ? " Os hemos enviado la confirmación por email." : "") + "</p></div></div>";
          } else {
            st.className = "mprb-st err"; st.textContent = j.error || "No se ha podido reservar. Inténtalo otra vez.";
            btn.disabled = false; if (j.status === 409) loadDay(sel.d, days.querySelector('[data-d="' + sel.d + '"]'));
          }
        }).catch(function () { st.className = "mprb-st err"; st.textContent = "Sin conexión. Inténtalo otra vez."; btn.disabled = false; });
    });
  }

  // ---------- Robot Presupuestos ----------
  function presupuestos(cfg) {
    var box = document.getElementById("robot-presupuestos") || document.querySelector("[data-robot-presupuestos]");
    if (!box || !cfg.presupuestos) return;
    var p = cfg.presupuestos, wrap = el("div", { "class": "mprb" });
    wrap.innerHTML = '<form class="mprb-box" novalidate><h3>Pedid presupuesto</h3><p class="mprb-note">Contadnos qué necesitáis y os respondemos lo antes posible.</p>' +
      (p.tipos && p.tipos.length ? '<label>¿Qué necesitáis?<select name="tipo">' + p.tipos.map(function (s) { return "<option>" + esc(s) + "</option>"; }).join("") + "</select></label>" : "") +
      (p.campos || []).map(function (c, i) { return '<label>' + esc(c) + '<input name="campo' + i + '" data-l="' + esc(c) + '"></label>'; }).join("") +
      '<label>Descripción<textarea name="message" rows="3" placeholder="Cuantos más detalles, mejor"></textarea></label>' +
      contactFields() + '<button class="mprb-btn" type="submit">Pedir presupuesto</button><p class="mprb-st" role="status"></p></form>';
    box.appendChild(wrap);
    var f = wrap.querySelector("form"), st = wrap.querySelector(".mprb-st");
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!val(f, "name") || (!val(f, "phone") && !val(f, "email"))) { st.className = "mprb-st err"; st.textContent = "Escribid vuestro nombre y un teléfono o email."; return; }
      var fields = {}; if (f.elements.tipo) fields["Tipo"] = f.elements.tipo.value;
      [].forEach.call(f.querySelectorAll("[data-l]"), function (i) { if (i.value.trim()) fields[i.getAttribute("data-l")] = i.value.trim(); });
      var btn = f.querySelector(".mprb-btn"); btn.disabled = true; st.className = "mprb-st"; st.textContent = "Enviando…";
      post({ kind: "presupuesto", name: val(f, "name"), phone: val(f, "phone"), email: val(f, "email"), message: val(f, "message"), hp: val(f, "hp"), fields: fields })
        .then(function (j) {
          if (j.ok) { track("robot_presupuesto"); wrap.innerHTML = '<div class="mprb-box"><div class="mprb-done"><h3>¡Petición enviada!</h3><p style="margin:8px 0 0">La revisamos y os contestamos lo antes posible.' + (val(f, "email") ? " Os hemos mandado una copia por email." : "") + "</p></div></div>"; }
          else { st.className = "mprb-st err"; st.textContent = j.error || "No se ha podido enviar."; btn.disabled = false; }
        }).catch(function () { st.className = "mprb-st err"; st.textContent = "Sin conexión. Inténtalo otra vez."; btn.disabled = false; });
    });
  }

  // ---------- Robot Respuesta / Agenda: formularios de contacto ----------
  function contacto() {
    [].forEach.call(document.querySelectorAll('form[data-robot="contacto"]'), function (f) {
      if (!f.querySelector('[name="hp"]')) f.appendChild(el("input", { "class": "mprb-hp", name: "hp", tabindex: "-1", autocomplete: "off", "aria-hidden": "true" }));
      var st = f.querySelector("[data-robot-status]") || f.appendChild(el("p", { "class": "mprb-st", role: "status", "data-robot-status": "" }));
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var map = { name: ["nombre", "name"], email: ["email", "correo"], phone: ["telefono", "phone", "tel", "movil"], message: ["mensaje", "message", "comentario"] };
        var body = { kind: "contacto", fields: {} }, used = {};
        Object.keys(map).forEach(function (k) { map[k].some(function (n) { var x = f.elements[n]; if (x && x.value) { body[k] = String(x.value).trim(); used[n] = 1; return true; } }); });
        [].forEach.call(f.elements, function (x) { if (x.name && !used[x.name] && x.name !== "hp" && x.type !== "submit" && x.value && x.type !== "hidden") body.fields[x.name] = String(x.value).trim(); });
        body.hp = val(f, "hp");
        if (!body.name || (!body.phone && !body.email)) { st.className = "mprb-st err"; st.textContent = "Escribid vuestro nombre y un teléfono o email."; return; }
        var btn = f.querySelector('[type="submit"]'); if (btn) btn.disabled = true;
        st.className = "mprb-st"; st.textContent = "Enviando…";
        post(body).then(function (j) {
          if (j.ok) { track("robot_contacto"); st.className = "mprb-st ok"; st.textContent = "¡Recibido! Os contestamos lo antes posible."; f.reset(); }
          else { st.className = "mprb-st err"; st.textContent = j.error || "No se ha podido enviar."; }
          if (btn) btn.disabled = false;
        }).catch(function () { st.className = "mprb-st err"; st.textContent = "Sin conexión. Inténtalo otra vez."; if (btn) btn.disabled = false; });
      });
    });
  }

  // ---------- Robot Calendario ----------
  function easter(y) {
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25), g = Math.floor((b - f + 1) / 3);
    var h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451);
    return new Date(y, Math.floor((h + l - 7 * m + 114) / 31) - 1, ((h + l - 7 * m + 114) % 31) + 1);
  }
  function holidays(y, cal) {
    var s = {};
    if (cal.festivosNacionales) {
      ["01-01", "01-06", "05-01", "08-15", "10-12", "11-01", "12-06", "12-08", "12-25"].forEach(function (x) { s[y + "-" + x] = 1; });
      var gf = easter(y); gf.setDate(gf.getDate() - 2); s[ymd(gf)] = 1;
    }
    (cal.festivosLocales || []).forEach(function (x) { s[x] = 1; });
    return s;
  }
  function calendario(cfg) {
    var cal = cfg.calendario || {}, now = new Date(), t = ymd(now), msg = "";
    (cal.vacaciones || []).some(function (v) { if (v.desde && v.hasta && t >= v.desde && t <= v.hasta) { msg = (v.texto || "Cerrado por vacaciones") + " hasta el " + new Date(v.hasta + "T12:00:00").toLocaleDateString("es-ES", { day: "numeric", month: "long" }) + "."; return true; } });
    if (!msg) {
      var hs = holidays(now.getFullYear(), cal), hs2 = holidays(now.getFullYear() + 1, cal);
      if (hs[t]) msg = "Hoy es festivo: estamos cerrados. Mañana volvemos.";
      else for (var i = 1; i <= 3 && !msg; i++) {
        var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i), k = ymd(d);
        if (hs[k] || hs2[k]) msg = "Aviso: el " + d.toLocaleDateString("es-ES", { weekday: "long", day: "numeric" }) + " cerramos por festivo.";
      }
      (cal.vacaciones || []).some(function (v) {
        if (msg || !v.desde) return false;
        var diff = (new Date(v.desde + "T00:00:00") - now) / 864e5;
        if (diff > 0 && diff <= 7) { msg = (v.texto || "Cerramos por vacaciones") + " del " + new Date(v.desde + "T12:00:00").toLocaleDateString("es-ES", { day: "numeric", month: "long" }) + " al " + new Date(v.hasta + "T12:00:00").toLocaleDateString("es-ES", { day: "numeric", month: "long" }) + "."; return true; }
      });
    }
    if (!msg) (cal.avisos || []).some(function (a) { if (a.desde && a.hasta && t >= a.desde && t <= a.hasta && a.texto) { msg = a.texto; return true; } });
    if (!msg) return;
    try { if (sessionStorage.getItem("mprb-x") === msg) return; } catch (e) {}
    var b = el("div", { "class": "mprb mprb-banner", role: "status" }, esc(msg) + '<button type="button" aria-label="Cerrar">×</button>');
    b.querySelector("button").onclick = function () { b.remove(); try { sessionStorage.setItem("mprb-x", msg); } catch (e) {} };
    document.body.insertBefore(b, document.body.firstChild);
  }

  // ---------- Robot Asistente ----------
  function asistente(cfg) {
    var a = cfg.asistente || {}, faq = (a.faq || []).slice(0, 12);
    var wa = cfg.whatsapp ? "https://wa.me/" + String(cfg.whatsapp).replace(/\D/g, "") : "";
    var tel = cfg.phone ? "tel:" + String(cfg.phone).replace(/\s/g, "") : "";
    var hasCitas = !!document.getElementById("robot-citas") && !!cfg.citas, hasPres = !!document.getElementById("robot-presupuestos") && !!cfg.presupuestos;
    var builtins = [
      { q: "¿Qué horario tenéis?", k: "horario,hora,abierto,abris,cerrais,cierran,abren,cuando", a: cfg.hours ? "Nuestro horario: " + cfg.hours : "" },
      { q: "¿Dónde estáis?", k: "donde,direccion,llegar,ubicacion,mapa,calle", a: cfg.address ? "Estamos en " + cfg.address + "." : "" },
      { q: "¿Cómo os llamo?", k: "telefono,llamar,movil,whatsapp,contacto", a: (cfg.phone ? "Llamadnos al " + cfg.phone : "") + (wa ? (cfg.phone ? " o " : "") + "escribidnos por WhatsApp" : "") + "." },
      hasCitas ? { q: "Quiero pedir cita", k: "cita,reservar,reserva,hueco,turno", a: "¡Claro! Os llevo al calendario de citas.", go: "robot-citas" } : null,
      hasPres ? { q: "Quiero un presupuesto", k: "presupuesto,precio,cuesta,cuanto,tarifa,coste", a: "Contadnos qué necesitáis y os decimos el precio.", go: "robot-presupuestos" } : null
    ].filter(function (x) { return x && x.a && x.a !== "."; });
    var all = faq.concat(builtins);
    var root = el("div", { "class": "mprb" });
    root.innerHTML = '<button class="mprb-fab" type="button" aria-label="Abrir el asistente">' + BOT + '</button>' +
      '<div class="mprb-chat" role="dialog" aria-label="Asistente"><div class="mprb-head">' + BOT.replace('class="mprb-bob"', "").replace("<svg ", '<svg style="width:32px;height:32px" ') + "<b>" + esc(a.nombre || "Asistente de " + cfg.name) + '</b><button type="button" aria-label="Cerrar">×</button></div>' +
      '<div class="mprb-log" aria-live="polite"></div><div class="mprb-chips"></div><form class="mprb-in"><input placeholder="Escribid vuestra pregunta" aria-label="Pregunta"><button class="mprb-btn" type="submit">Enviar</button></form></div>';
    document.body.appendChild(root);
    var fab = root.querySelector(".mprb-fab"), chat = root.querySelector(".mprb-chat"), log = root.querySelector(".mprb-log"), chips = root.querySelector(".mprb-chips");
    function say(html, who) { var m = el("div", { "class": "mprb-msg " + (who || "mprb-bot") }, html); log.appendChild(m); log.scrollTop = log.scrollHeight; }
    function answer(item) {
      say(esc(item.a));
      if (item.go) { var t = document.getElementById(item.go); if (t) setTimeout(function () { chat.classList.remove("open"); t.scrollIntoView({ behavior: "smooth", block: "start" }); }, 700); }
    }
    function fallback() {
      say("No estoy seguro de eso. Lo mejor es preguntarlo directamente" + (wa ? ': <a href="' + esc(wa) + '" target="_blank" rel="noopener">escribidnos por WhatsApp</a>' : "") + (tel ? (wa ? " o " : ": ") + '<a href="' + esc(tel) + '">llamadnos</a>' : "") + ".");
    }
    all.forEach(function (it) { var c = el("button", { type: "button", "class": "mprb-chip" }, esc(it.q)); c.onclick = function () { say(esc(it.q), "mprb-me"); answer(it); track("robot_asistente", { q: it.q }); }; chips.appendChild(c); });
    var opened = false;
    fab.onclick = function () { chat.classList.toggle("open"); if (!opened) { opened = true; say(esc(a.saludo || "¡Hola! ¿En qué os puedo ayudar?")); } };
    root.querySelector(".mprb-head button").onclick = function () { chat.classList.remove("open"); };
    root.querySelector(".mprb-in").addEventListener("submit", function (e) {
      e.preventDefault(); var inp = e.target.querySelector("input"), q = inp.value.trim(); if (!q) return;
      inp.value = ""; say(esc(q), "mprb-me"); track("robot_asistente", { q: q.slice(0, 120) });
      var nq = norm(q), best = null, score = 0;
      all.forEach(function (it) {
        var s = 0; String(it.k || "").split(",").forEach(function (k) { k = norm(k.trim()); if (k && nq.indexOf(k) >= 0) s += k.length; });
        norm(it.q).split(/\W+/).forEach(function (w) { if (w.length > 4 && nq.indexOf(w) >= 0) s += 1; });
        if (s > score) { score = s; best = it; }
      });
      setTimeout(function () { best ? answer(best) : fallback(); }, 350);
    });
  }


  // ---------- Robot Abierto ----------
  function hm(t) { var p = String(t).split(":"); return (+p[0]) * 60 + (+p[1] || 0); }
  function franjasDe(cfg, d) {
    var h = cfg.horario || {}, cal = cfg.calendario || {}, k = ymd(d);
    if (holidays(d.getFullYear(), cal)[k]) return [];
    if ((cal.vacaciones || []).some(function (v) { return v.desde && v.hasta && k >= v.desde && k <= v.hasta; })) return [];
    if (h.semana) return h.semana[d.getDay()] || h.semana[String(d.getDay())] || [];
    return (h.dias || []).indexOf(d.getDay()) >= 0 ? (h.franjas || []) : [];
  }
  function estado(cfg) {
    var now = new Date(), mins = now.getHours() * 60 + now.getMinutes(), hoy = franjasDe(cfg, now);
    for (var i = 0; i < hoy.length; i++) {
      var a = hm(hoy[i][0]), b = hm(hoy[i][1]);
      if (mins >= a && mins < b) return { open: true, soon: b - mins <= 30, txt: (b - mins <= 30 ? "Cierra pronto, a las " : "Abierto ahora · cierra a las ") + hoy[i][1] };
    }
    for (var dd = 0; dd < 15; dd++) {
      var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + dd), fr = franjasDe(cfg, d);
      for (var j = 0; j < fr.length; j++) {
        if (dd === 0 && hm(fr[j][0]) <= mins) continue;
        var cuando = dd === 0 ? "hoy" : dd === 1 ? "mañana" : "el " + d.toLocaleDateString("es-ES", { weekday: "long" });
        return { open: false, txt: "Cerrado ahora · abrimos " + cuando + " a las " + fr[j][0] };
      }
    }
    return { open: false, txt: "Cerrado ahora" };
  }
  function abierto(cfg) {
    if (!cfg.horario) return;
    var host = document.getElementById("robot-abierto"), bar;
    if (host) { bar = el("span", { "class": "mprb mprb-badge mprb-open", style: "display:inline-flex;border:0;background:transparent;padding:0" }); host.appendChild(bar); }
    else { bar = el("div", { "class": "mprb mprb-open", role: "status" }); var ban = document.querySelector(".mprb-banner"); document.body.insertBefore(bar, ban ? ban.nextSibling : document.body.firstChild); }
    function upd() { var e = estado(cfg); bar.classList.toggle("off", !e.open); bar.classList.toggle("soon", !!e.soon); bar.innerHTML = "<i></i><span>" + esc(e.txt) + "</span>"; }
    upd(); setInterval(upd, 60000);
  }

  // ---------- Robot Huecos ----------
  function huecos(cfg) {
    if (!cfg.citas || !document.getElementById("robot-citas")) return;
    try { if (sessionStorage.getItem("mprb-h")) return; } catch (e) {}
    var now = new Date(), days = [];
    for (var i = 0; i < 7 && days.length < 2; i++) { var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i); if (cfg.citas.dias.indexOf(d.getDay()) >= 0) days.push(d); }
    (function tryDay(k) {
      if (k >= days.length) return;
      var d = days[k];
      getJSON("a=slots&site=" + SITE + "&date=" + ymd(d)).then(function (j) {
        var n = (j.slots || []).length;
        if (!n) return tryDay(k + 1);
        var dif = Math.round((new Date(d.getFullYear(), d.getMonth(), d.getDate()) - new Date(now.getFullYear(), now.getMonth(), now.getDate())) / 864e5);
        var cuando = dif === 0 ? "Hoy" : dif === 1 ? "Mañana" : "El " + d.toLocaleDateString("es-ES", { weekday: "long" });
        var t = el("div", { "class": "mprb mprb-toast", role: "status" }, "<span>" + (n <= 3 ? "¡Últimos huecos! " : "") + esc(cuando) + " quedan <b>" + n + (n === 1 ? " hueco libre" : " huecos libres") + "</b></span>" +
          '<button class="mprb-btn" type="button">Reservar</button><button class="x" type="button" aria-label="Cerrar">×</button>');
        document.body.appendChild(t);
        setTimeout(function () { t.classList.add("in"); }, 2500);
        function close() { t.classList.remove("in"); try { sessionStorage.setItem("mprb-h", "1"); } catch (e) {} setTimeout(function () { t.remove(); }, 500); }
        t.querySelector(".mprb-btn").onclick = function () { track("robot_huecos"); close(); document.getElementById("robot-citas").scrollIntoView({ behavior: "smooth", block: "start" }); };
        t.querySelector(".x").onclick = close;
        setTimeout(function () { if (t.isConnected) close(); }, 25000);
      }).catch(function () {});
    })(0);
  }

  // ---------- arranque ----------
  function start(cfg) {
    if (!cfg || !cfg.ok) return;
    var s = el("style", null, CSS); document.head.appendChild(s);
    var r = cfg.robots || [];
    contacto();
    if (r.indexOf("citas") >= 0) citas(cfg);
    if (r.indexOf("presupuestos") >= 0) presupuestos(cfg);
    if (r.indexOf("festivos") >= 0) calendario(cfg);
    if (r.indexOf("asistente") >= 0) asistente(cfg);
    if (r.indexOf("abierto") >= 0) abierto(cfg);
    if (r.indexOf("huecos") >= 0 && r.indexOf("citas") >= 0) huecos(cfg);
  }
  // ---------- Robot Informe: cuenta visitas y clics en Llamar / WhatsApp ----------
  function hit(t) {
    try {
      var b = JSON.stringify({ site: SITE, t: t });
      if (navigator.sendBeacon) navigator.sendBeacon(API + "?a=hit", new Blob([b], { type: "text/plain" }));
      else fetch(API + "?a=hit", { method: "POST", body: b, keepalive: true });
    } catch (e) {}
  }
  function informe() {
    try { if (!sessionStorage.getItem("mprb-v")) { sessionStorage.setItem("mprb-v", "1"); hit("visita"); } } catch (e) { hit("visita"); }
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]"); if (!a) return;
      var h = a.getAttribute("href") || "";
      if (/^tel:/i.test(h)) hit("llamada");
      else if (/wa\.me|whatsapp\.com|api\.whatsapp/i.test(h)) hit("whatsapp");
    }, true);
  }
  function boot() { informe(); getJSON("a=config&site=" + SITE).then(start).catch(function () {}); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
