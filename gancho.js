/* Ganchos de MejoraPaginas: «Mira tu web ahora» (boceto al instante), aviso a los 20 s y aviso de precio visto.
   Eventos PostHog: preview_creada, preview_estilo, demo_gratis, web_click, web_precio, aviso_visto, aviso_cerrado. */
(function(){
  var WA='34634045679';
  function ads(){try{return /[?&](gclid|gad_source|gbraid|wbraid)=/.test(location.search)||!!sessionStorage.getItem('mp_ads')}catch(x){return false}}
  function cap(ev,p){p=p||{};p.pagina=location.pathname;p.anuncio=ads();try{if(window.posthog)posthog.capture(ev,p)}catch(x){}}
  function seen(k){try{return sessionStorage.getItem(k)}catch(x){return null}}
  function mark(k){try{sessionStorage.setItem(k,'1')}catch(x){}}
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}

  /* Sectores: colores, titular, servicios e ilustración */
  var S={
    taller:{n:'Taller mecánico',c:['#0f2a4a','#e8552b','#ffb347'],h:'Tu coche, en buenas manos',sv:['Mecánica general','Cambio de aceite y filtros','Pre-ITV y diagnosis'],cta:'Pedir cita',ic:'car'},
    pelu:{n:'Peluquería o estética',c:['#3a1d3f','#d9487d','#f6c1d4'],h:'Sal guapa, sal con ganas',sv:['Corte y peinado','Color y mechas','Tratamientos'],cta:'Reservar cita',ic:'scissors'},
    bar:{n:'Bar o restaurante',c:['#2b1a0f','#c8632b','#f4c27a'],h:'Cocina de casa, como siempre',sv:['Menú del día','Carta de raciones','Reservas y encargos'],cta:'Reservar mesa',ic:'plate'},
    clinica:{n:'Clínica o fisio',c:['#0b3b4a','#14a3a3','#a8e6e2'],h:'Cuidamos de tu salud',sv:['Primera visita','Tratamientos','Seguimiento'],cta:'Pedir cita',ic:'cross'},
    tienda:{n:'Tienda o comercio',c:['#1b2a1f','#2f9e5b','#bfe8cc'],h:'Lo que buscas, a la vuelta de la esquina',sv:['Productos de calidad','Atención cercana','Encargos y envíos'],cta:'Ver productos',ic:'bag'},
    oficios:{n:'Reformas u oficios',c:['#1f1f2b','#f0a020','#ffe08a'],h:'Trabajos bien hechos, a tiempo',sv:['Reformas','Reparaciones','Presupuesto sin compromiso'],cta:'Pedir presupuesto',ic:'tool'},
    otro:{n:'Otro negocio',c:['#16224a','#2445d4','#b9c7ff'],h:'Tu negocio, como se merece',sv:['Nuestros servicios','Atención personal','Contacto rápido'],cta:'Contactar',ic:'star'}
  };
  var ALT=[['#111827','#7c3aed','#ddd6fe'],['#0c2a1f','#10b981','#a7f3d0'],['#2a0f14','#e11d48','#fecdd3'],['#0f172a','#0ea5e9','#bae6fd']];
  var ICONS={
    car:'<g><rect x="10" y="34" width="80" height="22" rx="9" fill="C2"/><path d="M24 34l10-14h32l10 14z" fill="C2" opacity=".85"/><rect x="38" y="23" width="24" height="10" rx="2" fill="#fff" opacity=".5"/><circle cx="30" cy="58" r="9" fill="#111"/><circle cx="70" cy="58" r="9" fill="#111"/><circle cx="30" cy="58" r="4" fill="C3"/><circle cx="70" cy="58" r="4" fill="C3"/><circle cx="86" cy="42" r="3" fill="#fff8b0" class="pv-blink"/></g>',
    scissors:'<g><circle cx="34" cy="56" r="10" fill="none" stroke="C2" stroke-width="5"/><circle cx="66" cy="56" r="10" fill="none" stroke="C2" stroke-width="5"/><path d="M40 48L64 14" stroke="C3" stroke-width="5" stroke-linecap="round" class="pv-snip1"/><path d="M60 48L36 14" stroke="C3" stroke-width="5" stroke-linecap="round" class="pv-snip2"/></g>',
    plate:'<g><ellipse cx="50" cy="56" rx="38" ry="10" fill="C3" opacity=".5"/><path d="M16 50a34 26 0 0 1 68 0z" fill="C2"/><circle cx="50" cy="22" r="3" fill="C3"/><path d="M40 16c0-6 6-6 6-12M54 16c0-6 6-6 6-12" stroke="#fff" stroke-width="2.5" fill="none" opacity=".7" class="pv-steam"/></g>',
    cross:'<g><circle cx="50" cy="40" r="30" fill="C3" opacity=".35" class="pv-pulse"/><rect x="42" y="18" width="16" height="44" rx="4" fill="C2"/><rect x="28" y="32" width="44" height="16" rx="4" fill="C2"/></g>',
    bag:'<g><rect x="22" y="28" width="56" height="40" rx="8" fill="C2"/><path d="M38 28v-6a12 12 0 0 1 24 0v6" stroke="C3" stroke-width="5" fill="none"/><circle cx="50" cy="48" r="6" fill="#fff" opacity=".85" class="pv-pulse"/></g>',
    tool:'<g class="pv-swing"><rect x="44" y="20" width="12" height="46" rx="5" fill="C3"/><rect x="26" y="12" width="48" height="16" rx="5" fill="C2"/></g>',
    star:'<g class="pv-pulse"><path d="M50 10l11 24 26 3-19 18 5 26-23-13-23 13 5-26-19-18 26-3z" fill="C2"/></g>'
  };
  function svgIcon(k,c){return '<svg viewBox="0 0 100 76" aria-hidden="true">'+ICONS[k].replace(/C2/g,c[1]).replace(/C3/g,c[2])+'</svg>'}

  var css='.mpf{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}.mpf input,.mpf select{flex:1 1 200px;min-width:0;font:500 1rem/1.2 Inter,system-ui,sans-serif;padding:14px 16px;border-radius:14px;border:1.5px solid var(--line,#dde2ee);background:var(--surface,#fff);color:var(--ink,#0e1830)}'+
  '.mpf select{flex:1 1 160px;appearance:auto}.mpf input:focus,.mpf select:focus{outline:3px solid rgba(37,211,102,.35);border-color:#25d366}'+
  '.mpf button{flex:1 1 100%;display:inline-flex;align-items:center;justify-content:center;gap:8px;border:0;border-radius:14px;padding:15px 18px;background:#25d366;color:#06301a;font:800 1.05rem Inter,system-ui,sans-serif;cursor:pointer}'+
  'p.mpf-note{font:400 .85rem/1.4 Inter,system-ui,sans-serif!important;color:var(--muted,#566079)!important;margin:8px 0 0!important}'+
  '.aviso{position:fixed;left:12px;right:12px;bottom:12px;z-index:2147482000;max-width:440px;margin:0 auto;background:var(--surface,#fff);color:var(--ink,#0e1830);border:1px solid var(--line,#dde2ee);border-radius:20px;padding:18px 18px 16px;box-shadow:0 18px 50px rgba(14,24,48,.28);transform:translateY(130%);transition:transform .45s cubic-bezier(.2,.9,.3,1.2)}'+
  '.aviso.on{transform:none}.aviso h3{font:800 1.2rem/1.15 "Bricolage Grotesque",system-ui,sans-serif;margin:0 28px 6px 0}.aviso p{margin:0;color:var(--muted,#566079);font-size:.95rem}'+
  '.x-btn{position:absolute;top:8px;right:8px;width:38px;height:38px;border:0;border-radius:50%;background:transparent;color:inherit;font-size:24px;cursor:pointer}'+
  '.pv-wrap{position:fixed;inset:0;z-index:2147483000;background:rgba(8,12,24,.72);backdrop-filter:blur(4px);display:flex;align-items:flex-start;justify-content:center;overflow-y:auto;padding:16px}'+
  '.pv-box{position:relative;width:100%;max-width:420px;background:#fff;color:#0e1830;border-radius:24px;padding:18px 16px 16px;margin:auto 0;font-family:Inter,system-ui,sans-serif}'+
  '.pv-box h3{font:800 1.25rem/1.15 "Bricolage Grotesque",system-ui,sans-serif;margin:0 34px 4px 0}.pv-box>p{margin:0;color:#566079;font-size:.92rem}'+
  '.pv-phone{margin:14px auto 12px;width:100%;max-width:300px;border-radius:34px;background:#0b1120;padding:10px;box-shadow:0 24px 50px rgba(14,24,48,.35)}'+
  '.pv-scr{border-radius:26px;overflow:hidden;height:440px;overflow-y:auto;background:#f6f7fb;scrollbar-width:none}.pv-scr::-webkit-scrollbar{display:none}'+
  '.pv-hero{padding:16px 16px 20px;color:#fff;position:relative;overflow:hidden}.pv-nav{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:.9rem}'+
  '.pv-nav i{font-style:normal;font-size:.72rem;background:rgba(255,255,255,.18);padding:5px 9px;border-radius:99px}'+
  '.pv-hero h4{font:800 1.45rem/1.05 "Bricolage Grotesque",system-ui,sans-serif;margin:14px 0 6px;max-width:15ch}.pv-hero p{margin:0;font-size:.8rem;opacity:.85}'+
  '.pv-hero svg{position:absolute;right:-8px;top:58px;width:96px;opacity:.9}'+
  '.pv-btns{display:flex;gap:6px;margin-top:14px;position:relative}.pv-btns span{font-size:.75rem;font-weight:800;padding:8px 11px;border-radius:99px}'+
  '.pv-sec{padding:14px}.pv-sec b{display:block;font-size:.8rem;margin-bottom:8px;color:#0e1830}.pv-card{background:#fff;border:1px solid #e3e7ef;border-radius:12px;padding:10px 12px;margin-bottom:7px;font-size:.8rem;display:flex;align-items:center;gap:9px}'+
  '.pv-card em{width:26px;height:26px;border-radius:8px;flex:0 0 26px}.pv-stars{color:#f5a700;letter-spacing:2px;font-size:.9rem}'+
  '.pv-foot{padding:14px;font-size:.75rem;color:#fff}'+
  '.pv-cta{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;border:0;border-radius:16px;padding:16px;background:#25d366;color:#06301a;font:800 1.08rem Inter,system-ui,sans-serif;text-decoration:none;cursor:pointer}'+
  '.pv-alt{display:block;width:100%;margin-top:8px;border:1.5px solid #dde2ee;background:#fff;color:#0e1830;border-radius:14px;padding:12px;font:700 .95rem Inter,system-ui,sans-serif;cursor:pointer}'+
  '.pv-trust{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:10px;font-size:.8rem;color:#566079}'+
  '@keyframes pvBlink{0%,100%{opacity:1}50%{opacity:.2}}@keyframes pvPulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}'+
  '@keyframes pvS1{0%,100%{transform:rotate(0)}50%{transform:rotate(-10deg)}}@keyframes pvS2{0%,100%{transform:rotate(0)}50%{transform:rotate(10deg)}}@keyframes pvSteam{0%{opacity:0;transform:translateY(4px)}50%{opacity:.8}100%{opacity:0;transform:translateY(-6px)}}@keyframes pvSwing{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}'+
  '.pv-blink{animation:pvBlink 1.4s infinite}.pv-pulse{animation:pvPulse 2s infinite;transform-origin:center;transform-box:fill-box}.pv-snip1{animation:pvS1 1s infinite;transform-origin:50px 48px}.pv-snip2{animation:pvS2 1s infinite;transform-origin:50px 48px}.pv-steam{animation:pvSteam 2s infinite}.pv-swing{animation:pvSwing 1.6s infinite;transform-origin:50px 66px}'+
  '@media (prefers-reduced-motion:reduce){.aviso{transition:none}.pv-blink,.pv-pulse,.pv-snip1,.pv-snip2,.pv-steam,.pv-swing{animation:none}}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

  var WAI='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="#06301a"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>';
  function opts(){var o='<option value="" disabled selected>¿Qué tipo de negocio?</option>';for(var k in S)o+='<option value="'+k+'">'+S[k].n+'</option>';return o}
  function formHTML(id){return '<form class="mpf" data-d24="'+id+'" novalidate>'+
    '<input name="negocio" aria-label="Nombre de tu negocio" autocomplete="organization" placeholder="Nombre de tu negocio" maxlength="60" required>'+
    '<select name="sector" aria-label="Tipo de negocio">'+opts()+'</select>'+
    '<button type="submit">Ver mi web ahora</button></form>'+
    '<p class="mpf-note">Gratis y al instante. Sin dejar email ni teléfono.</p>'}
  [].forEach.call(document.querySelectorAll('[data-demo24]'),function(el,i){el.innerHTML=formHTML(el.getAttribute('data-demo24')||('b'+i))});

  /* Boceto de la web */
  function site(name,k,c){var s=S[k],n=esc(name);
    return '<div class="pv-hero" style="background:linear-gradient(140deg,'+c[0]+','+c[1]+')">'+
      '<div class="pv-nav"><span>'+n+'</span><i>Llamar</i></div>'+
      '<h4>'+esc(s.h)+'</h4><p>'+n+' · Atención cercana y precios claros</p>'+
      '<div class="pv-btns"><span style="background:#25d366;color:#06301a">WhatsApp</span><span style="background:'+c[2]+';color:'+c[0]+'">'+esc(s.cta)+'</span></div>'+
      svgIcon(s.ic,c)+'</div>'+
      '<div class="pv-sec"><b>Servicios</b>'+s.sv.map(function(t,i){return '<div class="pv-card"><em style="background:'+(i%2?c[2]:c[1])+'"></em>'+esc(t)+'</div>'}).join('')+'</div>'+
      '<div class="pv-sec" style="padding-top:0"><b>Lo que dicen los clientes</b><div class="pv-card" style="display:block"><span class="pv-stars">★★★★★</span><br><span style="color:#566079">Tus opiniones de Google, aquí</span></div></div>'+
      '<div class="pv-sec" style="padding-top:0"><b>Dónde estamos</b><div class="pv-card" style="display:block;height:80px;background:repeating-linear-gradient(45deg,#eef1f7,#eef1f7 10px,#e4e8f1 10px,#e4e8f1 20px)"></div></div>'+
      '<div class="pv-foot" style="background:'+c[0]+'">'+n+' · Horario · Teléfono · Cómo llegar</div>'}
  function waUrl(name,k){return 'https://wa.me/'+WA+'?text='+encodeURIComponent('Hola, he visto el boceto de la web de '+name+' ('+S[k].n.toLowerCase()+') y me gustaría tenerla. ¿Me contáis?')}
  function preview(name,k,from){
    var c=S[k].c,alt=-1;
    var w=document.createElement('div');w.className='pv-wrap';w.setAttribute('role','dialog');w.setAttribute('aria-label','Tu web');
    w.innerHTML='<div class="pv-box"><button class="x-btn" type="button" aria-label="Cerrar">×</button>'+
      '<h3>Así podría ser la web de '+esc(name)+'</h3><p>Boceto rápido. La de verdad lleva tus fotos, tus servicios, tu horario y tus opiniones de Google.</p>'+
      '<div class="pv-phone"><div class="pv-scr">'+site(name,k,c)+'</div></div>'+
      '<a class="pv-cta" href="'+waUrl(name,k)+'" target="_blank" rel="noopener">'+WAI+'La quiero: escribir por WhatsApp</a>'+
      '<button class="pv-alt" type="button">Probar otros colores</button>'+
      '<div class="pv-trust"><span>✓ Publicada al día siguiente</span><span>✓ Precio cerrado</span><span>✓ Si no te gusta, no pagas</span></div></div>';
    document.body.appendChild(w);document.body.style.overflow='hidden';
    cap('preview_creada',{negocio:name.slice(0,60),sector:k,donde:from});
    function close(){w.remove();document.body.style.overflow=''}
    w.querySelector('.x-btn').onclick=close;w.addEventListener('click',function(e){if(e.target===w)close()});
    w.querySelector('.pv-alt').onclick=function(){alt=(alt+1)%ALT.length;w.querySelector('.pv-scr').innerHTML=site(name,k,ALT[alt]);cap('preview_estilo',{sector:k})};
    w.querySelector('.pv-cta').addEventListener('click',function(){
      mark('mp_wa');cap('demo_gratis',{negocio:name.slice(0,60),sector:k,donde:from});cap('web_click',{tipo:'whatsapp',donde:'preview'});
      if(window.gtag){gtag('event','generate_lead',{form_name:'preview'});gtag('event','contact',{method:'whatsapp'})}
    });
  }
  document.addEventListener('submit',function(e){var f=e.target;if(!f.matches||!f.matches('form.mpf'))return;e.preventDefault();
    var inp=f.querySelector('input'),sel=f.querySelector('select'),n=(inp.value||'').trim(),k=sel.value||'otro';
    if(n.length<2){inp.focus();inp.placeholder='Escribe aquí el nombre de tu negocio';return}
    var av=document.querySelector('.aviso');if(av)av.remove();
    preview(n,k,f.getAttribute('data-d24'));
  },true);
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="wa.me"]');if(a)mark('mp_wa')},true);

  /* Han visto el precio */
  var pr=document.getElementById('precio');
  if(pr&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting){io.disconnect();cap('web_precio')}},{threshold:.35});io.observe(pr)}

  /* Aviso a los 15 s (una vez por visita, no si ya ha escrito) */
  if(document.body.hasAttribute('data-aviso')&&!seen('mp_aviso')){
    setTimeout(function(){
      if(seen('mp_wa')||seen('mp_aviso')||document.visibilityState!=='visible'||document.querySelector('.pv-wrap'))return;
      var ae=document.activeElement;if(ae&&(ae.tagName==='INPUT'||ae.tagName==='SELECT'||ae.tagName==='TEXTAREA'))return;
      mark('mp_aviso');
      var d=document.createElement('div');d.className='aviso';d.setAttribute('role','dialog');d.setAttribute('aria-label','Mira tu web');
      d.innerHTML='<button class="x-btn" type="button" aria-label="Cerrar">×</button><h3>¿Quieres ver tu web ahora mismo?</h3><p>Escribe el nombre de tu negocio y te la enseñamos en 2 segundos. Gratis.</p><div data-pop></div>';
      d.querySelector('[data-pop]').innerHTML=formHTML('aviso');
      document.body.appendChild(d);requestAnimationFrame(function(){requestAnimationFrame(function(){d.classList.add('on')})});
      cap('aviso_visto');
      d.querySelector('.x-btn').onclick=function(){d.classList.remove('on');cap('aviso_cerrado');setTimeout(function(){d.remove()},500)};
    },15000);
  }
})();
