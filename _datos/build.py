#!/usr/bin/env python3
"""Genera la portada y las fichas a partir de _datos/inmuebles.json.
Uso:  python3 _datos/build.py   (desde la raíz del repositorio)
"""
import json, os, html, urllib.parse

SITE = "https://robertoestradahinojosa-pixel.github.io/inmuebles/"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AG = {
    "nombre": "Estrada & Asociados",
    "tel": "645 27 28 32", "tel_raw": "+34645272832",
    "fijo": "934 48 33 48", "fijo_raw": "+34934483348",
    "email": "info@estradayasociados.com",
    "web": "https://estradayasociados.com/",
    "dir": "Avenida Miraflores 27, 08905 L'Hospitalet de Llobregat",
}
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700&family=Playfair+Display:wght@400;700&display=swap" rel="stylesheet">')
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M3 15.5 16 4l13 11.5" fill="none" stroke="#d9b65a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M7 14.5V27h18V14.5" fill="none" stroke="#d9b65a" stroke-width="2.6" stroke-linejoin="round"/><rect x="13.2" y="18" width="5.6" height="9" fill="#d9b65a"/></svg>')
e = html.escape
eur = lambda n: f"{n:,.0f}".replace(",", ".") + " €"


def ic(name):
    P = {
        "cama": '<path d="M3 18v-7a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v7M3 15h18M6 9V6h12v3M3 18v2M21 18v2"/>',
        "bano": '<path d="M4 12h16v3a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4v-3zM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2"/>',
        "m2": '<path d="M4 4h16v16H4zM4 9h3M4 14h3M9 20v-3M14 20v-3"/>',
        "planta": '<path d="M5 21V4h14v17M9 8h2M13 8h2M9 12h2M13 12h2M10 21v-4h4v4"/>',
        "sol": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M19 5l-1.5 1.5M6.5 17.5 5 19"/>',
        "balcon": '<path d="M3 13h18M5 13v8M19 13v8M9 13v8M15 13v8M3 21h18M7 13V5h10v8M12 5v8"/>',
        "cocina": '<path d="M5 3v18M5 9c-2-1-2-5 0-6M10 3v6a2 2 0 0 0 4 0V3M12 11v10M18 3c-2 2-2 8 0 9v9"/>',
        "lavado": '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6h2"/>',
        "finca": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
        "sofa": '<path d="M5 11V8a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v3M3 12a2 2 0 0 1 4 0v3h10v-3a2 2 0 0 1 4 0v5H3zM6 17v2M18 17v2"/>',
        "metro": '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 14h.01M15 14h.01M8 21l2-4M16 21l-2-4"/>',
        "ciudad": '<path d="M3 21h18M6 21V7l5-3v17M11 10h7v11M14 13h1M14 17h1M8 10h.01M8 14h.01"/>',
        "tienda": '<path d="M4 9l1-5h14l1 5M4 9a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0A2.7 2.7 0 0 0 20 9M5 11v9h14v-9M10 20v-5h4v5"/>',
        "arbol": '<path d="M12 22v-7M12 15c-4 0-6-2.5-6-5 0-2 1.200-3.500 3-4 .5-2 2-3 3-3s2.500 1 3 3c1.800.5 3 2 3 4 0 2.500-2 5-6 5z"/>',
        "ok": '<path d="M5 12l5 5L20 7"/>',
    }
    return '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + P.get(name, P["ok"]) + '</svg>'


IG = "https://www.instagram.com/estrada_y_asociados/"
TT = "https://www.tiktok.com/@estradayasociados.lh"
GR = "https://maps.app.goo.gl/k3EfRisRkU1LQq2XA"
# Reseñas reales de Google (extractos literales, leídos del perfil el 14-12-2026)
RESENAS_NOTA, RESENAS_N = "4,8", 392
RESENAS = [
    ("Eric Cavalcanti", "Compra de piso", "Nos ayudaron muchísimo durante todo el proceso de compra del piso y siempre estuvieron disponibles para resolver cualquier duda."),
    ("ALS Caminos", "Venta del piso familiar", "El trato ha sido excelente, con muchísima paciencia y entendiendo la dificultad para la familia, siempre hablándonos con total transparencia."),
    ("Rosa Mari Lorenz Feliz", "Trato personal", "Roberto Estrada es una persona cercana, profesional, comprometida y, sobre todo, de esas personas que te transmiten tranquilidad y confianza desde el primer momento."),
]
SVG_IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>'
SVG_TT = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.5 3c.3 2.200 1.600 3.700 3.800 3.900v3.100c-1.400.1-2.700-.3-3.800-1v6.300c0 3.400-2.600 5.700-5.700 5.700S5 18.600 5 15.500c0-3.300 2.800-5.900 6.300-5.500v3.200c-1.500-.3-3.100.6-3.100 2.300 0 1.400 1.100 2.400 2.500 2.400 1.500 0 2.600-1 2.600-2.800V3h3.200z"/></svg>'
SVG_G = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l2.900 6.300 6.900.8-5.100 4.700 1.400 6.800L12 17.200 5.900 20.600l1.400-6.800L2.200 9.100l6.900-.8z"/></svg>'


def redes(cls="redes"):
    return (f'<div class="{cls}"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{SVG_IG}<span>Instagram</span></a>'
            f'<a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{SVG_TT}<span>TikTok</span></a>'
            f'<a href="{GR}" target="_blank" rel="noopener" aria-label="Reseñas en Google">{SVG_G}<span>Reseñas</span></a></div>')


def resenas():
    cards = "".join(f'<figure class="rv"><div class="rvh"><span class="st" aria-label="5 de 5 estrellas">★★★★★</span><em>{e(k)}</em></div><blockquote>«{e(t)}»</blockquote><figcaption>{e(n)} · Google</figcaption></figure>' for n, k, t in RESENAS)
    return f"""<section id="resenas"><h2>Lo que <span class="box">opinan</span></h2>
<a class="score" href="{GR}" target="_blank" rel="noopener"><b>{RESENAS_NOTA}</b><span><i class="st">★★★★★</i>{RESENAS_N} reseñas en Google</span></a>
<div class="rvs">{cards}</div>
<a class="btn dark" href="{GR}" target="_blank" rel="noopener">Ver todas las reseñas en Google</a></section>"""


def head(title, desc, base, og_img=""):
    og = f'<meta property="og:image" content="{e(og_img)}">' if og_img else ""
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{og}
{FONTS}
<link rel="stylesheet" href="{base}assets/style.css">
</head><body>"""


def top(base):
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="{base or './'}"><img src="{base}assets/logo-icono.png" alt="" width="34" height="42"><span><b>ESTRADA Y ASOCIADOS</b><small>Inmobiliarios desde 1996</small></span></a>
<nav><a class="btn line hide-s" href="{base}">Inmuebles en venta</a><a class="btn gold" href="tel:{AG['tel_raw']}">Llamar</a></nav>
</div></header>"""


def footer(base=""):
    return f"""<footer><div class="wrap fw">
<img class="flogo" src="{base}assets/logo.jpg" alt="Estrada y Asociados, inmobiliarios desde 1996" width="120" height="120">
<div><p><b>Estrada y Asociados</b> · L'Hospitalet de Llobregat, desde 1996<br>
{e(AG['dir'])}<br><a href="tel:{AG['tel_raw']}">{AG['tel']}</a> · <a href="tel:{AG['fijo_raw']}">{AG['fijo']}</a> · <a href="mailto:{AG['email']}">{AG['email']}</a><br>
AICAT 1850 · API A10113 · <a href="{AG['web']}">estradayasociados.com</a></p>
{redes()}
<p class="fine">Calculadoras orientativas, sin valor contractual. El precio no incluye impuestos ni gastos de compraventa.</p></div>
</div></footer>"""


def portada(items):
    cards = ""
    for d in items:
        ph = f'<img src="{d["slug"]}/mini.jpg" alt="" loading="lazy">' if d["num_fotos"] else f'<img class="nofoto" src="assets/logo-icono.png" alt="">'
        bits = []
        if d["habitaciones"]: bits.append(f'{d["habitaciones"]} hab.')
        if d["banos"]: bits.append(f'{d["banos"]} baño' + ("s" if d["banos"] > 1 else ""))
        bits.append(f'{d["m2_construidos"]} m²')
        cards += f"""<a class="card" data-t="{'v' if d['residencial'] else 'o'}" href="{d['slug']}/">
<div class="ph">{ph}<span class="tag">{e(d['tipo'])}</span></div>
<div class="bd"><div class="pr">{eur(d['precio'])}</div><h3>{e(d['zona'])}</h3>
<div class="mt">{' · '.join(bits)}</div></div></a>"""
    nv = sum(1 for d in items if d["residencial"])
    return head("Inmuebles en venta · Estrada y Asociados",
                "Viviendas, locales y edificios en venta de Estrada y Asociados en L'Hospitalet de Llobregat, Barcelona y la costa, con calculadora de hipoteca y simulador de compra.", "",
                ) + top("") + f"""
<div class="hero"><div class="wrap"><div class="tagline">Estrada y Asociados · desde 1996</div>
<h1>Inmuebles<br><span class="box">en venta</span></h1>
<p>Fotos, zona, hipoteca y simulador en cada inmueble.</p></div></div>
<main class="wrap">
<div class="filtros"><button class="on" data-f="">Todos · {len(items)}</button><button data-f="v">Viviendas · {nv}</button><button data-f="o">Locales y otros · {len(items)-nv}</button></div>
<div class="grid">{cards}</div>{resenas()}</main>
{footer()}
<script>document.querySelectorAll('.filtros button').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.filtros button').forEach(function(x){{x.classList.toggle('on',x===b)}});var f=b.getAttribute('data-f');document.querySelectorAll('.card').forEach(function(c){{c.style.display=(!f||c.getAttribute('data-t')===f)?'':'none'}})}}}});</script>
</body></html>"""


def ficha(d):
    base = "../"
    n = d["num_fotos"]
    fotos = [f"fotos/{i:02d}.jpg" for i in range(1, n + 1)]
    ng = 5 if n >= 5 else (3 if n >= 3 else min(n, 1))
    gal = ""
    for i in range(ng):
        more = f'<span class="more">Ver las {n} fotos</span>' if (i == ng - 1 and n > 1) else ""
        gal += f'<button type="button" data-foto="{i}" style="background-image:url(\'{fotos[i]}\')" aria-label="Abrir foto {i+1}">{more}</button>'
    galhtml = f'<div class="gal g{ng}">{gal}</div>' if ng else ""
    tiles = "".join(f'<div class="tile">{ic(i)}<b>{e(a)}</b>' + (f'<span>{e(t)}</span>' if t else '') + '</div>' for i, a, t in d["destacados"])
    strip = "".join(f'<button type="button" data-foto="{i}" style="background-image:url(\'{fotos[i]}\')" aria-label="Abrir foto {i+1}"></button>' for i in range(ng, n))
    striphtml = f'<div class="strip" aria-label="Más fotos">{strip}</div>' if n - ng >= 3 else ""
    paras = "".join(f"<p>{e(x)}</p>" for x in d["parrafos"])
    zp = "".join(f'<div class="tile z">{ic(i)}<b>{e(a)}</b><span>{e(t)}</span></div>' for i, a, t in d["zona_puntos"])
    zphtml = f'<div class="tiles">{zp}</div>' if zp else ""
    mapa = "https://maps.google.com/maps?q=" + urllib.parse.quote(d["mapa_q"]) + "&z=15&output=embed"
    data = json.dumps({"ref": d["ref"], "titulo": d["titulo"], "precio": d["precio"], "fotos": fotos, "email": AG["email"]}, ensure_ascii=False)
    h1 = f'{e(d["h1"][0])}<br><span class="box">{e(d["h1"][1])}</span>'
    res = d["residencial"]
    facts = ""
    if d["habitaciones"]: facts += f'<div class="fact">{ic("cama")}<b>{d["habitaciones"]}</b><span>Hab.</span></div>'
    if d["banos"]: facts += f'<div class="fact">{ic("bano")}<b>{d["banos"]}</b><span>Baños</span></div>'
    facts += f'<div class="fact">{ic("m2")}<b>{d["m2_construidos"]}</b><span>m²</span></div>'
    if d["planta"]: facts += f'<div class="fact">{ic("planta")}<b>{e(d["planta"])}</b><span>Planta</span></div>'
    extra = [f'Ref. {e(d["ref"])}']
    if d["m2_utiles"]: extra.append(f'{d["m2_utiles"]} m² útiles')
    extra.append(f'{eur(d["precio"]/d["m2_construidos"])}/m²')
    if d["estado"]: extra.append("Estado: " + e(d["estado"].lower()))
    red = ('<label class="chk"><input id="h_red" type="checkbox"><span>ITP reducido del 5 % (jóvenes hasta 35 años, familias numerosas y otros colectivos, con límite de renta)</span></label>'
           if res else '<input id="h_red" type="checkbox" hidden>')
    nota_h = "Cálculo orientativo. Te buscamos la hipoteca real sin coste." if res else "Cálculo orientativo con ITP. Según la operación, este inmueble puede tributar por IVA en lugar de ITP; te lo confirmamos."
    sim = f"""<section id="simulador" class="calc"><h2>Vendo y <span class="box">compro este</span></h2>
<div class="cg"><div>
<div class="fld"><label for="v_venta">Vendo mi piso por (€)</label><input id="v_venta" type="number" inputmode="numeric" step="1000" min="0" value="220000"></div>
<div class="fld"><label for="v_hip">Hipoteca que me queda (€)</label><input id="v_hip" type="number" inputmode="numeric" step="1000" min="0" value="40000"></div>
<div class="fld"><label for="v_ahorro">Ahorro que aporto (€)</label><input id="v_ahorro" type="number" inputmode="numeric" step="1000" min="0" value="10000"></div>
<details class="adv"><summary>Ajustar gastos, plazo e interés</summary>
<div class="fld"><label for="v_hon">Honorarios de venta (% + IVA)</label><input id="v_hon" type="number" inputmode="decimal" step="0.1" min="0" value="3.5"></div>
<div class="fld"><label for="v_plus">Plusvalía municipal (€)</label><input id="v_plus" type="number" inputmode="numeric" step="100" min="0" value="3000"></div>
<div class="fld"><label for="v_otros">Otros gastos de venta (€)</label><input id="v_otros" type="number" inputmode="numeric" step="100" min="0" value="1000"></div>
<div class="fld"><label for="v_precio">Precio de compra (€)</label><input id="v_precio" type="number" inputmode="numeric" step="1000" min="0"></div>
<div class="fld"><label for="v_gcompra">Gastos de compra sin ITP (€)</label><input id="v_gcompra" type="number" inputmode="numeric" step="100" min="0" value="2500"></div>
<div class="fld"><label for="v_anos">Plazo <output id="v_anos_o"></output></label><input id="v_anos" type="range" min="5" max="35" step="1" value="25"></div>
<div class="fld"><label for="v_tin">Interés anual (%)</label><input id="v_tin" type="number" inputmode="decimal" step="0.05" min="0" value="2.75"></div>
<label class="chk"><input id="v_red" type="checkbox"><span>ITP reducido del 5 % en la compra</span></label>
</details>
</div><div class="res">
<div class="cap" id="v_cap"></div><div class="big" id="v_big"></div>
<div class="cap2">Cómo pagas la compra <b id="v_coste"></b></div>
<div class="barra"><i id="vb_v" class="c1"></i><i id="vb_a" class="c3"></i><i id="vb_h" class="c2"></i></div>
<ul class="leg"><li><i class="c1"></i>Tu venta <b id="v_neto"></b></li><li><i class="c3"></i>Ahorro <b id="v_aho_r"></b></li><li><i class="c2"></i>Hipoteca <b id="v_hipn"></b></li></ul>
<div class="verdict" id="v_ver"></div>
<span hidden><i id="v_hip_r"></i><i id="v_honor"></i><i id="v_pl_r"></i><i id="v_itp"></i><i id="v_disp"></i></span>
</div></div>
<p class="note">Orientativo. No incluye el IRPF de la venta, que puede quedar exento si reinviertes en vivienda habitual.</p></section>""" if res else ""
    jump_sim = '<a href="#simulador">Vendo y compro</a>' if res else ""
    return head(f"{d['titulo']} · {eur(d['precio'])} · Estrada y Asociados", d["entradilla"], base, "fotos/01.jpg" if n else "") + top(base) + f"""
<div class="fhead"><div class="wrap">
<div class="crumb"><a href="{base}">Inmuebles en venta</a> › Ref. {e(d['ref'])}</div>
<h1>{h1}</h1><div class="sub">{e(d['calle'])} · {e(d['ciudad'])}</div>
<div class="facts"><div class="price">{eur(d['precio'])}</div>{facts}</div>
</div></div>
{galhtml}
<nav class="jump"><div class="wrap"><a href="#vivienda">Inmueble</a><a href="#zona">Zona</a><a href="#hipoteca">Hipoteca</a>{jump_sim}<a href="#resenas">Reseñas</a><a href="#visita">Visita</a></div></nav>

<div class="wrap"><div class="cols one"><main>
<section id="vivienda"><h2>{'La <span class="box">vivienda</span>' if res else 'El <span class="box">inmueble</span>'}</h2>
<p class="lead">{e(d['entradilla'])}</p>
<div class="tiles">{tiles}</div>
<details class="more-txt"><summary>Leer la descripción completa</summary><h3 class="dt">{e(d['titulo'])}</h3>{paras}
<p class="ref">{' · '.join(extra)}</p></details>
</section>
</main></div></div>

{striphtml}

<div class="wrap"><div class="cols"><main>

<section id="zona"><h2>La <span class="box">zona</span></h2>
{zphtml}
<iframe class="map" loading="lazy" title="Mapa de la zona" src="{e(mapa)}"></iframe></section>

<section id="hipoteca" class="calc"><h2>Tu <span class="box">hipoteca</span></h2>
<div class="cg"><div>
<div class="fld"><label for="h_precio">Precio (€)</label><input id="h_precio" type="number" inputmode="numeric" step="1000" min="0"></div>
<div class="fld"><label for="h_pct">Financiación <output id="h_pct_o"></output></label><input id="h_pct" type="range" min="50" max="100" step="5" value="{80 if res else 70}"></div>
<div class="fld"><label for="h_anos">Plazo <output id="h_anos_o"></output></label><input id="h_anos" type="range" min="10" max="35" step="1" value="{30 if res else 20}"></div>
<details class="adv"><summary>Ajustar interés y gastos</summary>
<div class="fld"><label for="h_tin">Interés anual (%)</label><input id="h_tin" type="number" inputmode="decimal" step="0.05" min="0" value="2.75"></div>
<div class="fld"><label for="h_otros">Notaría, registro, gestoría, tasación (€)</label><input id="h_otros" type="number" inputmode="numeric" step="100" min="0" value="2500"></div>
{red}
</details>
</div><div class="res">
<div class="cap">Cuota al mes</div><div class="big" id="h_cuota"></div>
<div class="cap2">Ahorro que necesitas <b id="h_total"></b></div>
<div class="barra"><i id="hb_e" class="c1"></i><i id="hb_i" class="c2"></i><i id="hb_o" class="c3"></i></div>
<ul class="leg"><li><i class="c1"></i>Entrada <b id="h_entrada"></b></li><li><i class="c2"></i><span id="h_itp_l">ITP</span> <b id="h_itp"></b></li><li><i class="c3"></i>Gastos <b id="h_otros_r"></b></li></ul>
<div class="rows"><div><span>Hipoteca</span><b id="h_prestamo"></b></div>
<div><span>Ingresos netos orientativos</span><b id="h_ing"></b></div></div>
<span id="h_int" hidden></span>
</div></div>
<p class="note">{nota_h}</p></section>

{sim}

{resenas()}

<section class="cta"><h2>¿Cuánto vale <span class="box">tu piso</span>?</h2>
<a class="btn gold" href="{AG['web']}">Valoración gratuita</a></section>

</main>
<aside class="side" id="visita">
<div class="agent"><img src="{base}assets/robert.jpg" alt="Robert Estrada" width="76" height="76"><div><b>Robert Estrada</b><span>Director · API A10113</span><span>30 años de experiencia</span></div></div>
<h3>Pide una visita</h3>
<div class="tel"><a class="btn dark full" href="tel:{AG['tel_raw']}">Llamar · {AG['tel']}</a>
<a class="btn line full" style="color:#16203a;border-color:#16203a" href="tel:{AG['fijo_raw']}">Oficina · {AG['fijo']}</a></div>
<form id="contacto">
<div class="fld"><label for="c_nombre">Nombre</label><input id="c_nombre" type="text" autocomplete="name" required></div>
<div class="fld"><label for="c_tel">Teléfono</label><input id="c_tel" type="tel" autocomplete="tel" required></div>
<button class="btn gold full" type="submit">Quiero visitarlo</button>
<p class="mini">Se abre tu correo con el mensaje listo para enviar.</p></form>
{redes("redes dark")}
</aside></div></div>

{footer(base)}
<div class="bar"><a class="btn gold" href="tel:{AG['tel_raw']}">Llamar</a><a class="btn line" href="#visita">Pedir visita</a></div>
<div class="lb" id="lb" role="dialog" aria-label="Fotos"><button class="x" id="lbx" aria-label="Cerrar">✕</button><button class="p" id="lbp" aria-label="Anterior">‹</button><img id="lbimg" alt="Foto del inmueble"><button class="n" id="lbn" aria-label="Siguiente">›</button><div class="c" id="lbc"></div></div>
<script>window.INMUEBLE={data};</script><script src="{base}assets/app.js"></script>
</body></html>"""


def main():
    items = json.load(open(os.path.join(ROOT, "_datos", "inmuebles.json"), encoding="utf-8"))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(portada(items))
    for d in items:
        os.makedirs(os.path.join(ROOT, d["slug"]), exist_ok=True)
        open(os.path.join(ROOT, d["slug"], "index.html"), "w", encoding="utf-8").write(ficha(d))
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    with open(os.path.join(ROOT, "_datos", "enlaces.csv"), "w", encoding="utf-8") as f:
        f.write("referencia;tipo;direccion;precio;enlace\n")
        for d in items:
            f.write(f"{d['ref']};{d['tipo']};{d['calle']}, {d['ciudad']};{d['precio']};{SITE}{d['slug']}/\n")
    print("OK", len(items), "inmuebles")


if __name__ == "__main__":
    main()
