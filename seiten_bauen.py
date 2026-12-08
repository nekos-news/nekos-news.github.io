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
        ("woche.html", 7, 7, "Letzte 7 Tage", "Die krassesten Meldungen der letzten 7 Tage"),
        ("monat.html", 31, 10, "Dieser Monat", "Die krassesten Meldungen der letzten 30 Tage"),
        ("jahr.html", 366, 20, "Dieses Jahr", "Die krassesten Meldungen der letzten 12 Monate"),
    ):
        auswahl = [a for a in alle if (heute - datetime.date.fromisoformat(a["datum"])).days < tage]
        auswahl.sort(key=lambda a: (-a.get("krass", 0), a["datum"]), reverse=False)
        auswahl = sorted(auswahl, key=lambda a: (-a.get("krass", 0), -datetime.date.fromisoformat(a["datum"]).toordinal()))[:anzahl]
        # Ohne Kopfzettel und ohne Platzierungen; Überschrift = Zeitraum (Wunsch Nicolas 2026-11-08)
        von = heute - datetime.timedelta(days=tage - 1)
        zeitraum = "KI-Zusammenfassung der letzten 7 Tage" if tage <= 7 else ("KI-Zusammenfassung der letzten 30 Tage" if tage <= 31 else "KI-Zusammenfassung der letzten 12 Monate")  # Nicolas 2026-11-29
        teile = ['<div class="wrap">', '  <section class="gruppe" id="liste">\n    <h2 class="zettel zettel-gross">%s</h2>\n    <p class="zeitraum">%s</p>' % (titel, zeitraum)]  # Zeitraum, damit Woche und Jahr unterscheidbar sind (UI-Runde 2026-11-29)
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
        # KI-Auswahl-Kasten entfernt (Nicolas 2026-11-30); die Zeile unter dem Titel sagt „KI-Zusammenfassung …“
        teile.append("</div>")
        seite("\n".join(teile), titel, datei)

def shop():
    """Shop, 2. Fassung (2026-11-29): Inhalt und Stil in shop_seite.py."""
    import shop_seite
    seite(shop_seite.inhalt(), "Shop", "shop.html")
    ohne_ki("shop.html")
    pfad = os.path.join(HIER, "shop.html"); t = open(pfad, encoding="utf-8").read()
    t = re.sub(r'\s*<img class="logo-oben"[^>]*>', "", t, count=1).replace("<body>", '<body class="shop-dunkel">', 1)
    open(pfad, "w", encoding="utf-8").write(t)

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
    <div class="kanaele vita-kanaele">PATREONKANAELE<a class="anfrage" href="mailto:neko.anfragen@gmail.com?subject=Anfrage%20an%20Neko"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5 H21 A1 1 0 0 1 22 6 V18 A1 1 0 0 1 21 19 H3 A1 1 0 0 1 2 18 V6 A1 1 0 0 1 3 5 Z M4 7.2 V17 H20 V7.2 L12 12.6 Z M5.6 7 L12 11.2 L18.4 7 Z"/></svg>Anfragen</a></div>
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
WERTETEST_PLATZ      <details class="faq-frage"><summary>👋 Wer steckt hinter Nekos_news?</summary><p>Ich bin studierter Kommunikationsdesigner und mache politische Kurzvideos auf Social Media.</p></details>
      <details class="faq-frage"><summary>✂️ Wie entstehen deine Videos?</summary><p>Ich setze mich an ein Thema und überlege mir, wie man es kreativ umsetzen kann, damit die Hürde möglichst klein ist, sich für komplexe Themen zu interessieren. Dann recherchiere ich die Fakten und baue das Video in meinem Papier-Look.</p></details>
      <details class="faq-frage"><summary>📰 Sind die News auf dieser Seite von dir?</summary><p>Nein. Die News-Seite stellt eine KI automatisch zusammen: Sie fasst Berichte echter Journalist:innen zusammen und verlinkt die Originalartikel. Anders als meine Videos prüfe ich das nicht selbst.</p></details>
      <details class="faq-frage"><summary>🤖 Warum findest du KI dafür okay?</summary><p>Nicht jeder von uns kann es sich leisten, sich jeden Tag umfangreich zu informieren. Und nicht jeder kann sich ein teures KI-Abo leisten, das einem die Arbeit abnimmt. Ich verstehe die ökologische Kritik an KI. Aber hier finde ich das Pragmatische wichtiger: Du bekommst echte Infos aus echten Nachrichtenquellen, einfach zusammengefasst, auf Wunsch in einfacher Sprache und ohne Werbung. Genau deswegen finde ich das in Ordnung.</p></details>
      <details class="faq-frage"><summary>⏰ Wie oft gibt es neue News?</summary><p>Jeden Morgen gegen 7 Uhr eine neue Ausgabe. Gegen 17 Uhr wird nur ergänzt, wenn tagsüber etwas Großes passiert ist.</p></details>
      <details class="faq-frage"><summary>💡 Kann ich dir ein Thema vorschlagen?</summary><p>Klar, schreib mir an <a href="mailto:neko.anfragen@gmail.com">neko.anfragen@gmail.com</a>. Ich kann nicht jedes Thema machen, aber ich lese alles.</p></details>
      <details class="faq-frage"><summary>🐞 Auf der Seite klemmt etwas?</summary><p>Schick mir am besten einen Screenshot von dem Fehler an <a href="mailto:neko.anfragen@gmail.com?subject=Fehler%20auf%20der%20Seite">neko.anfragen@gmail.com</a>, dazu kurz, was du gemacht hast und mit welchem Handy oder Browser. Dann kann ich ihn schnell finden.</p></details>
      <details class="faq-frage"><summary>🤝 Kooperationen und Anfragen?</summary><p>Bitte per Mail an <a href="mailto:neko.anfragen@gmail.com">neko.anfragen@gmail.com</a>, kurz mit Worum geht’s, Zeitraum und Ansprechperson.</p></details>
      <details class="faq-frage"><summary>🛍️ Wann kommt der Shop?</summary><p>Bald. Hoodie, Kappe und Sticker sind schon zu sehen, bestellen kann man noch nicht.</p></details>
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
        ("Kurz gesagt", "Diese Seite setzt keine Cookies (einzige Ausnahme: der Zugang zum noch geheimen Shop, siehe unten), nutzt kein Tracking und keine Analyse-Werkzeuge. Schriften, Bilder und Audios liegen auf dieser Seite selbst. Daten an Dritte gehen nur, wenn du selbst etwas antippst, das ausdrücklich zu einem anderen Anbieter führt."),
        ("Verantwortlich", "Verantwortlich für diese Seite ist der Betreiber, siehe Impressum. Kontakt: <a href=\"mailto:neko.anfragen@gmail.com\">neko.anfragen@gmail.com</a>."),
        ("Hosting", "Die Seite und die Audiodateien liegen bei Cloudflare Pages (Cloudflare Inc., USA). Beim Aufruf verarbeitet Cloudflare technisch nötige Daten wie IP-Adresse, Zeitpunkt und aufgerufene Datei, um die Seite auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer sicheren, funktionierenden Seite). Für die Übermittlung in die USA stützt sich Cloudflare auf das EU-US Data Privacy Framework bzw. Standardvertragsklauseln."),
        ("Einstellungen im Browser", "Was du im Hilfe-Menü einstellst (z. B. Größer, Kontrast, Migräne-Modus) und ob du das Intro schon gesehen hast, wird nur in deinem eigenen Browser gespeichert (localStorage/sessionStorage) und nicht an uns übertragen. Das ist für die von dir gewünschte Funktion unbedingt nötig (§ 25 Abs. 2 Nr. 2 TDDDG). Du kannst es jederzeit in deinem Browser löschen."),
        ("Shop-Zugang", "Der Shop ist noch nicht veröffentlicht und nur mit Passwort erreichbar. Gibst du das richtige Passwort ein, setzt die Seite einen Cookie in deinem Browser, damit du es nicht bei jedem Klick erneut eingeben musst. Er wird gelöscht, sobald du den Browser schließt. Der Cookie enthält nur ein Freigabe-Zeichen, weder dein Passwort noch Angaben zu dir; gespeichert wird nichts auf unserer Seite. Das ist für die von dir gewünschte Funktion unbedingt nötig (§ 25 Abs. 2 Nr. 2 TDDDG). Du kannst den Cookie jederzeit in deinem Browser löschen."),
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
/* Wahlen-Seite, Fassung 3 (2026-11-29): Merksatz, Bundestag, Deutschlandkarte, Begriffe als Pop-up */
#wahlen .papier { overflow: visible; padding-bottom: 2.2rem !important; }  /* Quellen nicht vom Papierrand anschneiden */
#wahlen h3 { margin-bottom: 0.6rem; }
.wahl-laedt { color: var(--creme); text-align: center; font: 600 0.9rem var(--sans); }
#merksatz { font-size: 1.08rem; line-height: 1.6; margin: 0.2rem 0 0.8rem; }
/* antippbare Begriffe: deutlich erkennbar */
.begriff { display: inline; border: 0; padding: 0 0.12em; margin: 0; font: inherit; color: inherit; cursor: pointer; background: linear-gradient(transparent 62%, rgba(200,96,58,0.28) 62%);
  text-decoration: underline 2px dotted var(--rost); text-underline-offset: 0.22em; -webkit-text-decoration: underline dotted var(--rost); }
.begriff::after { content: "?"; display: inline-block; margin-left: 0.15em; width: 0.95em; height: 0.95em; line-height: 0.95em; border-radius: 50%; background: var(--rost); color: var(--creme);
  font: 900 0.62em var(--sans); text-align: center; vertical-align: 0.35em; text-decoration: none; }
.begriff.partei-wort { font-weight: 800; background: linear-gradient(transparent 62%, color-mix(in srgb, var(--pf) 30%, transparent) 62%); text-decoration-color: var(--pf); }
.begriff.partei-wort::after { background: var(--pf); }
b .begriff, .begriff b { font-weight: inherit; }
/* Wie funktionieren Wahlen? */
.wie { margin: 0 0 1rem; border: 2px solid var(--anthrazit); background: rgba(255,255,255,0.35); }
.wie > summary { cursor: pointer; list-style: none; display: flex; justify-content: space-between; align-items: center; gap: 0.5rem; padding: 0.6rem 0.75rem; font: 800 0.9rem var(--sans); }
.wie > summary::-webkit-details-marker { display: none; }
.wie > summary::after { content: "+"; font: 900 1.2rem var(--sans); color: var(--rost); }
.wie[open] > summary::after { content: "–"; }
#wie-inhalt { padding: 0 0.75rem 0.6rem; }
.wie-absatz { font-size: 0.92rem; line-height: 1.5; margin: 0.4rem 0; }
.schritte { list-style: none; margin: 0.3rem 0 0.6rem; padding: 0; display: grid; gap: 0.55rem; counter-reset: schritt; }
.schritte li { counter-increment: schritt; display: grid; grid-template-columns: 1.8rem 1fr; gap: 0.55rem; align-items: start; line-height: 1.45; font-size: 0.95rem; }
.schritte li::before { content: counter(schritt); display: grid; place-items: center; width: 1.8rem; height: 1.8rem; background: var(--rost); color: var(--creme); font: 900 0.9rem var(--sans);
  background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; }
/* Bundestag */
.halbkreis { display: block; width: 100%; max-width: 26rem; margin: 0.2rem auto 0.3rem; overflow: visible; }
.halbkreis circle { transition: opacity 0.25s; }
.halbkreis circle { transform-box: fill-box; transform-origin: center; transition: opacity 0.25s, transform 0.25s; cursor: pointer; }
.halbkreis.fokus circle:not(.an) { opacity: 0.3; filter: url(#hk-unscharf); }
.halbkreis.fokus circle.an { transform: scale(1.2) translateY(-0.3px); }
.halbkreis .hk-zahl { transition: fill 0.2s; }
.de-svg .land path.flaeche, .de-svg .land path.lage { stroke: none !important; }
.de-svg .land path.rand { pointer-events: none; }
.wahl-lead { margin: -0.6rem 0 0; color: var(--creme); font: 600 1.02rem/1.5 var(--lesen); text-shadow: 0 1px 2px rgba(0,0,0,0.5); }
.wahl-sprung { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: -0.6rem; }
.wahl-sprung a { font: 800 0.74rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; text-decoration: none; padding: 0.55rem 0.8rem 0.5rem; color: var(--anthrazit); background-color: var(--papier-3); background-image: var(--faser); }
.erg-wahl { padding: 0.8rem 0 0.9rem; border-bottom: 1px solid rgba(46,43,42,0.16); }
.erg-wahl:last-child { border-bottom: 0; }
.erg-wahl h4 { margin: 0 0 0.45rem; font: 800 0.95rem var(--sans); }
.erg-wahl h4 small { display: block; font: 600 0.72rem var(--sans); letter-spacing: 0.04em; color: var(--rost); text-transform: uppercase; margin-bottom: 0.15rem; }
.erg-wahl .erg-mehr { border: 0; background: none; padding: 0.4rem 0 0; font: 800 0.74rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; color: var(--rost); cursor: pointer; }
.wahl-sprung a:last-child { background-color: var(--rost); color: var(--creme); }
.wahl-lead .lead-bsp { background-color: var(--rost); background-image: var(--raster), var(--faser); background-size: var(--raster-gr), auto; padding: 0.04em 0.32em 0.02em; }
.karte-schluessel { display: flex; flex-wrap: wrap; gap: 0.3rem 0.9rem; }
.karte-schluessel span { display: inline-flex; align-items: center; gap: 0.35rem; }
.karte-schluessel i { display: inline-block; width: 1.2rem; height: 0.9rem; border: 1.5px solid var(--anthrazit); background: #8a8178; }
.karte-schluessel .ks-punkte { background: #8a8178 radial-gradient(circle, #2e2b2a 0 2px, #f4ecdc 2px 3px, transparent 3.5px) 0 0 / 9px 9px; }
.karte-schluessel .ks-streifen { background: repeating-linear-gradient(-35deg, #8a8178 0 4px, #f4ecdc 4px 5px, #2e2b2a 5px 8px, #f4ecdc 8px 9px); }
html.ruhig .halbkreis circle { transition: none; }
.hk-zahl { font: 800 7px var(--serif); fill: var(--anthrazit); }
.hk-klein { font: 600 2.8px var(--sans); fill: var(--mittelgrau); }
.mehrheit { max-width: 26rem; margin: 0.3rem auto 0.5rem; }
.mh-leiste { position: relative; display: flex; height: 1.1rem; }
.mh-leiste i { display: block; height: 100%; background-image: var(--raster) !important; background-size: var(--raster-gr); background-blend-mode: multiply; }
.mh-leiste i.opp { opacity: 0.45; }
.mh-linie { position: absolute; top: -0.35rem; bottom: -0.35rem; width: 3px; margin-left: -1.5px; background: var(--anthrazit); }
.mh-text { position: relative; display: flex; justify-content: space-between; font: 700 0.74rem var(--sans); margin-top: 0.35rem; color: var(--anthrazit); min-height: 2.2rem; }
.mh-ziel { position: absolute; top: 1.05rem; transform: translateX(-50%); white-space: nowrap; color: var(--mittelgrau); }
.erkl { font-size: 0.92rem; }
.unterzeile { font: 800 0.8rem var(--sans); letter-spacing: 0.06em; text-transform: uppercase; margin: 1.1rem 0 0.45rem; color: var(--anthrazit); }
.unterzeile small { text-transform: none; letter-spacing: 0; font-weight: 600; color: var(--mittelgrau); margin-left: 0.35rem; }
.partei-liste { display: grid; gap: 0.35rem; }
.partei-zeile { --pf: #888; display: grid; grid-template-columns: 0.55rem minmax(0,1fr) auto auto 0.7rem; align-items: center; gap: 0.6rem; width: 100%; text-align: left; cursor: pointer;
  border: 0; background: rgba(255,255,255,0.4); padding: 0.5rem 0.6rem 0.5rem 0; color: var(--anthrazit); font: 600 0.9rem var(--sans); box-shadow: 0 1px 0 rgba(46,43,42,0.18); }
.pz-farbe { align-self: stretch; background: var(--pf); background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; margin: -0.5rem 0; }
.pz-name b { display: block; font-weight: 900; }
.pz-name small, .pz-sitze small { display: block; font: 600 0.7rem var(--sans); color: var(--mittelgrau); line-height: 1.25; }
.pz-sitze { text-align: right; font: 800 0.95rem var(--maschine); }
.pz-rolle { font: 800 0.66rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; padding: 0.2rem 0.4rem; border: 1.5px solid var(--mittelgrau); color: var(--mittelgrau); }
.pz-rolle.reg { border-color: var(--rost); background: var(--rost); color: var(--creme); }
.pz-pfeil { font: 900 1.2rem var(--sans); color: var(--mittelgrau); }
/* Deutschlandkarte */
.de-karte { max-width: 22rem; margin: 0.4rem auto 0.3rem; }
.de-svg { display: block; width: 100%; height: auto; overflow: visible; filter: drop-shadow(2px 3px 0 rgba(46,43,42,0.3)); }
.de-svg .land { cursor: pointer; outline: none; }
.de-svg .land path { stroke: #f4ecdc; stroke-width: 1.6; stroke-linejoin: round; transition: opacity 0.2s, stroke-width 0.2s; }
.de-svg .tipp-feld { fill: transparent; }
.de-svg .land:hover path, .de-svg .land:focus-visible path { stroke: var(--anthrazit); stroke-width: 3; }
.de-svg .land.gewaehlt path { stroke: var(--anthrazit); stroke-width: 4; }
.karte-tipp { text-align: center; font: 700 0.82rem var(--sans); color: var(--mittelgrau); margin: 0.2rem 0 0.2rem; }
.karte-erkl { text-align: center; font-size: 0.82rem; color: var(--mittelgrau); margin: 0.3rem 0; }
.streifen-bsp { display: inline-block; width: 1.1rem; height: 0.8rem; vertical-align: -0.1rem; background: repeating-linear-gradient(45deg, #2b2b2b 0 4px, #d2232a 4px 8px); }
.chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 0.4rem; margin: 0.5rem 0 0.4rem; }
.partei-chip { --pf: #888; border: 0; cursor: pointer; font: 800 0.78rem var(--sans); letter-spacing: 0.03em; color: #fff; background: var(--pf); padding: 0.38rem 0.6rem 0.34rem;
  filter: drop-shadow(1px 2px 0 rgba(46,43,42,0.35)); background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; }
.partei-chip.hell { color: var(--anthrazit); }
.vs-marke { display: block; margin-top: 0.2rem; font: 800 0.66rem var(--sans); font-style: normal; color: #b3261e; letter-spacing: 0.02em; }
.de-svg .vs-punkt { pointer-events: none; }
.de-svg .vs-punkt circle { fill: #b3261e; stroke: #f4ecdc; stroke-width: 2.5; }
.de-svg .vs-punkt text { fill: #fff; font: 900 15px var(--sans); }
.vs-bsp { display: inline-grid; place-items: center; width: 1.1rem; height: 1.1rem; border-radius: 50%; background: #b3261e; color: #fff; font: 900 0.7rem var(--sans); vertical-align: 0.05rem; }
.land-wort::after { content: "›"; background: none; color: var(--rost); width: auto; font-size: 0.9em; vertical-align: 0; }
.vs-box { text-align: left; margin: 0.9rem 0 0.4rem; padding: 0.6rem 0.75rem 0.4rem; border-left: 5px solid #b3261e; background: rgba(179,38,30,0.07); }
.vs-box .unterzeile { margin-top: 0.1rem; color: #b3261e; }
.vs-box p { margin: 0.3rem 0; font-size: 0.9rem; line-height: 1.45; }
.vs-box p.klein, .vs-zeile p.klein { font-size: 0.8rem; color: var(--mittelgrau); }
.vs-zeile { display: grid; grid-template-columns: auto minmax(0,1fr); gap: 0.6rem; align-items: start; padding: 0.45rem 0; border-top: 1px dashed rgba(46,43,42,0.25); }
.vs-zeile:first-of-type { border-top: 0; }
.vs-zeile .partei-chip { white-space: nowrap; }
.vs-zeile small { color: var(--mittelgrau); font-size: 0.75rem; white-space: nowrap; }
.vs-zeile.blass .partei-chip { opacity: 0.4; filter: grayscale(0.6); }
.vs-zeile.blass > div { opacity: 0.75; }
.vs-im { display: inline-block; font: 800 0.62rem var(--sans); text-transform: uppercase; letter-spacing: 0.05em; background: #b3261e; color: #fff; padding: 0.1rem 0.3rem; margin-left: 0.2rem; }
.vs-nicht { display: inline-block; font: 800 0.62rem var(--sans); text-transform: uppercase; letter-spacing: 0.05em; border: 1px solid var(--mittelgrau); color: var(--mittelgrau); padding: 0.05rem 0.3rem; margin-left: 0.2rem; }
html.kontrast .vs-box { background: #fff; border-left-color: #000; }
html.kontrast .vs-box .unterzeile, html.kontrast .vs-marke { color: #000; }
html.kontrast .vs-im { background: #000; }
@media (max-width: 520px) { .vs-zeile { grid-template-columns: minmax(0,1fr); gap: 0.3rem; } .vs-zeile .partei-chip { justify-self: start; } }
/* Pop-up */
.info-grund { position: fixed; inset: 0; z-index: 60; display: grid; place-items: center; padding: 4.5rem 0.9rem 1.5rem; overflow-y: auto; box-sizing: border-box; }
.info-grund::before { content: ""; position: fixed; inset: 0; z-index: -1; background: rgba(5,14,36,0.7); -webkit-backdrop-filter: blur(16px) brightness(0.7); backdrop-filter: blur(16px) brightness(0.7); }
.info-grund[hidden] { display: none !important; }
.info-blatt { --pf: #888; position: relative; box-sizing: border-box; width: min(32rem, calc(100vw - 2.4rem)); margin: 0 !important; padding: 1.5rem 1.2rem 1.6rem !important;
  transform: rotate(-0.5deg); animation: info-rein 0.3s cubic-bezier(0.2, 0.9, 0.25, 1.1) both; }
@keyframes info-rein { from { opacity: 0; transform: translateY(1.2rem) rotate(-0.5deg); } }
html.ruhig .info-blatt { animation: none; transform: none; }
.info-zu { position: absolute; top: -0.9rem; right: -0.5rem; width: 2.4rem; height: 2.4rem; border: 0; border-radius: 50%; background: var(--rost); color: var(--creme); font: 800 1rem var(--sans); cursor: pointer; filter: drop-shadow(0 3px 0 rgba(0,0,0,0.3)); }
.nw { white-space: nowrap; }
.info-zurueck { display: block; border: 0; background: none; padding: 0; margin: 0 0 0.4rem; font: 800 0.8rem var(--sans); color: var(--rost); cursor: pointer; }
.info-blatt h3 { display: inline-flex !important; align-items: center; gap: 0.5rem; margin: 0 0 0.3rem !important; position: relative !important; top: 0 !important; left: 0 !important; transform: rotate(-1deg) !important; max-width: 100%; }
.info-blatt h3::before, .info-blatt h3::after { display: none !important; }
.info-text { line-height: 1.55; margin: 0.45rem 0; }
.voll-name { font: 700 0.85rem var(--sans); color: var(--mittelgrau); margin: 0.1rem 0 0.4rem; }
.pf-punkt { width: 0.9rem; height: 0.9rem; border-radius: 50%; background: var(--pf); flex: none; box-shadow: 0 0 0 2px var(--creme); }
.antwort { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 0.3rem; margin: 0.3rem 0 0.4rem; }
.antwort .partei-chip { font-size: 0.92rem; padding: 0.42rem 0.7rem 0.38rem; }
.antwort .plus { font: 900 1.1rem var(--sans); color: var(--anthrazit); }
.info-blatt h3 + .antwort-text { margin-top: 0.6rem; }
.antwort-text { text-align: center; margin: 0.2rem 0 0.6rem; line-height: 1.5; }
.steckbrief { display: grid; grid-template-columns: auto minmax(0,1fr); gap: 0.45rem 0.8rem; margin: 0.7rem 0; font-size: 0.9rem; }
.steckbrief dt { font: 800 0.7rem var(--sans); letter-spacing: 0.05em; text-transform: uppercase; color: var(--mittelgrau); padding-top: 0.15rem; }
.steckbrief dd { margin: 0; }
.steckbrief dd small { display: block; font-size: 0.78rem; color: var(--mittelgrau); }
.partei-web { font: 800 0.82rem var(--sans); color: var(--rost) !important; text-decoration: none; margin-right: 0.8rem; }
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
.wahl-quelle { margin-top: 0.7rem !important; font-size: 0.72rem; line-height: 1.7; }
.wahl-mehr { margin: 0.5rem 0 0.2rem; font-size: 0.86rem; }
.wahl-mehr summary { cursor: pointer; font: 700 0.8rem var(--sans); color: var(--rost); }
.wahl-mehr p { margin: 0.35rem 0 0; color: var(--anthrazit); }
/* Wahltest */
.wahltest-karte { text-align: center; }
.wahltest-karte p { text-align: left; }
.wahltest-karte .werte-los { margin: 0.6rem auto 0.2rem; }
.wahltest-karte .werte-hinweis { font-size: 0.74rem; color: var(--mittelgrau); }
.stempel { display: block; width: fit-content; margin: 0 auto 0.4rem !important; font: 900 0.7rem var(--sans); letter-spacing: 0.12em; text-transform: uppercase; color: var(--rost); border: 2px solid var(--rost); padding: 0.2rem 0.5rem; }
#wahl-stand { display: block; text-align: center; color: var(--creme); opacity: 0.8; font: 700 0.72rem var(--maschine); margin: -1.9rem 0 0; }
/* Hilfe-Modi */
html.kontrast .partei-chip, html.kontrast .partei-zeile { outline: 2px solid #000; }
html.kontrast .hk-zahl { fill: #000; }
html.kontrast .begriff { background: none; text-decoration-color: #000; }
html.kontrast .begriff::after, html.kontrast .pz-rolle.reg, html.kontrast .schritte li::before, html.kontrast .info-zu { background: #000 !important; color: #fff !important; border-color: #000; }
html.kontrast .info-blatt a, html.kontrast .partei-web { color: #000 !important; text-decoration: underline; }
html.kontrast .de-svg .land path { stroke: #000; }
html.gross .partei-zeile { grid-template-columns: 0.55rem minmax(0,1fr) auto 0.7rem; }
html.gross .partei-zeile .pz-rolle { grid-column: 2; justify-self: start; }
html.gross .partei-zeile .pz-sitze { grid-row: 1; grid-column: 3; }
html.gross .balken-zeile { grid-template-columns: minmax(0,1fr) 4.8rem; }
html.gross .balken-zeile .bz-balken { grid-column: 1 / -1; grid-row: 2; }
html.gross .steckbrief { grid-template-columns: minmax(0,1fr); gap: 0.15rem; }
html.gross .steckbrief dd { margin-bottom: 0.4rem; }
html.ruhig .halbkreis circle, html.ruhig .de-svg .land path { transition: none; }
@media (max-width: 360px) { .partei-zeile { grid-template-columns: 0.5rem minmax(0,1fr) auto 0.6rem; } .partei-zeile .pz-rolle { grid-column: 2; justify-self: start; } .partei-zeile .pz-sitze { grid-row: 1; grid-column: 3; } }

/* ---------- Feinschliff (2026-11-29, „etwas schöner“) ---------- */
#merksatz { font-size: 1.12rem; line-height: 1.75; }
/* Begriffe ruhiger: nur gepunktete Linie + kleines Fragezeichen */
.begriff { background: none; text-decoration: underline 1.5px dotted var(--rost); text-underline-offset: 0.25em; padding: 0; }
.begriff::after { width: 0.85em; height: 0.85em; line-height: 0.85em; font-size: 0.55em; vertical-align: 0.6em; margin-left: 0.1em; opacity: 0.85; }
/* Parteien im Text als kleine Papier-Etiketten */
/* 2026-11-29 (Nicolas): kein „?“ mehr; antippbare Begriffe als kleiner Kasten wie die Überschriften (Rost, helle Schrift) */
.begriff:not(.partei-wort) { text-decoration: none; background-color: var(--rost); background-image: var(--raster), var(--faser); background-size: var(--raster-gr), auto; color: var(--creme);
  font-weight: 700; padding: 0.04em 0.32em 0.02em; margin: 0 0.04em; -webkit-box-decoration-break: clone; box-decoration-break: clone; transform: rotate(-0.6deg); display: inline; }
.begriff::after { display: none !important; }
.begriff:not(.partei-wort):hover { background-color: #a9452a; }
html.kontrast .begriff:not(.partei-wort) { background: #000 !important; color: #fff !important; }
/* Ruhiger (Nicolas 2026-11-29: „überstimulierend, zu fett, zu bunt“): alle antippbaren Wörter gleich und dezent –
   zarter Rost-Kasten, normale Schrift; Parteien nur mit kleinem Farbpunkt statt bunter Etiketten */
#wahlen .begriff:not(.partei-wort), .info-blatt .begriff:not(.partei-wort) { background: none !important; background-image: none !important; color: inherit !important; font-weight: inherit !important; transform: none !important; padding: 0 !important; border-bottom: 2px solid rgba(200,96,58,0.75); }
#wahlen .begriff.partei-wort, .info-blatt .begriff.partei-wort { background: none !important; background-image: none !important; color: inherit !important; font: inherit !important; font-weight: 700 !important; letter-spacing: 0 !important;
  transform: none !important; box-shadow: none !important; padding: 0 !important; display: inline !important; vertical-align: baseline !important; line-height: inherit !important; border-bottom: 0 !important; }
#bundestag p, #laender p, .info-blatt p { line-height: 1.55 !important; }
#wahlen .begriff:not(.partei-wort), .info-blatt .begriff:not(.partei-wort) { border-bottom-style: dotted !important; }
#wahlen .begriff.partei-wort::before, .info-blatt .begriff.partei-wort::before { content: ""; display: inline-block; width: 0.55em; height: 0.55em; border-radius: 50%; background: var(--pf); margin-right: 0.25em; vertical-align: 0.08em; }
/* 2026-12-02 (Nicolas): Strichellinien „sehr hässlich“, Parteien nicht nur mit rotem Punkt, „eher so einen Hintergrund“ →
   Begriffe wie mit Textmarker unterlegt, Parteien als zart getönter Kasten in Parteifarbe mit Farbkante links (ruhig, nicht knallig wie 29.11.) */
#wahlen .begriff:not(.partei-wort), .info-blatt .begriff:not(.partei-wort) { border-bottom: 0 !important; text-decoration: none !important;
  background: linear-gradient(transparent 52%, rgba(240,160,126,0.5) 52%, rgba(240,160,126,0.5) 92%, transparent 92%) !important; padding: 0 0.08em !important; margin: 0 !important;
  -webkit-box-decoration-break: clone; box-decoration-break: clone; transition: background 0.15s; }
#wahlen .begriff:not(.partei-wort):hover, .info-blatt .begriff:not(.partei-wort):hover { background: linear-gradient(transparent 20%, rgba(240,160,126,0.55) 20%, rgba(240,160,126,0.55) 92%, transparent 92%) !important; }
#wahlen .begriff.partei-wort, .info-blatt .begriff.partei-wort { background: rgba(46,43,42,0.08) !important; background: color-mix(in srgb, var(--pf) 24%, transparent) !important;
  box-shadow: none !important; padding: 0 0.18em !important; margin: 0 !important; border-radius: 3px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
#wahlen .begriff.partei-wort:hover, .info-blatt .begriff.partei-wort:hover { background: color-mix(in srgb, var(--pf) 32%, transparent) !important; }
#wahlen .begriff.partei-wort::before, .info-blatt .begriff.partei-wort::before { display: none !important; }
html.kontrast #wahlen .begriff, html.kontrast .info-blatt .begriff { background: none !important; box-shadow: none !important; text-decoration: underline !important; }
.wahl-lead .lead-bsp { background: none !important; border-bottom: 2px solid #f0a07e; padding: 0 !important; }
.begriff.partei-wort { text-decoration: none; background: var(--pf); color: #fff; font: 800 0.8em var(--sans); letter-spacing: 0.02em; padding: 0.12em 0.4em 0.08em; margin: 0 0.05em;
  background-image: var(--raster); background-size: var(--raster-gr); background-blend-mode: multiply; box-shadow: 1px 1.5px 0 rgba(46,43,42,0.35); display: inline-block; line-height: 1.35; vertical-align: 0.06em; transform: rotate(-1deg); }
.begriff.partei-wort:nth-of-type(even) { transform: rotate(1deg); }
.begriff.partei-wort[data-partei="FDP"], .begriff.partei-wort[data-partei="Freie Wähler"] { color: var(--anthrazit); }
.begriff.partei-wort::after { display: none; }
/* Aufklapper als Notizzettel */
.wie { border: 0; background: #f6e6b8; box-shadow: 2px 3px 0 rgba(46,43,42,0.25); transform: rotate(-0.6deg); position: relative; margin-top: 0.4rem; }
.wie::before { content: ""; position: absolute; top: -0.55rem; left: 50%; width: 3.6rem; height: 1.1rem; margin-left: -1.8rem; background: rgba(217,154,78,0.55); transform: rotate(2deg); }
.wie > summary { font-size: 0.95rem; padding: 0.75rem 0.85rem; }
.wie > summary::after { width: 1.6rem; height: 1.6rem; display: grid; place-items: center; background: var(--rost); color: var(--creme); border-radius: 50%; font-size: 1rem; }
html.ruhig .wie { transform: none; }
/* Parteiliste: ruhiger, Papierstreifen leicht schräg */
.partei-zeile { grid-template-columns: 0.5rem minmax(0,1fr) auto auto 0.8rem; background: #fbf5e8; box-shadow: 1px 2px 0 rgba(46,43,42,0.2); padding-top: 0.6rem; padding-bottom: 0.6rem; }
.partei-zeile:nth-child(odd) { transform: rotate(-0.35deg); } .partei-zeile:nth-child(even) { transform: rotate(0.3deg); }
.pz-farbe { margin: -0.6rem 0; }
.pz-rolle { border: 0; padding: 0; color: var(--mittelgrau); font-size: 0.62rem; }
.pz-rolle.reg { padding: 0.25rem 0.45rem; transform: rotate(-2deg); }
.vs-marke { grid-column: 2 / -1; display: flex; flex-wrap: wrap; gap: 0.3rem; align-items: center; margin: 0.1rem 0 0; font: 700 0.72rem/1.35 var(--sans); color: #b3261e; }
.vs-marke i { font-style: normal; font-weight: 900; font-size: 0.62rem; letter-spacing: 0.06em; text-transform: uppercase; color: #fff; background: #b3261e; padding: 0.15rem 0.35rem; transform: rotate(-1.5deg); }
html.ruhig .partei-zeile, html.ruhig .begriff.partei-wort, html.ruhig .vs-marke i { transform: none; }
/* Karte: Legende kompakt */
.karte-erkl { font-size: 0.8rem; line-height: 1.45; max-width: 22rem; margin-left: auto; margin-right: auto; }
.karte-tipp { display: inline-block; position: relative; left: 50%; transform: translateX(-50%) rotate(-2deg); font: 400 1.35rem "Reenie Beanie", "Caveat", cursive; color: var(--rost); }
/* Pop-ups: Klebestreifen oben */
.info-tesa { position: absolute; top: -0.7rem; left: 50%; width: 4.2rem; height: 1.2rem; margin-left: -2.1rem; background: rgba(217,154,78,0.6); transform: rotate(-3deg); z-index: 2; pointer-events: none; }
/* Wahl-Test: Knopf größer */
.wahltest-karte .werte-los { font-size: 1.05rem; padding: 0.7rem 1.4rem; }
html.kontrast .wie { background: #fff; outline: 2px solid #000; }
html.kontrast .begriff.partei-wort { outline: 1.5px solid #000; }
html.gross .vs-marke { grid-column: 2 / -1; }

/* Länder-Pop-up aufgeräumt (2026-11-29) */
.land-reg { display: grid; gap: 0.4rem; padding: 0.7rem 0 0.9rem; border-bottom: 1px solid rgba(46,43,42,0.15); }
.land-reg > small { font: 800 0.62rem var(--sans); letter-spacing: 0.14em; text-transform: uppercase; color: var(--rost); }
.land-reg-chips { display: flex; flex-wrap: wrap; align-items: center; gap: 0.35rem; }
.land-reg-chips .land-koal { font: 600 0.85rem var(--lesen); margin-left: 0.2rem; }
.land-reg p { margin: 0; font: 400 0.98rem/1.45 var(--lesen); }
.vs-kurz { margin-top: 1rem; padding: 0.7rem 0.8rem 0.6rem; border-left: 3px solid #b3261e; background: rgba(179,38,30,0.06); }
.vs-kurz h4.unterzeile { margin-top: 0 !important; color: #b3261e; }
.vs-k summary { display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem; cursor: pointer; padding: 0.35rem 0; list-style: none; font: 700 0.92rem var(--lesen); }
.vs-k summary::-webkit-details-marker { display: none; }
.vs-k summary::after { content: "+"; margin-left: auto; font: 800 1rem var(--sans); color: #b3261e; }
.vs-k[open] summary::after { content: "–"; }
.vs-k p { margin: 0.2rem 0 0.5rem; font: 400 0.88rem/1.45 var(--lesen); }
.vs-kurz .vs-raus { margin: 0.4rem 0 0.2rem; font: 400 0.8rem/1.4 var(--lesen); opacity: 0.7; }
</style>"""

def wahlen():
    """Wahlen-Reiter im News-Menü (2026-11-29, Fassung 3): Merksatz + „Wie funktionieren Wahlen?“, Bundestag, Deutschlandkarte, Wahl-Test.
    Begriffe und Parteien sind im Text antippbar (Pop-up). Daten: daten/wahlen.json, daten/de_karte.json"""
    inhalt = WAHLEN_CSS + '''
<div class="wrap">
  <section class="gruppe" id="wahlen">
    <h2 class="zettel zettel-gross">Wahlen</h2>
    <span id="wahl-stand"></span>
    <p class="wahl-laedt">Wahldaten werden geladen …</p>
    <article class="papier riss" id="bundestag">
      <h3>Wer regiert Deutschland?</h3>
      <p id="merksatz"></p>
      <details class="wie"><summary>Wie funktionieren Wahlen?</summary><div id="wie-inhalt"></div></details>
      <div id="bt-inhalt"></div>
      <div id="bt-quellen"></div>
    </article>
    <article class="papier riss" id="laender">
      <h3>Wer regiert in den Ländern?</h3>
      <p class="karte-tipp">Tipp auf ein Bundesland: aktuelles Wahlergebnis und wer regiert</p>
      <div class="de-karte" id="de-karte"></div>
      <p class="karte-erkl karte-schluessel"><span><i class="ks-voll" aria-hidden="true"></i>Fläche: Partei der Regierungsspitze</span><span><i class="ks-punkte" aria-hidden="true"></i>Punkte: Partner</span><span><i class="ks-streifen" aria-hidden="true"></i>Streifen: 3. Partner</span></p>
      <p class="karte-erkl vs-legende" id="vs-legende" hidden></p>
      <div class="chips" id="karte-legende"></div>
    </article>
    <article class="papier riss wahltest-karte" id="wahltest">
      <span class="stempel">Interaktiv</span>
      <h3>Was soll ich wählen?</h3>
      <p>39 Fragen: Alltagsszenen statt Politik-Thesen, dazu echte Zitate aus der Politik, bei denen du erst nach deiner Antwort erfährst, wer sie gesagt hat. Du antwortest nur mit Regler oder Ja/Nein und siehst am Ende, was dir wirklich wichtig ist und welche Parteien von ihren Grundwerten her zu dir passen könnten. Dauert ca. 10 Minuten, deine Antworten bleiben auf deinem Gerät.</p>
      <button type="button" class="werte-los" data-wertetest>Test starten</button>
      <p class="werte-hinweis">Keine Wahlwerbung und keine Wahlempfehlung: Die Auswertung ist ausschließlich eine KI-Einschätzung.</p>
    </article>
  </section>
</div>
<script src="/js/wertetest.js" defer></script>
<script src="/js/wahlen.js" defer></script>'''
    seite(inhalt, "Wahlen", "wahlen.html")
    ohne_ki("wahlen.html")
    pfad = os.path.join(HIER, "wahlen.html"); t = open(pfad, encoding="utf-8").read()
    open(pfad, "w", encoding="utf-8").write(re.sub(r'\s*<img class="logo-oben"[^>]*>', "", t, count=1))  # kein Logo oben (Wunsch Nicolas 2026-11-29)

if __name__ == "__main__":
    bestenliste(); shop(); neko(); datenschutz(); impressum(); wahlen()
    print("Seiten gebaut: woche, monat, jahr, shop, neko, wahlen")
