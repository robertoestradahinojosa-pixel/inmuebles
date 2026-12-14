/* Estrada & Asociados — ficha de inmueble: galería, hipoteca, simulador vendo+compro, contacto */
(function () {
  var D = window.INMUEBLE || {};
  var $ = function (id) { return document.getElementById(id); };
  var eur = function (n) { n = Math.round(n) || 0; return (n < 0 ? '-' : '') + String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' €'; };
  var num = function (id) { var v = parseFloat(String($(id).value).replace(',', '.')); return isFinite(v) ? v : 0; };

  /* ITP Catalunya (vivienda de segunda mano): tarifa por tramos vigente desde 27-6-2025 */
  function itp(precio, reducido) {
    if (reducido) return precio * 0.05;
    var tramos = [[600000, 0.10], [900000, 0.11], [1500000, 0.12], [Infinity, 0.13]];
    var cuota = 0, prev = 0;
    for (var i = 0; i < tramos.length; i++) {
      var top = tramos[i][0], t = tramos[i][1];
      if (precio > prev) cuota += (Math.min(precio, top) - prev) * t;
      prev = top;
    }
    return cuota;
  }
  function cuota(capital, tin, anos) {
    if (capital <= 0) return 0;
    var n = anos * 12, r = tin / 100 / 12;
    return r === 0 ? capital / n : capital * r / (1 - Math.pow(1 + r, -n));
  }
  window.EA_CALC = { itp: itp, cuota: cuota };

  /* ---------- Hipoteca ---------- */
  function hipoteca() {
    var precio = num('h_precio'), pct = num('h_pct'), anos = num('h_anos'), tin = num('h_tin');
    var otros = num('h_otros'), red = $('h_red').checked;
    $('h_pct_o').textContent = pct + ' %';
    $('h_anos_o').textContent = anos + ' años';
    var prestamo = precio * pct / 100, entrada = precio - prestamo;
    var imp = itp(precio, red), c = cuota(prestamo, tin, anos);
    $('h_cuota').textContent = eur(c);
    $('h_prestamo').textContent = eur(prestamo);
    $('h_entrada').textContent = eur(entrada);
    $('h_itp_l').textContent = red ? 'ITP (tipo reducido 5 %)' : 'ITP (' + (precio > 600000 ? 'tarifa por tramos' : '10 %') + ')';
    $('h_itp').textContent = eur(imp);
    $('h_otros_r').textContent = eur(otros);
    $('h_total').textContent = eur(entrada + imp + otros);
    $('h_int').textContent = eur(c * anos * 12 - prestamo);
    $('h_ing').textContent = eur(c / 0.35);
    var tot = entrada + imp + otros || 1;
    $('hb_e').style.width = entrada / tot * 100 + '%'; $('hb_i').style.width = imp / tot * 100 + '%'; $('hb_o').style.width = otros / tot * 100 + '%';
  }

  /* ---------- Vendo y compro ---------- */
  function vendo() {
    var venta = num('v_venta'), hip = num('v_hip'), hon = num('v_hon'), plus = num('v_plus'), otros = num('v_otros');
    var precio = num('v_precio'), ahorro = num('v_ahorro'), anos = num('v_anos'), tin = num('v_tin');
    var gcompra = num('v_gcompra'), red = $('v_red').checked;
    $('v_anos_o').textContent = anos + ' años';
    var honor = venta * hon / 100 * 1.21;
    var neto = venta - hip - honor - plus - otros;
    var imp = itp(precio, red);
    var coste = precio + imp + gcompra;
    var necesita = coste - neto - ahorro;
    var c = cuota(Math.max(necesita, 0), tin, anos);
    $('v_honor').textContent = '− ' + eur(honor);
    $('v_hip_r').textContent = '− ' + eur(hip);
    $('v_pl_r').textContent = '− ' + eur(plus + otros);
    $('v_neto').textContent = eur(neto);
    $('v_coste').textContent = eur(coste);
    $('v_itp').textContent = eur(imp);
    $('v_disp').textContent = eur(neto + ahorro);
    var hipn = Math.max(necesita, 0), usaVenta = Math.max(Math.min(neto, coste), 0), usaAho = Math.max(Math.min(ahorro, coste - usaVenta), 0);
    $('v_aho_r').textContent = eur(usaAho); $('v_hipn').textContent = eur(hipn);
    var ct = coste || 1;
    $('vb_v').style.width = usaVenta / ct * 100 + '%'; $('vb_a').style.width = usaAho / ct * 100 + '%'; $('vb_h').style.width = hipn / ct * 100 + '%';
    var big = $('v_big'), cap = $('v_cap'), ver = $('v_ver');
    if (necesita <= 0) {
      big.textContent = eur(-necesita); cap.textContent = 'Te sobra, sin hipoteca';
      ver.textContent = 'Compras sin pedir hipoteca.';
    } else {
      big.textContent = eur(c); cap.textContent = 'Nueva cuota al mes';
      var ltv = necesita / precio * 100;
      ver.textContent = 'Hipoteca del ' + ltv.toFixed(0) + ' % del precio. ' + (ltv <= 80 ? 'Dentro de lo que financian los bancos.' : 'Supera el 80 % habitual: háblalo con nuestro asesor.');
    }
  }

  function bind(ids, fn) { ids.forEach(function (id) { var e = $(id); if (e) { e.addEventListener('input', fn); e.addEventListener('change', fn); } }); }
  if ($('h_precio')) {
    $('h_precio').value = D.precio; if ($('v_precio')) $('v_precio').value = D.precio;
    bind(['h_precio', 'h_pct', 'h_anos', 'h_tin', 'h_otros', 'h_red'], hipoteca);
    bind(['v_venta', 'v_hip', 'v_hon', 'v_plus', 'v_otros', 'v_precio', 'v_ahorro', 'v_anos', 'v_tin', 'v_gcompra', 'v_red'], vendo);
    hipoteca(); if ($('v_precio')) vendo();
  }

  /* ---------- Galería ---------- */
  var fotos = D.fotos || [], i = 0, lb = $('lb');
  function show(k) { i = (k + fotos.length) % fotos.length; $('lbimg').src = fotos[i]; $('lbc').textContent = (i + 1) + ' / ' + fotos.length; }
  if (lb && fotos.length) {
    document.querySelectorAll('[data-foto]').forEach(function (b) {
      b.addEventListener('click', function () { show(+b.getAttribute('data-foto')); lb.classList.add('on'); });
    });
    $('lbx').onclick = function () { lb.classList.remove('on'); };
    $('lbp').onclick = function () { show(i - 1); };
    $('lbn').onclick = function () { show(i + 1); };
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.classList.remove('on'); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('on')) return;
      if (e.key === 'Escape') lb.classList.remove('on');
      if (e.key === 'ArrowLeft') show(i - 1);
      if (e.key === 'ArrowRight') show(i + 1);
    });
    var x0 = null;
    lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) show(i + (d < 0 ? 1 : -1)); x0 = null; });
  }

  /* ---------- Contacto: abre el correo del visitante con los datos ya escritos ---------- */
  var f = $('contacto');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var body = 'Hola, me interesa el inmueble ref. ' + D.ref + ' (' + D.titulo + ', ' + eur(D.precio) + ').\n\n' +
      'Nombre: ' + $('c_nombre').value + '\nTeléfono: ' + $('c_tel').value + '\n\n' + 'Me gustaría visitar esta vivienda.\n\n' + location.href;
    location.href = 'mailto:' + D.email + '?subject=' + encodeURIComponent('Solicitud de visita · ref. ' + D.ref) + '&body=' + encodeURIComponent(body);
  });
})();
