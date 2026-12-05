# Plantilla «tienda de móviles» de MejoraPaginas (estilo Apple, iPhone 3D, tienda completa en un solo HTML).
# Uso: python3 generar.py tiendas/<tienda>.py  -> escribe demo/<codigo>/index.html
# La plantilla aporta el CSS y el iPhone 3D; este script genera menús, páginas, catálogo y JS con los datos de cada tienda.
import json, re, sys, os, html, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '../../../../..'))
E = lambda s: html.escape(str(s), quote=True)

def eur(n):
    s = f"{n:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return s + ' €'

def between(s, a, b, new, keep_b=True):
    i = s.index(a); j = s.index(b, i + len(a))
    return s[:i] + new + (s[j:] if keep_b else s[j + len(b):])

def wa(c, text=''):
    return f"https://wa.me/{c['wa']}" + (('?text=' + __import__('urllib.parse').parse.quote(text)) if text else '')

def header(c):
    nav = []
    for it in c['nav']:
        if it[0] == 'cat':
            nav.append(f'<div><button type="button" onclick="go(\'#/c/{it[1]}\')">{E(it[2])}</button><div class="mega" id="mg-{it[1]}"></div></div>')
        else:
            nav.append(f'<div><a href="{it[1]}">{E(it[2])}</a></div>')
    sheet = []
    for it in c['nav']:
        if it[0] == 'cat':
            sheet.append(f'<details><summary>{E(it[3] if len(it) > 3 else it[2])} <span aria-hidden="true">+</span></summary><div id="sm-{it[1]}"></div></details>')
        else:
            sheet.append(f'<a href="{it[1]}">{E(it[2])}</a>')
    sheet += [f'<a href="{h}">{E(t)}</a>' for h, t in c.get('sheet_extra', [])]
    cart = '' if c.get('noprice') else '<button class="ic" type="button" aria-label="Carrito" onclick="openC()"><svg><use href="#bag"/></svg><span class="badge" id="bdg">0</span></button>'
    acc = '<a class="ic" href="#/mi-cuenta" aria-label="Mi cuenta"><svg><use href="#user"/></svg></a>' if c.get('cuenta') else ''
    tel = f'<a class="btn b-ghost dk" href="tel:+34{c["tel"].replace(" ", "")}"><svg><use href="#tel"/></svg>{E(c["tel"])}</a>' if c.get('tel') else ''
    wab = f'<a class="btn b-wa" href="{wa(c)}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>' if c.get('wa') else ''
    return f'''<header>
 <div class="hd">
  <a class="brand" href="#/"><i aria-hidden="true"></i>{E(c['name'])}</a>
  <nav class="nav" aria-label="Principal">
   {''.join(nav)}
  </nav>
  <button class="ic" type="button" aria-label="Buscar" onclick="openS()"><svg><use href="#srch"/></svg></button>
  {acc}{cart}
  <button class="ic menu-btn" type="button" aria-label="Menú" onclick="sheet(1)"><svg><use href="#menu"/></svg></button>
 </div>
</header>
<div class="top-promo">{c['promo']}</div>

<div class="sheet" id="sheet" role="dialog" aria-label="Menú">
 <div class="x"><button class="ic" type="button" aria-label="Cerrar menú" onclick="sheet(0)"><svg><use href="#x"/></svg></button></div>
 <nav>{''.join(sheet)}</nav>
 <div class="ct">{wab}{tel}</div>
</div>

'''

def home(c):
    h = c['hero']
    if c.get('noprice'):
        cta = f'<a class="btn b-blue" href="{wa(c, "Hola, ¿qué precio tiene el " + h["model"] + "?")}" target="_blank" rel="noopener">Preguntar precio</a><a class="btn b-ghost dk" href="#/p/{h["id"]}">Ver ficha</a>'
        pl = f'<p>{h["line"]}</p>'
    else:
        cta = f'<button class="btn b-blue" type="button" onclick="addC(\'{h["id"]}\')">Añadir al carrito</button><a class="btn b-ghost dk" href="#/p/{h["id"]}">Ver ficha</a>'
        pl = f'<p>{h["line"]}</p>'
    s1, s2, s3 = h['sides']
    tiles = ''.join(f'<a class="tile{(" " + t[5]) if len(t) > 5 else ""} rv" href="{t[0]}"><div><b>{E(t[1])}</b><br><span>{E(t[2])}</span></div><div class="im" data-img="{E(t[3])}" data-t="{t[4]}"></div></a>' for t in c['tiles'])
    secs = []
    secs.append(f'''<section class="sec" style="padding-top:60px"><div class="wrap">
 <div class="sh"><div><h2>{E(c['claim'])}</h2></div></div>
 <div class="tiles">{tiles}</div>
</div></section>''')
    if c.get('rail'):
        r = c['rail']
        secs.append(f'''<section class="sec" style="padding-top:0"><div class="wrap">
 <div class="sh"><div><h2>{E(r['t'])}</h2><p>{E(r['s'])}</p></div><a class="lnk" href="{r['href']}">Ver todo</a></div>
 <div class="rail" id="railO"></div>
</div></section>''')
    secs.append(f'''<section class="sec" style="padding-top:0"><div class="wrap">
 <div class="sh"><div><h2>{E(c['brands_t'])}</h2></div></div>
 <div class="brands" id="brandT"></div>
</div></section>''')
    secs.append(f'''<section class="sec" style="padding-top:0"><div class="wrap">
 <div class="sh"><div><h2>{E(c['new_t'])}</h2><p>{E(c['new_s'])}</p></div></div>
 <div class="grid" id="gridN"></div>
</div></section>''')
    if c.get('extra_home'):
        secs.append(c['extra_home'])
    if not c.get('noprice') and c.get('budget'):
        secs.append(f'''<section class="sec" style="padding-top:0" id="presupuesto"><div class="wrap">
 <div class="bud rv">
  <div><h2 style="font-size:clamp(30px,4vw,44px)">{E(c['budget']['t'])}</h2><span class="note" style="display:block;margin-top:14px">Hasta</span><big id="bv">450 €</big><input type="range" id="rg" min="{c['budget']['min']}" max="{c['budget']['max']}" step="10" value="{c['budget']['v']}" aria-label="Presupuesto máximo"><p class="note">Precios de su tienda.</p></div>
  <div class="mini" id="res" aria-live="polite"></div>
 </div>
</div></section>''')
    pros = ''.join(f'<div class="pro rv"><b>{E(p[0])}</b><span>{E(p[1])}</span></div>' for p in c['pros'])
    secs.append(f'''<section class="sec dark"><div class="wrap">
 <div class="sh"><div><h2>{c['dark_t']}</h2><p>{E(c['dark_s'])}</p></div></div>
 <div class="pros">{pros}</div>
</div></section>''')
    if c.get('vip'):
        secs.append(f'''<section class="sec"><div class="wrap">
 <div class="vip rv"><div><span class="note">{E(c['vip'][0])}</span><b>{E(c['vip'][1])}</b><p class="muted" style="margin-top:8px">{E(c['vip'][2])}</p></div><a class="btn b-dark" href="{c['vip'][3]}">{E(c['vip'][4])}</a></div>
</div></section>''')
    secs.append('''<section class="sec" style="padding-top:%s"><div class="wrap">
 <div class="sh"><div><h2>Preguntas frecuentes.</h2></div></div>
 <div class="faq rv" id="faq"></div>
</div></section>''' % ('0' if c.get('vip') else '84px'))
    return f'''<!-- INICIO -->
<div class="view on" id="v-home">
<section class="scene" id="scene" aria-label="{E(h['model'])}">
 <div class="stick">
  <canvas id="gl" aria-hidden="true"></canvas>
  <div class="cap top" id="c0"><h1><span class="ti" id="h1t">{E(h['model'])}.</span><small id="h1s">{E(h['sub'])}</small></h1><span class="hint" id="hint">Toca el iPhone</span></div>
  <div class="cap bot" id="c0b">{pl}<div class="cta">{cta}</div></div>
  <div class="side l off" id="s1"><b class="ti">{E(s1[0])}</b><span>{E(s1[1])}</span></div>
  <div class="side r off" id="s2"><b class="ti">{E(s2[0])}</b><span>{E(s2[1])}</span></div>
  <div class="cap bot off" id="s3"><p>{s3[0]}</p><div class="cta"><a class="btn b-blue" href="{s3[1]}">{E(s3[2])}</a></div></div>
 </div>
</section>
{chr(10).join(secs)}
</div>

'''

def facts(c):
    f = ''.join(f'<div><svg><use href="#{i}"/></svg><span><b{(" id=" + chr(34) + bid + chr(34)) if bid else ""}>{E(t)}</b>{x}</span></div>' for i, bid, t, x in c['facts'])
    pays = ''.join(f'<span>{E(p)}</span>' for p in c['pays'])
    f += f'<div><svg><use href="#card"/></svg><span><b>Paga como quieras</b><span class="pays" style="margin-top:8px">{pays}</span></span></div>'
    return f

def pages(c):
    out = []
    if c.get('rail'):
        out.append(f'''<!-- OFERTAS -->
<div class="view" id="v-of"><div class="wrap">
 <div class="ph-hd" style="padding-top:34px"><h1>{E(c['rail']['page_t'])}</h1><p class="muted" style="margin-top:8px;font-size:19px">{E(c['rail']['page_s'])}</p></div>
 <div class="grid" id="oG"></div><div style="height:80px"></div>
</div></div>
''')
    for route, t, sub, blocks in c['pages']:
        bl = ''.join(f'<div{" class=" + chr(34) + "full" + chr(34) if full else ""}><h3>{E(h)}</h3>{body}</div>' for h, body, full in blocks)
        out.append(f'''<div class="view" id="v-{route}"><div class="wrap">
 <div class="ph-hd" style="padding-top:34px"><h1>{E(t)}</h1><p class="muted" style="margin-top:8px;font-size:19px;max-width:48ch">{sub}</p></div>
 <div class="doc">{bl}</div>
</div></div>
''')
    cards = []
    if c.get('wa') or c.get('tel'):
        btns = ''
        if c.get('wa'): btns += f'<a class="btn b-wa" href="{wa(c, "Hola " + c["name"] + ", quería consultaros una cosa")}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>'
        if c.get('tel'): btns += f'<a class="btn b-ghost" href="tel:+34{c["tel"].replace(" ", "")}"><svg><use href="#tel"/></svg>Llamar</a>'
        cards.append(f'<div class="cc rv"><span class="k">{E(c["tel_label"])}</span><b>{E(c["tel"])}</b><span class="muted" style="font-size:15px">{E(c["hours_text"])}</span><div class="row">{btns}</div></div>')
    if c.get('email'):
        cards.append(f'<div class="cc rv"><span class="k">Correo</span><b style="overflow-wrap:anywhere">{E(c["email"])}</b><a class="lnk" href="mailto:{E(c["email"])}">Escribir un correo</a></div>')
    if c.get('addr'):
        a = c['addr']
        cards.append(f'<div class="cc rv"><span class="k">{E(a[3] if len(a) > 3 else "Dirección")}</span><b>{E(a[0])}</b><span class="muted" style="font-size:15px">{E(a[1])}</span><a class="lnk" href="https://www.google.com/maps/search/?api=1&query={__import__("urllib.parse").parse.quote(a[2])}" target="_blank" rel="noopener">Cómo llegar</a></div>')
    for k, b, x in c.get('contact_extra', []):
        cards.append(f'<div class="cc rv"><span class="k">{E(k)}</span><b>{E(b)}</b>{x}</div>')
    live = '<p style="margin-top:12px"><span class="live" id="live">Comprobando horario…</span></p>' if c.get('open') else ''
    out.append(f'''<!-- CONTACTO -->
<div class="view" id="v-ct"><div class="wrap">
 <div class="ph-hd" style="padding-top:34px"><h1>Contacto.</h1><p class="muted" style="margin-top:8px;font-size:19px">{E(c['contact_s'])}</p>{live}</div>
 <div class="cg">{''.join(cards)}</div>
 <div class="doc" style="margin-top:14px"><div class="full"><h3>Escríbenos</h3><form class="form" id="frm"><label>Nombre<input required autocomplete="name"></label><label>Teléfono<input type="tel" required autocomplete="tel"></label><label>Mensaje<textarea rows="4"></textarea></label><button class="btn b-blue" style="justify-self:start">Enviar</button></form></div></div>
</div></div>
''')
    if c.get('cuenta'):
        out.append(f'''<!-- MI CUENTA -->
<div class="view" id="v-ac"><div class="wrap">
 <div class="ph-hd" style="padding-top:34px"><h1>Mi cuenta.</h1><p class="muted" style="margin-top:8px;font-size:19px">{E(c['cuenta'])}</p></div>
 <div class="doc">
  <div><h3>Entrar</h3><form class="form fx"><label>Correo<input type="email" required autocomplete="email"></label><label>Contraseña<input type="password" required autocomplete="current-password"></label><button class="btn b-dark" style="justify-self:start">Entrar</button></form></div>
  <div><h3>Crear cuenta</h3><form class="form fx"><label>Correo<input type="email" required autocomplete="email"></label><label>Contraseña<input type="password" required autocomplete="new-password"></label><button class="btn b-blue" style="justify-self:start">Crear cuenta</button></form></div>
 </div>
</div></div>
''')
    ya = ''.join(f'<div><b>{E(a)}</b><p>{E(b)}</p><span>{E(t)}</span></div>' for a, b, t in c['ideas_ya'])
    fin = ''.join(f'<div{" class=" + chr(34) + "top" + chr(34) if i < 3 else ""}><b>{E(a)}</b><p>{E(b)}</p><span>{E(t)}</span></div>' for i, (a, b, t) in enumerate(c['ideas']))
    out.append(f'''<!-- IDEAS -->
<div class="view" id="v-id"><div class="wrap">
 <div class="ph-hd" style="padding-top:34px"><span class="note">Propuesta de MejoraPaginas para {E(c['name'])}</span><h1 style="margin-top:8px">Ideas para vender más.</h1><p class="muted" style="margin-top:10px;font-size:19px;max-width:50ch">{E(c['ideas_intro'])}</p></div>
 <h3 style="margin:10px 0 14px">Ya en esta demo</h3>
 <div class="idg">{ya}</div>
 <h3 style="margin:44px 0 6px">Para la versión final</h3><p class="muted" style="margin-bottom:14px">Las tres primeras son las que más pueden mover las ventas.</p>
 <div class="idg">{fin}</div>
 <div class="vip" style="margin:30px 0 90px"><div><b>¿Empezamos?</b><p class="muted" style="margin-top:8px">Os la dejamos lista y en vuestro dominio. Las ideas, las vamos sumando juntos.</p></div><a class="btn b-dark" href="#/">Volver a la demo</a></div>
</div></div>

''')
    return ''.join(out)

def footer(c):
    cols = ''.join(f'<div><h4>{E(h)}</h4>{"".join(f"<a href={chr(34)}{u}{chr(34)}>{E(t)}</a>" for u, t in links)}</div>' for h, links in c['footer_cols'])
    att = []
    if c.get('tel'): att.append(f'<a href="tel:+34{c["tel"].replace(" ", "")}">{E(c["tel"])}</a>')
    if c.get('email'): att.append(f'<a href="mailto:{E(c["email"])}" style="overflow-wrap:anywhere">{E(c["email"])}</a>')
    if c.get('hours_short'): att.append(f'<span>{E(c["hours_short"])}</span>')
    dock1 = '<a href="tel:+34%s"><svg><use href="#tel"/></svg>Llamar</a>' % c['tel'].replace(' ', '') if c.get('noprice') else '<button type="button" onclick="openC()"><svg><use href="#bag"/></svg>Carrito</button>'
    dock2 = f'<a class="w" href="{wa(c, "Hola " + c["name"])}" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>WhatsApp</a>' if c.get('wa') else (f'<a class="w" href="mailto:{c["email"]}">Escribir</a>' if c.get('email') else '')
    return f'''<footer><div class="wrap">
 <div class="fg">
  <div><a class="brand" href="#/" style="color:var(--ink)"><i aria-hidden="true"></i>{E(c['name'])}</a><p style="margin-top:10px;max-width:30ch">{E(c['footer_desc'])}</p></div>
  {cols}
  <div><h4>Atención</h4>{''.join(att)}</div>
 </div>
 <div class="fb"><span>© {E(c['name'])}{(' · ' + E(c['addr'][0] + ', ' + c['addr'][1])) if c.get('addr') else ''}</span><span>iPhone, iPad, Apple Watch, Galaxy y Pixel son marcas de sus fabricantes.</span></div>
</div></footer>

<div class="scrim" id="scrim" onclick="closeAll()"></div>
<aside class="cart" id="cart" aria-label="Carrito">
 <div class="ch"><h3>Tu carrito</h3><button class="ic" type="button" aria-label="Cerrar carrito" onclick="closeAll()" style="color:var(--ink)"><svg><use href="#x"/></svg></button></div>
 <div class="cl" id="cl"></div>
 <div class="cf" id="cf"></div>
</aside>
<div class="sbox" id="sbox" onclick="if(event.target===this)closeAll()"><div class="in"><input id="sq" type="search" placeholder="{E(c['search_ph'])}" aria-label="Buscar productos" autocomplete="off"><div class="sr" id="sr"></div></div></div>
<div class="toast" id="toast" role="status"></div>
<nav class="dock" id="dock" aria-label="Contacto rápido">{dock1}{dock2}</nav>

<script>'''

JS = r'''
document.documentElement.classList.add('js');
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);
const CFG=__CFG__;
const UP=CFG.up;
const P=__P__.map((x,i)=>({id:x[0],n:x[1],pr:x[2],img:x[3],br:x[4],old:x[5]||0,pm:!!x[6],so:!!x[7],o:i}));
const BY=Object.fromEntries(P.map(x=>[x.id,x]));
const CATS=__CATS__;
const BR={};for(const c in CATS)for(const b of CATS[c].b)BR[b[0]]={c,n:b[1],cnt:b[2],kind:b[3]||CATS[c].kind};
const catOf=x=>BR[x.br]?BR[x.br].c:Object.keys(CATS)[0];
const kindOf=x=>BR[x.br]?BR[x.br].kind:'phone';
const eur=n=>n.toLocaleString('es-ES',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const wa=t=>CFG.wa?'https://wa.me/'+CFG.wa+(t?'?text='+encodeURIComponent(t):''):'tel:+34'+CFG.tel.replace(/ /g,'');
if(!CFG.wa&&$('pW'))$('pW').style.display='none';
function art(k,label){const g='<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e9e9ee"/><stop offset="1" stop-color="#c9c9d0"/></linearGradient></defs>';
 if(k==='tablet')return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="18" y="12" width="64" height="76" rx="7" fill="url(#g)"/><rect x="22" y="16" width="56" height="68" rx="4" fill="#1d1d22"/></svg>';
 if(k==='watch')return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="38" y="6" width="24" height="22" rx="5" fill="#cfcfd6"/><rect x="38" y="72" width="24" height="22" rx="5" fill="#cfcfd6"/><rect x="28" y="24" width="44" height="52" rx="13" fill="url(#g)"/><rect x="32" y="28" width="36" height="44" rx="10" fill="#1d1d22"/></svg>';
 if(k==='speaker')return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="14" y="30" width="72" height="42" rx="21" fill="url(#g)"/><circle cx="34" cy="51" r="11" fill="#1d1d22"/><circle cx="66" cy="51" r="11" fill="#1d1d22"/></svg>';
 if(k==='part')return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="30" y="8" width="40" height="84" rx="8" fill="#1d1d22"/><rect x="33" y="11" width="34" height="78" rx="6" fill="#2b2b33"/><path d="M70 40h12v6H70z" fill="#c9a24a"/></svg>';
 if(k==='tool')return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="16" y="22" width="68" height="56" rx="14" fill="url(#g)"/><circle cx="50" cy="50" r="12" fill="#1d1d22"/></svg>';
 return '<svg viewBox="0 0 100 100" aria-hidden="true">'+g+'<rect x="30" y="6" width="40" height="82" rx="9" fill="url(#g)"/><rect x="33" y="9" width="34" height="76" rx="7" fill="#1d1d22"/><rect x="44" y="12" width="12" height="3.5" rx="1.75" fill="#000"/></svg>'}
function pic(img,k,label){return img?'<img src="'+(img.startsWith('http')?img:UP+img)+'" alt="'+esc(label||'')+'" loading="lazy" decoding="async" data-k="'+k+'">':art(k,label)}
document.addEventListener('error',e=>{const t=e.target;if(t.tagName==='IMG'&&t.dataset.k){const s=document.createElement('span');s.style.cssText='display:grid;place-items:center;width:100%;height:100%';s.innerHTML=art(t.dataset.k);t.replaceWith(s)}},true);
const askT=x=>CATS[catOf(x)].pl?'Hola, quería presupuesto para: '+x.n+'.':'Hola, me interesa el '+x.n+'. ¿'+(CFG.noprice?'Qué precio tiene y lo tenéis':'Lo tenéis')+' disponible?';
function priceHTML(x){if(CFG.noprice)return '<div class="pr"><b style="font-size:16px">'+esc(CATS[catOf(x)].pl||'Precio en tienda')+'</b></div>';const sale=x.old>x.pr;return '<div class="pr'+(sale?' sale':'')+'"><b>'+(CFG.desde?'<small style="font-size:12px;font-weight:500;color:var(--ink-3)">desde </small>':'')+eur(x.pr)+'</b>'+(sale?'<s>'+eur(x.old)+'</s>':'')+'</div>'}
function card(x){const sale=x.old>x.pr;const b=BR[x.br];
 const tag=x.so?'<span class="tag" style="background:var(--ink-3)">Agotado</span>':sale?'<span class="tag">−'+Math.round((1-x.pr/x.old)*100)+' %</span>':x.pm?'<span class="tag pm">'+esc(CFG.pmLabel||'Premium')+'</span>':'';
 const btn=CFG.noprice||x.so?'<a class="btn b-ghost add" href="'+wa(x.so?'Hola, ¿cuándo vuelve el '+x.n+'?':askT(x))+'" target="_blank" rel="noopener">'+(x.so?'Avísame':'Preguntar')+'</a>':'<button class="btn b-ghost add" type="button" onclick="addC(\''+x.id+'\')">Añadir</button>';
 return '<article class="pc">'+tag+'<a href="#/p/'+x.id+'" class="ph">'+pic(x.img,kindOf(x),x.n)+'</a><span class="note">'+(b?esc(b.n):'')+'</span><a href="#/p/'+x.id+'" class="nm">'+esc(x.n)+'</a>'+priceHTML(x)+btn+'</article>'}
document.querySelectorAll('.tile .im').forEach(el=>{el.innerHTML=pic(el.dataset.img,el.dataset.t,'')});
const OF=P.filter(x=>CFG.railIds?CFG.railIds.includes(x.id):x.old>x.pr&&!x.so);
if($('railO'))$('railO').innerHTML=(CFG.railIds?CFG.railIds.map(i=>BY[i]):OF).map(card).join('');
$('brandT').innerHTML=CFG.brands.map(b=>'<a class="bt rv" href="'+b[3]+'"><span class="ph">'+pic(BY[b[2]]?BY[b[2]].img:b[2],BY[b[2]]?kindOf(BY[b[2]]):'phone',b[1])+'</span>'+esc(b[1])+'<small>'+esc(b[0])+'</small></a>').join('')+'<a class="bt all rv" href="'+CFG.allHref+'"><b style="font-size:21px;letter-spacing:-.03em">'+esc(CFG.allT)+'</b><small>'+esc(CFG.allS)+'</small></a>';
$('gridN').innerHTML=CFG.newIds.map(i=>card(BY[i])).join('');
function megaHTML(c){const C=CATS[c];return '<div class="wrap"><div class="big"><h4>Explorar</h4><a href="#/c/'+c+'">Todo</a>'+(CFG.rail?'<a href="#/ofertas">'+esc(CFG.rail)+'</a>':'')+'</div><div><h4>'+esc(C.bt||'Por marca')+'</h4><div class="cols">'+C.b.map(b=>'<a href="#/c/'+c+'/'+b[0]+'">'+esc(b[1])+'<small>'+b[2]+'</small></a>').join('')+'</div></div></div>'}
for(const c in CATS){const m=$('mg-'+c);if(m)m.innerHTML=megaHTML(c);const s=$('sm-'+c);if(s)s.innerHTML='<a href="#/c/'+c+'">Todo</a>'+CATS[c].b.map(b=>'<a href="#/c/'+c+'/'+b[0]+'">'+esc(b[1])+'</a>').join('')}
$('faq').innerHTML=CFG.faq.map(f=>'<details><summary>'+f[0]+'<i aria-hidden="true">+</i></summary><p>'+f[1]+'</p></details>').join('');
function bud(){const r=$('rg');if(!r)return;const v=+r.value,mn=+r.min,mx=+r.max;r.style.setProperty('--p',((v-mn)/(mx-mn)*100)+'%');$('bv').textContent=v+' €';
 const m=P.filter(x=>CFG.budBrands.includes(x.br)&&!x.so&&x.pr<=v).sort((a,b)=>b.pr-a.pr).slice(0,6);
 $('res').innerHTML=m.length?m.map(x=>'<a href="#/p/'+x.id+'"><span class="ph">'+pic(x.img,'phone',x.n)+'</span>'+esc(x.n)+'<span>'+eur(x.pr)+'</span></a>').join(''):'<p class="note">Sube un poco el presupuesto.</p>'}
if($('rg')){$('rg').addEventListener('input',bud);bud()}
let C={};try{C=JSON.parse(localStorage.getItem('cart-'+CFG.key)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem('cart-'+CFG.key,JSON.stringify(C))}catch(e){}};
function toast(t){const el=$('toast');el.textContent=t;el.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(()=>el.classList.remove('on'),2200)}
function addC(id){if(CFG.noprice)return;C[id]=(C[id]||0)+1;save();paintC();toast(BY[id].n+' añadido al carrito')}
function qty(id,d){C[id]=(C[id]||0)+d;if(C[id]<=0)delete C[id];save();paintC()}
function paintC(){if(CFG.noprice)return;const ids=Object.keys(C).filter(i=>BY[i]);const n=ids.reduce((a,i)=>a+C[i],0);const b=$('bdg');b.textContent=n;b.classList.toggle('on',n>0);
 if(!ids.length){$('cl').innerHTML='<div class="empty"><p>Tu carrito está vacío.</p><a class="lnk" href="#/c/'+Object.keys(CATS)[0]+'" onclick="closeAll()">Ver productos</a></div>';$('cf').innerHTML='';return}
 $('cl').innerHTML=ids.map(i=>{const x=BY[i];return '<div class="ci"><span class="ph">'+pic(x.img,kindOf(x),x.n)+'</span><div><b>'+esc(x.n)+'</b><span>'+eur(x.pr)+'</span></div><div class="qty"><button type="button" aria-label="Quitar uno" onclick="qty(\''+i+'\',-1)">−</button><span style="min-width:20px;text-align:center">'+C[i]+'</span><button type="button" aria-label="Añadir uno" onclick="qty(\''+i+'\',1)">+</button></div></div>'}).join('');
 const tot=ids.reduce((a,i)=>a+BY[i].pr*C[i],0);const sh=CFG.ship(tot);
 $('cf').innerHTML='<div><span>Subtotal</span><span>'+eur(tot)+'</span></div><div><span>'+esc(sh[0])+'</span><span style="'+(sh[2]?'color:var(--green);font-weight:600':'')+'">'+esc(sh[1])+'</span></div><div class="tt"><span>Total</span><span>'+eur(tot)+(sh[2]?'':' + envío')+'</span></div>'+(CFG.cartNote?'<p class="note">'+esc(CFG.cartNote)+'</p>':'')+'<button class="btn b-blue" type="button" onclick="toast(\'Pedido de prueba: en la demo no se cobra nada\')">Finalizar compra</button>'}
paintC();
function sheet(o){$('sheet').classList.toggle('open',!!o);document.body.style.overflow=o?'hidden':''}
function openC(){if(CFG.noprice)return;$('cart').classList.add('on');$('scrim').classList.add('on')}
function openS(){$('sbox').classList.add('on');setTimeout(()=>$('sq').focus(),50);srch()}
function closeAll(){$('cart').classList.remove('on');$('scrim').classList.remove('on');$('sbox').classList.remove('on');sheet(0)}
addEventListener('keydown',e=>{if(e.key==='Escape')closeAll()});
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
function srch(){const q=norm($('sq').value.trim());const r=(q?P.filter(x=>norm(x.n+' '+(BR[x.br]?BR[x.br].n:'')).includes(q)):CFG.newIds.map(i=>BY[i])).slice(0,8);
 $('sr').innerHTML=(q?'':'<span class="note">Lo más buscado</span>')+(r.length?r.map(x=>'<a href="#/p/'+x.id+'" onclick="closeAll()"><span class="ph">'+pic(x.img,kindOf(x),'')+'</span>'+esc(x.n)+'<span>'+(CFG.noprice?'':eur(x.pr))+'</span></a>').join(''):'<p class="note" style="padding:14px 4px">No lo vemos en la demo. Pregúntanos por WhatsApp y te decimos si lo tenemos.</p>')}
$('sq').addEventListener('input',srch);
function go(h){location.hash=h}
let cur={c:'',b:''};
function showV(id){document.querySelectorAll('.view').forEach(v=>v.classList.toggle('on',v.id===id))}
function renderCat(c,b){const Cc=CATS[c];if(!Cc)return go('#/');cur={c,b};const bb=b&&BR[b]&&BR[b].c===c?BR[b]:null;
 $('cCr').innerHTML='<a href="#/">Inicio</a><span>›</span>'+(bb?'<a href="#/c/'+c+'">'+esc(Cc.t)+'</a><span>›</span><span>'+esc(bb.n)+'</span>':'<span>'+esc(Cc.t)+'</span>');
 $('cT').textContent=bb?(Cc.pre?Cc.pre+bb.n:bb.n):Cc.t;$('cS').textContent=bb?(Cc.bs||'').replace('{n}',bb.cnt):Cc.s;
 $('cB').innerHTML='<button class="chip'+(bb?'':' on')+'" type="button" onclick="go(\'#/c/'+c+'\')">Todo<small>'+Cc.total+'</small></button>'+Cc.b.map(x=>'<button class="chip'+(bb&&b===x[0]?' on':'')+'" type="button" onclick="go(\'#/c/'+c+'/'+x[0]+'\')">'+esc(x[1])+'<small>'+x[2]+'</small></button>').join('');
 let L=P.filter(x=>catOf(x)===c&&(!bb||x.br===b));const o=$('cO').value;L.sort(o==='a'?(x,y)=>x.pr-y.pr:o==='d'?(x,y)=>y.pr-x.pr:(x,y)=>(x.so-y.so)||(x.o-y.o));
 $('cG').innerHTML=L.map(card).join('');const tot=bb?bb.cnt:Cc.total;
 $('cN').textContent=L.length+(L.length<tot?' de '+tot:'')+' productos'+(L.length<tot?' en esta demo':'');
 const m=$('cM');if(L.length<tot){m.hidden=false;m.innerHTML='<div><b style="font-size:19px">¿Buscas otro modelo?</b><p class="muted" style="font-size:15px">La web final mostrará los '+tot+' con su foto y su precio. Mientras, pregúntanos.</p></div><a class="btn b-wa" href="'+wa('Hola, busco un '+(bb?bb.n:'móvil'))+'" target="_blank" rel="noopener"><svg><use href="#wa"/></svg>Preguntar</a>'}else m.hidden=true}
$('cO').addEventListener('change',()=>renderCat(cur.c,cur.b));
if(CFG.noprice)$('cO').style.display='none';
function dd(d){return d.toLocaleDateString('es-ES',{weekday:'long',day:'numeric',month:'long'})}
function renderPd(id){const x=BY[id];if(!x)return go('#/');const c=catOf(x),b=BR[x.br],sale=x.old>x.pr;
 $('pCr').innerHTML='<a href="#/">Inicio</a><span>›</span><a href="#/c/'+c+'">'+esc(CATS[c].t)+'</a><span>›</span><a href="#/c/'+c+'/'+x.br+'">'+(b?esc(b.n):'')+'</a>';
 $('pG').innerHTML=pic(x.img,kindOf(x),x.n);$('pB').textContent=(b?b.n:'')+(x.pm?' · '+(CFG.pmLabel||'Premium'):'')+' · '+(CATS[c].cond||'Reacondicionado');$('pN').textContent=x.n;
 $('pP').className='pr'+(sale?' sale':'');$('pP').innerHTML=CFG.noprice?'<b style="font-size:24px">'+esc(CATS[c].pl||'Precio en tienda')+'</b><span class="note" style="flex-basis:100%">Los precios cambian a menudo: pregúntanos y te decimos el de hoy.</span>':('<b>'+eur(x.pr)+'</b>'+(sale?'<s>'+eur(x.old)+'</s><span class="tag" style="position:static">Ahorras '+eur(x.old-x.pr)+'</span>':'')+'<span class="note" style="flex-basis:100%">'+esc(CFG.priceNote)+'</span>');
 const A=$('pA');if(CFG.noprice||x.so){A.textContent=x.so?'Agotado · Avísame':(CATS[c].pl?'Pedir presupuesto':'Preguntar precio');A.onclick=()=>open(wa(x.so?'Hola, ¿cuándo vuelve el '+x.n+'?':askT(x)),'_blank')}else{A.textContent='Añadir al carrito';A.onclick=()=>addC(id)}
 $('pW').href=wa(askT(x));
 if($('pD')&&CFG.shipDays){const t=new Date(),a=new Date(t),z=new Date(t);a.setDate(t.getDate()+CFG.shipDays[0]);z.setDate(t.getDate()+CFG.shipDays[1]);$('pD').textContent=CFG.shipLabel+' · llegada estimada entre el '+dd(a)+' y el '+dd(z)}
 $('pRel').innerHTML=P.filter(y=>y.br===x.br&&y.id!==id).sort((p1,p2)=>(p1.so-p2.so)||Math.abs(p1.pr-x.pr)-Math.abs(p2.pr-x.pr)).slice(0,4).map(card).join('')}
function route(){const h=location.hash.replace(/^#\/?/,'').split('/');const k=h[0]||'';
 if(k==='')showV('v-home');else if(k==='c'){renderCat(h[1],h[2]||'');showV('v-cat')}else if(k==='p'){renderPd(h[1]);showV('v-pd')}
 else if(k==='ofertas'&&$('v-of')){$('oG').innerHTML=OF.map(card).join('');showV('v-of')}
 else if(k==='contacto')showV('v-ct');else if(k==='mi-cuenta'&&$('v-ac'))showV('v-ac');else if(k==='ideas')showV('v-id');
 else if(k==='legal'){$('lgT').textContent=h[1]==='privacidad'?'Política de privacidad.':'Condiciones de compra y uso.';showV('v-lg')}
 else if($('v-'+k))showV('v-'+k);else showV('v-home');
 closeAll();if(k!==''||!route.f)scrollTo(0,0);route.f=1;onS();obs()}
addEventListener('hashchange',route);
$('frm').addEventListener('submit',e=>{e.preventDefault();toast('Mensaje enviado (demo)');e.target.reset()});
document.querySelectorAll('.fx').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();toast('Cuenta de prueba: en la demo no se guarda nada')}));
(function(){const el=$('live');if(!el||!CFG.open)return;const f=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Madrid',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());const g=t=>f.find(x=>x.type===t).value;
 const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday')),h=+g('hour')+(+g('minute'))/60;const sl=CFG.open[wd]||[];const on=sl.some(r=>h>=r[0]&&h<r[1]);
 el.classList.toggle('on',on);el.textContent=on?'Abierto ahora':'Cerrado ahora: escríbenos y te respondemos al abrir'})();
let bootT=0;
function boot(){if(S>.2)return;window.tapPhone&&window.tapPhone();$('hint').style.opacity=0;clearTimeout(bootT);const t=$('h1t'),sub=$('h1s'),t0=t.textContent,s0=sub.textContent;
 setTimeout(()=>{t.innerHTML=[...CFG.bootWord].map((c,i)=>'<span class="lt" style="animation-delay:'+(i*45)+'ms">'+(c===' '?'&nbsp;':esc(c))+'</span>').join('');sub.textContent=CFG.bootSub},RM?0:1000);
 bootT=setTimeout(()=>{t.textContent=t0;sub.textContent=s0;$('hint').style.opacity=1},RM?3500:4600)}
$('gl').addEventListener('click',boot);
let S=0;const sc=$('scene'),dock=$('dock');
function onS(){const home=$('v-home').classList.contains('on');if(home){const r=sc.getBoundingClientRect(),h=sc.offsetHeight-innerHeight;S=Math.min(1,Math.max(0,-r.top/Math.max(1,h)));
 const on=(el,a,b)=>el.classList.toggle('off',!(S>=a&&S<b));on($('c0'),-1,.18);on($('c0b'),-1,.18);on($('s1'),.25,.5);on($('s2'),.5,.75);on($('s3'),.78,2)}
 dock.classList.toggle('show',!home||scrollY>innerHeight*.6)}
addEventListener('scroll',onS,{passive:true});
const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.1});
function obs(){document.querySelectorAll('.view.on .rv:not(.in)').forEach(el=>io.observe(el))}
route();
'''

def build(c):
    s = open(os.path.join(AQUI, 'plantilla.html'), encoding='utf-8').read()
    s = re.sub(r'<title>.*?</title>', f'<title>{E(c["title"])}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(c["desc"])}">', s, 1)
    s = s.replace('<div class="demo-bar">Propuesta de rediseño preparada por MejoraPaginas · Demo no oficial · <a href="#/ideas"', '<div class="demo-bar">Propuesta de rediseño preparada por MejoraPaginas · Demo no oficial · <a href="#/ideas"')
    s = between(s, '<header>', '<main>', header(c))
    s = between(s, '<!-- INICIO -->', '<!-- CATEGORÍA -->', home(c))
    i = s.index('<div class="facts">') + len('<div class="facts">'); j = s.index('\n   </div>\n  </div>\n </div>', i)
    s = s[:i] + facts(c) + s[j:]
    if not c.get('grades'):
        s = re.sub(r'<div class="opt"><span class="k">Estado estético</span>.*?<p class="gx" id="pX"></p></div>', '', s, 1, flags=re.S)
    s = between(s, '<!-- OFERTAS -->', '<!-- LEGAL -->', pages(c))
    s = between(s, '<footer>', '\ndocument.documentElement.classList.add', footer(c))
    i = s.index('\ndocument.documentElement.classList.add'); j = s.index('/* 3D:')
    cfg = dict(tel=c.get('tel',''), key=c['key'], up=c['up'], wa=c.get('wa', ''), noprice=bool(c.get('noprice')), desde=bool(c.get('desde')), pmLabel=c.get('pm_label', 'Premium'),
               railIds=c.get('rail', {}).get('ids'), rail=c.get('rail', {}).get('menu'), brands=c['brands'], allHref=c['all'][0], allT=c['all'][1], allS=c['all'][2],
               newIds=c['new_ids'], faq=c['faq'], budBrands=c.get('budget', {}).get('brands', []), cartNote=c.get('cart_note', ''), priceNote=c.get('price_note', 'IVA incluido'),
               shipDays=c.get('ship_days'), shipLabel=c.get('ship_label', ''), open=c.get('open'), bootWord=c['boot'][0], bootSub=c['boot'][1])
    js = JS.replace('__CFG__', json.dumps(cfg, ensure_ascii=False)[:-1] + ',ship:' + c['ship_js'] + '}')
    js = js.replace('__P__', json.dumps(c['products'], ensure_ascii=False)).replace('__CATS__', json.dumps(c['cats'], ensure_ascii=False))
    s = s[:i] + js + s[j:]
    out = os.path.join(REPO, 'demo', c['dir'], 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print('ok', out, len(s))

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('t', sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    build(m.C)
