/* Ganchos para que escriban: casilla «Tu demo gratis en 24 h», aviso a los 20 s y aviso de que han visto el precio.
   Eventos PostHog: web_precio, demo_gratis, aviso_visto, aviso_cerrado. */
(function(){
  var WA='34634045679';
  function ads(){try{return /[?&](gclid|gad_source|gbraid|wbraid)=/.test(location.search)||!!sessionStorage.getItem('mp_ads')}catch(x){return false}}
  function cap(ev,p){p=p||{};p.pagina=location.pathname;p.anuncio=ads();try{if(window.posthog)posthog.capture(ev,p)}catch(x){}}
  function seen(k){try{return sessionStorage.getItem(k)}catch(x){return null}}
  function mark(k){try{sessionStorage.setItem(k,'1')}catch(x){}}

  /* 1. Casilla «Tu demo gratis en 24 h» */
  var css='.d24{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.d24 input{flex:1 1 220px;min-width:0;font:500 1rem/1.2 Inter,system-ui,sans-serif;padding:14px 16px;border-radius:14px;border:1.5px solid var(--line,#dde2ee);background:var(--surface,#fff);color:var(--ink,#0e1830)}'+
  '.d24 input:focus{outline:3px solid rgba(37,211,102,.35);border-color:#25d366}.d24 button{flex:0 0 auto;display:inline-flex;align-items:center;gap:8px;border:0;border-radius:14px;padding:14px 18px;background:#25d366;color:#06301a;font:800 1rem Inter,system-ui,sans-serif;cursor:pointer}'+
  '.d24 button svg{width:20px;height:20px;fill:#06301a}.d24-note{font-size:.85rem;color:var(--muted,#566079);margin-top:8px}.d24 button:hover{transform:translateY(-1px)}'+
  '.aviso{position:fixed;left:12px;right:12px;bottom:12px;z-index:60;max-width:440px;margin:0 auto;background:var(--surface,#fff);color:var(--ink,#0e1830);border:1px solid var(--line,#dde2ee);border-radius:20px;padding:18px 18px 16px;box-shadow:0 18px 50px rgba(14,24,48,.28);transform:translateY(130%);transition:transform .45s cubic-bezier(.2,.9,.3,1.2)}'+
  '.aviso.on{transform:none}.aviso h3{font:800 1.2rem/1.15 "Bricolage Grotesque",system-ui,sans-serif;margin:0 28px 6px 0}.aviso p{margin:0;color:var(--muted,#566079);font-size:.95rem}'+
  '.aviso-x{position:absolute;top:8px;right:8px;width:36px;height:36px;border:0;border-radius:50%;background:transparent;color:inherit;font-size:22px;cursor:pointer}'+
  '@media (prefers-reduced-motion:reduce){.aviso{transition:none}}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

  var ICON='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 13.6c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6c-.1.2-.3.3-.1.6.1.3.7 1.1 1.4 1.8 1 .8 1.8 1.1 2 1.2.3.1.4.1.6-.1l.8-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.1.1.6-.1 1.2z"/></svg>';
  function formHTML(id){return '<form class="d24" data-d24="'+id+'" novalidate><label class="sr" for="d24-'+id+'" style="position:absolute;left:-9999px">Nombre de tu negocio</label>'+
    '<input id="d24-'+id+'" name="negocio" autocomplete="organization" placeholder="Nombre de tu negocio y pueblo" maxlength="80" required>'+
    '<button type="submit">'+ICON+'Quiero mi demo gratis</button></form>'+
    '<p class="d24-note">Te la enviamos por WhatsApp en menos de 24 h. Sin compromiso y sin pagar nada.</p>'}
  [].forEach.call(document.querySelectorAll('[data-demo24]'),function(el,i){el.innerHTML=formHTML(el.getAttribute('data-demo24')||('b'+i))});

  document.addEventListener('submit',function(e){var f=e.target;if(!f.matches||!f.matches('form.d24'))return;e.preventDefault();
    var inp=f.querySelector('input'),n=(inp.value||'').trim();
    if(n.length<2){inp.focus();inp.placeholder='Escribe aquí el nombre de tu negocio';return}
    var txt='Hola, quiero ver gratis cómo quedaría la web de '+n+'.';
    cap('demo_gratis',{negocio:n.slice(0,80),donde:f.getAttribute('data-d24')});
    cap('web_click',{tipo:'whatsapp',donde:'demo24'});
    if(window.gtag){gtag('event','generate_lead',{form_name:'demo24'});gtag('event','contact',{method:'whatsapp'})}
    mark('mp_wa');
    var url='https://wa.me/'+WA+'?text='+encodeURIComponent(txt);
    setTimeout(function(){location.href=url},150);
  },true);
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="wa.me"]');if(a)mark('mp_wa')},true);

  /* 2. Han visto el precio */
  var pr=document.getElementById('precio');
  if(pr&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();cap('web_precio')}},{threshold:.35});io.observe(pr)}

  /* 3. Aviso a los 20 s (una vez por visita, no si ya ha escrito) */
  if(document.body.hasAttribute('data-aviso')&&!seen('mp_aviso')){
    setTimeout(function(){
      if(seen('mp_wa')||seen('mp_aviso')||document.visibilityState!=='visible')return;
      var ae=document.activeElement;if(ae&&ae.tagName==='INPUT'||ae&&ae.tagName==='TEXTAREA')return;
      mark('mp_aviso');
      var d=document.createElement('div');d.className='aviso';d.setAttribute('role','dialog');d.setAttribute('aria-label','Demo gratis');
      d.innerHTML='<button class="aviso-x" type="button" aria-label="Cerrar">×</button><h3>¿Te enseñamos gratis cómo quedaría tu web?</h3><p>Dinos el nombre de tu negocio y mañana tienes la demo en tu WhatsApp.</p><div data-demo24-pop></div>';
      d.querySelector('[data-demo24-pop]').innerHTML=formHTML('aviso');
      document.body.appendChild(d);requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('on')})});
      cap('aviso_visto');
      d.querySelector('.aviso-x').onclick=function(){d.classList.remove('on');cap('aviso_cerrado');setTimeout(function(){d.remove()},500)};
    },20000);
  }
})();
