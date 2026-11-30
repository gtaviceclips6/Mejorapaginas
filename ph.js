/* Estadísticas propias (PostHog, UE, sin cookies). En /demo/<código>/ marca qué demo se ha abierto. */
!function(t,e){var o,n,p,r;e.__SV||(window.posthog=e,e._i=[],e.init=function(i,s,a){function g(t,e){var o=e.split(".");2==o.length&&(t=t[o[0]],e=o[1]),t[e]=function(){t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}(p=t.createElement("script")).type="text/javascript",p.crossOrigin="anonymous",p.async=!0,p.src=s.api_host.replace(".i.posthog.com","-assets.i.posthog.com")+"/static/array.js",(r=t.getElementsByTagName("script")[0]).parentNode.insertBefore(p,r);var u=e;for(void 0!==a?u=e[a]=[]:a="posthog",u.people=u.people||[],u.toString=function(t){var e="posthog";return"posthog"!==a&&(e+="."+a),t||(e+=" (stub)"),e},u.people.toString=function(){return u.toString(1)+".people (stub)"},o="init capture register register_once unregister opt_out_capturing has_opted_out_capturing opt_in_capturing reset identify get_distinct_id".split(" "),n=0;n<o.length;n++)g(u,o[n]);e._i.push([i,s,a])},e.__SV=1)}(document,window.posthog||[]);
(function(){
  var m=location.pathname.match(/^\/demo\/([a-z0-9]+)\/?/);
  if(!m&&typeof window.MP_DEMO==='string'&&/^[a-z0-9]+$/.test(window.MP_DEMO))m=[0,window.MP_DEMO];
  posthog.init('phc_yS6KGeNZTxBNCT6A7zn3iQ3tSMyPPDNPesuKnLTrtAXx',{api_host:'https://eu.i.posthog.com',persistence:'memory',autocapture:false,capture_pageview:false,disable_session_recording:true,
    loaded:function(ph){
      if(m){ph.register({demo_code:m[1]});ph.capture('demo_abierta',{demo_code:m[1]});
        var t0=Date.now(),sent=false;function fin(){if(sent)return;sent=true;ph.capture('demo_tiempo',{demo_code:m[1],segundos:Math.round((Date.now()-t0)/1000)})}
        var hb=null,nb=0;function beat(){if(document.visibilityState!=='visible'||nb>=60){clearInterval(hb);hb=null;return}nb++;ph.capture('demo_viva',{demo_code:m[1]})}
        function startHb(){if(!hb&&nb<60)hb=setInterval(beat,30000)}startHb();
        document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden'){fin();clearInterval(hb);hb=null}else{ph.capture('demo_viva',{demo_code:m[1]});startHb()}});
        document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href*="wa.me"]');if(a)ph.capture('demo_click',{demo_code:m[1],tipo:a.href.indexOf('tel:')===0?'llamar':'whatsapp'})},true);
      } else {ph.capture('$pageview');
        document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href*="wa.me"],a[href*="api.whatsapp.com"],a[href^="mailto:"]');if(!a)return;
          var h=a.getAttribute('href')||'',tipo=/^tel:/i.test(h)?'llamar':/^mailto:/i.test(h)?'email':'whatsapp';
          ph.capture('web_click',{tipo:tipo,pagina:location.pathname,anuncio:(function(){try{return /[?&](gclid|gad_source|gbraid|wbraid)=/.test(location.search)||!!sessionStorage.getItem('mp_ads')}catch(x){return false}})()});
          if(window.gtag)gtag('event','contact',{method:tipo,page_path:location.pathname})},true);
        try{if(/[?&](gclid|gad_source|gbraid|wbraid)=/.test(location.search))sessionStorage.setItem('mp_ads',location.search.slice(0,300))}catch(e){}
        var wb=null,wn=0;function wbeat(){if(document.visibilityState!=='visible'||wn>=60){clearInterval(wb);wb=null;return}wn++;ph.capture('web_viva')}
        function wstart(){if(!wb&&wn<60)wb=setInterval(wbeat,30000)}wstart();
        document.addEventListener('visibilitychange',function(){if(document.visibilityState==='hidden'){clearInterval(wb);wb=null}else{ph.capture('web_viva');wstart()}});
      }
    }});
})();
