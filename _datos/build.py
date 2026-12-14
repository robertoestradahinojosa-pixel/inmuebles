#!/usr/bin/env python3
"""Genera la portada y las fichas a partir de _datos/inmuebles.json.
Uso:  python3 _datos/build.py   (desde la raíz del repositorio)
"""
import json, os, html, urllib.parse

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
<a class="brand" href="{base}index.html">{LOGO}<span><b>ESTRADA &amp; ASOCIADOS</b><small>Inmobiliarios desde 1996</small></span></a>
<nav><a class="btn line hide-s" href="{base}index.html">Inmuebles en venta</a><a class="btn gold" href="tel:{AG['tel_raw']}">Llamar</a></nav>
</div></header>"""


def footer():
    return f"""<footer><div class="wrap">
<p><b>{e(AG['nombre'])}</b> · Agencia inmobiliaria en L'Hospitalet de Llobregat desde 1996<br>
{e(AG['dir'])} · <a href="tel:{AG['tel_raw']}">{AG['tel']}</a> · <a href="tel:{AG['fijo_raw']}">{AG['fijo']}</a> · <a href="mailto:{AG['email']}">{AG['email']}</a><br>
AICAT 1850 · API A10113 · <a href="{AG['web']}">estradayasociados.com</a></p>
<p>Las calculadoras ofrecen estimaciones orientativas, sin valor contractual ni de oferta vinculante. Los importes reales dependen de tu entidad financiera, de tu situación fiscal y de los aranceles de notaría y registro. El precio publicado no incluye impuestos ni gastos de compraventa.</p>
</div></footer>"""


def portada(items):
    cards = ""
    for d in items:
        cards += f"""<a class="card" href="{d['slug']}/index.html">
<div class="ph" style="background-image:url('{d['slug']}/fotos/01.jpg')" role="img" aria-label="{e(d['titulo'])}"></div>
<div class="bd"><div class="pr">{eur(d['precio'])}</div><h3>{e(d['titulo'])}</h3>
<div class="mt">{e(d['zona'])}<br>{d['habitaciones']} hab. · {d['banos']} baños · {d['m2_construidos']} m²</div>
<div class="go">Ver ficha, hipoteca y simulador →</div></div></a>"""
    return head("Inmuebles en venta · Estrada & Asociados",
                "Viviendas en venta de Estrada & Asociados en L'Hospitalet de Llobregat y Barcelona, con calculadora de hipoteca y simulador de compra.", "",
                ) + top("") + f"""
<div class="hero"><div class="wrap"><div class="tagline">Estrada &amp; Asociados · desde 1996</div>
<h1>Inmuebles<br><span class="box">en venta</span></h1>
<p>Cada vivienda con su ficha completa, la información del barrio, la cuota de hipoteca calculada al momento y un simulador para saber si te salen los números vendiendo tu piso actual.</p></div></div>
<main class="wrap"><div class="grid">{cards}</div></main>
{footer()}</body></html>"""


def ficha(d):
    base = "../"
    fotos = [f"fotos/{i:02d}.jpg" for i in range(1, d["num_fotos"] + 1)]
    gal = ""
    for i in range(min(5, len(fotos))):
        more = f'<span class="more">Ver las {len(fotos)} fotos</span>' if i == 4 else ""
        gal += f'<button type="button" data-foto="{i}" style="background-image:url(\'{fotos[i]}\')" aria-label="Abrir foto {i+1}">{more}</button>'
    feats = "".join(f"<li>{e(x)}</li>" for x in d["caracteristicas"])
    paras = "".join(f"<p>{e(x)}</p>" for x in d["parrafos"])
    zp = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in d["zona_puntos"])
    mapa = "https://maps.google.com/maps?q=" + urllib.parse.quote(d["mapa_q"]) + "&z=16&output=embed"
    data = json.dumps({"ref": d["ref"], "titulo": d["titulo"], "precio": d["precio"], "fotos": fotos, "email": AG["email"]}, ensure_ascii=False)
    h1 = f'{e(d["titulo_h1"][0])}<br><span class="box">{e(d["titulo_h1"][1])}</span>'
    return head(f"{d['titulo']} · {eur(d['precio'])} · Estrada & Asociados", d["entradilla"], base, "fotos/01.jpg") + top(base) + f"""
<div class="fhead"><div class="wrap">
<div class="crumb"><a href="{base}index.html">Inmuebles en venta</a> › {e(d['zona'])} › Ref. {e(d['ref'])}</div>
<h1>{h1}</h1><div class="sub">{e(d['titulo'])} · {e(d['zona'])}</div>
<div class="facts"><div class="price">{eur(d['precio'])}</div>
<div class="fact"><b>{d['habitaciones']}</b><span>Habitaciones</span></div>
<div class="fact"><b>{d['banos']}</b><span>Baños</span></div>
<div class="fact"><b>{d['m2_construidos']} m²</b><span>Construidos</span></div>
<div class="fact"><b>{e(d['planta'])}</b><span>Planta</span></div></div>
</div></div>
<div class="gal">{gal}</div>

<div class="wrap"><div class="cols"><main>

<section id="vivienda"><h2>La <span class="box">vivienda</span></h2>
<p class="lead">{e(d['entradilla'])}</p>{paras}
<ul class="feat">{feats}</ul></section>

<section id="datos"><h2>Datos</h2>
<table class="tbl">
<tr><td>Referencia</td><td>{e(d['ref'])}</td></tr>
<tr><td>Tipo</td><td>{e(d['tipo'])}</td></tr>
<tr><td>Precio</td><td>{eur(d['precio'])}</td></tr>
<tr><td>Superficie construida</td><td>{d['m2_construidos']} m²</td></tr>
<tr><td>Superficie útil</td><td>{d['m2_utiles']} m²</td></tr>
<tr><td>Precio por m² construido</td><td>{eur(d['precio']/d['m2_construidos'])}/m²</td></tr>
<tr><td>Habitaciones / baños</td><td>{d['habitaciones']} / {d['banos']}</td></tr>
<tr><td>Planta</td><td>{e(d['planta'])}</td></tr>
<tr><td>Estado de conservación</td><td>{e(d['estado'])}</td></tr>
<tr><td>Ubicación</td><td>{e(d['direccion'])}</td></tr>
</table></section>

<section id="zona"><h2>La <span class="box">zona</span></h2>
<p>{e(d['zona_texto'])}</p><div class="zone">{zp}</div>
<iframe class="map" loading="lazy" title="Mapa de la zona" src="{e(mapa)}"></iframe></section>

<section id="hipoteca" class="calc"><h2>Calcula tu <span class="box">hipoteca</span></h2>
<p class="intro">Cuánto pagarías al mes y cuánto ahorro necesitas para comprar esta vivienda. Cambia cualquier dato.</p>
<div class="cg"><div>
<div class="fld"><label for="h_precio">Precio de la vivienda (€)</label><input id="h_precio" type="number" inputmode="numeric" step="1000" min="0"></div>
<div class="fld"><label for="h_pct">Financiación del banco <output id="h_pct_o"></output></label><input id="h_pct" type="range" min="50" max="100" step="5" value="80"></div>
<div class="fld"><label for="h_anos">Plazo <output id="h_anos_o"></output></label><input id="h_anos" type="range" min="10" max="35" step="1" value="30"></div>
<div class="fld"><label for="h_tin">Tipo de interés anual (%)</label><input id="h_tin" type="number" inputmode="decimal" step="0.05" min="0" value="2.75"></div>
<div class="fld"><label for="h_otros">Notaría, registro, gestoría y tasación (€)</label><input id="h_otros" type="number" inputmode="numeric" step="100" min="0" value="2500"></div>
<label class="chk"><input id="h_red" type="checkbox"><span>Aplico el ITP reducido del 5 % (vivienda habitual de jóvenes hasta 35 años, familias numerosas o monoparentales y otros colectivos, con límite de renta).</span></label>
</div><div class="res">
<div class="cap">Cuota mensual estimada</div><div class="big" id="h_cuota"></div>
<div class="rows">
<div><span>Importe de la hipoteca</span><b id="h_prestamo"></b></div>
<div><span>Entrada</span><b id="h_entrada"></b></div>
<div><span id="h_itp_l">ITP</span><b id="h_itp"></b></div>
<div><span>Notaría, registro, gestoría y tasación</span><b id="h_otros_r"></b></div>
<div class="tot"><span>Ahorro que necesitas</span><b id="h_total"></b></div>
<div><span>Intereses totales del préstamo</span><b id="h_int"></b></div>
<div><span>Ingresos netos orientativos del hogar</span><b id="h_ing"></b></div>
</div>
<p class="note">Los ingresos orientativos parten de la regla habitual de no destinar más del 35 % de los ingresos netos a la cuota. El tipo de interés es un ejemplo: nuestro asesor financiero te busca la oferta real sin coste.</p>
</div></div></section>

<section id="simulador" class="calc"><h2>Vendo mi piso y <span class="box">compro este</span></h2>
<p class="intro">Si para comprar necesitas vender tu vivienda actual, aquí ves cuánto te queda limpio y qué hipoteca te haría falta.</p>
<div class="cg"><div>
<div class="fld"><label for="v_venta">Precio de venta de tu vivienda actual (€)</label><input id="v_venta" type="number" inputmode="numeric" step="1000" min="0" value="220000"></div>
<div class="fld"><label for="v_hip">Hipoteca pendiente de tu vivienda actual (€)</label><input id="v_hip" type="number" inputmode="numeric" step="1000" min="0" value="40000"></div>
<div class="fld"><label for="v_hon">Honorarios de venta (% + IVA)</label><input id="v_hon" type="number" inputmode="decimal" step="0.1" min="0" value="3.5"></div>
<div class="fld"><label for="v_plus">Plusvalía municipal estimada (€)</label><input id="v_plus" type="number" inputmode="numeric" step="100" min="0" value="3000"></div>
<div class="fld"><label for="v_otros">Otros gastos de venta: cancelación de hipoteca, certificados (€)</label><input id="v_otros" type="number" inputmode="numeric" step="100" min="0" value="1000"></div>
<div class="fld"><label for="v_ahorro">Ahorro propio que aportas (€)</label><input id="v_ahorro" type="number" inputmode="numeric" step="1000" min="0" value="10000"></div>
<div class="fld"><label for="v_precio">Precio de la vivienda que compras (€)</label><input id="v_precio" type="number" inputmode="numeric" step="1000" min="0"></div>
<div class="fld"><label for="v_gcompra">Notaría, registro, gestoría y tasación de la compra (€)</label><input id="v_gcompra" type="number" inputmode="numeric" step="100" min="0" value="2500"></div>
<div class="fld"><label for="v_anos">Plazo de la nueva hipoteca <output id="v_anos_o"></output></label><input id="v_anos" type="range" min="5" max="35" step="1" value="25"></div>
<div class="fld"><label for="v_tin">Tipo de interés anual (%)</label><input id="v_tin" type="number" inputmode="decimal" step="0.05" min="0" value="2.75"></div>
<label class="chk"><input id="v_red" type="checkbox"><span>Aplico el ITP reducido del 5 % en la compra.</span></label>
</div><div class="res">
<div class="cap" id="v_cap"></div><div class="big" id="v_big"></div>
<div class="verdict" id="v_ver"></div>
<div class="rows">
<div><span>Hipoteca pendiente que cancelas</span><b id="v_hip_r"></b></div>
<div><span>Honorarios de venta con IVA</span><b id="v_honor"></b></div>
<div><span>Plusvalía y otros gastos de venta</span><b id="v_pl_r"></b></div>
<div class="tot"><span>Te queda limpio de la venta</span><b id="v_neto"></b></div>
<div><span>ITP de la compra</span><b id="v_itp"></b></div>
<div><span>Coste total de la compra</span><b id="v_coste"></b></div>
<div><span>Dinero disponible (venta + ahorro)</span><b id="v_disp"></b></div>
</div>
<p class="note">No incluye el IRPF por la ganancia de la venta. Si reinviertes en tu nueva vivienda habitual puede quedar exento total o parcialmente; te lo calculamos en una valoración gratuita.</p>
</div></div></section>

<section class="cta"><h2>¿Cuánto vale <span class="box">tu piso</span>?</h2>
<p>Para que el simulador sea fiable necesitas el precio real de tu vivienda. Te la valoramos gratis y sin compromiso.</p>
<a class="btn gold" href="{AG['web']}">Pedir valoración gratuita</a></section>

</main>
<aside class="side" id="visita"><h3>Pide una visita</h3>
<p>Ref. {e(d['ref'])} · {eur(d['precio'])}</p>
<div class="tel"><a class="btn dark full" href="tel:{AG['tel_raw']}">Llamar al {AG['tel']}</a>
<a class="btn line full" style="color:#16203a;border-color:#16203a" href="tel:{AG['fijo_raw']}">Oficina {AG['fijo']}</a></div>
<form id="contacto">
<div class="fld"><label for="c_nombre">Nombre</label><input id="c_nombre" type="text" autocomplete="name" required></div>
<div class="fld"><label for="c_tel">Teléfono</label><input id="c_tel" type="tel" autocomplete="tel" required></div>
<div class="fld"><label for="c_msg">Mensaje</label><textarea id="c_msg" rows="3">Me gustaría visitar esta vivienda.</textarea></div>
<button class="btn gold full" type="submit">Enviar solicitud por correo</button>
<p class="mini">Se abrirá tu aplicación de correo con el mensaje ya escrito para {AG['email']}.</p></form>
</aside></div></div>

{footer()}
<div class="bar"><a class="btn gold" href="tel:{AG['tel_raw']}">Llamar</a><a class="btn line" href="#visita">Pedir visita</a></div>
<div class="lb" id="lb" role="dialog" aria-label="Fotos"><button class="x" id="lbx" aria-label="Cerrar">✕</button><button class="p" id="lbp" aria-label="Anterior">‹</button><img id="lbimg" alt="Foto de la vivienda"><button class="n" id="lbn" aria-label="Siguiente">›</button><div class="c" id="lbc"></div></div>
<script>window.INMUEBLE={data};</script><script src="{base}assets/app.js"></script>
</body></html>"""


def main():
    items = json.load(open(os.path.join(ROOT, "_datos", "inmuebles.json"), encoding="utf-8"))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(portada(items))
    for d in items:
        os.makedirs(os.path.join(ROOT, d["slug"]), exist_ok=True)
        open(os.path.join(ROOT, d["slug"], "index.html"), "w", encoding="utf-8").write(ficha(d))
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    print("OK", len(items), "inmuebles")


if __name__ == "__main__":
    main()
