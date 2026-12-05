/* MejoraPaginas: comportamiento común de todas las páginas (menú, entradas al hacer scroll, oferta de diciembre). */
(function () {
  var d = document;
  /* menú del móvil */
  var bar = d.querySelector('.bar'), btn = d.querySelector('.menu-btn');
  if (bar && btn) {
    btn.addEventListener('click', function () {
      var open = bar.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    bar.addEventListener('click', function (e) { if (e.target.closest('.nav-links a')) { bar.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && bar.classList.contains('open')) { bar.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); } });
  }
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
