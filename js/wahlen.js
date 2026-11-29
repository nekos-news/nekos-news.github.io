/* Wahlen-Seite (Wunsch Nicolas 2026-11-29): Bundestag als Halbkreis, Länder als Kachel-Karte, Parteien antippbar.
   Daten: /daten/wahlen.json (recherchiert mit Quellen, Stand steht in der Datei). */
(function () {
  var wurzel = document.getElementById('wahlen'); if (!wurzel) return;
  var FARBE = { 'CDU/CSU': '#2b2b2b', 'CDU': '#2b2b2b', 'CSU': '#0f6fb4', 'SPD': '#d2232a', 'AfD': '#1d9bd7', 'Grüne': '#3f8f2f', 'Linke': '#b8336a',
    'BSW': '#7a2a5c', 'FDP': '#e9c400', 'Freie Wähler': '#e8891c', 'SSW': '#1f3f8a', 'Thüringen.Gerecht': '#9b5a86', 'fraktionslos': '#9a948b', 'Sonstige': '#b9b2a6' };
  var LINKS_RECHTS = ['Linke', 'BSW', 'Thüringen.Gerecht', 'SSW', 'Grüne', 'SPD', 'FDP', 'Freie Wähler', 'CDU/CSU', 'CDU', 'CSU', 'AfD', 'fraktionslos'];
  var KACHEL = { SH: [2, 0], HB: [1, 1], HH: [2, 1], MV: [3, 1], NW: [0, 2], NI: [1, 2], ST: [2, 2], BE: [3, 2], BB: [4, 2], RP: [0, 3], HE: [1, 3], TH: [2, 3], SN: [3, 3], SL: [0, 4], BW: [1, 4], BY: [2, 4] };
  function f(p) { return FARBE[p] || FARBE.Sonstige; }
  function hell(p) { return ['FDP', 'Freie Wähler', 'Sonstige', 'fraktionslos'].indexOf(p) >= 0; }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function zahl(x) { return x == null ? '–' : String(Math.round(x * 100) / 100).replace('.', ','); }
  function datum(d) { if (!d) return '–'; var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d); return m ? +m[3] + '.' + +m[2] + '.' + m[1] : d; }
  function ordnen(liste, key) { return liste.slice().sort(function (a, b) { var x = LINKS_RECHTS.indexOf(a[key]), y = LINKS_RECHTS.indexOf(b[key]); return (x < 0 ? 50 : x) - (y < 0 ? 50 : y); }); }
  function chip(p, extra) { return '<button type="button" class="partei-chip' + (hell(p) ? ' hell' : '') + '" data-partei="' + esc(p) + '" style="--pf:' + f(p) + '">' + esc(p) + (extra ? ' <b>' + extra + '</b>' : '') + '</button>'; }

  fetch('/daten/wahlen.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(bauen).catch(function () {
    wurzel.querySelector('.wahl-laedt').textContent = 'Die Wahldaten konnten gerade nicht geladen werden.'; });

  function bauen(D) {
    var bt = D.bundestag, laender = D.laender || [], parteien = {};
    (D.parteien || []).forEach(function (p) { parteien[p.partei] = p; });
    wurzel.querySelector('.wahl-laedt').remove();

    /* ---------- Bundestag ---------- */
    var fr = ordnen(bt.fraktionen, 'partei'), gesamt = bt.sitze_gesamt, mehrheit = Math.floor(gesamt / 2) + 1;
    var reihen = 12, r0 = 0.36, punkte = [];
    var proReihe = [], summe = 0; for (var i = 0; i < reihen; i++) { var rr = r0 + (1 - r0) * i / (reihen - 1); proReihe.push(rr); summe += rr; }
    var verteilt = 0; proReihe = proReihe.map(function (rr, i) { var n = i === reihen - 1 ? gesamt - verteilt : Math.round(gesamt * rr / summe); verteilt += n; return { r: rr, n: n }; });
    proReihe.forEach(function (z) { for (var k = 0; k < z.n; k++) { var w = Math.PI * (1 - (z.n === 1 ? 0.5 : k / (z.n - 1))); punkte.push({ w: w, x: 50 + 46 * z.r * Math.cos(w), y: 50 - 46 * z.r * Math.sin(w) }); } });
    punkte.sort(function (a, b) { return b.w - a.w; });
    var farben = []; fr.forEach(function (x) { for (var k = 0; k < x.sitze; k++) farben.push(x.partei); });
    var svg = '<svg class="halbkreis" viewBox="0 0 100 54" role="img" aria-label="Sitzverteilung im Bundestag">' + punkte.map(function (p, i) {
      var pa = farben[i] || 'Sonstige'; return '<circle cx="' + p.x.toFixed(2) + '" cy="' + p.y.toFixed(2) + '" r="0.92" fill="' + f(pa) + '" data-p="' + esc(pa) + '"/>'; }).join('') +
      '<text x="50" y="46" text-anchor="middle" class="hk-zahl">' + gesamt + '</text><text x="50" y="51.5" text-anchor="middle" class="hk-klein">Sitze · Mehrheit ab ' + mehrheit + '</text></svg>';
    var reg = bt.regierung || {};
    var regSitze = fr.filter(function (x) { return x.rolle === 'Regierung'; }).reduce(function (s, x) { return s + x.sitze; }, 0);
    wurzel.querySelector('#bt-inhalt').innerHTML = svg +
      '<div class="chips">' + fr.map(function (x) { return chip(x.partei, x.sitze); }).join('') + '</div>' +
      '<p class="wahl-zeile"><b>Regierung:</b> ' + esc(reg.koalition || '–') + (regSitze ? ' (' + regSitze + ' von ' + gesamt + ' Sitzen)' : '') + (reg.kanzler ? ' · Kanzler: ' + esc(reg.kanzler) : '') + '</p>' +
      (bt.nicht_im_bundestag ? '<p class="wahl-zeile klein">Knapp unter 5 %: ' + Object.keys(bt.nicht_im_bundestag).map(function (k) { return esc(k) + ' ' + zahl(bt.nicht_im_bundestag[k]) + ' %'; }).join(', ') + '</p>' : '') +
      '<p class="wahl-zeile klein">Gewählt am ' + datum(bt.wahl_datum) + (bt.naechste_wahl ? ' · nächste Wahl: ' + esc(bt.naechste_wahl) : '') + '</p>' +
      (bt.aenderungen_seit_wahl ? '<details class="wahl-mehr"><summary>Was sich seit der Wahl geändert hat</summary><p>' + esc(bt.aenderungen_seit_wahl) + '</p></details>' : '') +
      '<p class="einfach-hinweis">Der Bundestag macht die Gesetze für ganz Deutschland. Wer mehr als die Hälfte der Sitze hat, kann regieren.</p>';
    var hk = wurzel.querySelector('.halbkreis');
    function markieren(p) { hk.classList.toggle('fokus', !!p); hk.querySelectorAll('circle').forEach(function (c) { c.classList.toggle('an', c.getAttribute('data-p') === p); }); }

    /* ---------- Länder ---------- */
    var ansicht = 'staerkste';
    var karte = wurzel.querySelector('#karte');
    function kachelFarbe(l) { if (ansicht === 'staerkste') return f(l.staerkste_partei); var k = (l.regierung && l.regierung.koalition) || []; return k.length ? f(k[0]) : FARBE.Sonstige; }
    function kachelStreifen(l) { if (ansicht !== 'regierung') return ''; var k = (l.regierung && l.regierung.koalition) || []; return '<span class="streifen">' + k.map(function (p) { return '<i style="background:' + f(p) + '"></i>'; }).join('') + '</span>'; }
    function karteZeichnen() {
      karte.innerHTML = laender.map(function (l) { var pos = KACHEL[l.kuerzel] || [0, 0], p = ansicht === 'staerkste' ? l.staerkste_partei : ((l.regierung && l.regierung.koalition) || [])[0];
        return '<button type="button" class="kachel' + (hell(p) ? ' hell' : '') + '" data-land="' + esc(l.kuerzel) + '" style="grid-column:' + (pos[0] + 1) + ';grid-row:' + (pos[1] + 1) + ';--kf:' + kachelFarbe(l) + '" aria-label="' + esc(l.land) + '">' +
          '<b>' + esc(l.kuerzel) + '</b>' + kachelStreifen(l) + '</button>'; }).join('');
      var leg = {}; laender.forEach(function (l) { (ansicht === 'staerkste' ? [l.staerkste_partei] : ((l.regierung && l.regierung.koalition) || [])).forEach(function (p) { if (p) leg[p] = (leg[p] || 0) + 1; }); });
      wurzel.querySelector('#karte-legende').innerHTML = ordnen(Object.keys(leg).map(function (p) { return { partei: p }; }), 'partei').map(function (x) {
        return chip(x.partei, leg[x.partei] + (ansicht === 'staerkste' ? '× stärkste' : '× in Regierung')); }).join('');
    }
    wurzel.querySelectorAll('[data-ansicht]').forEach(function (b) { b.addEventListener('click', function () { ansicht = b.getAttribute('data-ansicht');
      wurzel.querySelectorAll('[data-ansicht]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); karteZeichnen(); }); });
    karteZeichnen();

    var land = wurzel.querySelector('#land-info');
    function landZeigen(k) {
      var l = laender.filter(function (x) { return x.kuerzel === k; })[0]; if (!l) return;
      karte.querySelectorAll('.kachel').forEach(function (b) { b.classList.toggle('gewaehlt', b.getAttribute('data-land') === k); });
      var erg = (l.ergebnis || []).slice().sort(function (a, b) { var x = a.partei === 'Sonstige', y = b.partei === 'Sonstige'; return x !== y ? (x ? 1 : -1) : (b.prozent || 0) - (a.prozent || 0); }), max = Math.max.apply(null, erg.map(function (e) { return e.prozent || 0; }).concat([1]));
      var r = l.regierung || {};
      land.innerHTML = '<h3>' + esc(l.land) + '</h3>' +
        '<p class="wahl-zeile klein">Landtagswahl am ' + datum(l.letzte_wahl) + (l.naechste_wahl ? ' · nächste: ' + esc(l.naechste_wahl) : '') + '</p>' +
        '<div class="balken-liste">' + erg.map(function (e) { return '<button type="button" class="balken-zeile" data-partei="' + esc(e.partei) + '"><span class="bz-name">' + esc(e.partei) + '</span>' +
          '<span class="bz-balken"><i style="width:' + (100 * (e.prozent || 0) / max).toFixed(1) + '%;background:' + f(e.partei) + '"></i></span><span class="bz-zahl">' + zahl(e.prozent) + ' %' + (e.sitze != null ? '<small>' + e.sitze + ' Sitze</small>' : '') + '</span></button>'; }).join('') + '</div>' +
        '<p class="wahl-zeile"><b>Regierung:</b> ' + ((r.koalition || []).length ? (r.koalition || []).map(function (p) { return chip(p); }).join(' ') : '–') + '</p>' +
        (r.ministerpraesident ? '<p class="wahl-zeile">' + esc(r.titel || 'Ministerpräsident') + ': ' + esc(r.ministerpraesident) + (r.partei_mp ? ' (' + esc(r.partei_mp) + ')' : '') + '</p>' : '') +
        (r.hinweis ? (r.laeuft ? '<p class="wahl-hinweis">' + esc(r.hinweis) + '</p>' : '<p class="wahl-zeile klein">' + esc(r.hinweis) + '</p>') : '') +
        quellenHtml(l.quellen);
      land.hidden = false;
      if (window.innerWidth < 760) land.scrollIntoView({ behavior: document.documentElement.classList.contains('ruhig') ? 'auto' : 'smooth', block: 'nearest' });
    }
    karte.addEventListener('click', function (e) { var b = e.target.closest('.kachel'); if (b) landZeigen(b.getAttribute('data-land')); });

    /* ---------- Parteien ---------- */
    var pInfo = wurzel.querySelector('#partei-info');
    function parteiZeigen(name) {
      var basis = name === 'CDU/CSU' ? ['CDU', 'CSU'] : [name];
      var btf = fr.filter(function (x) { return x.partei === name || basis.indexOf(x.partei) >= 0 || (x.partei === 'CDU/CSU' && /^(CDU|CSU)$/.test(name)); })[0];
      var inLand = laender.filter(function (l) { return (l.ergebnis || []).some(function (e) { return basis.indexOf(e.partei) >= 0 && e.sitze; }); });
      var regLand = laender.filter(function (l) { return ((l.regierung && l.regierung.koalition) || []).some(function (p) { return basis.indexOf(p) >= 0; }); });
      var mpLand = laender.filter(function (l) { return l.regierung && basis.indexOf(l.regierung.partei_mp) >= 0; });
      var steck = basis.map(function (b) { return parteien[b]; }).filter(Boolean);
      pInfo.style.setProperty('--pf', f(name));
      pInfo.innerHTML = '<button type="button" class="zu" aria-label="Schließen">✕</button><h3><span class="pf-punkt"></span>' + esc(name) + '</h3>' +
        (btf ? '<p class="wahl-zeile"><b>Bundestag:</b> ' + btf.sitze + ' von ' + gesamt + ' Sitzen' + (btf.zweitstimmen_prozent != null ? ' · ' + zahl(btf.zweitstimmen_prozent) + ' % der Zweitstimmen' : '') + ' · ' + esc(btf.rolle || '') + '</p>' +
          (btf.fraktionsvorsitz ? '<p class="wahl-zeile klein">Fraktionsvorsitz: ' + esc(btf.fraktionsvorsitz) + '</p>' : '') : '<p class="wahl-zeile">Nicht im Bundestag.</p>') +
        '<p class="wahl-zeile"><b>Landtage:</b> in ' + inLand.length + ' von 16 vertreten' + (inLand.length ? ' (' + inLand.map(function (l) { return l.kuerzel; }).join(', ') + ')' : '') + '</p>' +
        '<p class="wahl-zeile"><b>Regiert mit in:</b> ' + (regLand.length ? regLand.map(function (l) { return esc(l.land); }).join(', ') : 'keinem Land') + '</p>' +
        (mpLand.length ? '<p class="wahl-zeile klein">Stellt die Regierungsspitze in: ' + mpLand.map(function (l) { return esc(l.land); }).join(', ') + '</p>' : '') +
        steck.map(function (s) { return '<p class="wahl-zeile klein">' + (steck.length > 1 ? '<b>' + esc(s.partei) + ':</b> ' : '') + (s.vorsitz ? 'Vorsitz: ' + esc(s.vorsitz) : '') + (s.gegruendet ? ' · gegründet ' + s.gegruendet : '') +
          (s.website ? ' · <a href="' + esc(s.website) + '" rel="noopener">Website</a>' : '') + '</p>'; }).join('');
      pInfo.hidden = false; grund.hidden = false; pInfo.scrollTop = 0; markieren(fr.some(function (x) { return x.partei === name; }) ? name : (btf ? btf.partei : null));
      var z = pInfo.querySelector('.zu'); if (z) z.focus({ preventScroll: true });
    }
    var grund = document.createElement('div'); grund.className = 'partei-grund'; grund.hidden = true; document.body.appendChild(grund); document.body.appendChild(pInfo);
    function zu() { pInfo.hidden = true; grund.hidden = true; markieren(null); }
    grund.addEventListener('click', zu);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pInfo.hidden) zu(); });
    pInfo.addEventListener('click', function (e) { if (e.target.closest('.zu')) zu(); });
    document.addEventListener('click', function (e) { var c = e.target.closest('[data-partei]'); if (!c || !wurzel.contains(c) && !pInfo.contains(c)) return; parteiZeigen(c.getAttribute('data-partei')); });

    function quellenHtml(q) { if (!q || !q.length) return ''; var zaehl = {}, gesehen = {};
      q.forEach(function (u) { var h = host(u); zaehl[h] = (zaehl[h] || 0) + 1; });
      return '<p class="quelle wahl-quelle">' + q.map(function (u) { var h = host(u); gesehen[h] = (gesehen[h] || 0) + 1;
        return '<a href="' + esc(u) + '" rel="noopener">' + esc(h) + (zaehl[h] > 1 ? ' ' + gesehen[h] : '') + '</a>'; }).join(' · ') + '</p>'; }
    function host(u) { try { return new URL(u).hostname.replace(/^www\./, '').replace(/^de\.wikipedia\.org$/, 'Wikipedia'); } catch (e) { return 'Link'; } }
    wurzel.querySelector('#bt-quellen').innerHTML = quellenHtml(bt.quellen);
    wurzel.querySelector('#wahl-stand').textContent = 'Stand: ' + datum(D.stand);
  }
})();
