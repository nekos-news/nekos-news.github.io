/* Wahlen-Seite (Fassung 3, Nicolas 2026-11-29): Merksatz oben, „Wie funktionieren Wahlen?“ zum Aufklappen, Bundestag-Schaubild,
   Deutschlandkarte (Land antippen = Pop-up), Begriffe und Parteien im Text antippbar (Pop-up mit unscharfem Hintergrund).
   Daten: /daten/wahlen.json (recherchiert mit Quellen) und /daten/de_karte.json (Natural Earth, gemeinfrei). */
(function () {
  var wurzel = document.getElementById('wahlen'); if (!wurzel) return;
  var FARBE = { 'CDU/CSU': '#2b2b2b', 'CDU': '#2b2b2b', 'CSU': '#0f6fb4', 'SPD': '#d2232a', 'AfD': '#1d9bd7', 'Grüne': '#3f8f2f', 'Linke': '#b8336a',
    'BSW': '#7a2a5c', 'FDP': '#e9c400', 'Freie Wähler': '#e8891c', 'SSW': '#1f3f8a', 'Thüringen.Gerecht': '#9b5a86', 'fraktionslos': '#9a948b', 'Sonstige': '#b9b2a6' };
  var NAME = { 'Die Heimat': 'früher NPD', 'Der III. Weg': 'rechtsextreme Kleinpartei', 'Freie Sachsen': 'rechtsextreme Regionalpartei aus Sachsen', 'DKP': 'Deutsche Kommunistische Partei',
    'MLPD': 'Marxistisch-Leninistische Partei Deutschlands', 'Generation Deutschland': 'Jugendorganisation der AfD', 'CDU/CSU': 'Union aus CDU und CSU', 'CDU': 'Christlich Demokratische Union Deutschlands', 'CSU': 'Christlich-Soziale Union in Bayern', 'SPD': 'Sozialdemokratische Partei Deutschlands',
    'AfD': 'Alternative für Deutschland', 'Grüne': 'Bündnis 90/Die Grünen', 'Linke': 'Die Linke', 'BSW': 'Bündnis Soziale Gerechtigkeit und Wirtschaftliche Vernunft',
    'FDP': 'Freie Demokratische Partei', 'Freie Wähler': 'Freie Wähler', 'SSW': 'Südschleswigscher Wählerverband', 'Thüringen.Gerecht': 'Gruppe im Thüringer Landtag',
    'fraktionslos': 'Abgeordnete ohne Fraktion' };
  var ERKLAER = { 'CDU/CSU': 'CDU und CSU sind zwei Parteien, arbeiten im Bundestag aber als eine Fraktion zusammen. Die CSU tritt nur in Bayern an, die CDU in allen anderen Ländern.',
    'SSW': 'Partei der dänischen Minderheit und der Friesen in Schleswig-Holstein. Muss die 5-%-Hürde nicht schaffen.',
    'fraktionslos': 'Abgeordnete, die keiner Fraktion (mehr) angehören.', 'Thüringen.Gerecht': 'Gruppe im Thüringer Landtag aus früheren BSW-Abgeordneten.' };
  /* Begriffe: allgemeines Grundwissen, bewusst einfach formuliert */
  var BEGRIFFE = {
    bundestag: ['Bundestag', 'Das Parlament für ganz Deutschland. Die Abgeordneten beschließen die Gesetze, wählen den Bundeskanzler und kontrollieren die Regierung. Er wird normalerweise alle vier Jahre gewählt.'],
    landtag: ['Landtag', 'Das Parlament eines Bundeslandes. Es macht die Gesetze für das Land, zum Beispiel zu Schulen und Polizei, und wählt den Ministerpräsidenten. In Berlin heißt es Abgeordnetenhaus, in Hamburg und Bremen Bürgerschaft.'],
    koalition: ['Koalition', 'Mehrere Parteien regieren zusammen, weil keine allein mehr als die Hälfte der Sitze hat. Vorher schreiben sie in einem Koalitionsvertrag auf, was sie gemeinsam umsetzen wollen.'],
    opposition: ['Opposition', 'Alle Parteien im Parlament, die nicht mitregieren. Sie kontrollieren und kritisieren die Regierung und stellen eigene Vorschläge vor.'],
    fraktion: ['Fraktion', 'Die Abgeordneten einer Partei im Parlament bilden zusammen eine Fraktion. CDU und CSU bilden im Bundestag eine gemeinsame Fraktion.'],
    mehrheit: ['Mehrheit', 'Wer mehr als die Hälfte der Sitze hat, kann Gesetze beschließen und den Regierungschef wählen. Darum braucht eine Regierung meistens eine Mehrheit im Parlament.'],
    huerde: ['5-%-Hürde', 'Eine Partei kommt nur ins Parlament, wenn sie mindestens 5 % der Stimmen bekommt. Bei der Bundestagswahl gibt es Ausnahmen, etwa für Parteien nationaler Minderheiten wie den SSW.'],
    kanzler: ['Bundeskanzler', 'Der Chef der Bundesregierung. Er wird vom Bundestag gewählt, bestimmt die Richtlinien der Politik und schlägt die Minister vor.'],
    mp: ['Ministerpräsident', 'Der Chef der Regierung in einem Bundesland, gewählt vom Landtag. In Berlin heißt er Regierender Bürgermeister, in Hamburg Erster Bürgermeister, in Bremen Bürgermeister und Präsident des Senats.'],
    zweitstimme: ['Erst- und Zweitstimme', 'Bei der Bundestagswahl hast du zwei Stimmen. Mit der Erststimme wählst du eine Person aus deinem Wahlkreis, mit der Zweitstimme eine Partei. Die Zweitstimme entscheidet, wie viele Sitze eine Partei bekommt.'],
    regierungsbildung: ['Regierungsbildung', 'Die Zeit nach einer Wahl, in der Parteien verhandeln, wer zusammen regiert. Bis die neue Regierung steht, bleibt die alte geschäftsführend im Amt.'],
    minderheitsregierung: ['Minderheitsregierung', 'Eine Regierung ohne eigene Mehrheit im Parlament. Sie muss sich für jedes Gesetz Stimmen aus der Opposition suchen.']
  };
  var LINKS_RECHTS = ['Linke', 'BSW', 'Thüringen.Gerecht', 'SSW', 'Grüne', 'SPD', 'FDP', 'Freie Wähler', 'CDU/CSU', 'CDU', 'CSU', 'AfD', 'fraktionslos'];
  function f(p) { return FARBE[p] || FARBE.Sonstige; }
  function hell(p) { return ['FDP', 'Freie Wähler', 'Sonstige', 'fraktionslos'].indexOf(p) >= 0; }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function zahl(x) { if (x == null) return '–'; var r = Math.round(x * 10) / 10; if (x < 5 && r >= 5) r = Math.floor(x * 100) / 100; return String(r).replace('.', ','); }
  var MONAT = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
  function datum(d, lang) { if (!d) return '–'; var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d); if (!m) return d; return lang ? +m[3] + '. ' + MONAT[+m[2] - 1] + ' ' + m[1] : +m[3] + '.' + +m[2] + '.' + m[1]; }
  function ordnen(liste, key) { return liste.slice().sort(function (a, b) { var x = LINKS_RECHTS.indexOf(a[key]), y = LINKS_RECHTS.indexOf(b[key]); return (x < 0 ? 50 : x) - (y < 0 ? 50 : y); }); }
  function chip(p) { return '<button type="button" class="partei-chip' + (hell(p) ? ' hell' : '') + '" data-partei="' + esc(p) + '" style="--pf:' + f(p) + '">' + esc(p) + '</button>'; }
  function pw(p) { return p === 'Sonstige' ? 'Andere' : '<button type="button" class="begriff partei-wort" data-partei="' + esc(p) + '" style="--pf:' + f(p) + '">' + esc(p) + '</button>'; }
  function bg(k, text) { return '<button type="button" class="begriff" data-begriff="' + k + '">' + esc(text || BEGRIFFE[k][0]) + '</button>'; }
  function und(liste) { return liste.length < 2 ? liste.join('') : liste.slice(0, -1).join(', ') + ' und ' + liste[liste.length - 1]; }
  /* Begriffe in Freitext aus den Daten antippbar machen (nur das erste Vorkommen) */
  function verlinken(t) { return esc(t).replace(/(Minderheitsregierung|Regierungsbildung|Koalition|Opposition)/, function (w) { return bg(w.toLowerCase(), w); }); }

  Promise.all([fetch('/daten/wahlen.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }),
    fetch('/daten/de_karte.json').then(function (r) { return r.json(); }).catch(function () { return null; })]).then(function (x) { bauen(x[0], x[1]); }).catch(function (e) {
    var l = wurzel.querySelector('.wahl-laedt'); if (l) l.textContent = 'Die Wahldaten konnten gerade nicht geladen werden.'; if (window.console) console.error(e); });

  function bauen(D, KARTE) {
    var bt = D.bundestag, laender = D.laender || [], parteien = {}, nachKuerzel = {};
    (D.parteien || []).forEach(function (p) { parteien[p.partei] = p; });
    var VS = D.verfassungsschutz || { bund: [], laender: {}, begriffe: {} };
    Object.keys(VS.begriffe || {}).forEach(function (k) { var t = VS.begriffe[k]; if (t && t.text) BEGRIFFE['vs-' + k] = [{ gesichert_extremistisch: 'Gesichert extremistisch', verdachtsfall: 'Verdachtsfall', prueffall: 'Prüffall' }[k] || k, t.text, t.quellen]; });
    function vsBund(p) { return (VS.bund || []).filter(function (x) { return x.partei === p; })[0]; }
    function vsLand(k) { return (VS.laender || {})[k] || []; }
    function gesichert(e) { return /gesichert/i.test(e.einstufung || ''); }
    function hoechste(e) { return gesichert(e) || /erheblicher Bedeutung/.test(e.einstufung || ''); }
    function vsBegriff(e) { var t = e.einstufung || ''; var k = /gesichert/i.test(t) ? 'vs-gesichert_extremistisch' : /verdacht/i.test(t) ? 'vs-verdachtsfall' : /prüf/i.test(t) ? 'vs-prueffall' : null;
      return k && BEGRIFFE[k] ? '<button type="button" class="begriff" data-begriff="' + k + '">' + esc(t) + '</button>' : esc(t); }
    function vsLandHtml(k, land) { var L = vsLand(k); if (!L.length) return '';
      var sort = L.slice().sort(function (a, b) { return (b.im_landtag ? 1 : 0) - (a.im_landtag ? 1 : 0) || (gesichert(b) ? 1 : 0) - (gesichert(a) ? 1 : 0); });
      return '<div class="vs-box"><h4 class="unterzeile">Verfassungsschutz in ' + esc(land) + '</h4>' + sort.map(function (e) {
        return '<div class="vs-zeile' + (e.im_landtag ? '' : ' blass') + '">' + chip(e.partei) + '<div><b>' + vsBegriff(e) + '</b>' + (e.seit ? ' <small>seit ' + esc(e.seit) + '</small>' : '') +
          (e.im_landtag ? ' <span class="vs-im">sitzt im Landtag</span>' : ' <span class="vs-nicht">nicht im Landtag</span>') +
          (e.teil ? '<p class="klein">Betrifft nur einen Teil: ' + esc(e.teil) + '</p>' : '') + (/erheblicher Bedeutung/.test(e.einstufung || '') ? '<p class="klein">Höchste Stufe im niedersächsischen Verfassungsschutz, laut Fachleuten vergleichbar mit ' + bg('vs-gesichert_extremistisch', '„gesichert extremistisch“') + '.</p>' : '') + (e.text ? '<p>' + esc(e.text) + '</p>' : '') + (e.gerichtlich ? '<p class="klein">' + esc(e.gerichtlich) + '</p>' : '') + '</div></div>'; }).join('') +
        quellenHtml([].concat.apply([], L.map(function (e) { return e.quellen || []; })).filter(function (u, i, a) { return a.indexOf(u) === i; })) + '</div>'; }
    function vsLandKurz(k, land) { var L = vsLand(k); if (!L.length) return '';
      var drin = L.filter(function (e) { return e.im_landtag; }), raus = L.filter(function (e) { return !e.im_landtag; });
      return '<div class="vs-kurz"><h4 class="unterzeile">Verfassungsschutz</h4>' +
        drin.map(function (e) { return '<details class="vs-k"><summary><span class="partei-chip' + (hell(e.partei) ? ' hell' : '') + '" style="--pf:' + f(e.partei) + '">' + esc(e.partei) + '</span><b>' + esc(e.einstufung || '') + '</b><span class="vs-im">im Landtag</span></summary>' +
          '<p class="klein">Was heißt das? ' + vsBegriff(e) + '</p>' +
          (e.text ? '<p>' + esc(e.text) + '</p>' : '') + (e.seit ? '<p class="klein">Seit ' + esc(e.seit) + '</p>' : '') + (e.gerichtlich ? '<p class="klein">' + esc(e.gerichtlich) + '</p>' : '') + (e.teil ? '<p class="klein">Betrifft nur einen Teil: ' + esc(e.teil) + '</p>' : '') + '</details>'; }).join('') +
        (raus.length ? '<p class="vs-raus">Außerdem beobachtet, nicht im Landtag: ' + raus.map(function (e) { return esc(e.partei); }).join(', ') + '</p>' : '') +
        quellenHtml([].concat.apply([], L.map(function (e) { return e.quellen || []; })).filter(function (u, i, a) { return a.indexOf(u) === i; })) + '</div>'; }
    laender.forEach(function (l) { nachKuerzel[l.kuerzel] = l; });
    var ld = wurzel.querySelector('.wahl-laedt'); if (ld) ld.remove();
    /* Sprung aus dem Menü (#bundestag, #wahltest) erst nach dem Aufbau, sonst landet man zu weit oben (2026-11-29) */
    setTimeout(function () { var z = location.hash && document.getElementById(location.hash.slice(1)); if (z) z.scrollIntoView({ block: 'start' }); }, 0);

    /* ---------- Bundestag ---------- */
    var fr = ordnen(bt.fraktionen, 'partei'), nachGroesse = bt.fraktionen.slice().sort(function (a, b) { return b.sitze - a.sitze; });
    var gesamt = bt.sitze_gesamt, mehrheit = Math.floor(gesamt / 2) + 1;
    var reihen = 12, r0 = 0.36, punkte = [], proReihe = [], summe = 0;
    for (var i = 0; i < reihen; i++) { var rr = r0 + (1 - r0) * i / (reihen - 1); proReihe.push(rr); summe += rr; }
    var verteilt = 0; proReihe = proReihe.map(function (rr, i) { var n = i === reihen - 1 ? gesamt - verteilt : Math.round(gesamt * rr / summe); verteilt += n; return { r: rr, n: n }; });
    proReihe.forEach(function (z) { for (var k = 0; k < z.n; k++) { var w = Math.PI * (1 - (z.n === 1 ? 0.5 : k / (z.n - 1))); punkte.push({ w: w, x: 50 + 46 * z.r * Math.cos(w), y: 50 - 46 * z.r * Math.sin(w) }); } });
    punkte.sort(function (a, b) { return b.w - a.w; });
    var farben = []; fr.forEach(function (x) { for (var k = 0; k < x.sitze; k++) farben.push(x.partei); });
    var svg = '<svg class="halbkreis" viewBox="0 0 100 52" role="img" aria-label="Sitzverteilung im Bundestag, ' + gesamt + ' Sitze"><defs><filter id="hk-unscharf" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="0.45"/></filter></defs>' + punkte.map(function (p, i) {
      var pa = farben[i] || 'Sonstige'; return '<circle cx="' + p.x.toFixed(2) + '" cy="' + p.y.toFixed(2) + '" r="0.92" fill="' + f(pa) + '" data-p="' + esc(pa) + '"/>'; }).join('') +
      '<text x="50" y="44" text-anchor="middle" class="hk-zahl">' + gesamt + '</text><text x="50" y="50" text-anchor="middle" class="hk-klein">Sitze im Bundestag</text></svg>';
    var reg = bt.regierung || {}, regFr = nachGroesse.filter(function (x) { return x.rolle === 'Regierung'; });
    var regSitze = regFr.reduce(function (s, x) { return s + x.sitze; }, 0);
    var kanzler = (reg.kanzler || '').replace(/\s*\(.*\)\s*$/, ''), kanzlerPartei = (/\(([^)]*)\)/.exec(reg.kanzler || '') || [])[1];
    var mh = (100 * mehrheit / gesamt).toFixed(2);
    var balken = '<div class="mehrheit" role="img" aria-label="Regierung ' + regSitze + ' von ' + gesamt + ' Sitzen, Mehrheit ab ' + mehrheit + '">' +
      '<div class="mh-leiste">' + nachGroesse.slice().sort(function (a, b) { return (a.rolle === 'Regierung' ? 0 : 1) - (b.rolle === 'Regierung' ? 0 : 1); }).map(function (x) {
        return '<i class="' + (x.rolle === 'Regierung' ? 'reg' : 'opp') + '" style="width:' + (100 * x.sitze / gesamt).toFixed(2) + '%;background:' + f(x.partei) + '"></i>'; }).join('') +
      '<span class="mh-linie" style="left:' + mh + '%"></span></div>' +
      '<div class="mh-text"><span><b>Regierung: ' + regSitze + '</b></span><span class="mh-ziel" style="left:' + mh + '%">Mehrheit ab ' + mehrheit + '</span><span><b>Opposition: ' + (gesamt - regSitze) + '</b></span></div></div>';
    var zeilen = nachGroesse.map(function (x) {
      return '<button type="button" class="partei-zeile" data-partei="' + esc(x.partei) + '" style="--pf:' + f(x.partei) + '">' +
        '<span class="pz-farbe"></span><span class="pz-name"><b>' + esc(x.partei) + '</b><small>' + esc(NAME[x.partei] || '') + '</small></span>' +
        '<span class="pz-sitze"><b>' + x.sitze + '</b><small>' + (x.sitze === 1 ? 'Sitz' : 'Sitze') + '</small></span><span class="pz-rolle ' + (x.rolle === 'Regierung' ? 'reg' : '') + '">' + (x.rolle === 'Regierung' ? 'regiert' : 'Opposition') + '</span>' +
        '<span class="pz-pfeil" aria-hidden="true">›</span>' + vsMarke(x.partei) + '</button>'; }).join('');
    function vsMarke(p) { var b = vsBund(p), g = [];
      Object.keys(VS.laender || {}).forEach(function (k) { vsLand(k).forEach(function (e) { if (e.partei === p && gesichert(e)) g.push(e); }); });
      var teile = [b ? b.einstufung : null, g.length ? g.length + (g.length === 1 ? ' Landesverband ' : ' Landesverbände ') + g[0].einstufung : null].filter(Boolean);
      return teile.length ? '<em class="vs-marke"><i>Verfassungsschutz</i>' + esc(teile.join(' · ')) + '</em>' : ''; }
    var draussen = bt.nicht_im_bundestag ? Object.keys(bt.nicht_im_bundestag) : [];
    /* Merksatz ganz oben */
    wurzel.querySelector('#merksatz').innerHTML = 'Die letzte ' + bg('bundestag', 'Bundestagswahl') + ' war am <b>' + datum(bt.wahl_datum, true) + '</b>. Seitdem regieren ' +
      und(regFr.map(function (x) { return pw(x.partei); })) + ' zusammen in einer ' + bg('koalition') + (kanzler ? '. ' + bg('kanzler') + ' ist <b>' + esc(kanzler) + '</b>' + (kanzlerPartei ? '<span class="nw"> (' + pw(kanzlerPartei) + ')</span>' : '') : '') + '.' +
      (bt.naechste_wahl ? ' Die nächste Wahl ist ' + esc(bt.naechste_wahl.replace(/\s*\(.*\)$/, '')) + '.' : '');
    /* Wie funktionieren Wahlen? */
    var st = D.statistik || [];
    wurzel.querySelector('#wie-inhalt').innerHTML =
      '<ol class="schritte"><li><span><b>Du wählst geheim.</b> In der Wahlkabine kreuzt du an, niemand sieht es. Bei der Bundestagswahl hast du zwei Stimmen <span class="nw">(' + bg('zweitstimme') + ')</span>.</span></li>' +
      '<li><span><b>Ausgezählt wird öffentlich.</b> Nach 18 Uhr zählen Wahlhelfer im Wahllokal die Stimmzettel aus, jeder darf zuschauen.</span></li>' +
      '<li><span><b>Aus Stimmen werden Sitze.</b> Wer mehr Stimmen hat, bekommt mehr Sitze. Parteien unter 5 % kommen nicht rein <span class="nw">(' + bg('huerde') + ')</span>.</span></li>' +
      '<li><span><b>Wer die ' + bg('mehrheit') + ' hat, regiert.</b> Schafft das keine Partei allein, verhandeln mehrere über eine ' + bg('koalition') + '.</span></li></ol>' +
      (st.length ? '<h4 class="unterzeile">Woher kommen die Zahlen, wenn die Wahl geheim ist?</h4>' + st.map(function (s) { return '<p class="wie-absatz"><b>' + esc(s.titel) + ':</b> ' + esc(s.text) + '</p>'; }).join('') +
        quellenHtml([].concat.apply([], st.map(function (s) { return s.quellen || []; })).filter(function (u, i, a) { return a.indexOf(u) === i; })) : '');
    wurzel.querySelector('#bt-inhalt').innerHTML = svg + balken +
      '<p class="wahl-zeile erkl">Für die ' + bg('mehrheit') + ' braucht es mehr als die Hälfte der ' + gesamt + ' Sitze, also mindestens ' + mehrheit + '. Die Regierung hat ' + regSitze + ', der Rest ist ' + bg('opposition') + '.</p>' +
      '<details class="wahl-mehr bt-liste"><summary>Wer sitzt im Bundestag? <small>' + fr.length + ' Fraktionen</small></summary><div class="partei-liste">' + zeilen + '</div></details>' +
      (draussen.length ? '<p class="wahl-zeile klein">Knapp nicht reingekommen: ' + draussen.map(function (k) { return pw(k) + ' mit ' + zahl(bt.nicht_im_bundestag[k]) + '&nbsp;%'; }).join(', ') +
        '. Eine Partei braucht mindestens 5 % der Stimmen <span class="nw">(' + bg('huerde') + ')</span>.</p>' : '') +
      (bt.aenderungen_seit_wahl ? '<details class="wahl-mehr"><summary>Was sich seit der Wahl geändert hat</summary><p>' + verlinken(bt.aenderungen_seit_wahl) + '</p></details>' : '');
    var hk = wurzel.querySelector('.halbkreis');
    function markieren(p) { hk.classList.toggle('fokus', !!p); hk.querySelectorAll('circle').forEach(function (c) { c.classList.toggle('an', c.getAttribute('data-p') === p); }); schild(p); }
    /* Halbkreis: Partei überfahren/antippen hebt ihre Sitze an, der Rest wird unscharf; nochmal tippen öffnet die Partei (Wunsch Nicolas 2026-11-29) */
    var hkZahl = hk.querySelector('.hk-zahl'), hkKlein = hk.querySelector('.hk-klein'), hkAkt = null;
    function schild(p) { var x = p && fr.filter(function (y) { return y.partei === p; })[0]; hkAkt = x ? p : null;
      hkZahl.textContent = x ? x.sitze : gesamt; hkKlein.textContent = x ? (p === 'fraktionslos' ? 'fraktionslos' : p + ' · ' + (x.sitze === 1 ? 'Sitz' : 'Sitze')) + ' · antippen' : 'Sitze im Bundestag';
      hkZahl.style.fill = x ? f(p) : ''; }
    hk.addEventListener('pointerover', function (e) { if (e.pointerType !== 'mouse') return; var c = e.target.closest('circle[data-p]'); if (c) markieren(c.getAttribute('data-p')); });
    hk.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse' && grund.hidden) markieren(null); });
    hk.addEventListener('click', function (e) { var c = e.target.closest('circle[data-p]'); if (!c) { markieren(null); return; } var p = c.getAttribute('data-p');
      if (hkAkt === p) parteiZeigen(p); else markieren(p); });

    /* ---------- Aktuelle Wahlergebnisse (Wunsch Nicolas 2026-11-29): die 3 jüngsten Wahlen, Bund und Länder ---------- */
    var ergZ = wurzel.querySelector('#erg-inhalt');
    if (ergZ) {
      var wahlenL = laender.map(function (l) { return { art: 'Landtagswahl ' + l.land, datum: l.letzte_wahl, erg: l.ergebnis || [], k: l.kuerzel }; });
      wahlenL.push({ art: 'Bundestagswahl', datum: bt.wahl_datum, erg: bt.fraktionen.filter(function (x) { return x.zweitstimmen_prozent != null; }).map(function (x) { return { partei: x.partei, prozent: x.zweitstimmen_prozent }; }) });
      wahlenL = wahlenL.filter(function (w) { return w.datum && w.erg.length; }).sort(function (a, b) { return a.datum < b.datum ? 1 : -1; }).slice(0, 3);
      ergZ.innerHTML = wahlenL.map(function (w) {
        var e = w.erg.filter(function (x) { return x.partei !== 'Sonstige' && x.prozent != null; }).sort(function (a, b) { return b.prozent - a.prozent; }).slice(0, 5), mx = Math.max.apply(null, e.map(function (x) { return x.prozent; }).concat([1]));
        return '<div class="erg-wahl"><h4><small>' + esc(datum(w.datum, true)) + '</small>' + esc(w.art) + '</h4><div class="balken-liste">' + e.map(function (x) {
          return '<button type="button" class="balken-zeile" data-partei="' + esc(x.partei) + '"><span class="bz-name">' + esc(x.partei) + '</span><span class="bz-balken"><i style="width:' + (100 * x.prozent / mx).toFixed(1) + '%;background:' + f(x.partei) + '"></i></span><span class="bz-zahl">' + zahl(x.prozent) + '&nbsp;%</span></button>'; }).join('') +
          '</div>' + (w.k ? '<button type="button" class="erg-mehr" data-land-pop="' + w.k + '">Alle Ergebnisse und wer regiert →</button>' : '') + '</div>'; }).join('');
    }
    /* ---------- Deutschlandkarte ---------- */
    var kz = wurzel.querySelector('#de-karte');
    if (KARTE && kz) {
      var muster = {}, defs = '';
      /* Neu 2026-11-29 (Nicolas: Streifen zu unübersichtlich): volle Fläche = Partei der Regierungsspitze, 1. Partner = Punkte, 2. Partner = Streifen */
      var reihe = function (l) { var r = l.regierung || {}, k = (r.koalition || []).slice(), c = r.partei_mp && k.indexOf(r.partei_mp) >= 0 ? r.partei_mp : k[0];
        return c ? [c].concat(k.filter(function (p) { return p !== c; })) : []; };
      var punkteM = function (p) { var id = 'pk-' + p.replace(/[^A-Za-z]/g, ''); if (!muster[id]) { muster[id] = 1;
        defs += '<pattern id="' + id + '" patternUnits="userSpaceOnUse" width="24" height="24"><circle cx="6" cy="6" r="3.6" fill="' + f(p) + '" stroke="#f4ecdc" stroke-width="1.3"/><circle cx="18" cy="18" r="3.6" fill="' + f(p) + '" stroke="#f4ecdc" stroke-width="1.3"/></pattern>'; } return 'url(#' + id + ')'; };
      var streifen = function (p) { var id = 'st-' + p.replace(/[^A-Za-z]/g, ''); if (!muster[id]) { muster[id] = 1;
        defs += '<pattern id="' + id + '" patternUnits="userSpaceOnUse" width="20" height="20" patternTransform="rotate(-35)"><rect x="0" y="0" width="20" height="1.3" fill="#f4ecdc"/><rect x="0" y="1.3" width="20" height="4" fill="' + f(p) + '"/><rect x="0" y="5.3" width="20" height="1.3" fill="#f4ecdc"/></pattern>'; } return 'url(#' + id + ')'; };
      var fuellung = function (l) { var k = reihe(l); return k.length ? f(k[0]) : FARBE.Sonstige; };
      var lagen = function (g, l) { var k = reihe(l); return (k[1] ? '<path class="lage" d="' + g.d + '" fill="' + punkteM(k[1]) + '" fill-rule="evenodd"/>' : '') +
        (k[2] ? '<path class="lage" d="' + g.d + '" fill="' + streifen(k[2]) + '" fill-rule="evenodd"/>' : '') + (k[3] ? '<path class="lage" d="' + g.d + '" fill="' + streifen(k[3]) + '" fill-rule="evenodd" transform="scale(1)" style="opacity:.7"/>' : ''); };
      var flaechen = Object.keys(KARTE.laender).sort(function (a, b) { return KARTE.laender[b].flaeche - KARTE.laender[a].flaeche; }).map(function (k) {
        var g = KARTE.laender[k], l = nachKuerzel[k]; if (!l) return '';
        var klein = ['HB', 'HH', 'BE'].indexOf(k) >= 0;
        return '<g class="land" data-land="' + k + '" tabindex="0" role="button" aria-label="' + esc(l.land) + ': ' + esc(((l.regierung && l.regierung.koalition) || []).join(', ')) + '">' +
          '<path class="flaeche" d="' + g.d + '" fill="' + fuellung(l) + '" fill-rule="evenodd"/>' + lagen(g, l) + '<path class="rand" d="' + g.d + '" fill="none" fill-rule="evenodd"/>' +
          (g.mitte && vsLand(k).some(function (e) { return e.im_landtag && hoechste(e); }) ? '<g class="vs-punkt" transform="translate(' + (g.mitte[0] + (klein ? 14 : 0)) + ',' + (g.mitte[1] - (klein ? 14 : 0)) + ')"><circle r="11"/><text y="5" text-anchor="middle">!</text></g>' : '') +
          (klein && g.mitte ? '<circle class="tipp-feld" cx="' + g.mitte[0] + '" cy="' + g.mitte[1] + '" r="24"/>' : '') + '</g>'; }).join('');
      kz.innerHTML = '<svg class="de-svg" viewBox="' + KARTE.viewBox + '" role="group" aria-label="Deutschlandkarte: Wer regiert in welchem Bundesland"><defs>' + defs + '</defs>' + flaechen + '</svg>';
      var regParteien = {}; laender.forEach(function (l) { ((l.regierung && l.regierung.koalition) || []).forEach(function (p) { regParteien[p] = 1; }); });
      var vsAn = Object.keys(VS.laender || {}).some(function (k) { return vsLand(k).some(function (e) { return e.im_landtag && hoechste(e); }); });
      var vl = wurzel.querySelector('#vs-legende'); if (vl) { vl.hidden = !vsAn; vl.innerHTML = '<span class="vs-bsp">!</span> = im Landtag sitzt eine Partei, die der Verfassungsschutz dort in der höchsten Stufe beobachtet (' + bg('vs-gesichert_extremistisch', 'gesichert extremistisch') + ')'; }
      wurzel.querySelector('#karte-legende').innerHTML = ordnen(Object.keys(regParteien).map(function (p) { return { partei: p }; }), 'partei').map(function (x) { return chip(x.partei); }).join('');
      kz.addEventListener('click', function (e) { var g = e.target.closest('.land'); if (g) landZeigen(g.getAttribute('data-land')); });
      kz.addEventListener('keydown', function (e) { var g = e.target.closest && e.target.closest('.land'); if (g && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); landZeigen(g.getAttribute('data-land')); } });
    }
    function landZeigen(k) {
      var l = nachKuerzel[k]; if (!l) return;
      kz.querySelectorAll('.land').forEach(function (g) { g.classList.toggle('gewaehlt', g.getAttribute('data-land') === k); });
      var erg = (l.ergebnis || []).slice().sort(function (a, b) { var x = a.partei === 'Sonstige', y = b.partei === 'Sonstige'; return x !== y ? (x ? 1 : -1) : (b.prozent || 0) - (a.prozent || 0); });
      var max = Math.max.apply(null, erg.map(function (e) { return e.prozent || 0; }).concat([1])), r = l.regierung || {}, ko = r.koalition || [];
      /* aufgeräumt (Nicolas 2026-11-29: „zu viel Trubel“): Regierung → Ergebnis → Verfassungsschutz kurz → Details aufklappbar */
      var mehr = [r.hinweis && !r.laeuft ? verlinken(r.hinweis) : '', l.hinweis ? esc(l.hinweis) : ''].filter(Boolean);
      zeigen('<h3>' + esc(l.land) + '</h3>' +
        '<div class="land-reg"><small>Regiert</small><div class="land-reg-chips">' + ko.map(chip).join('') + (ko.length > 1 ? '<span class="land-koal">' + bg('koalition') + '</span>' : '') + '</div>' +
          (r.ministerpraesident ? '<p>' + bg('mp', r.titel || 'Ministerpräsident') + ': <b>' + esc(r.ministerpraesident) + '</b></p>' : '') +
          (r.laeuft && r.hinweis ? '<p class="wahl-hinweis">' + verlinken(r.hinweis) + '</p>' : '') + '</div>' +
        '<h4 class="unterzeile">So wurde gewählt <small>' + bg('landtag', 'Landtagswahl') + ' am ' + datum(l.letzte_wahl) + '</small></h4>' +
        '<div class="balken-liste">' + erg.map(function (e) { var so = e.partei === 'Sonstige';
          return '<' + (so ? 'div' : 'button type="button"') + ' class="balken-zeile"' + (so ? '' : ' data-partei="' + esc(e.partei) + '"') + '><span class="bz-name">' + esc(so ? 'Andere' : e.partei) + '</span>' +
            '<span class="bz-balken"><i style="width:' + (100 * (e.prozent || 0) / max).toFixed(1) + '%;background:' + f(e.partei) + '"></i></span><span class="bz-zahl">' + zahl(e.prozent) + '&nbsp;%' +
            (e.sitze != null ? '<small>' + e.sitze + (e.sitze === 1 ? ' Sitz' : ' Sitze') + '</small>' : '<small>nicht drin</small>') + '</span></' + (so ? 'div' : 'button') + '>'; }).join('') + '</div>' +
        (l.sitze_gesamt ? '<p class="wahl-zeile klein">' + l.sitze_gesamt + ' Sitze, ' + bg('mehrheit') + ' ab ' + (Math.floor(l.sitze_gesamt / 2) + 1) + '.' + (l.naechste_wahl ? ' Nächste Wahl: ' + esc(datum(l.naechste_wahl, true)) + '.' : '') + '</p>' : '') +
        vsLandKurz(k, l.land) +
        (mehr.length ? '<details class="wahl-mehr"><summary>Mehr zur Wahl</summary><p>' + mehr.join('</p><p>') + '</p></details>' : '') +
        quellenHtml(l.quellen), ko[0] ? f(ko[0]) : '#888', function () { kz.querySelectorAll('.land').forEach(function (g) { g.classList.remove('gewaehlt'); }); });
    }

    /* ---------- Pop-up (wie „Mehr anzeigen“: Hintergrund unscharf) ---------- */
    var grund = document.createElement('div'); grund.className = 'info-grund'; grund.hidden = true;
    grund.innerHTML = '<article class="papier info-blatt" role="dialog" aria-modal="true"><span class="info-tesa" aria-hidden="true"></span><button type="button" class="info-zu" aria-label="Schließen">✕</button><div class="info-inhalt"></div></article>';
    document.body.appendChild(grund);
    var blatt = grund.querySelector('.info-blatt'), inhalt = grund.querySelector('.info-inhalt'), beimZu = null, verlauf = [], vorher = null;
    function zeigen(html, farbe, zu) {
      if (!grund.hidden && inhalt.innerHTML) verlauf.push([inhalt.innerHTML, blatt.style.getPropertyValue('--pf'), beimZu]); else { verlauf = []; vorher = document.activeElement; }
      inhalt.innerHTML = (verlauf.length ? '<button type="button" class="info-zurueck">‹ zurück</button>' : '') + html;
      blatt.style.setProperty('--pf', farbe || '#888'); beimZu = zu || beimZu;
      grund.hidden = false; grund.scrollTop = 0; document.documentElement.classList.add('info-offen');
      var z = grund.querySelector('.info-zu'); if (z) z.focus({ preventScroll: true });
    }
    function schliessen() { grund.hidden = true; inhalt.innerHTML = ''; verlauf = []; document.documentElement.classList.remove('info-offen'); markieren(null); if (beimZu) beimZu(); beimZu = null;
      if (vorher && vorher.focus) try { vorher.focus({ preventScroll: true }); } catch (e) {} }
    grund.addEventListener('click', function (e) {
      if (e.target === grund || e.target.closest('.info-zu')) { schliessen(); return; }
      if (e.target.closest('.info-zurueck')) { var v = verlauf.pop(); if (v) { inhalt.innerHTML = (verlauf.length ? '<button type="button" class="info-zurueck">‹ zurück</button>' : '') + v[0]; blatt.style.setProperty('--pf', v[1]); } }
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !grund.hidden) schliessen(); });
    document.addEventListener('click', function (e) {
      if (!wurzel.contains(e.target) && !grund.contains(e.target)) return;
      var b = e.target.closest('[data-begriff]'); if (b) { e.preventDefault(); var t = BEGRIFFE[b.getAttribute('data-begriff')]; if (t) zeigen('<h3>' + esc(t[0]) + '</h3><p class="info-text">' + esc(t[1]) + '</p>' + (t[2] ? quellenHtml(t[2]) : ''), '#C8603A'); return; }
      var lw = e.target.closest('[data-land-pop]'); if (lw) { landZeigen(lw.getAttribute('data-land-pop')); return; }
      var c = e.target.closest('[data-partei]'); if (c) parteiZeigen(c.getAttribute('data-partei'));
    });

    function vsParteiHtml(basis) {
      var b = basis.map(vsBund).filter(Boolean)[0];
      var lv = Object.keys(VS.laender || {}).map(function (k) { return { k: k, e: vsLand(k).filter(function (e) { return basis.indexOf(e.partei) >= 0; })[0] }; }).filter(function (x) { return x.e; });
      if (!b && !lv.length) return '';
      var g = lv.filter(function (x) { return gesichert(x.e); }), v = lv.filter(function (x) { return !gesichert(x.e); });
      var aktivB = b && b.aktiv === false ? ' <span class="vs-nicht">nicht mehr aktiv</span>' : '';
      function namen(l) { return und(l.map(function (x) { return '<button type="button" class="begriff land-wort" data-land-pop="' + x.k + '">' + esc((nachKuerzel[x.k] || {}).land || x.k) + '</button>'; })); }
      return '<div class="vs-box warn"><h4 class="unterzeile">Verfassungsschutz</h4>' +
        (b ? '<p><b>' + (lv.length ? 'Bundespartei: ' : '') + vsBegriff(b) + '</b>' + aktivB + '</p>' + (b.text ? '<p>' + esc(b.text) + '</p>' : '') + (b.gerichtlich ? '<p class="klein">' + esc(b.gerichtlich) + '</p>' : '') : '') +
        (g.length ? '<p><b>' + (g.length === 1 ? 'Landesverband' : g.length + ' Landesverbände') + ' ' + vsBegriff(g[0].e) + ':</b> ' + namen(g) + '</p>' : '') +
        (v.length ? '<p class="klein">Weitere Einstufungen: ' + v.map(function (x) { return esc((nachKuerzel[x.k] || {}).land || x.k) + ' (' + esc(x.e.einstufung) + ')'; }).join(', ') + '</p>' : '') +
        quellenHtml([].concat.apply([], (b ? [b] : []).concat(lv.map(function (x) { return x.e; })).map(function (e) { return e.quellen || []; })).filter(function (u, i, a) { return a.indexOf(u) === i; })) + '</div>';
    }
    function parteiZeigen(name) {
      var basis = name === 'CDU/CSU' ? ['CDU', 'CSU'] : [name];
      var btf = fr.filter(function (x) { return x.partei === name || basis.indexOf(x.partei) >= 0 || (x.partei === 'CDU/CSU' && /^(CDU|CSU)$/.test(name)); })[0];
      var regLand = laender.filter(function (l) { return ((l.regierung && l.regierung.koalition) || []).some(function (p) { return basis.indexOf(p) >= 0; }); });
      var mpLand = laender.filter(function (l) { return l.regierung && basis.indexOf(l.regierung.partei_mp) >= 0; });
      var inLand = laender.filter(function (l) { return (l.ergebnis || []).some(function (e) { return basis.indexOf(e.partei) >= 0 && e.sitze; }); });
      var steck = basis.map(function (b) { return parteien[b]; }).filter(Boolean);
      var html = '<h3><span class="pf-punkt"></span>' + esc(name) + '</h3>' +
        (NAME[name] && NAME[name] !== name ? '<p class="voll-name">' + esc(NAME[name]) + '</p>' : '') +
        vsParteiHtml(basis) +
        (ERKLAER[name] ? '<p class="info-text">' + esc(ERKLAER[name]) + '</p>' : '') +
        steck.map(function (s) { return s.steht_fuer ? '<p class="info-text">' + (steck.length > 1 ? '<b>' + esc(s.partei) + ':</b> ' : '') + esc(s.steht_fuer) + '</p>' : ''; }).join('') +
        '<dl class="steckbrief">' +
        steck.map(function (s) { var z = steck.length > 1 ? ' ' + esc(s.partei) : '';
          return (s.gegruendet ? '<dt>Gegründet' + z + '</dt><dd>' + esc(s.gegruendet_text || s.gegruendet) + '</dd>' : '') +
            (s.gruender ? '<dt>Gründer' + z + '</dt><dd>' + esc(s.gruender) + '</dd>' : '') +
            (s.vorsitz || s.hinweis ? '<dt>Vorsitz' + z + '</dt><dd>' + esc(s.vorsitz || s.hinweis) + '</dd>' : '') +
            (s.zusatz && !(VS.bund || []).length ? '<dt>Gut zu wissen' + z + '</dt><dd>' + esc(s.zusatz) + '</dd>' : ''); }).join('') +
        '<dt>Bundestag</dt><dd>' + (btf ? btf.sitze + ' von ' + gesamt + ' Sitzen · ' + (btf.rolle === 'Regierung' ? '<b>regiert</b>' : bg('opposition')) +
          (btf.zweitstimmen_prozent != null ? '<small>' + zahl(btf.zweitstimmen_prozent) + '&nbsp;% bei der Wahl ' + (bt.wahl_datum || '').slice(0, 4) + '</small>' : '') : 'nicht drin') + '</dd>' +
        '<dt>Regiert mit in</dt><dd>' + (regLand.length ? regLand.length + ' von 16 Ländern<small>' + esc(und(regLand.map(function (l) { return l.land; }))) + '</small>' : 'keinem Bundesland') + '</dd>' +
        (mpLand.length ? '<dt>Stellt den Chef in</dt><dd>' + esc(und(mpLand.map(function (l) { return l.land; }))) + '</dd>' : '') +
        '<dt>In Landtagen</dt><dd>' + inLand.length + ' von 16</dd></dl>' +
        steck.filter(function (s) { return s.website; }).map(function (s) { return '<a class="partei-web" href="' + esc(s.website) + '" rel="noopener">Website ' + esc(s.partei) + ' ›</a>'; }).join(' ') +
        quellenHtml([].concat.apply([], steck.map(function (s) { return s.quellen || []; })).filter(function (u, i, a) { return a.indexOf(u) === i; }));
      zeigen(html, f(name));
      markieren(fr.some(function (x) { return x.partei === name; }) ? name : (btf ? btf.partei : null));
    }

    function quellenHtml(q) { if (!q || !q.length) return ''; var zaehl = {}, gesehen = {};
      q.forEach(function (u) { var h = host(u); zaehl[h] = (zaehl[h] || 0) + 1; });
      return '<p class="quelle wahl-quelle">' + q.map(function (u) { var h = host(u); gesehen[h] = (gesehen[h] || 0) + 1;
        return '<a href="' + esc(u) + '" rel="noopener">' + esc(h) + (zaehl[h] > 1 ? ' ' + gesehen[h] : '') + '</a>'; }).join(' · ') + '</p>'; }
    function host(u) { try { return new URL(u).hostname.replace(/^www\./, '').replace(/^de\.wikipedia\.org$/, 'Wikipedia'); } catch (e) { return 'Link'; } }
    wurzel.querySelector('#bt-quellen').innerHTML = quellenHtml(bt.quellen);
    wurzel.querySelector('#wahl-stand').textContent = 'Stand: ' + datum(D.stand);
  }
})();
