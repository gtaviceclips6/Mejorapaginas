/* MejoraPaginas: comportamiento común de todas las páginas (menú, entradas al hacer scroll, oferta de diciembre). */
(function () {
  var d = document;
  /* la barra se vuelve oscura sobre las secciones oscuras, como en Apple */
  var bar = d.querySelector('.bar');
  if (bar && !d.body.classList.contains('scan')) {
    var bt = 0;
    var tone = function () { bt = 0; bar.style.pointerEvents = 'none'; var el = d.elementFromPoint(12, bar.offsetHeight + 6); bar.style.pointerEvents = '';
      bar.classList.toggle('dark', !!(el && el.closest && el.closest('.night, .h3, .t-dark, .lab-hero'))); };
    addEventListener('scroll', function () { if (!bt) bt = requestAnimationFrame(tone); }, { passive: true });
    addEventListener('load', tone); tone();
  }

  /* menú: desplegables (clic, teclado y ratón) y panel del móvil */
  var bar = d.querySelector('.bar'), btn = d.querySelector('.menu-btn');
  var subs = [].slice.call(d.querySelectorAll('.has-sub'));
  var wide = matchMedia('(min-width: 901px)'), hov = matchMedia('(hover: hover)');
  function setSub(li, on) {
    li.classList.toggle('open', on);
    li.querySelector('.nv-top').setAttribute('aria-expanded', on ? 'true' : 'false');
  }
  function closeAll(except) { subs.forEach(function (li) { if (li !== except) setSub(li, false); }); }
  function setMenu(on) {
    if (!bar || !btn) return;
    bar.classList.toggle('open', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    btn.setAttribute('aria-label', on ? 'Cerrar el menú' : 'Abrir el menú');
    if (!on) closeAll();
  }
  subs.forEach(function (li) {
    var top = li.querySelector('.nv-top'), t = 0;
    top.addEventListener('click', function () {
      var on = !li.classList.contains('open');
      if (wide.matches) closeAll(li);
      setSub(li, on);
    });
    li.addEventListener('mouseenter', function () { if (!wide.matches || !hov.matches) return; clearTimeout(t); closeAll(li); setSub(li, true); });
    li.addEventListener('mouseleave', function () { if (!wide.matches || !hov.matches) return; clearTimeout(t); t = setTimeout(function () { setSub(li, false); }, 160); });
    li.addEventListener('focusout', function (e) { if (wide.matches && !li.contains(e.relatedTarget)) setSub(li, false); });
    li.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
      var as = [].slice.call(li.querySelectorAll('.mi')); if (!as.length) return;
      e.preventDefault(); if (!li.classList.contains('open')) setSub(li, true);
      var i = as.indexOf(d.activeElement), n = e.key === 'ArrowDown' ? i + 1 : i - 1;
      as[(n + as.length) % as.length].focus();
    });
  });
  if (btn) btn.addEventListener('click', function () { setMenu(!bar.classList.contains('open')); });
  d.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.mi, .nv-i > a')) { setMenu(false); return; }
    if (wide.matches && !(e.target.closest && e.target.closest('.has-sub'))) closeAll();
  });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var o = d.querySelector('.has-sub.open');
    if (o && wide.matches) { setSub(o, false); o.querySelector('.nv-top').focus(); return; }
    if (bar && bar.classList.contains('open')) { setMenu(false); btn.focus(); }
  });
  wide.addEventListener && wide.addEventListener('change', function () { setMenu(false); });
  /* una entrada por bloque, cuando aparece */
  var rv = [].slice.call(d.querySelectorAll('.rv'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }
  /* oferta de diciembre: se esconde sola el 1 de enero */
  var fin = new Date('2027-01-01T00:00:00+01:00').getTime();
  if (Date.now() < fin) {
    [].forEach.call(d.querySelectorAll('[data-promo-block]'), function (e) { e.hidden = false; });
  }
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-promo]'); if (!a) return;
    try { if (window.posthog) posthog.capture('promo_diciembre', { donde: a.getAttribute('data-promo') }); } catch (x) {}
    if (window.gtag) gtag('event', 'select_promotion', { promotion_name: 'diciembre_20', creative_slot: a.getAttribute('data-promo') });
  }, true);
  /* año en el pie */
  [].forEach.call(d.querySelectorAll('[data-year]'), function (e) { e.textContent = new Date().getFullYear(); });
})();
