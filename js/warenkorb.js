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
      if (groessen && groessen.hidden) g = null;
      if (groessen && !groessen.hidden && !g) { groessen.classList.remove('wackel'); void groessen.offsetWidth; groessen.classList.add('wackel'); return; }
      var id = (art.dataset.produkt || art.id) + (g ? '-' + g.textContent : ''), da = korb.filter(function (x) { return x.id === id; })[0];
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
    function zeig() { return; var i = 0; for (var k = 0; k < punkte.length; k++) punkte[k].classList.toggle('an', k === i); }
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
  /* delegiert, damit auch nachgeladene Produktbilder zoomen (2026-11-30) */
  document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('img.zoombar'); if (!b || g.contains(b)) return; bilder = Array.prototype.slice.call(document.querySelectorAll('img.zoombar')); auf(bilder.indexOf(b)); });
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
/* Zipper 3 (Nicolas 2026-11-29): Tasche über die ganze Breite, V-Öffnung hinter dem Zug, leises Ratsch-Geräusch beim Ziehen */
(function () {
  var z = document.getElementById('zipper'), hinter = document.getElementById('hinter-zip'); if (!z || !hinter) return;
  var t = z.querySelector('.tasche'), zug = z.querySelector('.zip-zug'), ziehen = false, start = 0, x0 = 0, x = 0, fertig = false, weg = 0;
  var START = Math.max(56, Math.round(innerWidth * 0.16)), ac = null;  /* nicht am Rand, sonst greift auf dem iPhone die Zurück-Wischgeste */
  /* Seitenbreite in CSS-Pixeln (am Desktop ist die Seite gezoomt, dann stimmt 100vw nicht) */
  function vb() { var zm = parseFloat(getComputedStyle(document.documentElement).zoom) || 1; document.documentElement.style.setProperty('--vb', (document.documentElement.clientWidth / zm) + 'px'); }
  vb(); addEventListener('resize', vb);
  function ton() { if (document.documentElement.classList.contains('ruhig')) return;
    try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === 'suspended') ac.resume(); if (!(ac.sampleRate > 0)) return;
      var n = Math.floor(ac.sampleRate * 0.012), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0);
      for (var i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 3);
      var s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = b; f.type = 'bandpass'; f.frequency.value = 2600 + Math.random() * 1800; f.Q.value = 1.4;
      g.gain.value = 0.05 + Math.random() * 0.03; s.connect(f); f.connect(g); g.connect(ac.destination); s.start(); } catch (e) {} }
  function setze(v) { var alt = x; x = Math.max(START, Math.min(t.clientWidth - 26, v)); var o = x - START, d = Math.min(o * 0.32, t.clientHeight * 0.55);
    t.style.setProperty('--x', x + 'px'); t.style.setProperty('--d', d + 'px'); t.style.setProperty('--l', Math.hypot(x, d) + 'px'); t.style.setProperty('--a', (Math.atan2(d, x) * 180 / Math.PI) + 'deg');
    weg += Math.abs(x - alt); while (weg > 7) { weg -= 7; ton(); } }
  /* Pendel: der Anhänger schwingt nach, wenn man schnell zieht (Nicolas 2026-11-29) */
  var img = zug.querySelector('img.lasche') || zug.querySelector('img'), w = 0, wv = 0, ziel = 0, lx = null, lt = 0, schwingt = false;
  function schwung(vx) { ziel = Math.max(-38, Math.min(38, -vx * 22)); if (!schwingt) { schwingt = true; requestAnimationFrame(pendel); } }
  function pendel() { ziel *= 0.86; var a = -0.09 * (w - ziel) - 0.12 * wv; wv += a; w += wv; img.style.transform = 'rotate(' + w.toFixed(2) + 'deg)';
    if (Math.abs(w) < 0.05 && Math.abs(wv) < 0.05 && Math.abs(ziel) < 0.05) { schwingt = false; w = wv = 0; img.style.transform = ''; return; } requestAnimationFrame(pendel); }
  function bewegung(cx) { var now = performance.now(); if (lx !== null && now > lt) schwung((cx - lx) / (now - lt)); lx = cx; lt = now; }
  function oeffnen() { if (fertig) return; fertig = true; zug.setAttribute('aria-expanded', 'true');
    var ziel = t.clientWidth - 26, von = x, t0 = null;
    (function lauf(ts) { if (!ts) return requestAnimationFrame(lauf); if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 420); setze(von + (ziel - von) * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(lauf); else auf(); })();
  }
  function auf() { schwung(1.4); z.classList.add('offen'); document.body.classList.add('zip-auf');
    setTimeout(function () { z.classList.add('fertig'); hinter.classList.add('da'); }, 750); }
  setze(START); weg = 0;
  zug.addEventListener('pointerdown', function (e) { ziehen = true; lx = null; z.classList.add('ziehen'); start = e.clientX; x0 = x; zug.setPointerCapture(e.pointerId); e.preventDefault(); });
  zug.addEventListener('pointermove', function (e) { if (!ziehen) return; var alt = x; setze(x0 + e.clientX - start); if (x !== alt) bewegung(e.clientX); });
  function los(e) { if (!ziehen) return; ziehen = false; z.classList.remove('ziehen'); var bewegt = Math.abs(e.clientX - start) > 6; if (fertig) return;
    if (!bewegt || x / t.clientWidth > 0.55) oeffnen(); else { var von = x, t0 = null; (function zur(ts) { if (!ts) return requestAnimationFrame(zur); if (!t0) t0 = ts; var p = Math.min(1, (ts - t0) / 300); setze(von + (START - von) * p); if (p < 1) requestAnimationFrame(zur); })(); } }
  zug.addEventListener('pointerup', los); zug.addEventListener('pointercancel', los);
  zug.addEventListener('focus', function () { zug.blur(); });  /* kein Springen durch Fokus-Scrollen */
  zug.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); oeffnen(); } });
  addEventListener('resize', function () { if (!fertig) setze(x); });
  if (/^#(sticker|pins|kratzer|lifestyle)$/.test(location.hash)) { fertig = true; setze(t.clientWidth - 26); z.classList.add('offen', 'fertig'); hinter.classList.add('da'); document.body.classList.add('zip-auf');
    setTimeout(function () { var z2 = document.getElementById(location.hash.slice(1)); if (z2) z2.scrollIntoView({ block: 'center' }); }, 300); }  /* Bugfix 2026-11-30: Anker zeigen */
})();
/* Galerie am Desktop: Pfeile und mit der Maus ziehen (Nicolas 2026-11-29) */
(function () {
  document.querySelectorAll('.tasche-inhalt .galerie').forEach(function (g) {
    var box = g.parentElement, l = document.createElement('button'), r = document.createElement('button');
    l.type = r.type = 'button'; l.className = 'gal-pfeil l'; r.className = 'gal-pfeil r'; l.textContent = '‹'; r.textContent = '›'; l.setAttribute('aria-label', 'Vorheriges Bild'); r.setAttribute('aria-label', 'Nächstes Bild');
    box.appendChild(l); box.appendChild(r);
    function schritt() { var b = g.querySelector('img'); return b ? b.getBoundingClientRect().width + 10 : g.clientWidth * 0.8; }
    function stand() { l.disabled = g.scrollLeft < 5; r.disabled = g.scrollLeft > g.scrollWidth - g.clientWidth - 5; }
    function mitten() { var bs = g.querySelectorAll('img'), p0 = parseFloat(getComputedStyle(g).paddingLeft) || 0, o0 = bs.length ? bs[0].offsetLeft : 0; return Array.prototype.map.call(bs, function (im) { return im.offsetLeft - o0 + p0 + im.offsetWidth / 2 - g.clientWidth / 2; }); }
    function geh(d) { var m = mitten(), jetzt = 0, bd = 1e9; m.forEach(function (x, i) { if (Math.abs(x - g.scrollLeft) < bd) { bd = Math.abs(x - g.scrollLeft); jetzt = i; } }); var z = Math.max(0, Math.min(m.length - 1, jetzt + d)); g.scrollTo({ left: m[z], behavior: 'smooth' }); }
    l.addEventListener('click', function () { geh(-1); });
    r.addEventListener('click', function () { geh(1); });
    g.addEventListener('scroll', function () { requestAnimationFrame(stand); }, { passive: true }); addEventListener('resize', stand); setTimeout(stand, 300);
    var x0 = null, s0 = 0, bewegt = false;
    g.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; x0 = e.clientX; s0 = g.scrollLeft; bewegt = false; });
    addEventListener('pointermove', function (e) { if (x0 === null) return; var d = e.clientX - x0; if (Math.abs(d) > 5) { bewegt = true; g.classList.add('zieht'); } if (bewegt) g.scrollLeft = s0 - d; });
    addEventListener('pointerup', function () { if (x0 === null) return; x0 = null; if (bewegt) { g.classList.remove('zieht'); geh(0); } });
    g.addEventListener('click', function (e) { if (bewegt) { e.stopPropagation(); e.preventDefault(); bewegt = false; } }, true);
  });
})();
/* Weitere Produkte aus Drop 01: Kachel antippen = Produkt kommt nach vorne (Nicolas 2026-11-30) */
(function () {
  var dat = document.getElementById('produkte-daten'), art = document.getElementById('hoodie'); if (!dat || !art) return;
  var P = JSON.parse(dat.textContent), gal = art.querySelector('.galerie'), punkte = art.querySelector('.galerie-punkte'), kicker = art.querySelector('.produkt-kopf .kicker');
  var story = art.querySelector('.story'), gr = art.querySelector('.groessen'), grT = art.querySelector('.groessen-tabelle'), info = art.querySelector('.bald-info');
  var urspr = { gal: gal.innerHTML, punkte: punkte.innerHTML, kicker: kicker.textContent, story: story.innerHTML, info: info.innerHTML };
  function e(t) { return String(t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function zeig(id, scroll) {
    var x = P.filter(function (p) { return p.id === id; })[0]; if (!x) return;
    document.querySelectorAll('.produkt-kacheln .kachel').forEach(function (k) { k.classList.toggle('an', k.dataset.produkt === id); });
    if (id === 'hoodie') { gal.innerHTML = urspr.gal; punkte.innerHTML = urspr.punkte; kicker.textContent = urspr.kicker; story.innerHTML = urspr.story; info.innerHTML = urspr.info; }
    else {
      gal.innerHTML = x.bilder.map(function (b, i) { return '<img class="zoombar" src="' + e(b[0]) + '" alt="' + e(b[1]) + '" loading="' + (i < 2 ? 'eager' : 'lazy') + '">'; }).join('');
      punkte.innerHTML = x.bilder.map(function () { return '<i></i>'; }).join(''); kicker.textContent = x.kicker; story.textContent = x.story;
      info.innerHTML = '<b>Noch nicht bestellbar.</b> Leg es schon mal in den Warenkorb, Preis und Start kommen bald.';
    }
    gal.scrollLeft = 0; if (punkte.children[0]) punkte.children[0].classList.add('an');
    gr.hidden = !x.groessen; if (grT) grT.hidden = !x.groessen; gr.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', 'false'); });
    art.dataset.art = x.art; art.dataset.bild = id === 'hoodie' ? 'bilder/shop/hoodie/back.jpg' : x.bilder[x.bilder.length > 1 ? 1 : 0][0]; art.dataset.produkt = id;
    if (scroll) { var y = art.querySelector('.produkt-kopf').getBoundingClientRect().top + scrollY - 100; scrollTo({ top: y, behavior: 'smooth' }); }
  }
  document.addEventListener('click', function (ev) { var k = ev.target.closest('.produkt-kacheln .kachel'); if (k) zeig(k.dataset.produkt, true); });
})();

/* Querformat-Fotos nicht breiter als der Bildschirm (Nicolas 2026-11-30: Fotos mittig) */
(function () {
  function pruef(im) { if (im.naturalWidth > im.naturalHeight * 1.05) im.classList.add('quer'); }
  document.addEventListener('load', function (e) { var t = e.target; if (t.tagName === 'IMG' && t.closest('.galerie')) pruef(t); }, true);
  document.querySelectorAll('.galerie img').forEach(function (im) { if (im.complete) pruef(im); });
})();
/* Punkte: das Bild, das am nächsten an der Mitte steht */
(function () {
  document.querySelectorAll('.galerie').forEach(function (g) {
    g.addEventListener('scroll', function () { requestAnimationFrame(function () {
      var p = g.nextElementSibling; if (!p || !p.classList.contains('galerie-punkte')) return;
      var m = g.getBoundingClientRect().left + g.clientWidth / 2, best = 0, bd = 1e9;
      g.querySelectorAll('img').forEach(function (im, i) { var r = im.getBoundingClientRect(), d = Math.abs(r.left + r.width / 2 - m); if (d < bd) { bd = d; best = i; } });
      for (var k = 0; k < p.children.length; k++) p.children[k].classList.toggle('an', k === best);
    }); }, { passive: true });
  });
})();
