#!/usr/bin/env python3
"""Auftragsdatei für die eigenständigen News-Videos (FILMCRAFT/ANALYSE), Wunsch Nicolas 2026-11-21 („Ja, ab morgen“).

Eingabe (schreibt der Morgenlauf): daten/news/<datum>/entwurf.json
  {"meldungen": [{"id": "m3", "starts": ["krasse Aussage wie eine Überschrift"], "herkunft": "Das berichtet heute die Tagesschau.", "frage": "…?",
                  "belegstellen": ["wörtlich aus dem Originalartikel", …1–2], "fotos": [{"datei": "daten/news/<datum>/m3_foto1.jpg", "nachweis": "Foto: … / Wikimedia Commons, CC BY-SA 4.0"}, …]}]}
  (3–5 Favoriten; Fotos mit commons_foto.py holen, nur freie Lizenzen)

Ausgabe: daten/news_auftrag_<datum>.json (Format von FILMCRAFT, 2026-11-21) und in daten/news/<datum>/:
  <id>_haupt.mp3 + <id>_haupt.woerter.json  = Herkunftssatz + Kernteil der Meldung (vor „Mehr anzeigen“) OHNE die Überschrift
  Seit 2026-11-21 (Nicolas): pro Meldung NUR EIN Video mit EINEM Start, nur Kurzfassung 30–45 s; haupt = Herkunft + Kern + Schlusssatz
  („… Den ganzen Überblick findest du auf unserer Seite, Nekos News.“); keine Frage mehr. seite_url = Archivseite mit #id.
  <id>_start1.mp3 + .woerter.json            = der eine Start
  Gleiche Stimme wie die Zeitung (Qwen, STIL probe4 seit 2026-12-01, gleiche Aussprache-Liste), ohne Musik.
  Seit 2026-12-01 (Wunsch Nicolas über ANALYSE) je Meldung zusätzlich: text_hook (roter Hook oben, 6–8 Wörter), emoji (1–2, Anfang der Caption),
  hashtags (2 themenspezifische), caption_text = eigens geschrieben im Entwurf, klingt wie Nicolas (seit 2026-12-09; haupt_text selbst bleibt emojifrei, weil er gesprochen wird).
daten/news/ und news_auftrag_*.json sind in .gitignore: nichts davon geht online.

Nutzung: ~/NekoTools/qwen_tts/venv/bin/python news_auftrag.py <datum> [--nur m9]
  --nur <id>: nur diese Meldung neu sprechen (nach Änderung in entwurf.json), die übrigen Einträge der Auftragsdatei bleiben.
Wartet von selbst, solange ein anderer Qwen-Lauf, FilmCraft-Render oder der Handy-Emulator läuft (Mac-Abstürze 2026-11-17/21).
"""
import json, os, re, subprocess, sys, time, hashlib, tempfile, glob

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/NekoTools/qwen_tts"))
sys.path.insert(0, HIER)
Z = sf = woerter = klartext = None


def lade():
    """Schwere Module (Qwen/torch, Whisper) erst NACH dem Warten laden (Mac-Helfer 2026-12-03: beim Warten 10 GB festgehalten)."""
    global Z, sf, woerter, klartext
    import zeitung_audio_qwen as Z          # bloecke, aussprache, Cache, Stimme, ffmpeg-Einstellungen
    import soundfile as sf
    from wortzeiten import woerter
    from zeitung_audio import klartext


# SCHLUSS gestrichen 2026-12-01 (Nicolas): kein Verweis auf die Seite am Ende.
SEITE = "https://nekos-news.pages.dev/archiv/%s#%s"   # Archivseite bleibt fest, #mX öffnet die Meldung




def kuerzbar_zeiten(woerter_datei, stellen, haupt):
    """Seit 2026-12-02 (Wunsch FILMCRAFT, News 4× hochladen inkl. Kurzfassung): im Entwurf als „kuerzbar“ markierte,
    schlüssig weglassbare Sätze/Absätze im Haupt-Ton wiederfinden → [{text, von, bis}] (Sekunden in <id>_haupt.mp3)."""
    n = lambda w: re.sub(r"[^a-zäöüß0-9]", "", w.lower())
    ws = [(t, n(w)) for t, w in json.load(open(woerter_datei, encoding="utf-8")) if n(w)]
    raus = []
    for st in stellen:
        such = [n(w) for w in st.split() if n(w)]
        if n(st) not in n(haupt): print("WARNUNG kuerzbar steht nicht wörtlich im Haupttext:", st[:60], flush=True)
        treffer = [i for i in range(len(ws) - len(such) + 1) if [w for _, w in ws[i:i + len(such)]] == such] if such else []
        if not treffer: print("WARNUNG kuerzbar nicht im Ton gefunden:", st[:60], flush=True); continue
        i = treffer[0]; e = i + len(such)
        raus.append(dict(text=st, von=round(ws[i][0], 2), bis=round(ws[e][0], 2) if e < len(ws) else None))
    return raus

def mit_herkunft(haupt, herkunft):
    """Herkunftssatz nur einmal (Hinweise FILMCRAFT/ANALYSE 2026-11-28, m1/m3/m10):
    reine Quellensätze im Kern („Das zeigt eine Studie des IW, über die die RP berichtet.“) fliegen raus;
    nennt danach schon der erste Satz des Kerns die Quelle („Klüssendorf hat beim Juso-Kongress gesagt …“),
    fällt der Herkunftssatz weg, sonst kommt er davor."""
    woerter = lambda t: {w.strip(".,:;„“\"") for w in t.split()}
    namen = {w for w in woerter(herkunft) if len(w) >= 5 and w[:1].isupper() and w not in ("Instituts", "Studie", "Zahlen")}
    saetze = re.split(r"(?<=[.!?])\s+", haupt.strip())
    MON = r"(Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\b"
    for i in range(len(saetze) - 1, 0, -1):   # Ordnungszahl („am 5. Dezember“) ist kein Satzende (2026-12-09)
        if re.search(r"\b\d{1,2}\.$", saetze[i - 1]) and (re.match(MON, saetze[i]) or saetze[i][:1].islower()):
            saetze[i - 1] += " " + saetze.pop(i)
    quelle = re.compile(r"^(Das|Dies) (zeig|sagt|bericht|meld|schreib|geht aus)\w*")
    rest = [t for t in saetze if not (quelle.match(t) and namen & woerter(t))]
    if rest and namen & woerter(rest[0]):
        # Das Medium bleibt gesprochen (ANALYSE 2026-11-28: „Quelle im Ton schafft Vertrauen“)
        medium = re.search(r"bericht(?:et|en) (die|das|der) ([^.,]+)", herkunft)
        if medium and not (woerter(medium.group(2)) & woerter(rest[0])):
            verb = "berichten" if herkunft[medium.start():].startswith("berichten") else "berichtet"
            q = "Das %s %s %s." % (verb, medium.group(1), medium.group(2).strip())
            if len(rest) > 1 and anhaengen(rest[1], q): rest[1] = anhaengen(rest[1], q)
            else: rest.insert(1, q)
        print("  Herkunft steht schon im ersten Satz, Herkunftssatz entfällt", flush=True)
        return " ".join(rest)
    # Seit 2026-12-09 (Blind-Prüfer über die Zentrale: bei einem eigenen Quellensatz in den ersten 3–5 s wischen die Leute weg):
    # Quelle an den ersten Inhaltssatz hängen („…, berichtet der Tagesspiegel.“), sonst als Satz 2 statt ganz vorn.
    if rest and anhaengen(rest[0], herkunft): return " ".join([anhaengen(rest[0], herkunft)] + rest[1:])
    print("  WARNUNG Quelle ließ sich nicht anhängen, steht jetzt als Satz 2:", herkunft.strip(), flush=True)
    return " ".join(rest[:1] + [herkunft.strip()] + rest[1:])


def anhaengen(satz, herkunft):
    """„Das berichten die taz und der Tagesspiegel.“ + Inhaltssatz → „Inhaltssatz, berichten die taz und der Tagesspiegel.“ (None, wenn es nicht passt)."""
    m = re.match(r"^(?:Das|Dies) (\w+) (.+?)\.?$", herkunft.strip())
    satz = satz.strip()
    if not m or not satz.endswith(".") or satz.endswith(("“.", '".', "».")) or len(satz.split()) > 35: return None
    return "%s, %s %s." % (satz[:-1], m.group(1), m.group(2))

def warte_bis_frei():
    # Klammer-Trick + Shell-Hüllen ignorieren (ANALYSE 2026-12-03: 7 h gewartet, weil pgrep eine zsh -c-Zeile traf, in der die Wörter nur als Text standen)
    muster = "[z]eitung_audio_qwen|[v]ertonen.py|[d]azn_probe|[f]ilmcraft-cli|[q]emu-system"
    start = time.time(); gemeldet = False
    while True:
        r = subprocess.run(["pgrep", "-fl", muster], capture_output=True, text=True).stdout.splitlines()
        r = [z for z in r if z.split(" ", 1)[0].isdigit() and int(z.split(" ", 1)[0]) != os.getpid()]
        r = [z for z in r if not re.match(r"\d+ (/bin/)?(zsh|bash|sh) -c", z)]
        if not r: return
        print("warte, es läuft noch:", [z[:160] for z in r], flush=True)
        if not gemeldet and time.time() - start > 3600:
            print("WARNUNG: warte schon über 60 Minuten – bitte prüfen, ob der Prozess wirklich läuft", flush=True); gemeldet = True
        time.sleep(30)


def seite_fuer(datum):
    s = open(os.path.join(HIER, "index.html"), encoding="utf-8").read()
    if 'data-datum="%s"' % datum not in s: s = open(os.path.join(HIER, "archiv", datum + ".html"), encoding="utf-8").read()
    return s


def quellen(seite, mid):
    m = re.search(r'<article[^>]*id="%s"[^>]*>(.*?)</article>' % mid, seite, re.S)
    q = re.findall(r'<[^>]*class="quelle"[^>]*>(.*?)</(?:p|div)>', m.group(1), re.S) if m else []
    return re.findall(r'href="(https?://[^"]+)"', " ".join(q) or (m.group(1) if m else ""))


def mit_emojis(text, emojis):
    """Caption-Fassung: Emojis hinter Satz 1 und hinter den vorletzten Satz (nicht in den gesprochenen Text)."""
    if not emojis: return text
    saetze = re.split(r'(?<=[^\d\s][.!?])\s+(?=[A-ZÄÖÜ„"0-9])', text.strip())   # nicht nach „8.“ usw. (ANALYSE 2026-12-02: Emoji stand in „am 8. Dezember“)
    stellen = [0] + ([max(1, len(saetze) - 2)] if len(emojis) > 1 and len(saetze) > 2 else [])
    for e, i in zip(emojis, stellen): saetze[i] = saetze[i] + " " + e
    return " ".join(saetze)


def sprich(s, stil, text, ziel):
    """Text wie die Zeitung vertonen (Cache wie zeitung_audio_qwen), als MP3 mit Lautheit -16 LUFS."""
    t = Z.aussprache(text.strip())
    c = os.path.join(Z.CACHE, hashlib.sha1((stil + "|" + os.path.basename(s.stil["ref"]) + "|%d|%s|" % (s.stil["lang"], s.stil.get("v", "")) + t).encode()).hexdigest() + ".wav")
    roh = c
    for runde in range(3):   # Hör-Prüfer wie bei der Zeitung (Wunsch Nicolas 2026-12-08): falsche Wörter/abgeschnittenes Ende → neu sprechen, max. 2×
        if not os.path.exists(roh):
            w, sr, werte = s.sprich(t); os.makedirs(Z.CACHE, exist_ok=True); sf.write(roh, w, sr)
            print("  Treffer min %.2f  %s" % (min(werte), t[:60]), flush=True)
        c = Z.straffen_datei(roh, t)   # Pausen im Satz kürzer wie in der Zeitung (Nicolas 2026-11-24), seit 2026-12-08 Pausen nach Satzzeichen
        try:
            sys.path.insert(0, os.path.expanduser("~/NekoTools/qwen_tts/pruefer")); import hoerpruefung as H
            funde = H.pruefe_datei(c, t).get("funde", [])
        except Exception as x: print("  Hör-Prüfer ging nicht:", x, flush=True); break
        schlecht = [f for f in funde if f[0] in ("wort", "ende", "anfang")]
        if funde: print("  Prüfer:", "; ".join("%s: %s" % f for f in funde), flush=True)
        if not schlecht or runde == 2: break
        for p in glob.glob(roh[:-4] + "*"): subprocess.run(["osascript", "-e", 'tell application "Finder" to delete POSIX file "%s"' % p], capture_output=True)
    # Heikle Wörter (Gewalt/Sex/Schimpf) ab ~55 % stumm + Zensur-Ton (Nicolas 2026-12-13: „gut“, nur Videos, nicht die Website-Zeitung)
    try:
        sys.path.insert(0, os.path.expanduser("~/NekoTools/qwen_tts")); import heikle_woerter as HW, straffen as ST
        if any(HW.heikel(x) for x in t.split()):
            w0, sr0 = sf.read(c, dtype="float32"); w1, liste = HW.anschneiden(w0, sr0, ST._woerter(w0, sr0), ton=HW.ton_laden(sr0))
            if liste:
                c = ziel[:-4] + ".zensur.wav"; sf.write(c, w1, sr0); print("  Zensiert:", ", ".join(x[1] for x in liste), flush=True)
    except Exception as x: print("  Zensur ging nicht:", x, flush=True)
    Z.ff("-i", c, "-af", Z.LN, *Z.ENDE, ziel)
    json.dump(woerter(ziel), open(ziel[:-4] + ".woerter.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


def haupttext(seite, bl, m):
    """Gesprochener Hauptteil einer Meldung (auch für text_pruefung_news.py, 2026-12-09)."""
    mid = m["id"]
    teile = [x.strip() for x in bl[mid].split(Z.TRENNER) if x.strip()]
    kern = teile[0]
    # Seit 2026-12-01 immer die LANGE Fassung mit der ganzen Geschichte (Nicolas: „immer die längere Version, sodass die gesamte Story erzählt ist“):
    # Kern + „Mehr anzeigen“, ohne den Satz „Die Originalartikel findest du bei …“ (Quelle steht schon im Herkunftssatz).
    # Seit 2026-11-28 wechselt der Quellensatz (zeitung_audio.py, Liste AUS); alle Varianten entfernen (Fehler 2026-12-08: „Alles Weitere liest du bei …“ blieb im Video)
    mehr = re.sub(r"\s*(?:Die|Den) Originalartikel findest du bei.*?\.\s*$|\s*Nachlesen kannst du das bei.*?\.\s*$|\s*Mehr dazu steht bei.*?\.\s*$|\s*Alles Weitere liest du bei.*?\.\s*$", "", " ".join(teile[1:])).strip()
    ueberschrift = re.search(r'<article[^>]*id="%s"[^>]*>.*?<h3>(.*?)</h3>' % mid, seite, re.S)
    erster = klartext(ueberschrift.group(1)) + "."
    haupt = kern[len(erster):].strip() if kern.startswith(erster) else kern
    # Satz 2 im Video = Herkunft („Das berichtet heute die Tagesschau.“), dann der Inhalt (Wunsch Nicolas 2026-11-21 über ANALYSE)
    if mehr: haupt = haupt + " " + mehr   # kurztext wird seit 2026-12-01 nicht mehr benutzt
    # „ersetzen“: [["alt", "neu"], …] im Entwurf = Korrekturen nur fürs Video, die Seite bleibt (2026-12-09, z. B. überholte Termine)
    for alt, neu in m.get("ersetzen", []):
        if alt not in haupt: print("  WARNUNG ersetzen nicht gefunden (%s): %s" % (mid, alt[:60]), flush=True)
        haupt = haupt.replace(alt, neu)
    # „sprechtext“ im Entwurf = fertiger Videotext von SKRIPT (Nicolas 2026-12-11: SKRIPT schreibt die News-Videotexte)
    if m.get("sprechtext"): return re.sub(r"\s{2,}", " ", m["sprechtext"]).strip()
    haupt = re.sub(r"\s{2,}", " ", haupt).strip()
    if m.get("herkunft"): haupt = mit_herkunft(haupt, m["herkunft"])
    return haupt


def status(datum, mid, schritt, wer, wartet=""):
    """Status-Tafel des Fließbands (~/NekoTools/status, seit 2026-12-09)."""
    try: subprocess.run([sys.executable, os.path.expanduser("~/NekoTools/status/status.py"), "setze", "n%s_%s" % (datum[8:], mid), schritt, wer] + ([wartet] if wartet else []), capture_output=True, timeout=20)
    except Exception as x: print("  Status-Tafel ging nicht:", x, flush=True)


def main():
    # Zeitungs-Reels pausiert (Nicolas 2026-12-11, Entscheidungs-Buch). Aufheben nur nach seinem Ja: Datei in den Papierkorb legen.
    # Einzelne Meldungen freigeben: Zeile „erlaubt: <datum> <id>“ in der Sperrdatei (nur mit Ja von Nicolas im Entscheidungs-Buch).
    sperre = os.path.expanduser("~/NekoTools/status/zeitungs_reels_pausiert.txt")
    nur_arg = sys.argv[sys.argv.index("--nur") + 1] if "--nur" in sys.argv else ""
    if os.path.exists(sperre) and "erlaubt: %s %s" % (sys.argv[1], nur_arg) not in [z.strip() for z in open(sperre, encoding="utf-8")]:
        print("PAUSIERT: Zeitungs-Reels sind seit 11.12.2026 pausiert (Nicolas). Kein Entwurf, kein News-Auftrag, keine Vertonung, keine Übergabe an FILMCRAFT/ANALYSE. Die Zeitung auf der Website läuft normal weiter. (Nach der Pause: höchstens 2 News-Videos pro Tag, 3 nur bei wichtigem Thema oder auf Nicolas' Ansage; ANALYSE wählt aus.)", flush=True); sys.exit(0)
    datum = sys.argv[1]
    ordner = os.path.join(HIER, "daten", "news", datum)
    entwurf = json.load(open(os.path.join(ordner, "entwurf.json"), encoding="utf-8"))
    warte_bis_frei(); lade()
    seite = seite_fuer(datum); bl = dict(Z.bloecke(seite))
    stil = os.environ.get("STIL", __import__("stimme").STANDARD); s = Z.Stimme(stil=stil)   # 2026-12-14: Standard aus stimme.STANDARD
    nur = sys.argv[sys.argv.index("--nur") + 1] if "--nur" in sys.argv else None
    aus = []
    for m in entwurf["meldungen"]:
        if nur and m["id"] != nur: continue
        mid = m["id"]; print(mid, flush=True)
        haupt = haupttext(seite, bl, m)
        erster = klartext(re.search(r'<article[^>]*id="%s"[^>]*>.*?<h3>(.*?)</h3>' % mid, seite, re.S).group(1)) + "."
        # Text-Prüfung VOR dem Vertonen (Ablauf „Zusammenarbeit der Sessions“, Nicolas 2026-12-09: „Ja, alles umsetzen“)
        import text_pruefung_news as TP
        fc_p = os.path.join(ordner, "faktencheck.json")
        hart, warn = TP.pruefe_meldung(mid, m.get("starts", []), haupt, json.load(open(fc_p, encoding="utf-8")) if os.path.exists(fc_p) else {}, datum)
        for f in warn: print("  Text-Warnung:", f, flush=True)
        if hart and os.environ.get("TEXT_OK") != "1":
            for f in hart: print("  TEXT-STOPP:", f, flush=True)
            print("  %s wird NICHT vertont: erst Text korrigieren (oder bewusst TEXT_OK=1)" % mid, flush=True); status(datum, mid, "textpruefung", "ZEITUNG"); continue
        status(datum, mid, "vertonung", "ZEITUNG")
        # Kein Schlusssatz mehr (Nicolas 2026-12-01: „Nie wieder dieses Ende, mehr Infos findest du auf unserer Seite.“; abnahme.py sperrt es)
        p = lambda n: os.path.join(ordner, "%s_%s.mp3" % (mid, n))
        sprich(s, stil, haupt, p("haupt"))
        starts = []
        for i, (t, f) in enumerate(zip(m["starts"], m["fotos"]), 1):
            sprich(s, stil, t, p("start%d" % i))
            starts.append(dict(text=t, audio=p("start%d" % i), woerter=p("start%d" % i)[:-4] + ".woerter.json",
                               foto=os.path.join(HIER, f["datei"]) if not os.path.isabs(f["datei"]) else f["datei"], nachweis=f["nachweis"]))
        q = quellen(seite, mid)
        aus.append(dict(id=mid, datum=datum, favorit=True, ueberschrift=erster.rstrip("."), haupt=p("haupt"),
                        woerter=p("haupt")[:-4] + ".woerter.json", haupt_text=haupt, haupt_sekunden=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p('haupt')],capture_output=True,text=True).stdout or 0),1), starts=starts, frage=m.get("frage", ""), seite_url=SEITE % (datum, mid), belegstellen=m.get("belegstellen", []),
                        artikel_url=q[0] if q else "", quellen=q,
                        text_hook=m.get("text_hook", ""), emoji=m.get("emoji", ""), hashtags=m.get("hashtags", []),
                        caption_text=m.get("caption_text", "").strip() or mit_emojis(haupt, m.get("caption_emojis", [])),   # seit 2026-12-09 eigens geschrieben, klingt wie Nicolas
                        kuerzbar=kuerzbar_zeiten(p("haupt")[:-4] + ".woerter.json", m.get("kuerzbar", []), haupt),   # bis=None: läuft bis zum Ende
                        personen_fotos=m.get("personen_fotos", [])))
        status(datum, mid, "hoerpruefung", "ZEITUNG", "FILMCRAFT")   # Hör-Prüfer lief in sprich(); Übergabe an FILMCRAFT
        cl = len(m.get("caption_text", "").strip())
        if not 250 <= cl <= 500: print("WARNUNG", mid, "caption_text im Entwurf " + ("fehlt" if not cl else "hat %d Zeichen" % cl) + " (eigens schreiben, 250–500 Zeichen, klingt wie Nicolas)", flush=True)
        if not m.get("text_hook") or not m.get("emoji") or len(m.get("hashtags", [])) < 2: print("WARNUNG", mid, "text_hook/emoji/hashtags fehlen im Entwurf", flush=True)
    ziel = os.path.join(HIER, "daten", "news_auftrag_%s.json" % datum)
    if nur:   # nur eine Meldung ersetzt, Reihenfolge bleibt
        alt = json.load(open(ziel, encoding="utf-8")); neu = {x["id"]: x for x in aus}
        aus = [neu.pop(x["id"], x) for x in alt] + list(neu.values())
    json.dump(aus, open(ziel, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(aus), "Meldungen ->", ziel)


if __name__ == "__main__": main()
