"""Shop, 2. Fassung (2026-11-29, Nicolas: „sieht trash aus“, „muss dunkel sein, damit er edel aussieht“, Bilder nicht anschneiden).
Dunkle Seite, großes Kampagnenbild, Galerie in voller Bildgröße, kurzer Text mit Haltung, Kappe/Sticker als „Als Nächstes“.
Die Hoodie-Bilder sind KI-Entwürfe von Nicolas (Downloads/HODDIE) und auf der Seite gekennzeichnet."""

BILDER = [("bild_1", "Hoodie getragen, Rückseite, auf einer Treppe"), ("back", "Rückseite mit gesticktem Stoppschild"), ("bild_2", "Vorderseite getragen"),
          ("backprint", "Stick in Nahaufnahme"), ("front", "Vorderseite mit Bauchtasche"), ("zipper", "Zipper"), ("aermel", "Tunnelzug am Ärmel")]

GROESSEN = "".join(f'<button type="button" aria-pressed="false">{g}</button>' for g in ("S", "M", "L", "XL", "XXL"))

WAGEN = ('<button type="button" class="wagen" aria-label="Einkaufswagen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3 H5 L7.4 14.2 A1.5 1.5 0 0 0 8.9 15.4 H18.6 '
         'A1.5 1.5 0 0 0 20 14.3 L21.8 7 H6.3 M9 20.5 A1.6 1.6 0 1 0 9 17.3 A1.6 1.6 0 1 0 9 20.5 Z M18 20.5 A1.6 1.6 0 1 0 18 17.3 A1.6 1.6 0 1 0 18 20.5 Z" fill="none" '
         'stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg><span class="anzahl">0</span></button>')


def inhalt():
    gal = "".join(f'<img src="bilder/shop/hoodie/{n}.jpg" alt="{t}" loading="{"eager" if i < 2 else "lazy"}">' for i, (n, t) in enumerate(BILDER))
    punkte = "<i></i>" * len(BILDER)
    return CSS + f'''<svg class="fahrbahn" viewBox="0 0 400 1600" preserveAspectRatio="none" aria-hidden="true"><path id="fahrbahn-pfad" d="M300 -40 C 360 200, 40 300, 120 520 S 380 760, 260 980 S 20 1260, 200 1640" fill="none" stroke="#f3efe8" stroke-width="16" stroke-dasharray="70 52" stroke-linecap="butt"/></svg>
<div class="wrap shop-wrap">
  <section class="shop-held" aria-label="Drop 01">
    <img src="bilder/shop/hoodie/bild_3.jpg" alt="Person im STOP-Hoodie, von hinten, in einer Halle" class="held-bild">
    <div class="held-text">
      <span class="kicker">Drop 01 · Nekos News</span>
      <h1 class="schild-titel"><svg class="emblem" viewBox="0 0 200 200" aria-hidden="true">
        <polygon class="okt" points="58.6,6 141.4,6 194,58.6 194,141.4 141.4,194 58.6,194 6,141.4 6,58.6" fill="#111" stroke="#f3efe8" stroke-width="9"/>
        <polygon points="62,17 138,17 183,62 183,138 138,183 62,183 17,138 17,62" fill="none" stroke="#f3efe8" stroke-width="1.6" stroke-dasharray="3 3" opacity="0.55"/>
        <text x="100" y="108" text-anchor="middle" font-family="Libre Franklin, Arial Black, sans-serif" font-weight="900" font-size="47" fill="#f3efe8" letter-spacing="0.5">STOP</text>
        <g class="label"><rect x="50" y="124" width="100" height="40" rx="6" fill="#d9d4cc" stroke="#f3efe8" stroke-width="3"/>
        <text x="100" y="141" text-anchor="middle" font-family="Libre Franklin, Arial, sans-serif" font-weight="800" font-size="12.5" letter-spacing="0.6" fill="#111">F*CKING</text>
        <text x="100" y="157" text-anchor="middle" font-family="Libre Franklin, Arial, sans-serif" font-weight="800" font-size="12.5" letter-spacing="0.6" fill="#111">FASCISTS</text></g>
      </svg><span class="sr">STOP – F*cking Fascists</span></h1>
      <p>Eine klare Linie. Und die überfährt man nicht.</p>
      <a href="#hoodie" class="held-los">Zum Hoodie</a>
    </div>
  </section>
  <section class="gruppe" id="shop">
    <span id="kleidung"></span>
    <article class="produkt shop-produkt" id="hoodie" data-name="STOP – F*cking Fascists" data-art="Hoodie" data-bild="bilder/shop/hoodie/back.jpg">
      <div class="galerie" role="region" aria-label="Bilder vom Hoodie, zum Wischen">{gal}</div>
      <div class="galerie-punkte" aria-hidden="true">{punkte}</div>
      <div class="produkt-text">
        <span class="kicker">Hoodie · Teddy-Fleece · Oversized</span>
        <h2>STOP – F*cking Fascists</h2>
        <p class="story" data-einfach="Ein schwarzer Pulli mit Kapuze. Hinten ist ein großes Stopp-Schild gegen Nazis.">Die Stadt hat Regeln, über die keiner diskutiert. Am Achteck hältst du an, über die Linie fährst du nicht. Bei Faschismus sollte das genauso klar sein.</p>
        <p class="lesarten"><b>Zwei Lesarten, beide richtig</b>Stoppt die Faschisten. Und: Hört auf, mit ihnen ins Bett zu steigen.</p>
        <div class="groessen" role="group" aria-label="Größe wählen"><span>Größe</span>{GROESSEN}</div>
        <p class="bald-info"><b>Noch nicht bestellbar.</b> Leg ihn schon mal in den Warenkorb, Preis und Start kommen bald.</p>
        <button type="button" class="in-korb">In den Warenkorb</button>
        <p class="hinweis-klein">Die Bilder sind Entwürfe (KI-Visualisierung), das fertige Teil kann leicht abweichen.</p>
      </div>
    </article>
    <div class="bald-kopf" id="lifestyle"><span class="kicker">Als Nächstes</span></div>
    <div class="bald-reihe">
      <article class="bald-teil" id="kappe"><div class="bald-bild"><span>MENSCH.</span></div><small>Kappe · bald</small></article>
      <article class="bald-teil" id="sticker"><div class="bald-bild"><span>You are<br>the product</span></div><small>Sticker · bald</small></article>
    </div>
  </section>
  {WAGEN}
  <script src="/js/warenkorb.js" defer></script>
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
.held-text { position: relative; z-index: 1; margin-top: -5.5rem !important; width: min(33rem, 84vw); margin: 0 auto; color: #f3efe8; display: grid; gap: 0.5rem; }
.held-text h1 { margin: 0; font: 900 4.6rem/0.9 var(--sans); letter-spacing: -0.02em; color: #f3efe8; }
.held-text p { margin: 0; font: 400 1.05rem/1.4 var(--lesen); color: #d8d2c9; }
.held-los { justify-self: start; margin-top: 0.5rem; padding: 0.85rem 1.4rem 0.8rem; background: #f3efe8; color: #0b0b0c; font: 800 0.8rem var(--sans); letter-spacing: 0.14em; text-transform: uppercase; text-decoration: none; }
.shop-produkt { color: #f3efe8; display: grid; gap: 0.4rem; }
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
.bald-kopf { margin-top: 0.6rem; border-top: 1px solid #2a2a2c; padding-top: 1.4rem; }
.bald-reihe { display: grid; grid-template-columns: 1fr 1fr; gap: 0.9rem; }
.bald-teil { display: grid; gap: 0.3rem; color: #f3efe8; }
.bald-teil .bald-bild { aspect-ratio: 4 / 5; overflow: hidden; background: #161617; border: 1px solid #2a2a2c; display: grid; place-items: center; text-align: center; padding: 0.8rem; }
.bald-teil .bald-bild span { font: 900 1.25rem/1.05 var(--sans); text-transform: uppercase; color: transparent; -webkit-text-stroke: 1px #6b6762; }  /* statt verschwommener Bilder (Nicolas 2026-11-29) */
.bald-teil img { width: 100%; height: 100%; object-fit: cover; image-rendering: pixelated; filter: blur(6px) brightness(0.55) grayscale(0.4); transform: scale(1.15); }
.bald-teil b { font: 800 0.9rem var(--sans); text-transform: uppercase; margin-top: 0.3rem; }
.bald-teil small { font: 600 0.72rem var(--sans); letter-spacing: 0.12em; text-transform: uppercase; color: #8a857e; }
body.shop-dunkel .wagen { background: #f3efe8 !important; background-image: none !important; color: #0b0b0c !important; }
body.shop-dunkel .wagen .anzahl { background: #c8603a; color: #fff; }
@media (min-width: 700px) { .shop-held, .shop-produkt .galerie { margin-inline: 0; } .shop-produkt .galerie { padding-inline: 0; scroll-padding-inline: 0; } .shop-held .held-bild { height: 40rem; } .held-text { width: auto; left: 1.4rem; right: 1.4rem; } }
html.kontrast body.shop-dunkel .produkt-text .story, html.kontrast body.shop-dunkel .held-text p { color: #fff; }

/* Kopf blendet weich ins Menü über: Bild beginnt ganz oben */
body.shop-dunkel .oben { display: none !important; }
.shop-held { margin-top: -2.2rem; }
.shop-held .kicker { color: #f3efe8 !important; text-shadow: 0 1px 6px rgba(0,0,0,0.9); }
body.shop-dunkel .kopfband { background: linear-gradient(to bottom, rgba(11,11,12,0.95), rgba(11,11,12,0.6) 60%, rgba(11,11,12,0)) !important; }
body.shop-dunkel .kopfband::before { display: none; }
/* Titel: das Emblem wie auf dem Hoodie (schwarzes Achteck, weißer Rand, Label), das Label klebt sich drauf */
.schild-titel { position: relative; width: 10rem; margin: 0.2rem auto 0.4rem; }
.held-text { text-align: center; justify-items: center; }
.held-los { justify-self: center !important; }
.schild-titel .emblem { display: block; width: 100%; height: auto; filter: drop-shadow(0 10px 20px rgba(0,0,0,0.7)); }
.schild-titel .okt { animation: emblem-rein 0.6s cubic-bezier(0.2, 1.3, 0.4, 1) both; transform-origin: 100px 100px; transform-box: view-box; }
.schild-titel .label { transform-origin: 100px 144px; transform-box: view-box; animation: label-drauf 0.4s cubic-bezier(0.3, 1.5, 0.5, 1) 0.7s both; }
.schild-titel .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
@keyframes emblem-rein { from { transform: scale(0.85); opacity: 0; } to { transform: scale(1); opacity: 1; } }
@keyframes label-drauf { 0% { transform: scale(1.9) rotate(-8deg); opacity: 0; } 60% { opacity: 1; } 100% { transform: scale(1) rotate(0); opacity: 1; } }
/* Fahrbahnlinie: groß, blass, fährt beim Scrollen mit */
.fahrbahn { position: fixed; z-index: 0; inset: 0; width: 100vw; height: 100vh; pointer-events: none; opacity: 0.07; }
.shop-wrap { position: relative; z-index: 2; }
/* Halbton auf Galerie und Lesarten-Kasten */
.produkt-text .lesarten { background-image: url("/bilder/halbton_hell.png"); background-size: 300px; }
html.ruhig .schild-titel .okt, html.ruhig .schild-titel .label { animation: none; }
@media (prefers-reduced-motion: reduce) { .schild-titel .okt, .schild-titel .label { animation: none; } }
</style>
"""
