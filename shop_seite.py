"""Shop, 2. Fassung (2026-11-29, Nicolas: „sieht trash aus“, „muss dunkel sein, damit er edel aussieht“, Bilder nicht anschneiden).
Dunkle Seite, großes Kampagnenbild, Galerie in voller Bildgröße, kurzer Text mit Haltung, Kappe/Sticker als „Als Nächstes“.
Die Hoodie-Bilder sind KI-Entwürfe von Nicolas (Downloads/HODDIE) und auf der Seite gekennzeichnet."""

BILDER = [("bild_1", "Sie im Hoodie, von hinten, auf einer Treppe"), ("bild_2", "Sie im Hoodie, von vorne"), ("bild_3", "Er im Hoodie, von hinten, in einer Halle"),
          ("front", "Hoodie von vorne"), ("back", "Hoodie von hinten mit Stoppschild"), ("backprint", "Stick in Nahaufnahme"), ("zipper", "Zipper „161“"), ("aermel", "Tunnelzug am Ärmel")]

GROESSEN = "".join(f'<button type="button" aria-pressed="false">{g}</button>' for g in ("S", "M", "L", "XL", "XXL"))

WAGEN = ('<button type="button" class="wagen" aria-label="Einkaufswagen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3 H5 L7.4 14.2 A1.5 1.5 0 0 0 8.9 15.4 H18.6 '
         'A1.5 1.5 0 0 0 20 14.3 L21.8 7 H6.3 M9 20.5 A1.6 1.6 0 1 0 9 17.3 A1.6 1.6 0 1 0 9 20.5 Z M18 20.5 A1.6 1.6 0 1 0 18 17.3 A1.6 1.6 0 1 0 18 20.5 Z" fill="none" '
         'stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg><span class="anzahl">0</span></button>')


import json
PRODUKTE = json.loads(r'''[{"id": "hoodie", "name": "STOP – F*cking Fascists", "art": "Hoodie", "kicker": "Drop 01 · Hoodie · Teddy-Fleece", "groessen": true, "story": null, "bilder": null, "kachel": "bilder/shop/hoodie/bild_1.jpg"}, {"id": "shirt", "name": "STOP – F*cking Fascists", "art": "T-Shirt", "kicker": "Drop 01 · T-Shirt · 5 Farben", "groessen": true, "story": "Das Stoppschild für jeden Tag. Groß auf dem Rücken, in Schwarz, Charcoal, Creme, Ziegelrot und Navy.", "bilder": [["bilder/shop/drop01/worn-shirt-schwarz.jpg", "Schwarzes Shirt getragen, von hinten"], ["bilder/shop/drop01/worn-shirt-rot.jpg", "Rotes Shirt getragen"], ["bilder/shop/drop01/03-shirt-black.jpg", "Shirt schwarz"], ["bilder/shop/drop01/04-shirt-washed-charcoal.jpg", "Shirt charcoal"], ["bilder/shop/drop01/05-shirt-cream.jpg", "Shirt creme"], ["bilder/shop/drop01/06-shirt-brick-red.jpg", "Shirt ziegelrot"], ["bilder/shop/drop01/07-shirt-navy.jpg", "Shirt navy"]], "kachel": "bilder/shop/drop01/worn-shirt-schwarz.jpg"}, {"id": "beutel", "name": "STOP – F*cking Fascists", "art": "Stoffbeutel", "kicker": "Drop 01 · Stoffbeutel", "groessen": false, "story": "Für Einkauf, Uni und Demo. Und alle hinter dir an der Kasse lesen mit.", "bilder": [["bilder/shop/drop01/worn-tote.jpg", "Stoffbeutel getragen"], ["bilder/shop/drop01/08-tote.jpg", "Stoffbeutel schwarz"]], "kachel": "bilder/shop/drop01/worn-tote.jpg"}, {"id": "sticker", "name": "STOP – F*cking Fascists", "art": "Sticker", "kicker": "Drop 01 · Sticker · 5 × 5 cm · auch Holo und Label", "groessen": false, "story": "Klein, 5 × 5 cm, in 6 Varianten von Schwarz über Stoppschild-Rot bis Regenbogen. Eine klare Linie für überall, wo eine fehlt.", "bilder": [["bilder/shop/drop01/sticker-bogen-6-varianten.jpg", "Stickerbogen mit 6 Varianten: weiße Outline, schwarze Outline, schwarz, weiß, rot und Holo"], ["bilder/shop/drop01/sticker-laterne-standard.jpg", "Kleiner Sticker an einer Laterne"], ["bilder/shop/drop01/sticker-laterne-holo.jpg", "Holo-Sticker an einer Laterne"], ["bilder/shop/drop01/neu-S06.jpg", "Holo-Sticker am Fahrrad"], ["bilder/shop/drop01/label-sticker-bogen.jpg", "Bogen mit Label-Stickern F*CKING FASCISTS"], ["bilder/shop/drop01/stoppschild-label.jpg", "Altes Stoppschild im Atelier, darunter der Label-Sticker F*CKING FASCISTS"]], "kachel": "bilder/shop/drop01/sticker-bogen-6-varianten.jpg"}, {"id": "pins", "name": "STOP – F*cking Fascists", "art": "Pins", "kicker": "Drop 01 · Anstecker aus Metall", "groessen": false, "story": "Klein, aus Metall, nicht zu übersehen. Für Jacke, Tasche und Kappe.", "bilder": [["bilder/shop/drop01/worn-pin.jpg", "Pin am Hoodie"], ["bilder/shop/drop01/12-pin-stop.jpg", "Pin STOP"]], "kachel": "bilder/shop/drop01/worn-pin.jpg"}, {"id": "aufnaeher", "name": "STOP – F*cking Fascists", "art": "Aufnäher", "kicker": "Drop 01 · Bügelpatch · gestickt", "groessen": false, "story": "Gestickt wie auf dem Hoodie, zum Aufbügeln. Einmal heiß drüber, und deine Jacke, Tasche oder Jeans zieht eine klare Linie.", "bilder": [["bilder/shop/drop01/buegelpatch-jackenaermel.jpg", "Bügelpatch am Ärmel einer dunklen Jacke"], ["bilder/shop/drop01/buegelpatch-stoffbeutel-bahn.jpg?v=2", "Bügelpatch auf einem schwarzen Stoffbeutel in der Bahn"], ["bilder/shop/drop01/buegelpatch-aufbuegeln-jeansjacke.jpg?v=2", "Bügelpatch wird mit Backpapier auf eine Jeansjacke gebügelt"], ["bilder/shop/drop01/buegelpatch-rueckseite-klebefolie.jpg", "Zwei Bügelpatches, einer zeigt die Rückseite mit Klebefolie"]], "kachel": "bilder/shop/drop01/buegelpatch-jackenaermel.jpg"}, {"id": "postkarte", "name": "STOP – F*cking Fascists", "art": "Postkarte", "kicker": "Drop 01 · Postkarte", "groessen": false, "story": "Das Stoppschild zum Verschicken oder an die Pinnwand.", "bilder": [["bilder/shop/drop01/postkarte-pinnwand.jpg", "Postkarte an der Pinnwand"], ["bilder/shop/drop01/postkarte-rueckseite.jpg", "Rückseite der Postkarte mit Briefmarkenfeld und Adresslinien"]], "kachel": "bilder/shop/drop01/postkarte-pinnwand.jpg"}]''')


def inhalt():
    gal = "".join(f'<img class="zoombar" src="bilder/shop/hoodie/{n}.jpg" alt="{t}" loading="{"eager" if i < 2 else "lazy"}">' for i, (n, t) in enumerate(BILDER))
    punkte = "<i></i>" * len(BILDER)
    import json as _j
    KACHELN = "".join(f'<button type="button" role="listitem" class="kachel{" an" if i == 0 else ""}" data-produkt="{x["id"]}"><img src="{x["kachel"]}" alt="" loading="lazy"><b>{x["art"]}</b></button>' for i, x in enumerate(PRODUKTE))
    daten = _j.dumps(PRODUKTE, ensure_ascii=False).replace('</', '<\\/')
    return CSS + f'''<div class="wrap shop-wrap">
  <section class="shop-held" aria-label="STOP – F*cking Fascists">
    <img src="bilder/shop/hoodie/backprint_gross.jpg" alt="Gesticktes Stoppschild „STOP – F*cking Fascists“ auf Teddy-Fleece, Nahaufnahme" class="held-bild zoombar">
  </section>
  <section class="gruppe" id="shop">
    <span id="kleidung"></span>
    <article class="produkt shop-produkt" id="hoodie" data-name="STOP – F*cking Fascists" data-art="Hoodie" data-bild="bilder/shop/hoodie/back.jpg">
      <div class="produkt-kopf">
        <span class="kicker">Drop 01 · Hoodie · Teddy-Fleece</span>
        <h1 class="stick">STOP – F*cking Fascists</h1>
        <p class="slogan-stick">Eine klare Linie. Und die überfährt man nicht.</p>
      </div>
      <div class="zipper" id="zipper">
        <div class="tasche">
          <div class="tasche-inhalt">
            <div class="galerie" role="region" aria-label="Bilder vom Hoodie, zum Wischen und Antippen">{gal}</div>
            <div class="galerie-punkte" aria-hidden="true">{punkte}</div>
          </div>
          <div class="klappe" aria-hidden="true"><span class="reihe-unten"></span><span class="klappe-kante"></span><span class="klappe-tipp">Aufziehen <span class="pfeil-zieh">→</span></span></div>
          <span class="reihe-oben" aria-hidden="true"></span><span class="reihe-zu" aria-hidden="true"></span>
          <button type="button" class="zip-zug" aria-expanded="false" aria-controls="hinter-zip" aria-label="Reißverschluss aufziehen, um den Hoodie zu sehen"><img class="lasche" src="bilder/shop/zip/zug_lasche.png?v=2" alt="" draggable="false"><img class="koerper" src="bilder/shop/zip/zug_koerper.png?v=2" alt="" draggable="false"></button>
        </div>
      </div>
      <div class="hinter-zip" id="hinter-zip">
        <div class="produkt-text">
          <p class="story" data-einfach="Ein schwarzer Pulli mit Kapuze. Hinten ist ein großes Stopp-Schild gegen Nazis.">Weich wie ein Teddy, deutlich wie ein Verkehrsschild. Auf dem Rücken das Stoppschild, an Kapuze und Ärmeln die Linie, die man nicht überfährt.</p>
          <p class="lesarten"><b>Zwei Lesarten, beide richtig</b>Stoppt die Faschisten. Und: Hört auf, mit ihnen ins Bett zu steigen.</p>
          <div class="groessen" role="group" aria-label="Größe wählen"><span>Größe</span>{GROESSEN}</div>
          <details class="groessen-tabelle"><summary>Größentabelle</summary><p>Kommt, sobald die genauen Maße feststehen.</p></details>
          <p class="bald-info"><b>Noch nicht bestellbar.</b> Leg ihn schon mal in den Warenkorb, Preis und Start kommen bald.</p>
          <button type="button" class="in-korb">In den Warenkorb</button>
          <p class="hinweis-klein">Die Bilder sind Entwürfe (KI-Visualisierung), das fertige Teil kann leicht abweichen.</p>
        </div>
        <span class="streifen" aria-hidden="true"></span>
        <div class="bald-kopf" id="lifestyle"><span class="kicker">Mehr aus Drop 01</span></div>
        <div class="produkt-kacheln" role="list">{KACHELN}</div>
      </div>
    </article>
  </section>
  {WAGEN}
  <script id="produkte-daten" type="application/json">{daten}</script>
  <script src="/js/warenkorb.js?v=22" defer></script>
</div>'''

CSS = """<style>
/* ===== Shop dunkel (2. Fassung 2026-11-29) ===== */
html:has(body.shop-dunkel), body.shop-dunkel { background: #0b0b0c !important; }
body.shop-dunkel .raster-ebene { opacity: 0.3; filter: grayscale(1) brightness(0.6); }
body.shop-dunkel .kopfband { background: #0b0b0c; } body.shop-dunkel .kopfband::before { opacity: 0.25; filter: grayscale(1); }
.shop-wrap { gap: 2.4rem; padding-top: 0; }
.shop-wrap .kicker { display: block; font: 700 0.68rem var(--sans); letter-spacing: 0.22em; text-transform: uppercase; color: #a8a29a; }
.shop-held { position: relative; margin-inline: calc(50% - 50vw); }
.shop-held .held-bild { display: block; width: 100%; height: min(118vw, 46rem); object-fit: cover; object-position: 50% 14%; }
.shop-held::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,11,12,0.85) 0, rgba(11,11,12,0) 24%, rgba(11,11,12,0) 55%, rgba(11,11,12,0.85) 85%, #0b0b0c 100%); height: min(118vw, 46rem); bottom: auto; pointer-events: none; }
.shop-produkt { color: #f3efe8; display: grid; grid-template-columns: minmax(0, 1fr); gap: 0.4rem; }
.hinter-zip, .hinter-innen { min-width: 0; }
.shop-produkt .galerie { display: flex; gap: 0.6rem; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; margin: 0; margin-inline: calc(50% - 50vw); padding-inline: calc((100vw - min(33rem, 84vw)) / 2); scroll-padding-inline: calc((100vw - min(33rem, 84vw)) / 2); }
.shop-produkt .galerie::-webkit-scrollbar { display: none; }
.shop-produkt .galerie img { flex: 0 0 auto; height: min(100vw, 32rem); width: auto; max-width: none; aspect-ratio: auto; object-fit: contain; scroll-snap-align: start; background: #161617; box-shadow: none; }
.shop-produkt .galerie-punkte { display: flex; justify-content: center; gap: 0.4rem; margin: 0.6rem 0 1.2rem; }
.shop-produkt .galerie-punkte i { width: 0.4rem; height: 0.4rem; border-radius: 50%; background: #444; transition: background 0.2s, transform 0.2s; }
.shop-produkt .galerie-punkte i.an { background: #f3efe8; transform: scale(1.3); }
.produkt-text { display: grid; gap: 0.9rem; }
.shop-produkt h2 { margin: 0; font: 900 2rem/1 var(--sans) !important; letter-spacing: -0.01em; text-transform: uppercase; color: #f3efe8; background: none !important; background-image: none !important; padding: 0 !important; transform: none !important; border: 0 !important; }
.shop-produkt h2::before, .shop-produkt h2::after { display: none !important; }
.produkt-text .story { margin: 0; font: 400 1.02rem/1.6 var(--lesen); color: #d8d2c9; }
.produkt-text .lesarten { margin: 0.2rem 0; padding: 1rem 1.1rem; border-left: 3px solid #c8603a; background: #161617; font: 400 1rem/1.55 var(--lesen); color: #f3efe8; }
.produkt-text .lesarten b { display: block; font: 700 0.7rem var(--sans); letter-spacing: 0.18em; text-transform: uppercase; color: #e48a65; margin-bottom: 0.35rem; }
.produkt-text .details { margin: 0; padding: 0; list-style: none; border-top: 1px solid #2a2a2c; }
.produkt-text .details li { padding: 0.65rem 0; border-bottom: 1px solid #2a2a2c; font: 500 0.92rem var(--sans); color: #d8d2c9; }
.shop-produkt .groessen { display: flex; flex-wrap: wrap; gap: 0.45rem; align-items: center; margin: 0.4rem 0 0; }
.shop-produkt .groessen span { width: 100%; font: 700 0.68rem var(--sans); letter-spacing: 0.2em; text-transform: uppercase; color: #a8a29a; margin: 0; }
.shop-produkt .groessen button { min-width: 3.1rem; padding: 0.7rem 0.6rem; border: 1px solid #4a4a4d; background: transparent; color: #f3efe8; font: 700 0.85rem var(--sans); cursor: pointer; }
.shop-produkt .groessen button[aria-pressed="true"] { background: #f3efe8; color: #0b0b0c; border-color: #f3efe8; }
.shop-produkt button.in-korb { width: 100%; padding: 1.05rem; border: 0; background: #c8603a !important; background-image: none !important; color: #fff; font: 800 0.88rem var(--sans); letter-spacing: 0.16em; text-transform: uppercase; cursor: pointer; transform: none !important; box-shadow: none; }
.shop-produkt button.in-korb.drin { background: #3f7a3a !important; }
.bald-info { margin: 0.2rem 0 0; font: 400 0.9rem/1.5 var(--sans); color: #d8d2c9; }
.bald-info b { color: #f3efe8; }
.hinweis-klein { margin: 0; font: 400 0.78rem/1.5 var(--sans); color: #8a857e; }
.produkt-kacheln { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.6rem; }
.produkt-kacheln .kachel { display: grid; gap: 0.3rem; padding: 0.35rem 0.35rem 0.5rem; border: 2px dashed rgba(236,232,225,0.3); border-radius: 10px; background: rgba(0,0,0,0.3); color: #ece8e1; cursor: pointer; text-align: center; }
.produkt-kacheln .kachel img { width: 100%; aspect-ratio: 1; object-fit: cover; border-radius: 6px; }
.produkt-kacheln .kachel b { font: 800 0.72rem var(--sans); letter-spacing: 0.06em; text-transform: uppercase; }
.produkt-kacheln .kachel.an { border-color: #c8603a; border-style: solid; background: rgba(200,96,58,0.15); }
.bald-kopf { margin-top: 0.6rem; border-top: 1px solid #2a2a2c; padding-top: 1.4rem; }
.bald-reihe { display: grid; grid-template-columns: 1fr 1fr; gap: 0.9rem; }
.bald-reihe.drei { grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.6rem; }
.bald-reihe.drei .bald-bild span { font-size: 0.95rem !important; }
.bald-teil { display: grid; gap: 0.3rem; color: #f3efe8; }
.bald-teil .bald-bild { aspect-ratio: 4 / 5; overflow: hidden; background: #161617; border: 1px solid #2a2a2c; display: grid; place-items: center; text-align: center; padding: 0.8rem; }
.bald-teil .bald-bild span { font: 900 1.25rem/1.05 var(--sans); text-transform: uppercase; color: transparent; -webkit-text-stroke: 1px #6b6762; }  /* statt verschwommener Bilder (Nicolas 2026-11-29) */
.bald-teil img { width: 100%; height: 100%; object-fit: cover; image-rendering: pixelated; filter: blur(6px) brightness(0.55) grayscale(0.4); transform: scale(1.15); }
.bald-teil b { font: 800 0.9rem var(--sans); text-transform: uppercase; margin-top: 0.3rem; }
.bald-teil small { font: 600 0.72rem var(--sans); letter-spacing: 0.12em; text-transform: uppercase; color: #8a857e; }
body.shop-dunkel .wagen { background: #f3efe8 !important; background-image: none !important; color: #0b0b0c !important; }
body.shop-dunkel .wagen .anzahl { background: #c8603a; color: #fff; }
@media (min-width: 700px) { .shop-held, .shop-produkt .galerie { margin-inline: 0; } .shop-produkt .galerie { padding-inline: 0; scroll-padding-inline: 0; } .shop-held .held-bild { height: 40rem; } .held-text { width: auto; left: 1.4rem; right: 1.4rem; } }
html.kontrast body.shop-dunkel .produkt-text .story, html.kontrast body.shop-dunkel 
/* ===== Teddy-Fassung (Nicolas 2026-11-29): alles Schwarze ist Teddy-Fleece, Schrift wirkt hineingestickt ===== */
html:has(body.shop-dunkel), body.shop-dunkel { background: #070707 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px !important; }
body.shop-dunkel .raster-ebene { display: none; }
body.shop-dunkel .oben { display: none !important; }
body.shop-dunkel .kopfband { background: linear-gradient(to bottom, rgba(8,8,8,0.7), rgba(8,8,8,0)) !important; }
body.shop-dunkel .kopfband::before, body.shop-dunkel .kopfband::after { display: none; }
body.shop-dunkel .fussband { background: linear-gradient(to top, rgba(8,8,8,0.9), rgba(8,8,8,0)) !important; }
.shop-held { margin-top: 6rem; display: grid; place-items: center; }  /* mehr Luft nach oben, Logo liegt unter dem dunklen Kopfband (Nicolas 2026-11-29) */
.shop-held::after { background: linear-gradient(180deg, rgba(14,14,14,0.9) 0, rgba(14,14,14,0) 22%, rgba(14,14,14,0) 70%, rgba(14,14,14,0.6) 100%) !important; height: auto !important; bottom: 0 !important; }
.shop-held .held-bild { width: min(75%, 26rem) !important; height: auto !important; aspect-ratio: 1; cursor: zoom-in; clip-path: polygon(30% 0, 70% 0, 97% 27%, 97% 69%, 70% 97%, 30% 97%, 3% 69%, 3% 27%); }  /* Achteck ausgeschnitten statt Rand ausblenden: das Weiß bleibt weiß (Nicolas 2026-11-29) */
.shop-held { filter: drop-shadow(0 8px 14px rgba(0,0,0,0.75)); }
.shop-held::after { display: none !important; }
.produkt-kopf { display: grid; gap: 0.5rem; text-align: center; justify-items: center; margin-top: -1rem; }
.shop-wrap { gap: 0 !important; }
#shop.gruppe { margin-top: -2.2rem; }
/* Warenkorb erst nach dem Aufziehen, sonst liegt er auf dem Zipper */
body.shop-dunkel:not(.zip-auf) .wagen:not(.voll) { opacity: 0; pointer-events: none; }
body.shop-dunkel .wagen { transition: opacity 0.4s; }
/* gestickte Schrift: hell, leicht erhaben, mit feiner Stichkante */
.stick, .shop-produkt h1.stick { margin: 0; font: 900 2.3rem/1.02 var(--sans) !important; text-transform: uppercase; color: #ece8e1 !important; letter-spacing: 0.01em;
  text-shadow: 0 1px 0 #bdb7ae, 0 2px 0 #8d877f, 0 3px 1px rgba(0,0,0,0.6), 0 6px 10px rgba(0,0,0,0.7); background: none !important; padding: 0 !important; transform: none !important; }
.stick::before, .stick::after { display: none !important; }
.slogan-stick { margin: 0; font: italic 400 1.05rem/1.4 var(--lesen); color: #d9d3ca; text-shadow: 0 1px 2px rgba(0,0,0,0.8); }
.shop-wrap .kicker { color: #bdb7ae !important; text-shadow: 0 1px 2px rgba(0,0,0,0.9); }
.produkt-text .story, .bald-info, .hinweis-klein { text-shadow: 0 1px 2px rgba(0,0,0,0.9); }
/* Flächen wie aufgenähte Patches: Teddy mit gestrichelter Naht */
.produkt-text .lesarten { background: rgba(0,0,0,0.25) url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px !important; border: 2px dashed rgba(236,232,225,0.4) !important; border-radius: 10px; padding: 1rem 1.1rem !important; box-shadow: inset 0 0 18px rgba(0,0,0,0.7); }
.shop-produkt .groessen button { border: 2px dashed rgba(236,232,225,0.45) !important; border-radius: 8px; background: rgba(0,0,0,0.3) !important; }
.shop-produkt .groessen button[aria-pressed="true"] { background: #ece8e1 !important; color: #111 !important; border-style: solid !important; }
.shop-produkt button.in-korb { border-radius: 10px; box-shadow: inset 0 0 0 3px #c8603a, inset 0 0 0 5px rgba(255,255,255,0.55), 0 6px 14px rgba(0,0,0,0.6) !important; }
.shop-produkt .galerie img { cursor: zoom-in; border-radius: 6px; }
.bald-teil .bald-bild { background: rgba(0,0,0,0.25) url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px !important; border: 2px dashed rgba(236,232,225,0.3) !important; border-radius: 10px; }
.bald-teil .bald-bild span { -webkit-text-stroke: 0 !important; color: #c9c3ba !important; text-shadow: 0 1px 0 #8d877f, 0 2px 3px rgba(0,0,0,0.8); }
.bald-kopf { border-top: 2px dashed rgba(236,232,225,0.2) !important; }
/* Warenkorb als runder Teddy-Patch */
body.shop-dunkel .wagen { width: 3.6rem; height: 3.6rem; padding: 0 !important; border-radius: 50% !important; justify-content: center; clip-path: none !important; transform: none !important;
  background: #151515 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px !important; color: #ece8e1 !important; border: 2px dashed rgba(236,232,225,0.55) !important; box-shadow: 0 6px 16px rgba(0,0,0,0.7) !important; }
body.shop-dunkel .wagen svg { width: 1.55rem; height: 1.55rem; }
body.shop-dunkel .wagen .anzahl { position: absolute; top: -0.25rem; right: -0.25rem; width: 1.35rem; height: 1.35rem; background: #c8603a !important; color: #fff !important; font: 800 0.72rem var(--sans); border-radius: 50%; display: grid; place-items: center; }
body.shop-dunkel .wagen:not(.voll) .anzahl { display: none; }
/* Fahrbahn-Streifen wie an Kapuze und Ärmeln, als Trenner (Nicolas 2026-11-29: „gestrichelte Linie für ein einheitliches Design“) */
.streifen { display: block; height: 0.55rem; margin: 0.4rem calc(50% - 50vw); background: repeating-linear-gradient(90deg, #ece8e1 0 2.2rem, transparent 2.2rem 3.4rem);
  box-shadow: 0 2px 4px rgba(0,0,0,0.6); opacity: 0.92; }
@media (min-width: 700px) { .streifen { margin-inline: 0; } }
/* Zipper 3 (Nicolas 2026-11-29): eine Tasche über die ganze Breite. Unter einer Teddy-Klappe liegen die Fotos.
   Ziehen öffnet die Klappe V-förmig hinter dem Zug, durch den Spalt sieht man die Fotos; ganz auf = Klappe fällt weg, dann kommt der Rest. */
.zipper { position: relative; margin: 1.6rem 0 0 calc(50% - var(--vb, 100vw) / 2); width: var(--vb, 100vw); }
#hoodie.shop-produkt { transform: none !important; }  /* sonst kippt die Tasche schief */
.tasche { position: relative; height: calc(min(var(--vb, 100vw), 32rem) + 5rem); overflow: hidden; touch-action: pan-y; }
.tasche-inhalt { position: absolute; inset: 1.3rem 0 0; background: #070707 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px;  /* Teddy statt Schwarz (Nicolas 2026-11-29) */ box-shadow: inset 0 18px 22px -12px #000; padding-top: 2.2rem; }  /* mehr Luft unter dem Zipper (Nicolas 2026-11-29) */
.tasche-inhalt .galerie { padding-inline: calc((var(--vb, 100vw) - min(33rem, 84vw)) / 2); scroll-padding-inline: calc((var(--vb, 100vw) - min(33rem, 84vw)) / 2); margin: 0 !important; }
.klappe, .tasche { -webkit-user-select: none; user-select: none; }
.klappe { position: absolute; inset: 1.3rem 0 0; z-index: 2; background: #070707 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px; box-shadow: inset 0 10px 14px -8px rgba(0,0,0,0.9);
  clip-path: polygon(0 var(--d, 0px), var(--x, 0px) 0, 100% 0, 100% 100%, 0 100%); transform-origin: 50% 0; }
.klappe .reihe-unten { position: absolute; left: 0; top: var(--d, 0px); height: 1.25rem; width: var(--l, 0px); transform-origin: 0 0; transform: rotate(calc(var(--a, 0deg) * -1));
  background: url("/bilder/shop/zip/zaehne.png") 0 100% / auto 200% repeat-x; filter: drop-shadow(0 3px 4px rgba(0,0,0,0.8)); }
.reihe-oben { position: absolute; z-index: 3; left: 0; top: 0; height: 1.3rem; width: var(--x, 0px); background: url("/bilder/shop/zip/zaehne.png") 0 0 / auto 200% repeat-x; }
.reihe-zu { position: absolute; z-index: 3; top: 0; height: 2.6rem; left: var(--x, 0px); right: 0; background: url("/bilder/shop/zip/zaehne.png") 0 50% / auto 100% repeat-x; background-position: calc(var(--x, 0px) * -1) 50%; box-shadow: 0 3px 8px rgba(0,0,0,0.75); }
.klappe-tipp { position: absolute; left: 0; right: 0; top: 42%; text-align: center; font: 700 0.8rem var(--sans); letter-spacing: 0.24em; text-transform: uppercase; color: #cfc9c0; text-shadow: 0 1px 3px #000; }
.klappe-tipp .pfeil-zieh { display: inline-block; animation: pfeil-zieh 1.3s ease-in-out infinite; }
@keyframes pfeil-zieh { 50% { transform: translateX(6px); } }
.zip-zug { position: absolute; z-index: 4; top: 0.2rem; left: var(--x, 0px); width: 2.34rem; height: 5.2rem; margin-left: -1.17rem;  /* Schieber sitzt mittig auf der Zahnreihe (Nicolas 2026-11-30) */ padding: 0; border: 0; background: none; cursor: grab; touch-action: none; filter: drop-shadow(0 5px 6px rgba(0,0,0,0.85)); }
.zip-zug img { width: 100%; height: 100%; object-fit: contain; object-position: top; pointer-events: none; user-select: none; -webkit-user-drag: none; }
.zipper:not(.ziehen):not(.offen) .zip-zug { animation: zug-schubs 2.6s ease-in-out 1.5s infinite; }
@keyframes zug-schubs { 0%, 70%, 100% { translate: 0 0; } 80% { translate: 14px 0; } 90% { translate: 0 0; } }
/* ganz offen: Klappe klappt nach unten weg, Zug und Reihen verschwinden, die Tasche wird zur normalen Galerie */
.zipper.offen .zip-zug { animation: none; }
.zipper.offen .reihe-zu { display: none; }
.zipper.offen .reihe-oben { width: 100%; }
/* offen: untere Zahnreihe liegt sichtbar getrennt unter der oberen, mit dunklem Spalt – sieht klar geöffnet aus (Nicolas 2026-11-30) */
.zip-zug img { position: absolute; left: 0; width: 100%; height: auto; object-fit: fill; }
.zip-zug img.koerper { top: 0; height: 35.3%; z-index: 2; }
.zip-zug img.lasche { top: 22%; height: 78%; z-index: 1; transform-origin: 50% 2%; will-change: transform; }  /* nur der Anhänger schwingt (Nicolas 2026-11-29) */  /* Zug bleibt sichtbar rechts stehen (Nicolas 2026-11-29) */
/* Öffnen 3. Fassung (Nicolas 2026-11-30: „verbuggt, halb unscharf, verliert Deckkraft“): Die Klappe ist ein fester Stoffteil.
   Beim Aufgehen wird die V-Öffnung zur ganzen Kante, dann rutscht die Klappe mit ihrer Zahnreihe am oberen Rand komplett nach unten aus der Tasche – ohne Durchsichtigkeit, ohne Unschärfe. */
.klappe-kante { display: none; position: absolute; left: 0; right: 0; top: 0; height: 1.3rem; background: url("/bilder/shop/zip/zaehne.png") 0 100% / auto 200% repeat-x; filter: drop-shadow(0 3px 4px rgba(0,0,0,0.8)); }
.zipper.offen .klappe { clip-path: none; animation: klappe-faellt 0.7s cubic-bezier(0.55, 0, 0.8, 0.35) forwards; will-change: transform; }
.zipper.offen .klappe .reihe-unten, .zipper.offen .klappe-tipp { display: none; }
.zipper.offen .klappe-kante { display: block; }
@keyframes klappe-faellt { from { transform: translateY(0); } to { transform: translateY(102%); } }
.zipper.fertig .klappe { display: none; }  /* Maße bleiben gleich, damit nichts springt */
.hinter-zip { display: none; }
.hinter-zip.da { display: grid; gap: 0.4rem; animation: faellt 0.7s cubic-bezier(0.2, 1.2, 0.35, 1) both; }
@keyframes faellt { from { opacity: 0; } to { opacity: 1; } }
html.ruhig .zip-zug, html.ruhig .klappe-tipp .pfeil-zieh, html.ruhig .hinter-zip.da, html.ruhig .zipper.offen .klappe { animation: none !important; }
/* Pfeile für die Galerie, vor allem am Desktop (Nicolas 2026-11-29) */
.gal-pfeil { position: absolute; z-index: 1; top: calc(0.6rem + min(var(--vb, 100vw), 32rem) / 2); margin-top: -1.6rem; width: 3.2rem; height: 3.2rem; border-radius: 50%; border: 2px dashed rgba(236,232,225,0.6);
  background: #111 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px; color: #ece8e1; font: 700 1.6rem/1 var(--sans); cursor: pointer; box-shadow: 0 6px 14px rgba(0,0,0,0.7); transition: opacity 0.2s, transform 0.15s; }
.gal-pfeil:hover { transform: scale(1.08); }
.gal-pfeil.l { left: max(0.8rem, calc((var(--vb, 100vw) - min(33rem, 84vw)) / 2 - 4rem)); }
.gal-pfeil.r { right: 0.8rem; }
.gal-pfeil[disabled] { opacity: 0; pointer-events: none; }
@media (hover: none) and (pointer: coarse) { .gal-pfeil { display: none; } }
.galerie.zieht { cursor: grabbing; scroll-snap-type: none !important; }
.galerie.zieht img { pointer-events: none; }
.groessen-tabelle { margin-top: -0.2rem; }
.groessen-tabelle summary { cursor: pointer; font: 700 0.75rem var(--sans); letter-spacing: 0.14em; text-transform: uppercase; color: #bdb7ae; text-decoration: underline dashed rgba(236,232,225,0.4); text-underline-offset: 4px; list-style: none; }
.groessen-tabelle summary::-webkit-details-marker { display: none; }
.groessen-tabelle p { margin: 0.5rem 0 0; font: 400 0.85rem/1.5 var(--sans); color: #d8d2c9; }
/* Warenkorb-Blatt im Teddy-Look (Bugfix 2026-11-30: CSS fehlte nach dem Umbau) */
.korb-grund { position: fixed; inset: 0; z-index: 60; display: grid; place-items: center; padding: 1rem; background: rgba(5,5,5,0.7); -webkit-backdrop-filter: blur(12px); backdrop-filter: blur(12px); }
.korb-grund[hidden] { display: none; }
.korb-blatt { position: relative; width: min(26rem, 100%); max-height: 85vh; overflow: auto; padding: 1.3rem 1.1rem 1.1rem; color: #ece8e1; background: #111 url("/bilder/shop/teddy.jpg?v=2") 0 0 / 200px; border: 2px dashed rgba(236,232,225,0.45); border-radius: 14px; box-shadow: 0 16px 40px rgba(0,0,0,0.8); }
.korb-blatt::before { display: none !important; }
.korb-blatt h3 { margin: 0 0 0.6rem; font: 900 1.4rem var(--sans) !important; text-transform: uppercase; color: #ece8e1; background: none !important; padding: 0 !important; }
.korb-zu { position: absolute; top: 0.6rem; right: 0.7rem; width: 2.2rem; height: 2.2rem; border-radius: 50%; border: 0; background: rgba(0,0,0,0.5); color: #ece8e1; font: 800 1.1rem var(--sans); cursor: pointer; }
.korb-zeile { display: flex; align-items: center; gap: 0.7rem; padding: 0.7rem 0; border-bottom: 1px dashed rgba(236,232,225,0.25); }
.korb-zeile img { width: 3.4rem; height: 3.4rem; object-fit: cover; border-radius: 6px; flex: none; }
.kz-name { flex: 1; display: grid; font: 700 0.9rem var(--sans); } .kz-name small { opacity: 0.7; font-weight: 500; }
.kz-menge { display: flex; align-items: center; gap: 0.45rem; }
.kz-menge button { width: 2rem; height: 2rem; border-radius: 50%; border: 2px dashed rgba(236,232,225,0.5); background: transparent; color: #ece8e1; font: 800 1rem var(--sans); cursor: pointer; }
.korb-summe { text-align: right; font: 700 0.85rem var(--sans); margin: 0.6rem 0 0; opacity: 0.8; }
.korb-kasse { display: block; width: 100%; margin-top: 0.9rem; padding: 0.9rem; border: 0; border-radius: 10px; background: #c8603a; color: #fff; font: 800 0.9rem var(--sans); letter-spacing: 0.12em; text-transform: uppercase; opacity: 0.5; }
.korb-hinweis { font: 400 0.8rem/1.5 var(--sans); margin: 0.6rem 0 0; color: #bdb7ae; }
.korb-leer { font: italic 400 0.95rem var(--lesen); }
/* Bild-Zoom */
.zoom-grund { position: fixed; inset: 0; z-index: 60; background: rgba(5,5,5,0.94); display: grid; place-items: center; touch-action: pinch-zoom; }
.zoom-grund[hidden] { display: none; }
.zoom-flaeche { width: 100vw; height: 100vh; overflow: auto; display: grid; place-items: center; -webkit-overflow-scrolling: touch; }
.zoom-flaeche img { max-width: 100vw; max-height: 100vh; object-fit: contain; cursor: zoom-in; transition: none; }
.zoom-flaeche.gross { place-items: start; }
.zoom-flaeche.gross img { max-width: none; max-height: none; width: 250vw; cursor: zoom-out; }
.zoom-zu, .zoom-pfeil { position: fixed; z-index: 61; border: 0; background: rgba(20,20,20,0.75); color: #ece8e1; width: 2.8rem; height: 2.8rem; border-radius: 50%; font: 700 1.3rem var(--sans); cursor: pointer; }
.zoom-zu { top: calc(env(safe-area-inset-top, 0px) + 0.8rem); right: 0.8rem; }
.zoom-pfeil { top: 50%; margin-top: -1.4rem; } .zoom-pfeil.l { left: 0.6rem; } .zoom-pfeil.r { right: 0.6rem; }
.zoom-tipp { position: fixed; z-index: 61; bottom: calc(env(safe-area-inset-bottom, 0px) + 1rem); left: 0; right: 0; text-align: center; font: 600 0.78rem var(--sans); color: #aaa; }
/* Nicolas 2026-11-30: Fotos mittig statt am linken Rand einrasten, etwas Rand links/rechts, Ecken etwas runder */
.tasche-inhalt .galerie { padding-inline: calc((var(--vb, 100vw) - min(88vw, 32rem) * 0.6) / 2) !important; scroll-padding-inline: 0 !important; }
.tasche-inhalt .galerie img, .shop-produkt .galerie img { height: min(88vw, 32rem); scroll-snap-align: center; border-radius: 12px; }
.tasche-inhalt .galerie img.quer, .shop-produkt .galerie img.quer { height: auto; width: min(88vw, 32rem); align-self: center; }
.produkt-kacheln .kachel { border-radius: 14px; }
.produkt-kacheln .kachel img, .korb-zeile img { border-radius: 9px; }
</style>
"""
