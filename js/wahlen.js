/* Wahlen-Seite, Neufassung für Einsteiger (Nicolas 2026-11-29: „Abkürzungen versteht keiner, nicht übersichtlich“).
   Aufbau: Fragen als Überschriften, Ländernamen ausgeschrieben, Parteien mit vollem Namen, Begriffe kurz erklärt.
   Daten: /daten/wahlen.json (recherchiert mit Quellen, Stand steht in der Datei). */
(function () {
  var wurzel = document.getElementById('wahlen'); if (!wurzel) return;
  var FARBE = { 'CDU/CSU': '#2b2b2b', 'CDU': '#2b2b2b', 'CSU': '#0f6fb4', 'SPD': '#d2232a', 'AfD': '#1d9bd7', 'Grüne': '#3f8f2f', 'Linke': '#b8336a',
    'BSW': '#7a2a5c', 'FDP': '#e9c400', 'Freie Wähler': '#e8891c', 'SSW': '#1f3f8a', 'Thüringen.Gerecht': '#9b5a86', 'fraktionslos': '#9a948b', 'Sonstige': '#b9b2a6' };
  /* Volle Namen (offizielle Parteinamen) */
  var NAME = { 'CDU/CSU': 'Union aus CDU und CSU', 'CDU': 'Christlich Demokratische Union', 'CSU': 'Christlich-Soziale Union in Bayern', 'SPD': 'Sozialdemokratische Partei Deutschlands',
    'AfD': 'Alternative für Deutschland', 'Grüne': 'Bündnis 90/Die Grünen', 'Linke': 'Die Linke', 'BSW': 'Bündnis Soziale Gerechtigkeit und Wirtschaftliche Vernunft',
    'FDP': 'Freie Demokratische Partei', 'Freie Wähler': 'Freie Wähler', 'SSW': 'Südschleswigscher Wählerverband', 'Thüringen.Gerecht': 'frühere BSW-Abgeordnete in Thüringen',
    'fraktionslos': 'Abgeordnete ohne Fraktion' };
  var ERKLAER = { 'CDU/CSU': 'CDU und CSU sind zwei Parteien, arbeiten im Bundestag aber als eine Gruppe zusammen. Die CSU tritt nur in Bayern an, die CDU in allen anderen Ländern.',
    'CDU': 'Tritt in allen Bundesländern an außer Bayern. Im Bundestag eine Gruppe mit der CSU.', 'CSU': 'Tritt nur in Bayern an. Im Bundestag eine Gruppe mit der CDU.',
    'SSW': 'Partei der dänischen Minderheit und der Friesen in Schleswig-Holstein. Muss die 5-%-Hürde nicht schaffen.',
    'fraktionslos': 'Abgeordnete, die keiner Fraktion (mehr) angehören.', 'Thüringen.Gerecht': 'Gruppe im Thüringer Landtag aus früheren BSW-Abgeordneten.' };
  var LINKS_RECHTS = ['Linke', 'BSW', 'Thüringen.Gerecht', 'SSW', 'Grüne', 'SPD', 'FDP', 'Freie Wähler', 'CDU/CSU', 'CDU', 'CSU', 'AfD', 'fraktionslos'];
  function f(p) { return FARBE[p] || FARBE.Sonstige; }
  function hell(p) { return ['FDP', 'Freie Wähler', 'Sonstige', 'fraktionslos'].indexOf(p) >= 0; }
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function zahl(x) { if (x == null) return '–'; var r = Math.round(x * 10) / 10; if (x < 5 && r >= 5) r = Math.floor(x * 100) / 100; return String(r).replace('.', ','); } /* 4,981 nicht als „5 %“ zeigen */
  function datum(d) { if (!d) return '–'; var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(d); return m ? +m[3] + '.' + +m[2] + '.' + m[1] : d; }
  function ordnen(liste, key) { return liste.slice().sort(function (a, b) { var x = LINKS_RECHTS.indexOf(a[key]), y = LINKS_RECHTS.indexOf(b[key]); return (x < 0 ? 50 : x) - (y < 0 ? 50 : y); }); }
  function chip(p, extra) { return '<button type="button" class="partei-chip' + (hell(p) ? ' hell' : '') + '" data-partei="' + esc(p) + '" style="--pf:' + f(p) + '">' + esc(p) + (extra ? ' <b>' + extra + '</b>' : '') + '</button>'; }
  function und(liste) { return liste.length < 2 ? liste.join('') : liste.slice(0, -1).join(', ') + ' und ' + liste[liste.length - 1]; }
  function sanft() { return document.documentElement.classList.contains('ruhig') ? 'auto' : 'smooth'; }
  function speicher(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  fetch('/daten/wahlen.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(bauen).catch(function (e) {
    var l = wurzel.querySelector('.wahl-laedt'); if (l) l.textContent = 'Die Wahldaten konnten gerade nicht geladen werden.'; if (window.console) console.error(e); });

  function bauen(D) {
    var bt = D.bundestag, laender = (D.laender || []).slice().sort(function (a, b) { return a.land.localeCompare(b.land, 'de'); }), parteien = {};
    (D.parteien || []).forEach(function (p) { parteien[p.partei] = p; });
    var ld = wurzel.querySelector('.wahl-laedt'); if (ld) ld.remove();

    /* ---------- Bundestag: Wer regiert Deutschland? ---------- */
    var fr = ordnen(bt.fraktionen, 'partei'), nachGroesse = bt.fraktionen.slice().sort(function (a, b) { return b.sitze - a.sitze; }), gesamt = bt.sitze_gesamt, mehrheit = Math.floor(gesamt / 2) + 1;
    var reihen = 12, r0 = 0.36, punkte = [], proReihe = [], summe = 0;
    for (var i = 0; i < reihen; i++) { var rr = r0 + (1 - r0) * i / (reihen - 1); proReihe.push(rr); summe += rr; }
    var verteilt = 0; proReihe = proReihe.map(function (rr, i) { var n = i === reihen - 1 ? gesamt - verteilt : Math.round(gesamt * rr / summe); verteilt += n; return { r: rr, n: n }; });
    proReihe.forEach(function (z) { for (var k = 0; k < z.n; k++) { var w = Math.PI * (1 - (z.n === 1 ? 0.5 : k / (z.n - 1))); punkte.push({ w: w, x: 50 + 46 * z.r * Math.cos(w), y: 50 - 46 * z.r * Math.sin(w) }); } });
    punkte.sort(function (a, b) { return b.w - a.w; });
    var farben = []; fr.forEach(function (x) { for (var k = 0; k < x.sitze; k++) farben.push(x.partei); });
    var svg = '<svg class="halbkreis" viewBox="0 0 100 52" role="img" aria-label="Sitzverteilung im Bundestag, ' + gesamt + ' Sitze">' + punkte.map(function (p, i) {
      var pa = farben[i] || 'Sonstige'; return '<circle cx="' + p.x.toFixed(2) + '" cy="' + p.y.toFixed(2) + '" r="0.92" fill="' + f(pa) + '" data-p="' + esc(pa) + '"/>'; }).join('') +
      '<text x="50" y="44" text-anchor="middle" class="hk-zahl">' + gesamt + '</text><text x="50" y="50" text-anchor="middle" class="hk-klein">Sitze im Bundestag</text></svg>';
    var reg = bt.regierung || {}, regFr = nachGroesse.filter(function (x) { return x.rolle === 'Regierung'; });
    var regSitze = regFr.reduce(function (s, x) { return s + x.sitze; }, 0);
    var kanzler = (reg.kanzler || '').replace(/\s*\(.*\)\s*$/, ''), kanzlerPartei = (/\(([^)]*)\)/.exec(reg.kanzler || '') || [])[1];
    var balken = '<div class="mehrheit" role="img" aria-label="Regierung ' + regSitze + ' von ' + gesamt + ' Sitzen, Mehrheit ab ' + mehrheit + '">' +
      '<div class="mh-leiste">' + fr.slice().sort(function (a, b) { return (a.rolle === 'Regierung' ? 0 : 1) - (b.rolle === 'Regierung' ? 0 : 1); }).map(function (x) {
        return '<i class="' + (x.rolle === 'Regierung' ? 'reg' : 'opp') + '" style="width:' + (100 * x.sitze / gesamt).toFixed(2) + '%;background:' + f(x.partei) + '"></i>'; }).join('') +
      '<span class="mh-linie" style="left:' + (100 * mehrheit / gesamt).toFixed(2) + '%"></span></div>' +
      '<div class="mh-text"><span><b>Regierung: ' + regSitze + '</b></span><span class="mh-ziel" style="left:' + (100 * mehrheit / gesamt).toFixed(2) + '%">Mehrheit ab ' + mehrheit + '</span><span><b>Opposition: ' + (gesamt - regSitze) + '</b></span></div></div>';
    var zeilen = nachGroesse.map(function (x) {
      return '<button type="button" class="partei-zeile" data-partei="' + esc(x.partei) + '" style="--pf:' + f(x.partei) + '">' +
        '<span class="pz-farbe"></span><span class="pz-name"><b>' + esc(x.partei) + '</b><small>' + esc(NAME[x.partei] || '') + '</small></span>' +
        '<span class="pz-sitze"><b>' + x.sitze + '</b><small>' + (x.sitze === 1 ? 'Sitz' : 'Sitze') + '</small></span><span class="pz-rolle ' + (x.rolle === 'Regierung' ? 'reg' : '') + '">' + (x.rolle === 'Regierung' ? 'regiert' : 'Opposition') + '</span>' +
        '<span class="pz-pfeil" aria-hidden="true">›</span></button>'; }).join('');
    var draussen = bt.nicht_im_bundestag ? Object.keys(bt.nicht_im_bundestag) : [];
    wurzel.querySelector('#bt-inhalt').innerHTML =
      '<p class="antwort">' + regFr.map(function (x) { return chip(x.partei); }).join('<span class="plus">+</span>') + '</p>' +
      '<p class="antwort-text">' + und(regFr.map(function (x) { return '<b>' + esc(x.partei) + '</b>'; })) + ' regieren zusammen (eine <a href="#wort-koalition" class="wort">Koalition</a>).' +
        (kanzler ? ' Bundeskanzler ist <b>' + esc(kanzler) + '</b>' + (kanzlerPartei ? ' (' + esc(kanzlerPartei) + ')' : '') + '.' : '') + '</p>' +
      svg + balken +
      '<p class="wahl-zeile erkl">Damit ein Gesetz durchkommt, braucht es mehr als die Hälfte der ' + gesamt + ' Sitze, also mindestens ' + mehrheit + '. Die Regierung hat ' + regSitze + '.</p>' +
      '<h4 class="unterzeile">Wer sitzt drin? <small>antippen für mehr</small></h4><div class="partei-liste">' + zeilen + '</div>' +
      (draussen.length ? '<p class="wahl-zeile klein">Knapp nicht reingekommen: ' + draussen.map(function (k) { return '<b>' + esc(k) + '</b> mit ' + zahl(bt.nicht_im_bundestag[k]) + ' %'; }).join(', ') +
        '. Eine Partei braucht mindestens 5 % der Stimmen (<a href="#wort-huerde" class="wort">5-%-Hürde</a>).</p>' : '') +
      '<p class="wahl-zeile klein">Gewählt am ' + datum(bt.wahl_datum) + (bt.naechste_wahl ? ' · nächste Bundestagswahl: ' + esc(bt.naechste_wahl) : '') + '</p>' +
      (bt.aenderungen_seit_wahl ? '<details class="wahl-mehr"><summary>Was sich seit der Wahl geändert hat</summary><p>' + esc(bt.aenderungen_seit_wahl) + '</p></details>' : '');
    var hk = wurzel.querySelector('.halbkreis');
    function markieren(p) { hk.classList.toggle('fokus', !!p); hk.querySelectorAll('circle').forEach(function (c) { c.classList.toggle('an', c.getAttribute('data-p') === p); }); }

    /* ---------- Länder: Wer regiert mein Bundesland? ---------- */
    var auswahl = wurzel.querySelector('#land-wahl'), land = wurzel.querySelector('#land-info'), liste = wurzel.querySelector('#laender-liste');
    auswahl.innerHTML = '<option value="">Auswählen …</option>' + laender.map(function (l) { return '<option value="' + esc(l.kuerzel) + '">' + esc(l.land) + '</option>'; }).join('');
    function mpText(l) { var r = l.regierung || {}; return r.ministerpraesident ? esc(r.titel || 'Ministerpräsident') + ': <b>' + esc(r.ministerpraesident) + '</b>' + (r.partei_mp ? ' (' + esc(r.partei_mp) + ')' : '') : ''; }
    liste.innerHTML = laender.map(function (l) { var k = (l.regierung && l.regierung.koalition) || [];
      return '<button type="button" class="land-zeile" data-land="' + esc(l.kuerzel) + '"><span class="lz-name">' + esc(l.land) + (l.regierung && l.regierung.laeuft ? ' <em>Regierung wird gebildet</em>' : '') + '</span>' +
        '<span class="lz-reg">' + k.map(function (p) { return '<span class="mini' + (hell(p) ? ' hell' : '') + '" style="--pf:' + f(p) + '">' + esc(p) + '</span>'; }).join('') + '</span><span class="pz-pfeil" aria-hidden="true">›</span></button>'; }).join('');
    function landZeigen(k, scrollen) {
      var l = laender.filter(function (x) { return x.kuerzel === k; })[0];
      liste.querySelectorAll('.land-zeile').forEach(function (b) { b.classList.toggle('gewaehlt', b.getAttribute('data-land') === k); });
      if (!l) { land.hidden = true; return; }
      auswahl.value = k; speicher('mz-land', k);
      var erg = (l.ergebnis || []).slice().sort(function (a, b) { var x = a.partei === 'Sonstige', y = b.partei === 'Sonstige'; return x !== y ? (x ? 1 : -1) : (b.prozent || 0) - (a.prozent || 0); });
      var max = Math.max.apply(null, erg.map(function (e) { return e.prozent || 0; }).concat([1])), r = l.regierung || {}, ko = r.koalition || [];
      land.innerHTML = '<h4 class="land-titel">' + esc(l.land) + '</h4>' +
        '<p class="antwort">' + (ko.length ? ko.map(function (p) { return chip(p); }).join('<span class="plus">+</span>') : '–') + '</p>' +
        '<p class="antwort-text">' + (ko.length === 1 ? '<b>' + esc(ko[0]) + '</b> regiert allein.' : und(ko.map(function (p) { return '<b>' + esc(p) + '</b>'; })) + ' regieren zusammen.') + (mpText(l) ? ' ' + mpText(l) + '.' : '') + '</p>' +
        (r.hinweis ? (r.laeuft ? '<p class="wahl-hinweis">' + esc(r.hinweis) + '</p>' : '<p class="wahl-zeile klein">' + esc(r.hinweis) + '</p>') : '') +
        '<h4 class="unterzeile">So wurde gewählt <small>Landtagswahl am ' + datum(l.letzte_wahl) + '</small></h4>' +
        '<div class="balken-liste">' + erg.map(function (e) { var so = e.partei === 'Sonstige';
          return '<' + (so ? 'div' : 'button type="button"') + ' class="balken-zeile"' + (so ? '' : ' data-partei="' + esc(e.partei) + '"') + '><span class="bz-name">' + esc(so ? 'Andere' : e.partei) + '</span>' +
            '<span class="bz-balken"><i style="width:' + (100 * (e.prozent || 0) / max).toFixed(1) + '%;background:' + f(e.partei) + '"></i></span><span class="bz-zahl">' + zahl(e.prozent) + ' %' +
            (e.sitze != null ? '<small>' + e.sitze + ' Sitze</small>' : '<small>nicht drin</small>') + '</span></' + (so ? 'div' : 'button') + '>'; }).join('') + '</div>' +
        (l.sitze_gesamt ? '<p class="wahl-zeile klein">Der Landtag hat ' + l.sitze_gesamt + ' Sitze, Mehrheit ab ' + (Math.floor(l.sitze_gesamt / 2) + 1) + '.' + (l.naechste_wahl ? ' Nächste Wahl: ' + esc(l.naechste_wahl) + '.' : '') + '</p>' : '') +
        (l.hinweis ? '<details class="wahl-mehr"><summary>Mehr zur Wahl</summary><p>' + esc(l.hinweis) + '</p></details>' : '') +
        quellenHtml(l.quellen);
      land.hidden = false;
      if (scrollen) land.scrollIntoView({ behavior: sanft(), block: 'start' });
    }
    auswahl.addEventListener('change', function () { landZeigen(auswahl.value, false); });
    liste.addEventListener('click', function (e) { var b = e.target.closest('.land-zeile'); if (b) landZeigen(b.getAttribute('data-land'), true); });
    var gemerkt = speicher('mz-land'); if (gemerkt) landZeigen(gemerkt, false);

    /* Wer regiert wo mit? */
    var mit = {}; laender.forEach(function (l) { ((l.regierung && l.regierung.koalition) || []).forEach(function (p) { (mit[p] = mit[p] || { n: 0, spitze: 0 }).n++; if (l.regierung.partei_mp === p) mit[p].spitze++; }); });
    wurzel.querySelector('#mit-liste').innerHTML = Object.keys(mit).sort(function (a, b) { return mit[b].n - mit[a].n || mit[b].spitze - mit[a].spitze; }).map(function (p) {
      return '<button type="button" class="balken-zeile" data-partei="' + esc(p) + '"><span class="bz-name">' + esc(p) + '</span><span class="bz-balken"><i style="width:' + (100 * mit[p].n / 16).toFixed(1) + '%;background:' + f(p) + '"></i></span>' +
        '<span class="bz-zahl">' + mit[p].n + ' von 16' + '' + '</span></button>'; }).join('');

    /* ---------- Partei-Blatt ---------- */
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
        (NAME[name] && NAME[name] !== name ? '<p class="voll-name">' + esc(NAME[name]) + '</p>' : '') +
        (ERKLAER[name] ? '<p class="wahl-zeile">' + esc(ERKLAER[name]) + '</p>' : '') +
        '<dl class="steckbrief">' +
        '<dt>Bundestag</dt><dd>' + (btf ? btf.sitze + ' von ' + gesamt + ' Sitzen · ' + (btf.rolle === 'Regierung' ? '<b>regiert</b>' : 'Opposition') +
          (btf.zweitstimmen_prozent != null ? '<small>' + zahl(btf.zweitstimmen_prozent) + ' % bei der Wahl ' + (bt.wahl_datum || '').slice(0, 4) + '</small>' : '') : 'nicht drin') + '</dd>' +
        '<dt>Regiert mit in</dt><dd>' + (regLand.length ? regLand.length + ' von 16 Ländern<small>' + esc(und(regLand.map(function (l) { return l.land; }))) + '</small>' : 'keinem Bundesland') + '</dd>' +
        (mpLand.length ? '<dt>Stellt den Chef in</dt><dd>' + esc(und(mpLand.map(function (l) { return l.land; }))) + '</dd>' : '') +
        '<dt>In Landtagen</dt><dd>' + inLand.length + ' von 16</dd>' +
        steck.map(function (s) { return (s.vorsitz || s.hinweis ? '<dt>Vorsitz' + (steck.length > 1 ? ' ' + esc(s.partei) : '') + '</dt><dd>' + esc(s.vorsitz || s.hinweis) + '</dd>' : '') +
          (s.gegruendet ? '<dt>Gegründet' + (steck.length > 1 ? ' ' + esc(s.partei) : '') + '</dt><dd>' + s.gegruendet + '</dd>' : ''); }).join('') + '</dl>' +
        steck.filter(function (s) { return s.website; }).map(function (s) { return '<a class="partei-web" href="' + esc(s.website) + '" rel="noopener">Website ' + esc(s.partei) + ' ›</a>'; }).join(' ');
      pInfo.hidden = false; grund.hidden = false; pInfo.scrollTop = 0; markieren(fr.some(function (x) { return x.partei === name; }) ? name : (btf ? btf.partei : null));
      var z = pInfo.querySelector('.zu'); if (z) z.focus({ preventScroll: true });
    }
    var grund = document.createElement('div'); grund.className = 'partei-grund'; grund.hidden = true; document.body.appendChild(grund); document.body.appendChild(pInfo);
    function zu() { pInfo.hidden = true; grund.hidden = true; markieren(null); }
    grund.addEventListener('click', zu);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pInfo.hidden) zu(); });
    pInfo.addEventListener('click', function (e) { if (e.target.closest('.zu')) zu(); });
    document.addEventListener('click', function (e) { var c = e.target.closest('[data-partei]'); if (!c || !wurzel.contains(c) && !pInfo.contains(c)) return; parteiZeigen(c.getAttribute('data-partei')); });
    /* Begriffe: Link öffnet die Erklärung unten */
    wurzel.addEventListener('click', function (e) { var a = e.target.closest('a.wort'); if (!a) return; var d = document.querySelector(a.getAttribute('href')); if (!d) return; e.preventDefault(); d.open = true; d.scrollIntoView({ behavior: sanft(), block: 'center' }); });

    function quellenHtml(q) { if (!q || !q.length) return ''; var zaehl = {}, gesehen = {};
      q.forEach(function (u) { var h = host(u); zaehl[h] = (zaehl[h] || 0) + 1; });
      return '<p class="quelle wahl-quelle">' + q.map(function (u) { var h = host(u); gesehen[h] = (gesehen[h] || 0) + 1;
        return '<a href="' + esc(u) + '" rel="noopener">' + esc(h) + (zaehl[h] > 1 ? ' ' + gesehen[h] : '') + '</a>'; }).join(' · ') + '</p>'; }
    function host(u) { try { return new URL(u).hostname.replace(/^www\./, '').replace(/^de\.wikipedia\.org$/, 'Wikipedia'); } catch (e) { return 'Link'; } }
    wurzel.querySelector('#bt-quellen').innerHTML = quellenHtml(bt.quellen);
    wurzel.querySelector('#wahl-stand').textContent = 'Stand: ' + datum(D.stand);
  }
})();
