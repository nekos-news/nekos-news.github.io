/* Warenkorb zum Ausprobieren (2026-11-29, Wunsch Nicolas): Produkte reinlegen, Menge/Größe ändern, Korb ansehen.
   Bestellen geht noch nicht (Zahlungsweg offen). Inhalt bleibt nur auf dem Gerät (localStorage). */
(function () {
  var wagen = document.querySelector('.wagen'); if (!wagen) return;
  document.body.appendChild(wagen);  /* aus .wrap lösen, sonst liegt der Verlauf unten darüber */
  var KEY = 'mz-korb', korb = [];
  try { korb = JSON.parse(localStorage.getItem('mz-korb') || '[]') || []; } catch (e) { korb = []; }
  function sichern() { try { localStorage.setItem(KEY, JSON.stringify(korb)); } catch (e) {} }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var anzahl = wagen.querySelector('.anzahl');
  function zaehlen() { var n = korb.reduce(function (s, x) { return s + x.menge; }, 0); anzahl.textContent = n; wagen.classList.toggle('voll', n > 0); }
  /* Knöpfe an den Produkten */
  document.querySelectorAll('.produkt[data-name]').forEach(function (art) {
    var knopf = art.querySelector('.in-korb'), groessen = art.querySelector('.groessen');
    if (groessen) groessen.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return;
      groessen.querySelectorAll('button').forEach(function (y) { y.setAttribute('aria-pressed', y === b); }); });
    knopf.addEventListener('click', function () {
      var g = groessen ? groessen.querySelector('[aria-pressed="true"]') : null;
      if (groessen && !g) { groessen.classList.remove('wackel'); void groessen.offsetWidth; groessen.classList.add('wackel'); return; }
      var id = art.id + (g ? '-' + g.textContent : ''), da = korb.filter(function (x) { return x.id === id; })[0];
      if (da) da.menge++; else korb.push({ id: id, name: art.dataset.name, art: art.dataset.art, groesse: g ? g.textContent : '', bild: art.dataset.bild || '', menge: 1 });
      sichern(); zaehlen(); knopf.textContent = 'Im Korb ✓'; knopf.classList.add('drin');
      wagen.classList.remove('hopst'); void wagen.offsetWidth; wagen.classList.add('hopst');
      setTimeout(function () { knopf.textContent = 'In den Warenkorb'; knopf.classList.remove('drin'); }, 1400);
    });
  });
  /* Korb-Blatt */
  var grund = document.createElement('div'); grund.className = 'korb-grund'; grund.hidden = true;
  grund.innerHTML = '<aside class="papier korb-blatt" role="dialog" aria-modal="true" aria-label="Warenkorb"><button type="button" class="korb-zu" aria-label="Schließen">✕</button><h3>Dein Warenkorb</h3><div class="korb-liste"></div>' +
    '<button type="button" class="korb-kasse" disabled>Zur Kasse</button><p class="korb-hinweis">Bestellen geht noch nicht: Der Shop ist im Aufbau. Was du hier reinlegst, bleibt nur auf deinem Gerät.</p></aside>';
  document.body.appendChild(grund);
  var liste = grund.querySelector('.korb-liste');
  function malen() {
    if (!korb.length) { liste.innerHTML = '<p class="korb-leer">Noch leer. Leg was rein!</p>'; return; }
    liste.innerHTML = korb.map(function (x, i) {
      return '<div class="korb-zeile">' + (x.bild ? '<img src="' + esc(x.bild) + '" alt="">' : '') + '<span class="kz-name"><b>' + esc(x.name) + '</b><small>' + esc(x.art) + (x.groesse ? ' · Größe ' + esc(x.groesse) : '') + '</small></span>' +
        '<span class="kz-menge"><button type="button" data-i="' + i + '" data-d="-1" aria-label="weniger">−</button><b>' + x.menge + '</b><button type="button" data-i="' + i + '" data-d="1" aria-label="mehr">+</button></span></div>'; }).join('') +
      '<p class="korb-summe">Preise folgen</p>';
  }
  liste.addEventListener('click', function (e) { var b = e.target.closest('button[data-i]'); if (!b) return; var x = korb[+b.dataset.i]; x.menge += +b.dataset.d;
    if (x.menge <= 0) korb.splice(+b.dataset.i, 1); sichern(); zaehlen(); malen(); });
  function auf() { malen(); grund.hidden = false; document.documentElement.classList.add('info-offen'); grund.querySelector('.korb-zu').focus(); }
  function zu() { grund.hidden = true; document.documentElement.classList.remove('info-offen'); wagen.focus(); }
  wagen.addEventListener('click', auf);
  grund.addEventListener('click', function (e) { if (e.target === grund || e.target.closest('.korb-zu')) zu(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !grund.hidden) zu(); });
  zaehlen();
})();
/* Galerie-Punkte (Hoodie-Bilder, 2026-11-29) */
(function () {
  document.querySelectorAll('.galerie').forEach(function (g) {
    var punkte = g.nextElementSibling && g.nextElementSibling.classList.contains('galerie-punkte') ? g.nextElementSibling.children : [];
    function zeig() { var i = Math.round(g.scrollLeft / Math.max(1, g.clientWidth)); for (var k = 0; k < punkte.length; k++) punkte[k].classList.toggle('an', k === i); }
    g.addEventListener('scroll', function () { requestAnimationFrame(zeig); }, { passive: true }); zeig();
  });
})();

/* Bilder antippen: groß öffnen, nochmal tippen = hineinzoomen, Pfeile/Wischen zum Blättern (Nicolas 2026-11-29) */
(function () {
  var bilder = Array.prototype.slice.call(document.querySelectorAll('img.zoombar')); if (!bilder.length) return;
  var g = document.createElement('div'); g.className = 'zoom-grund'; g.hidden = true; g.setAttribute('role', 'dialog'); g.setAttribute('aria-label', 'Bild groß');
  g.innerHTML = '<div class="zoom-flaeche"><img alt=""></div><button type="button" class="zoom-zu" aria-label="Schließen">✕</button><button type="button" class="zoom-pfeil l" aria-label="Vorheriges Bild">‹</button><button type="button" class="zoom-pfeil r" aria-label="Nächstes Bild">›</button><p class="zoom-tipp">Tippen zum Zoomen</p>';
  document.body.appendChild(g);
  var fl = g.querySelector('.zoom-flaeche'), im = fl.querySelector('img'), i = 0, x0 = null;
  function zeig(n) { i = (n + bilder.length) % bilder.length; fl.classList.remove('gross'); im.src = bilder[i].currentSrc || bilder[i].src; im.alt = bilder[i].alt; }
  function auf(n) { zeig(n); g.hidden = false; document.documentElement.classList.add('info-offen'); }
  function zu() { g.hidden = true; document.documentElement.classList.remove('info-offen'); }
  bilder.forEach(function (b, n) { b.addEventListener('click', function () { auf(n); }); });
  im.addEventListener('click', function (e) { e.stopPropagation(); var r = im.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
    var gross = fl.classList.toggle('gross'); if (gross) requestAnimationFrame(function () { fl.scrollLeft = px * im.offsetWidth - innerWidth / 2; fl.scrollTop = py * im.offsetHeight - innerHeight / 2; }); });
  g.querySelector('.zoom-zu').addEventListener('click', zu);
  g.querySelector('.l').addEventListener('click', function () { zeig(i - 1); });
  g.querySelector('.r').addEventListener('click', function () { zeig(i + 1); });
  fl.addEventListener('click', function (e) { if (e.target === fl) zu(); });
  fl.addEventListener('touchstart', function (e) { x0 = fl.classList.contains('gross') || e.touches.length > 1 ? null : e.touches[0].clientX; }, { passive: true });
  fl.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 50) zeig(i + (d < 0 ? 1 : -1)); x0 = null; });
  document.addEventListener('keydown', function (e) { if (g.hidden) return; if (e.key === 'Escape') zu(); if (e.key === 'ArrowLeft') zeig(i - 1); if (e.key === 'ArrowRight') zeig(i + 1); });
})();
/* Zipper 2 (Nicolas 2026-11-29): randlos; ziehen öffnet V-förmig; ab 60 % (oder Antippen) ganz auf, dann fallen Fotos und Text herunter.
   Vorher endet die Seite am Zipper. Einmal geöffnet bleibt es in dieser Sitzung offen. */
(function () {
  var z = document.querySelector('.zipper'), hinter = document.getElementById('hinter-zip'); if (!z || !hinter) return;
  var band = z.querySelector('.zip-band'), zug = z.querySelector('.zip-zug'), ziehen = false, start = 0, x0 = 0, x = 0, fertig = false;
  function breite() { return band.clientWidth; }
  function setze(v) { x = Math.max(0, Math.min(breite(), v)); var w = x > 4 ? Math.min(14, Math.atan2(30, x) * 180 / Math.PI) : 0;
    band.style.setProperty('--x', x + 'px'); band.style.setProperty('--w', w + 'deg'); band.style.setProperty('--g', (x * Math.tan(w * Math.PI / 180)) + 'px'); }
  function oeffnen(weich) { if (fertig) return; fertig = true; zug.setAttribute('aria-expanded', 'true'); zug.blur();
    var ziel = breite() - 24, t0 = null, von = x;
    function lauf(ts) { if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 380); setze(von + (ziel - von) * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(lauf); else fallen(); }
    if (weich) requestAnimationFrame(lauf); else { setze(ziel); fallen(); }
  }
  function fallen() { for (var e = z; e; e = e.parentElement) if (e.scrollLeft) e.scrollLeft = 0;  /* Fokus auf dem Zipper hatte die Seite seitlich verschoben */
    z.classList.add('offen'); hinter.classList.add('da'); document.body.classList.add('zip-auf');
    var innen = hinter.querySelector('.hinter-innen'); hinter.style.setProperty('--h', (innen.scrollHeight + 40) + 'px');
    requestAnimationFrame(function () { requestAnimationFrame(function () { hinter.classList.add('auf'); }); });
    innen.addEventListener('transitionend', function f() { innen.style.maxHeight = 'none'; innen.removeEventListener('transitionend', f); }); }
  zug.style.left = ''; setze(30);
  zug.addEventListener('pointerdown', function (e) { if (fertig) return; ziehen = true; start = e.clientX; x0 = x; zug.setPointerCapture(e.pointerId); e.preventDefault(); });
  zug.addEventListener('pointermove', function (e) { if (!ziehen) return; setze(x0 + e.clientX - start); });
  zug.addEventListener('pointerup', function (e) { if (!ziehen) return; ziehen = false; var bewegt = Math.abs(e.clientX - start) > 6;
    if (!bewegt || x / breite() > 0.6) oeffnen(true); else { var von = x, t0 = null; requestAnimationFrame(function zur(ts) { if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 300); setze(von + (30 - von) * p); if (p < 1) requestAnimationFrame(zur); }); } });
  zug.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); oeffnen(true); } });
  /* Immer zu beim Laden (Nicolas 2026-11-29: Zipper fehlte, weil er in der Sitzung schon offen war) */
  if (/^#(sticker|pins|kratzer|lifestyle)$/.test(location.hash)) oeffnen(false);
})();
