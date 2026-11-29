#!/usr/bin/env python3
"""Baut die festen Seiten aus vorlage.html (nur der Bereich zwischen den AUSGABE-Markern wird ersetzt):
- woche.html / monat.html / jahr.html: die „krassesten“ Meldungen aus daten/artikel.json (Feld krass 1–10)
- shop.html (Platzhalter), links.html (Über mich, Kanäle, Hinweis)
Nutzung: python3 seiten_bauen.py   (täglich nach der neuen Ausgabe)"""
import os, re, json, html, datetime

HIER = os.path.dirname(os.path.abspath(__file__))
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]

def vorlage():
    return open(os.path.join(HIER, "vorlage.html"), encoding="utf-8").read()

def seite(inhalt, titel, datei):
    s = vorlage()
    a = s.index("<!-- AUSGABE-START -->") + len("<!-- AUSGABE-START -->")
    b = s.index("<!-- AUSGABE-ENDE -->")
    s = s[:a] + "\n" + inhalt + "\n" + s[b:]
    s = s.replace("<title>Nekos News Shop</title>", f"<title>{html.escape(titel)} · Nekos News Shop</title>", 1)
    open(os.path.join(HIER, datei), "w", encoding="utf-8").write(s)

def kopf(zeile, titel, unter, neko="neko_zeitung.png"):
    return f'''<div class="wrap">
  <header class="kopf papier riss">
    <div class="zeile"><span>{zeile}</span></div>
    <h1 class="titel">{titel}</h1>
    <span class="unter">{unter}</span>
    <img class="neko" src="bilder/{neko}" alt="" width="110" height="150">
  </header>'''

FUSS = '''  <footer class="papier riss">
    <span>Kein Journalismus: Eine KI (Claude) fasst hier nur Berichte echter Journalist:innen zusammen und verlinkt die Originale.</span>
  </footer>
</div>'''

def bestenliste():
    pfad = os.path.join(HIER, "daten", "artikel.json")
    alle = json.load(open(pfad, encoding="utf-8")) if os.path.exists(pfad) else []
    if not alle: return
    heute = max(datetime.date.fromisoformat(a["datum"]) for a in alle)
    for datei, tage, anzahl, titel, unter in (
        ("woche.html", 7, 7, "Diese Woche", "Die krassesten Meldungen der letzten 7 Tage"),
        ("monat.html", 31, 10, "Dieser Monat", "Die krassesten Meldungen der letzten 30 Tage"),
        ("jahr.html", 366, 20, "Dieses Jahr", "Die krassesten Meldungen der letzten 12 Monate"),
    ):
        auswahl = [a for a in alle if (heute - datetime.date.fromisoformat(a["datum"])).days < tage]
        auswahl.sort(key=lambda a: (-a.get("krass", 0), a["datum"]), reverse=False)
        auswahl = sorted(auswahl, key=lambda a: (-a.get("krass", 0), -datetime.date.fromisoformat(a["datum"]).toordinal()))[:anzahl]
        # Ohne Kopfzettel und ohne Platzierungen; Überschrift = Zeitraum (Wunsch Nicolas 2026-11-08)
        teile = ['<div class="wrap">', '  <section class="gruppe" id="liste">\n    <h2 class="zettel zettel-gross">%s</h2>' % titel]
        if not auswahl:
            teile.append('    <article class="papier riss"><p>Noch keine Meldungen gesammelt.</p></article>')
        for i, a in enumerate(auswahl, 1):
            d = datetime.date.fromisoformat(a["datum"])
            mp3 = os.path.join(HIER, "audio", a["datum"], a["id"] + ".mp3")
            audio = f' data-audio="/audio/{a["datum"]}/{a["id"]}.mp3"' if os.path.exists(mp3) else ""  # Vorlesen auch auf Woche/Monat/Jahr (Wunsch Nicolas 2026-11-08)
            teile.append(f'''    <article class="papier riss" id="w{i}"{audio}>
      <h3>{html.escape(a["titel"])}</h3>
      <span class="rubrik">{html.escape(a.get("rubrik", ""))} · {d:%d.%m.}</span>
      <p class="fakt"><b title="KI-Zusammenfassung">KI-Zusammenfassung</b>{html.escape(a.get("fakt", ""))}</p>
      <p class="quelle">{a.get("quellen_html", "")} · <a href="archiv/{a["datum"]}.html#{a["id"]}">Zur Ausgabe</a></p>
    </article>''')
        teile.append("  </section>")
        # Blau wie der KI-Hinweis oben, kleiner; klar: Auswahl trifft die KI, nicht Neko (Wunsch Nicolas 2026-11-08)
        teile.append('  <p class="hinweis liste-hinweis"><svg class="schild" viewBox="0 0 64 56" aria-hidden="true"><path d="M32 3 L61 52 L3 52 Z" fill="#D99A4E" stroke="#2E2B2A" stroke-width="5" stroke-linejoin="round"/><text x="32" y="45" text-anchor="middle" font-family="Libre Franklin, Arial, sans-serif" font-weight="800" font-size="19" fill="#2E2B2A">KI</text></svg><span><b>Achtung, KI-Auswahl:</b> Welche Meldungen hier stehen, entscheidet eine KI, nicht Neko. Sie schätzt Tragweite, Betroffene, Ungerechtigkeit und Überraschung ein. Das ist eine Einschätzung, keine Messung.</span></p>')
        teile.append("</div>")
        seite("\n".join(teile), titel, datei)

def shop():
    """Shop-Vorschau (Stand 2026-11-08): kein Kopf, direkt „Kommt bald“; Bilder verpixelt wie noch nicht geladen, weißes Sprüh-„Coming Soon“ mit Tropfen und Ladebalken. Preise sind Beispielpreise."""
    inhalt = '''<div class="wrap">
  <section class="gruppe" id="shop">
    <h2 class="zettel zettel-gross" id="kleidung">Kleidung</h2>
    <article class="papier riss produkt" id="hoodie">
      <h3>STOP – F*cking Fascists</h3>
      HOODIE
      <p class="slogan">Eine klare Linie. Und die überfährt man nicht.</p>
      <p data-einfach="Ein schwarzer Pulli mit Kapuze. Hinten ist ein großes Stopp-Schild gegen Nazis. Die weißen Streifen sehen aus wie Streifen auf der Straße.">Schwarzer Hoodie mit großem Stoppschild auf dem Rücken. Die weißen Streifen an Kapuze und Ärmeln sind den Mittelstreifen auf der Straße nachempfunden: Sie markieren die Linie, die nicht überschritten wird. Dazu #NIEWIEDERISTJETZT.</p>
      <div class="preiszeile"><span class="marke" data-einfach="Kann man noch nicht kaufen">Noch nicht bestellbar</span></div>
    </article>
    <article class="papier riss produkt" id="kappe">
      <h3>MENSCH.</h3>
      KAPPE
      <p class="slogan">Ein Wort. Mehr muss man nicht erklären.</p>
      <p data-einfach="Eine schwarze Mütze mit Schirm. Darauf steht: MENSCH.">Schwarze Kappe mit weißem Schriftzug „MENSCH.“ – für alle, die nicht lange diskutieren wollen, auf welcher Seite sie stehen.</p>
      <div class="preiszeile"><span class="marke" data-einfach="Kann man noch nicht kaufen">Noch nicht bestellbar</span></div>
    </article>
    <h2 class="zettel zettel-gross" id="lifestyle">Lifestyle</h2>
    <article class="papier riss produkt" id="sticker">
      <h3>You are the product</h3>
      STICKER
      <p class="slogan">Kostenlos ist es nur, solange du die Ware bist.</p>
      <p data-einfach="Ein Aufkleber. Darauf steht: Du bist das Produkt.">Schwarz-weißer Sticker mit Strichcode. Klebt auf Laptop, Laterne und Handyhülle und erinnert daran, wer bei kostenlosen Apps eigentlich verkauft wird.</p>
      <div class="preiszeile"><span class="marke" data-einfach="Kann man noch nicht kaufen">Noch nicht bestellbar</span></div>
    </article>
  </section>
  <button type="button" class="wagen" aria-label="Einkaufswagen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 3 H5 L7.4 14.2 A1.5 1.5 0 0 0 8.9 15.4 H18.6 A1.5 1.5 0 0 0 20 14.3 L21.8 7 H6.3 M9 20.5 A1.6 1.6 0 1 0 9 17.3 A1.6 1.6 0 1 0 9 20.5 Z M18 20.5 A1.6 1.6 0 1 0 18 17.3 A1.6 1.6 0 1 0 18 20.5 Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></svg><span class="anzahl">0</span><span class="wagen-info" hidden>Bald bestellbar</span></button>
''' + FUSS
    inhalt = (inhalt.replace("HOODIE", '''HOODIEBILDER''').replace("KAPPE", '''KAPPEBILDER''').replace("STICKER", '''STICKERBILDER'''))
    inhalt = inhalt.replace("HOODIEBILDER", '<div class="produktbilder pix" role="img" aria-label="Hoodie STOP – F*cking Fascists – Vorschau folgt"><img src="bilder/shop/pix_hoodie_hinten.png" alt="" width="22" height="22"><img src="bilder/shop/pix_hoodie_vorne.png" alt="" width="22" height="22"><div class="coming"><span class="spray"><span class="z1">Com<span class="ipunkt">ı<b></b></span>ng</span><span class="z2">Soon<em>…</em></span><span class="stern">*</span><span class="strich"></span></span></div></div>').replace("KAPPEBILDER", '<div class="produktbilder pix eins" role="img" aria-label="Kappe MENSCH. – Vorschau folgt"><img src="bilder/shop/pix_kappe.png" alt="" width="22" height="22"><div class="coming"><span class="spray"><span class="z1">Com<span class="ipunkt">ı<b></b></span>ng</span><span class="z2">Soon<em>…</em></span><span class="stern">*</span><span class="strich"></span></span></div></div>').replace("STICKERBILDER", '<div class="produktbilder pix eins" role="img" aria-label="Sticker You are the product – Vorschau folgt"><img src="bilder/shop/pix_sticker_product.png" alt="" width="22" height="22"><div class="coming"><span class="spray"><span class="z1">Com<span class="ipunkt">ı<b></b></span>ng</span><span class="z2">Soon<em>…</em></span><span class="stern">*</span><span class="strich"></span></span></div></div>')
    seite(inhalt, "Shop", "shop.html")
    ohne_ki("shop.html")  # Shop ist keine KI-Zusammenfassung (Wunsch Nicolas 2026-11-08)

def links():
    s = vorlage()
    import re
    kanaele = re.search(r'<div class="kanaele">(.*?)</div>', s, re.S).group(1).strip()
    inhalt = kopf("Über mich", "Neko &amp; Nekos_News", "Links, Kanäle und worum es hier geht", "neko_zeitung.png") + f'''
  <section class="gruppe" id="links">
    <h2 class="zettel">Über mich</h2>
    <article class="papier riss">
      <p>Ich bin Neko und mache Nekos_news: politische Kurzvideos für Leute zwischen 20 und 35, links, antifaschistisch und mit Fakten, damit man mich auch dann nicht schlechtreden kann, wenn man anderer Meinung ist.</p>
    </article>
    <h2 class="zettel">Meine Kanäle</h2>
    <article class="papier riss">
      <div class="kanaele" style="justify-content:flex-start">{kanaele}</div>
    </article>
    <h2 class="zettel">Wichtig</h2>
    <article class="papier riss">
      <span class="rubrik">⚠ Kein Journalismus</span>
      <p>Ich bin kein Journalist und mache auf dieser Seite keinen eigenen Journalismus. Die Morgenzeitung fasst nur die Arbeit echter Journalistinnen und Journalisten zusammen und verlinkt die Originalartikel. Zusammengestellt wird sie jeden Morgen automatisch von einer KI (Claude); ich prüfe die Meldungen nicht selbst.</p>
    </article>
  </section>
''' + FUSS
    seite(inhalt, "Über mich & Links", "links.html")

def ohne_ki(datei):
    """Entfernt den „Kein Journalismus“-Hinweis oben und die KI-Fußzeile (Neko- und Shop-Seite)."""
    pfad = os.path.join(HIER, datei); t = open(pfad, encoding="utf-8").read()
    t = re.sub(r'\s*<p class="hinweis">.*?</p>', '', t, count=1, flags=re.S)
    t = re.sub(r'\s*<footer class="papier riss">\s*<span>Kein Journalismus.*?</footer>', '', t, count=1, flags=re.S)
    open(pfad, "w", encoding="utf-8").write(t)

PATREON = "https://www.patreon.com/Nekos_News"  # Link zu Nekos Patreon (von Nicolas 2026-11-16; leer = Knopf ausgeblendet)

FOLGEN_TIPP = '<span class="folgen-tipp" aria-hidden="true"><span>Folgen!</span><svg viewBox="0 0 40 40"><path d="M6 6 C 10 18, 18 28, 31 34 M31 34 L22 34.5 M31 34 L28.5 25.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'

# Werte-Test (2026-11-09): erst online, wenn Nicolas die Partei-Werte in daten/parteien.json freigegeben hat
WERTETEST = False  # 2026-11-29: Test ist auf die Wahlen-Seite umgezogen (Wunsch Nicolas); vorher erste FAQ-Frage
WERTETEST_HTML = '''      <details class="faq-frage werte-frage"><summary><span>Was soll ich wählen?<span class="hand-rot">interaktiv!</span></span></summary>
        <p>39 Fragen: Alltagsszenen statt Politik-Thesen, dazu echte Zitate aus der Politik, bei denen du erst nach deiner Antwort erfährst, wer sie gesagt hat. Du antwortest nur mit Regler oder Ja/Nein und siehst am Ende, was dir wirklich wichtig ist und welche Parteien von ihren Grundwerten her zu dir passen könnten. Dauert ca. 10 Minuten, deine Antworten bleiben auf deinem Gerät.</p>
        <button type="button" class="werte-los" data-wertetest>Test starten</button>
        <p class="werte-hinweis">Keine Wahlwerbung und keine Wahlempfehlung: Die Auswertung ist ausschließlich eine KI-Einschätzung.</p>
        <script src="/js/wertetest.js" defer></script>
      </details>
'''

def neko():
    patreon = (f'<a class="patreon" href="{PATREON}" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="15" cy="9.5" r="6.5"/><rect x="2.5" y="3" width="3.6" height="18"/></svg>Patreon</a>' if PATREON else "")
    inhalt = '''<div class="wrap">
  <section class="gruppe" id="neko">
    <article class="papier riss vita">
      <div class="vita-kopf">
        <span class="profil"><img src="bilder/profilbild.jpg" alt="Nekos Instagram-Profilbild" width="220" height="220"></span>
        <h3>Hi, ich bin <span class="name">[Neko]</span></h3>
      </div>
      <p class="vita-lead" data-einfach="Politik bestimmt, wie viel Miete du zahlst und wie viel Geld dir bleibt.">Politik entscheidet, wie viel <mark class="strich">Miete</mark> du zahlst und was vom Lohn übrig bleibt.</p>
      <p data-einfach="Darum zeige ich in meinen Videos, was Politik mit deinem Alltag zu tun hat.">Darum zeig ich in meinen Videos, was Politik mit deinem <mark class="kreis">Alltag</mark> zu tun hat.</p>
    </article>
  <div class="folgen">
    <div class="kanaele vita-kanaele">KANAELEPATREON<a class="anfrage" href="mailto:neko.anfragen@gmail.com?subject=Anfrage%20an%20Neko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5 H21 A1 1 0 0 1 22 6 V18 A1 1 0 0 1 21 19 H3 A1 1 0 0 1 2 18 V6 A1 1 0 0 1 3 5 Z M4 7.2 V17 H20 V7.2 L12 12.6 Z M5.6 7 L12 11.2 L18.4 7 Z"/></svg>Anfragen</a></div>
  </div>
  </section>
  <section class="gruppe" id="content">
    <img class="content-logo" src="bilder/logo_buchstaben.png" alt="Nekos News – Videos" width="330" height="280">
    <div class="filter" id="filter" role="group" aria-label="Nach Thema filtern"></div>
    <div class="raster" id="raster"></div>
  </section>
  <section class="gruppe" id="faq">
    <h2 class="zettel zettel-gross">FAQ</h2>
    <article class="papier riss faq">
WERTETEST_PLATZ      <details class="faq-frage"><summary>Wer steckt hinter Nekos_news?</summary><p>Ich, Neko. Ich bin studierter Kommunikationsdesigner und mache politische Kurzvideos auf Social Media.</p></details>
      <details class="faq-frage"><summary>Wie entstehen deine Videos?</summary><p>Ich setze mich an ein Thema und überlege mir, wie man es kreativ umsetzen kann, damit die Hürde möglichst klein ist, sich für komplexe Themen zu interessieren. Dann recherchiere ich die Fakten und baue das Video in meinem Papier-Look.</p></details>
      <details class="faq-frage"><summary>Sind die News auf dieser Seite von dir?</summary><p>Nein. Die News-Seite stellt eine KI automatisch zusammen: Sie fasst Berichte echter Journalist:innen zusammen und verlinkt die Originalartikel. Anders als meine Videos prüfe ich das nicht selbst.</p></details>
      <details class="faq-frage"><summary>Warum findest du KI dafür okay?</summary><p>Nicht jeder von uns kann es sich leisten, sich jeden Tag umfangreich zu informieren. Und nicht jeder kann sich ein teures KI-Abo leisten, das einem die Arbeit abnimmt. Ich verstehe die ökologische Kritik an KI. Aber hier finde ich das Pragmatische wichtiger: Du bekommst echte Infos aus echten Nachrichtenquellen, einfach zusammengefasst, auf Wunsch in einfacher Sprache und ohne Werbung. Genau deswegen finde ich das in Ordnung.</p></details>
      <details class="faq-frage"><summary>Wie oft gibt es neue News?</summary><p>Jeden Morgen gegen 7 Uhr eine neue Ausgabe. Gegen 17 Uhr wird nur ergänzt, wenn tagsüber etwas Großes passiert ist.</p></details>
      <details class="faq-frage"><summary>Kann ich dir ein Thema vorschlagen?</summary><p>Klar, schreib mir an <a href="mailto:neko.anfragen@gmail.com">neko.anfragen@gmail.com</a>. Ich kann nicht jedes Thema machen, aber ich lese alles.</p></details>
      <details class="faq-frage"><summary>Kooperationen und Anfragen?</summary><p>Bitte per Mail an <a href="mailto:neko.anfragen@gmail.com">neko.anfragen@gmail.com</a>, kurz mit Worum geht’s, Zeitraum und Ansprechperson.</p></details>
      <details class="faq-frage"><summary>Wann kommt der Shop?</summary><p>Bald. Hoodie, Kappe und Sticker sind schon zu sehen, bestellen kann man noch nicht.</p></details>
    </article>
  </section>
''' + FUSS
    k = open(os.path.join(HIER, "daten", "kanaele.html"), encoding="utf-8").read().strip()  # Kanal-Knöpfe (nicht mehr im Menü)
    # „Folgen!“-Pfeil hängt fest am Instagram-Knopf (nicht am ganzen Block), damit er bei jeder Breite und Schrift auf die Kanäle zeigt (Fehler kam 2026-11-08 zum zweiten Mal)
    k = re.sub(r'(<a class="ig".*?</a>)', lambda m: '<span class="folgen-anker">' + FOLGEN_TIPP + m.group(1) + '</span>', k, count=1, flags=re.S)
    assert 'folgen-anker' in k, "Instagram-Knopf für den Folgen-Pfeil nicht gefunden"
    inhalt = inhalt.replace("WERTETEST_PLATZ", WERTETEST_HTML if WERTETEST else "")
    seite(inhalt.replace("KANAELE", k).replace("PATREON", patreon), "Neko", "neko.html")
    # Auf der Profilseite kein „Kein Journalismus“-Hinweis (Wunsch Nicolas)
    ohne_ki("neko.html")
    pfad = os.path.join(HIER, "neko.html"); s = open(pfad, encoding="utf-8").read()
    s = re.sub(r'\s*<img class="logo-oben"[^>]*>', "", s, count=1)  # Logo steht auf der Neko-Seite bei den Videos (Wunsch Nicolas 2026-11-08)
    open(pfad, "w", encoding="utf-8").write(s)

def datenschutz():
    """Datenschutzerklärung (Entwurf 2026-11-08, ohne Gewähr; vor dem Shop von Rechtstext-Anbieter prüfen lassen)."""
    abschnitte = [
        ("Kurz gesagt", "Diese Seite setzt keine Cookies, nutzt kein Tracking und keine Analyse-Werkzeuge. Schriften, Bilder und Audios liegen auf dieser Seite selbst. Daten an Dritte gehen nur, wenn du selbst etwas antippst, das ausdrücklich zu einem anderen Anbieter führt."),
        ("Verantwortlich", "Verantwortlich für diese Seite ist der Betreiber, siehe Impressum. Kontakt: <a href=\"mailto:neko.anfragen@gmail.com\">neko.anfragen@gmail.com</a>."),
        ("Hosting", "Die Seite und die Audiodateien liegen bei Cloudflare Pages (Cloudflare Inc., USA). Beim Aufruf verarbeitet Cloudflare technisch nötige Daten wie IP-Adresse, Zeitpunkt und aufgerufene Datei, um die Seite auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren, funktionierenden Seite). Für die Übermittlung in die USA stützt sich Cloudflare auf das EU-US Data Privacy Framework bzw. Standardvertragsklauseln."),
        ("Einstellungen im Browser", "Was du im Hilfe-Menü einstellst (z. B. Größer, Kontrast, Migräne-Modus) und ob du das Intro schon gesehen hast, wird nur in deinem eigenen Browser gespeichert (localStorage/sessionStorage) und nicht an uns übertragen. Das ist für die von dir gewünschte Funktion unbedingt nötig (§ 25 Abs. 2 Nr. 2 TDDDG). Du kannst es jederzeit in deinem Browser löschen."),
        ("YouTube-Video (Gen Z)", "Das Gameplay-Video im Hilfe-Menü lädt erst, wenn du nach einem Hinweis auf „Video laden“ tippst. Dann wird es über youtube-nocookie.com von Google Ireland Ltd. geladen; dabei gehen Daten wie deine IP-Adresse an Google, auch in die USA. Rechtsgrundlage ist deine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), die du durch das Antippen erteilst. Schließt du das Fenster, wird nichts weiter geladen."),
        ("Links zu anderen Seiten", "Links zu Instagram, TikTok, YouTube und zu den Originalartikeln der Medien führen auf deren Seiten. Erst dort gelten deren Datenschutzregeln."),
        ("Anfragen per E-Mail", "Schreibst du an neko.anfragen@gmail.com, werden deine Nachricht und deine Adresse genutzt, um dir zu antworten. Das Postfach liegt bei Google (Gmail). Rechtsgrundlage ist Art. 6 Abs. 1 lit. b bzw. f DSGVO. Die Mails werden gelöscht, wenn sie nicht mehr gebraucht werden."),
        ("Deine Rechte", "Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, eine erteilte Einwilligung zu widerrufen. Außerdem kannst du dich bei einer Datenschutz-Aufsichtsbehörde beschweren, z. B. bei der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen."),
    ]
    teile = ['<div class="wrap">\n  <section class="gruppe" id="datenschutz">\n    <h2 class="zettel zettel-gross">Datenschutz</h2>']
    for titel, text in abschnitte:
        teile.append(f'    <article class="papier riss"><h3>{titel}</h3><p>{text}</p></article>')
    teile.append('    <p class="liste-info papier riss" style="padding:0.6rem 0.8rem">Stand: November 2026</p>\n  </section>\n</div>')
    seite("\n".join(teile), "Datenschutz", "datenschutz.html")
    ohne_ki("datenschutz.html")

IMPRESSUM_ADRESSE = ""  # z. B. "Vorname Nachname<br>Straße Nr.<br>PLZ Ort" – erst nach ausdrücklichem OK von Nicolas eintragen (wird öffentlich)

def impressum():
    adresse = IMPRESSUM_ADRESSE or "Adresse folgt."
    inhalt = f'''<div class="wrap">
  <section class="gruppe" id="impressum">
    <h2 class="zettel zettel-gross">Impressum</h2>
    <article class="papier riss"><h3>Angaben gemäß § 5 DDG</h3><p>{adresse}</p></article>
    <article class="papier riss"><h3>Kontakt</h3><p>E-Mail: <a href="mailto:neko.anfragen@gmail.com">neko.anfragen@gmail.com</a></p></article>
    <article class="papier riss"><h3>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h3><p>{adresse}</p></article>
    <article class="papier riss"><h3>Hinweis</h3><p>Die Nachrichten-Zusammenfassungen werden automatisch von einer KI erstellt und verlinken die Originalartikel. Für die Inhalte verlinkter Seiten sind deren Betreiber verantwortlich.</p></article>
  </section>
</div>'''
    seite(inhalt, "Impressum", "impressum.html")
    ohne_ki("impressum.html")

WAHLEN_CSS = """<style>
/* Wahlen-Seite, Neufassung für Einsteiger (2026-11-29) */
#wahlen .papier { overflow: visible; }
#wahlen h3 { margin-bottom: 0.6rem; }
.wahl-laedt { color: var(--creme); text-align: center; font: 600 0.9rem var(--sans); }
/* So funktioniert's */
.schritte { list-style: none; margin: 0.4rem 0 0.9rem; padding: 0; display: grid; gap: 0.55rem; counter-reset: schritt; }
.schritte li { counter-increment: schritt; display: grid; grid-template-columns: 2rem 1fr; gap: 0.6rem; align-items: start; line-height: 1.4; }
.schritte li::before { content: counter(schritt); display: grid; place-items: center; width: 2rem; height: 2rem; background: var(--rost); color: var(--creme); font: 900 1rem var(--sans);
  background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; }
.sprung { display: grid; gap: 0.45rem; margin-top: 0.4rem; }
.sprung a { display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; text-decoration: none; border: 2px solid var(--anthrazit); color: var(--anthrazit) !important;
  font: 800 0.86rem var(--sans); padding: 0.55rem 0.75rem; background: rgba(255,255,255,0.35); }
.sprung a::after { content: "›"; font-size: 1.2rem; line-height: 1; }
.sprung a.test { background: var(--rost); border-color: var(--rost); color: var(--creme) !important; }
/* Antwort ganz oben in jeder Karte */
.antwort { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 0.3rem; margin: 0.3rem 0 0.4rem; }
.antwort .partei-chip { font-size: 0.95rem; padding: 0.45rem 0.75rem 0.4rem; }
.antwort .plus { font: 900 1.1rem var(--sans); color: var(--anthrazit); }
.antwort-text { text-align: center; margin: 0.2rem 0 0.7rem; line-height: 1.45; }
a.wort { color: inherit !important; text-decoration: underline dotted; text-underline-offset: 0.2em; }
.erkl { font-size: 0.9rem; }
.unterzeile { font: 800 0.8rem var(--sans); letter-spacing: 0.06em; text-transform: uppercase; margin: 1.1rem 0 0.45rem; color: var(--anthrazit); }
.unterzeile small { text-transform: none; letter-spacing: 0; font-weight: 600; color: var(--mittelgrau); margin-left: 0.35rem; }
.halbkreis { display: block; width: 100%; max-width: 26rem; margin: 0.2rem auto 0.3rem; overflow: visible; }
.halbkreis circle { transition: opacity 0.25s; }
.halbkreis.fokus circle:not(.an) { opacity: 0.18; }
.hk-zahl { font: 800 7px var(--serif); fill: var(--anthrazit); }
.hk-klein { font: 600 2.8px var(--sans); fill: var(--mittelgrau); }
/* Mehrheitsbalken */
.mehrheit { max-width: 26rem; margin: 0.3rem auto 0.5rem; }
.mh-leiste { position: relative; display: flex; height: 1.1rem; }
.mh-leiste i { display: block; height: 100%; background-image: var(--raster) !important; background-size: var(--raster-gr); background-blend-mode: multiply; }
.mh-leiste i.opp { opacity: 0.45; }
.mh-linie { position: absolute; top: -0.35rem; bottom: -0.35rem; width: 3px; margin-left: -1.5px; background: var(--anthrazit); }
.mh-text { position: relative; display: flex; justify-content: space-between; font: 700 0.74rem var(--sans); margin-top: 0.35rem; color: var(--anthrazit); min-height: 2.2rem; }
.mh-ziel { position: absolute; top: 1.05rem; transform: translateX(-50%); white-space: nowrap; color: var(--mittelgrau); font-weight: 700; }
/* Parteien-Liste */
.partei-liste, .laender-liste { display: grid; gap: 0.35rem; }
.partei-zeile, .land-zeile { --pf: #888; display: grid; grid-template-columns: 0.55rem minmax(0,1fr) auto auto 0.7rem; align-items: center; gap: 0.6rem; width: 100%; text-align: left; cursor: pointer;
  border: 0; background: rgba(255,255,255,0.4); padding: 0.5rem 0.6rem 0.5rem 0; color: var(--anthrazit); font: 600 0.9rem var(--sans); box-shadow: 0 1px 0 rgba(46,43,42,0.18); }
.pz-farbe { align-self: stretch; background: var(--pf); background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; margin: -0.5rem 0; }
.pz-name b { display: block; font-weight: 900; }
.pz-name small, .pz-sitze small { display: block; font: 600 0.7rem var(--sans); color: var(--mittelgrau); line-height: 1.25; }
.pz-sitze { text-align: right; font: 800 0.95rem var(--maschine); }
.pz-rolle { font: 800 0.66rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; padding: 0.2rem 0.4rem; border: 1.5px solid var(--mittelgrau); color: var(--mittelgrau); }
.pz-rolle.reg { border-color: var(--rost); background: var(--rost); color: var(--creme); }
.pz-pfeil { font: 900 1.2rem var(--sans); color: var(--mittelgrau); }
/* Länder */
.land-wahl-feld { display: grid; gap: 0.3rem; margin: 0.2rem 0 0.4rem; font: 800 0.8rem var(--sans); letter-spacing: 0.04em; text-transform: uppercase; }
.land-wahl-feld select { font: 700 1rem var(--sans); padding: 0.6rem 2rem 0.6rem 0.7rem; border: 2px solid var(--anthrazit); background: #fffdf7; color: var(--anthrazit); border-radius: 0; -webkit-appearance: none; appearance: none;
  background-image: linear-gradient(45deg, transparent 50%, var(--anthrazit) 50%), linear-gradient(135deg, var(--anthrazit) 50%, transparent 50%); background-position: calc(100% - 1.1rem) 55%, calc(100% - 0.75rem) 55%; background-size: 0.35rem 0.35rem; background-repeat: no-repeat; }
#land-info { margin: 0.6rem 0 0.4rem; padding: 0.8rem 0.8rem 0.6rem; background: rgba(255,255,255,0.45); border-top: 4px solid var(--anthrazit); scroll-margin-top: 5rem; }
.land-titel { font: 900 1.25rem var(--serif); text-align: center; margin: 0 0 0.3rem; }
.land-zeile { display: flex !important; padding-left: 0.7rem; }
.land-zeile .lz-name { flex: 1 1 auto; min-width: 6.5rem; }
.land-zeile .lz-reg { flex: 0 1 auto; }
.land-zeile .pz-pfeil { flex: none; }
#mit-liste .balken-zeile { grid-template-columns: 8.8rem minmax(0,1fr) 4.6rem; }
.land-zeile.gewaehlt { outline: 2px solid var(--anthrazit); outline-offset: -2px; }
.lz-name { font-weight: 800; }
.lz-name em { display: block; font: 700 0.68rem var(--sans); font-style: normal; color: var(--rost); }
.lz-reg { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 0.2rem; }
.mini { --pf: #888; font: 800 0.66rem var(--sans); color: #fff; background: var(--pf); padding: 0.18rem 0.3rem; background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; white-space: nowrap; }
.mini.hell { color: var(--anthrazit); }
.chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.4rem; margin: 0.5rem 0 0.7rem; }
.partei-chip { --pf: #888; border: 0; cursor: pointer; font: 800 0.78rem var(--sans); letter-spacing: 0.03em; color: #fff; background: var(--pf); padding: 0.38rem 0.6rem 0.34rem;
  filter: drop-shadow(1px 2px 0 rgba(46,43,42,0.35)); background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; }
.partei-chip b { font-weight: 900; margin-left: 0.25rem; opacity: 0.9; }
.partei-chip.hell { color: var(--anthrazit); }
.wahl-zeile { margin: 0.35rem 0; }
.wahl-zeile.klein { font-size: 0.84rem; color: var(--mittelgrau); }
.wahl-hinweis { border-left: 3px solid var(--rost); padding-left: 0.6rem; font-size: 0.88rem; }
.balken-liste { display: grid; gap: 0.3rem; margin: 0.3rem 0 0.6rem; }
.balken-zeile { display: grid; grid-template-columns: 5.6rem minmax(0,1fr) 4.4rem; align-items: center; gap: 0.5rem; border: 0; background: none; padding: 0; cursor: pointer; text-align: left; font: 700 0.82rem var(--sans); color: var(--anthrazit); }
div.balken-zeile { cursor: default; color: var(--mittelgrau); }
.bz-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.bz-balken { height: 0.85rem; background: rgba(46,43,42,0.08); }
.bz-balken i { display: block; height: 100%; background-image: var(--raster) !important; background-size: var(--raster-gr); background-blend-mode: multiply; }
.bz-zahl { font: 800 0.8rem var(--maschine); text-align: right; }
.bz-zahl small { display: block; font: 600 0.64rem var(--sans); color: var(--mittelgrau); }
/* Wahltest */
.wahltest-karte { text-align: center; }
.wahltest-karte p { text-align: left; }
.wahltest-karte .werte-los { margin: 0.6rem auto 0.2rem; }
.wahltest-karte .werte-hinweis { font-size: 0.74rem; color: var(--mittelgrau); }
.stempel { display: block; width: fit-content; margin-left: auto !important; margin-right: auto !important; font: 900 0.7rem var(--sans); letter-spacing: 0.12em; text-transform: uppercase; color: var(--rost); border: 2px solid var(--rost); padding: 0.2rem 0.5rem; margin-bottom: 0.4rem; }
/* Begriffe */
.woerter details { border-bottom: 1px dashed rgba(46,43,42,0.35); padding: 0.5rem 0; scroll-margin-top: 6rem; }
.woerter summary { cursor: pointer; font: 800 0.95rem var(--sans); list-style: none; display: flex; justify-content: space-between; gap: 0.5rem; }
.woerter summary::-webkit-details-marker { display: none; }
.woerter summary::after { content: "+"; font-weight: 900; color: var(--rost); }
.woerter details[open] summary::after { content: "–"; }
.woerter details p { margin: 0.35rem 0 0.1rem; line-height: 1.45; }
/* Partei-Blatt */
#partei-info { position: fixed; z-index: 40; left: 50%; bottom: 0.8rem; width: min(31rem, calc(100vw - 1.6rem)); max-height: min(75vh, 36rem); overflow-y: auto; box-sizing: border-box;
  transform: translateX(-50%) !important; border-left: 6px solid var(--pf); margin: 0 !important; padding: 1.1rem 1.2rem 1.2rem !important; box-shadow: 0 12px 40px rgba(2,6,20,0.6); }
#partei-info[hidden], .partei-grund[hidden] { display: none !important; }
.partei-grund { position: fixed; inset: 0; z-index: 39; background: rgba(5,14,36,0.62); -webkit-backdrop-filter: blur(2px); backdrop-filter: blur(2px); }
#partei-info .zu { position: absolute; top: 0.6rem; right: 0.7rem; border: 0; background: none; font-size: 1.1rem; cursor: pointer; color: var(--anthrazit); }
#partei-info h3 { display: inline-flex !important; align-items: center; gap: 0.5rem; margin: 0.2rem 2.2rem 0.2rem 0 !important; position: relative !important; top: 0 !important; left: 0 !important; transform: none !important; max-width: calc(100% - 2.4rem); }
#partei-info h3::before, #partei-info h3::after { display: none !important; }
#partei-info .pf-punkt { box-shadow: 0 0 0 2px var(--creme); }
.voll-name { font: 700 0.85rem var(--sans); color: var(--mittelgrau); margin: 0.1rem 0 0.5rem; }
.pf-punkt { width: 0.9rem; height: 0.9rem; border-radius: 50%; background: var(--pf); flex: none; }
.steckbrief { display: grid; grid-template-columns: auto minmax(0,1fr); gap: 0.45rem 0.8rem; margin: 0.7rem 0; font-size: 0.9rem; }
.steckbrief dt { font: 800 0.7rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; color: var(--mittelgrau); padding-top: 0.15rem; }
.steckbrief dd { margin: 0; }
.steckbrief dd small { display: block; font-size: 0.78rem; color: var(--mittelgrau); }
.partei-web { font: 800 0.82rem var(--sans); color: var(--rost) !important; text-decoration: none; margin-right: 0.8rem; }
.wahl-quelle { margin-top: 0.7rem !important; font-size: 0.72rem; }
.wahl-mehr { margin: 0.5rem 0 0.2rem; font-size: 0.86rem; }
.wahl-mehr summary { cursor: pointer; font: 700 0.8rem var(--sans); color: var(--rost); }
.wahl-mehr p { margin: 0.35rem 0 0; color: var(--anthrazit); }
#wahl-stand { display: block; text-align: center; color: var(--creme); opacity: 0.8; font: 700 0.72rem var(--maschine); margin: -1.9rem 0 0; }
html.kontrast .partei-chip, html.kontrast .mini, html.kontrast .partei-zeile, html.kontrast .land-zeile { outline: 2px solid #000; }
html.kontrast .hk-zahl { fill: #000; }
html.kontrast #partei-info a, html.kontrast .partei-web { color: #000 !important; text-decoration: underline; }
html.kontrast .pz-rolle.reg, html.kontrast .sprung a.test, html.kontrast .schritte li::before { background: #000; border-color: #000; color: #fff !important; }
html.gross .partei-zeile { grid-template-columns: 0.55rem minmax(0,1fr) auto 0.7rem; }
html.gross .partei-zeile .pz-rolle { grid-column: 2; justify-self: start; }
html.gross .partei-zeile .pz-sitze { grid-row: 1; grid-column: 3; }
html.gross .balken-zeile { grid-template-columns: minmax(0,1fr) 4.8rem; }
html.gross .balken-zeile .bz-balken { grid-column: 1 / -1; grid-row: 2; }
html.gross .land-zeile { flex-wrap: wrap; }
html.gross .land-zeile .lz-name { flex-basis: calc(100% - 2rem); }
html.gross .land-zeile .lz-reg { order: 3; flex-basis: 100%; justify-content: flex-start; }
@media (max-width: 400px) { .land-zeile { flex-wrap: wrap; } .land-zeile .lz-name { flex-basis: calc(100% - 2rem); } .land-zeile .lz-reg { order: 3; flex-basis: 100%; justify-content: flex-start; } }
.land-zeile .lz-reg { min-width: 0; }
html.gross #mit-liste .balken-zeile { grid-template-columns: minmax(0,1fr) 5.4rem; }
.land-wahl-feld, .land-wahl-feld select { min-width: 0; max-width: 100%; box-sizing: border-box; }
html.gross .steckbrief { grid-template-columns: minmax(0,1fr); gap: 0.15rem; }
html.gross .steckbrief dd { margin-bottom: 0.4rem; }
html.ruhig .halbkreis circle { transition: none; }
@media (max-width: 360px) { .partei-zeile { grid-template-columns: 0.5rem minmax(0,1fr) auto 0.6rem; } .partei-zeile .pz-rolle { grid-column: 2; justify-self: start; } .partei-zeile .pz-sitze { grid-row: 1; grid-column: 3; } }
</style>"""

def wahlen():
    """Wahlen-Reiter im News-Menü (2026-11-29, Neufassung für Einsteiger): So funktioniert's, Bundestag, Länder, Wahl-Test, Begriffe. Daten: daten/wahlen.json"""
    inhalt = WAHLEN_CSS + '''
<div class="wrap">
  <section class="gruppe" id="wahlen">
    <h2 class="zettel zettel-gross">Wahlen</h2>
    <span id="wahl-stand"></span>
    <article class="papier riss" id="einstieg">
      <h3>Wahlen in 30 Sekunden</h3>
      <ol class="schritte">
        <li><span><b>Du wählst.</b> Alle 4 bis 5 Jahre wird der Bundestag gewählt, dazu in jedem Bundesland der Landtag.</span></li>
        <li><span><b>Die Stimmen werden zu Sitzen.</b> Je mehr Stimmen eine Partei bekommt, desto mehr Leute schickt sie ins Parlament.</span></li>
        <li><span><b>Wer mehr als die Hälfte der Sitze hat, regiert.</b> Schafft das keine Partei allein, tun sich mehrere zusammen.</span></li>
      </ol>
      <div class="sprung">
        <a href="#bundestag">Wer regiert Deutschland?</a>
        <a href="#laender">Wer regiert mein Bundesland?</a>
        <a href="#wahltest" class="test">Was soll ich wählen? Zum Test</a>
      </div>
    </article>
    <p class="wahl-laedt">Wahldaten werden geladen …</p>
    <article class="papier riss" id="bundestag">
      <h3>Wer regiert Deutschland?</h3>
      <div id="bt-inhalt"></div>
      <div id="bt-quellen"></div>
    </article>
    <article class="papier riss" id="laender">
      <h3>Wer regiert mein Bundesland?</h3>
      <p class="wahl-zeile klein">Jedes Bundesland hat sein eigenes Parlament (Landtag) und seine eigene Regierung. Die entscheidet zum Beispiel über Schulen und Polizei.</p>
      <label class="land-wahl-feld" for="land-wahl">Dein Bundesland<select id="land-wahl"></select></label>
      <div id="land-info" hidden></div>
      <h4 class="unterzeile">Alle 16 Länder <small>wer dort regiert</small></h4>
      <div class="laender-liste" id="laender-liste"></div>
      <h4 class="unterzeile">Welche Partei regiert wo mit?</h4>
      <div class="balken-liste" id="mit-liste"></div>
    </article>
    <article class="papier riss wahltest-karte" id="wahltest">
      <span class="stempel">Interaktiv</span>
      <h3>Was soll ich wählen?</h3>
      <p>39 Fragen: Alltagsszenen statt Politik-Thesen, dazu echte Zitate aus der Politik, bei denen du erst nach deiner Antwort erfährst, wer sie gesagt hat. Du antwortest nur mit Regler oder Ja/Nein und siehst am Ende, was dir wirklich wichtig ist und welche Parteien von ihren Grundwerten her zu dir passen könnten. Dauert ca. 10 Minuten, deine Antworten bleiben auf deinem Gerät.</p>
      <button type="button" class="werte-los" data-wertetest>Test starten</button>
      <p class="werte-hinweis">Keine Wahlwerbung und keine Wahlempfehlung: Die Auswertung ist ausschließlich eine KI-Einschätzung.</p>
    </article>
    <article class="papier riss woerter" id="woerter">
      <h3>Wörter kurz erklärt</h3>
      <details id="wort-koalition"><summary>Koalition</summary><p>Mehrere Parteien regieren zusammen, weil keine allein mehr als die Hälfte der Sitze hat. Vorher einigen sie sich in einem Vertrag, was sie gemeinsam umsetzen wollen.</p></details>
      <details id="wort-opposition"><summary>Opposition</summary><p>Alle Parteien im Parlament, die nicht mitregieren. Sie kontrollieren und kritisieren die Regierung und stimmen oft gegen ihre Pläne.</p></details>
      <details id="wort-fraktion"><summary>Fraktion</summary><p>Die Abgeordneten einer Partei im Parlament bilden zusammen eine Fraktion. CDU und CSU bilden im Bundestag eine gemeinsame.</p></details>
      <details id="wort-huerde"><summary>5-%-Hürde</summary><p>Eine Partei kommt nur ins Parlament, wenn sie mindestens 5 % der Stimmen bekommt. Bei der Bundestagswahl gibt es Ausnahmen, etwa für Parteien nationaler Minderheiten wie den SSW.</p></details>
      <details id="wort-kanzler"><summary>Kanzler und Ministerpräsident</summary><p>Der Bundeskanzler führt die Regierung von ganz Deutschland. In den Bundesländern heißt der Chef der Regierung Ministerpräsident, in Berlin, Hamburg und Bremen Bürgermeister.</p></details>
      <details id="wort-stimmen"><summary>Erststimme und Zweitstimme</summary><p>Bei der Bundestagswahl hast du zwei Stimmen. Mit der Erststimme wählst du eine Person aus deiner Gegend, mit der Zweitstimme eine Partei. Die Zweitstimme entscheidet, wie viele Sitze eine Partei bekommt.</p></details>
    </article>
    <article class="papier riss" id="partei-info" hidden></article>
  </section>
</div>
<script src="/js/wertetest.js" defer></script>
<script src="/js/wahlen.js" defer></script>'''
    seite(inhalt, "Wahlen", "wahlen.html")
    ohne_ki("wahlen.html")

if __name__ == "__main__":
    bestenliste(); shop(); neko(); datenschutz(); impressum(); wahlen()
    print("Seiten gebaut: woche, monat, jahr, shop, neko, wahlen")
