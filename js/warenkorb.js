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

/* Fahrbahnlinie zieht beim Scrollen mit (Nicolas 2026-11-29) */
  (function () { var p = document.getElementById('fahrbahn-pfad'); if (!p || matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('ruhig')) return;
    var l = p.getTotalLength(); p.style.strokeDasharray = '70 52'; var an = false;
    function z() { an = false; var max = Math.max(1, document.documentElement.scrollHeight - innerHeight); p.style.strokeDashoffset = String(-scrollY * 0.6); p.parentNode.style.transform = 'translateY(' + (-(scrollY / max) * 18) + 'vh)'; }
    addEventListener('scroll', function () { if (!an) { an = true; requestAnimationFrame(z); } }, { passive: true }); z(); })();
