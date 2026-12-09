#!/usr/bin/env python3
"""Text-Prüfung VOR dem Vertonen der News-Videos (Ablauf „Zusammenarbeit der Sessions“, von Nicolas freigegeben 2026-12-09:
„Ja, alles umsetzen“). Anlass 08./09.12.: dpa/EPA, „100% serious“, „holt der Soldaten“, Quellen-Satz vorn – alles fiel erst
im fertigen Video auf. Prüft genau die Texte, die gesprochen werden (Hook = starts, Hauptteil nach mit_herkunft):

  HART (Vertonung startet nicht):
    - englische Wörter/Floskeln und Denglisch („100% serious“, „Deal“ ist erlaubt, siehe ERLAUBT_EN)
    - Quellen-Satz als eigener Satz ganz vorn oder als Schluss („Das berichtet …“, „Mehr dazu bei …“)
    - Zahl im Hook, die im Hauptteil nicht vorkommt (Hook-Fehler wie „900“ statt „100“)
    - Faktencheck der Meldung fehlt in faktencheck.json
  WARNUNG (vor dem Sprechen ansehen, ggf. umformulieren):
    - Kürzel/Namen, die weder in der Aussprache-Liste noch in BEKANNT stehen (Aussprache unklar)
    - Stolperstellen im ersten Satz: Verb auf -t/-d + „er“ („holt er“ → „holt der“), Hook länger als 14 Wörter

Aufruf:  python3 text_pruefung_news.py <datum> [--nur m6]     Exit 1 bei harten Funden.
news_auftrag.py ruft pruefe_meldung() selbst auf und bricht bei harten Funden ab (außer TEXT_OK=1 nach bewusster Prüfung).
"""
import json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser("~/NekoTools/qwen_tts"))

# Kürzel, die die Stimme nachweislich richtig spricht (Hörproben/Zeitung bis 09.12.); neue nur nach Hörprobe ergänzen
BEKANNT = set("""AfD SPD CDU CSU FDP ARD ZDF NDR WDR MDR SWR BR RBB HR SR EU USA UN NATO US UK dpa AFP epd KNA AP DGB IG ICE
CNN NBC ABC BBC CBS UPI FBI CIA KI IT TV ÖPNV BGH BVerfG BND GmbH AG SUV LKW PKW Lkw Pkw DFB FIFA UEFA RKI WHO IWF IW
ifo DIW ADAC IOC NGO SED DDR BRD ARD-Deutschlandtrend t-online FDA MGB IUCN""".split())
# englische Wörter, die als Fremdwort im Deutschen normal sind (keine Floskel)
ERLAUBT_EN = set("deal shutdown truth social news magazine post posts online team chef job jobs app apps internet video videos fans fan show stars star boss bosses influencer influencerin".split())
EN = set("""the a an and or of to in on for with is are was were be been it its this that these those you your we our they their
he she his her not no yes very really serious seriously absolutely totally great good bad best worst ever never just only
because about what who why how when where which will would should could can must may might do does did done make made
breaking fake big huge love hate thank thanks please sorry okay ok wow""".split())
QUELLE_VORN = re.compile(r"^(Das|Dies) (berichte|berichtet|berichten|meldet|melden|schreibt|schreiben|zeigt|zeigen|sagt|sagen)\b")
QUELLE_ENDE = re.compile(r"(Originalartikel|Nachlesen kannst du|Mehr dazu (steht|bei|findest)|Alles Weitere|liest du bei|findest du bei|auf unserer Seite)", re.I)
STOLPER = re.compile(r"\b(\w+[td]) er\b")


def saetze(t):
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÄÖÜ„\"])", t.strip()) if s]


def englisch(t):
    funde = []
    for m in re.finditer(r"[„\"“]([^“\"”]+)[“\"”]", t):   # Zitate auf Englisch
        w = re.findall(r"[A-Za-z']+", m.group(1).lower())
        if w and sum(x in EN for x in w) >= max(1, len(w) // 3): funde.append("englisches Zitat „%s“" % m.group(1))
    for w in re.findall(r"\b[a-z]+\b", t):
        if w in EN and w not in ("a", "an", "in", "so", "do", "will", "made", "die", "was", "be", "ok", "wow", "hate", "fan", "job", "show", "best", "bad", "big") and w not in ERLAUBT_EN:
            funde.append("englisches Wort „%s“" % w)
    if re.search(r"\d+\s?%\s+[a-z]+\b", t) and re.search(r"\d+\s?%\s+(" + "|".join(EN) + r")\b", t, re.I):
        funde.append("Prozent mit englischem Wort („100% serious“-Muster)")
    return sorted(set(funde))


def kuerzel(t):
    from aussprache_liste import AUSSPRACHE
    funde = []
    for w in sorted(set(re.findall(r"\b(?:[A-ZÄÖÜ]{2,6}s?|[a-z]+[A-Z]\w+|[A-Z][a-z]+[A-Z]\w*)\b", t))):
        if w in BEKANNT or w.rstrip("s") in BEKANNT: continue
        if any(re.search(r, w) for r, _ in AUSSPRACHE): continue
        funde.append(w)
    return funde


def zahlen(t):
    return set(re.sub(r"[.,](?=\d{3}\b)", "", z) for z in re.findall(r"\d[\d.,]*\d|\d", t))


def pruefe_meldung(mid, starts, haupt, faktencheck=None):
    """→ (harte Funde, Warnungen) für eine Meldung."""
    hart, warn = [], []
    for i, s in enumerate(starts, 1):
        for f in englisch(s): hart.append("Hook %d: %s" % (i, f))
        if len(s.split()) > 14: warn.append("Hook %d hat %d Wörter (max. 14)" % (i, len(s.split())))
        for m in STOLPER.finditer(s): warn.append("Hook %d: „%s“ kann zu „%s der“ verschmelzen – umformulieren" % (i, m.group(0), m.group(1)))
        fehl = zahlen(s) - zahlen(haupt)
        if fehl: hart.append("Hook %d: Zahl %s steht nicht im Hauptteil" % (i, ", ".join(sorted(fehl))))
    ss = saetze(haupt)
    for f in englisch(haupt): hart.append("Hauptteil: " + f)
    if ss and QUELLE_VORN.match(ss[0]): hart.append("Hauptteil beginnt mit eigenem Quellen-Satz: „%s“" % ss[0])
    if ss and (QUELLE_ENDE.search(ss[-1]) or QUELLE_VORN.match(ss[-1])): hart.append("Hauptteil endet mit Quellen-/Website-Satz: „%s“" % ss[-1])
    if ss:
        for m in STOLPER.finditer(ss[0]): warn.append("erster Satz: „%s“ kann zu „%s der“ verschmelzen" % (m.group(0), m.group(1)))
    k = kuerzel(" ".join(starts) + " " + haupt)
    if k: warn.append("Aussprache unklar (nicht in Aussprache-Liste/BEKANNT): " + ", ".join(k))
    if faktencheck is not None and mid not in faktencheck: hart.append("kein Eintrag in faktencheck.json (Fakten gegen den Artikel prüfen)")
    return hart, warn


def main():
    datum = sys.argv[1]; nur = sys.argv[sys.argv.index("--nur") + 1] if "--nur" in sys.argv else None
    import news_auftrag as N
    N.lade()
    ordner = os.path.join(HIER, "daten", "news", datum)
    entwurf = json.load(open(os.path.join(ordner, "entwurf.json"), encoding="utf-8"))
    fc_p = os.path.join(ordner, "faktencheck.json"); fc = json.load(open(fc_p, encoding="utf-8")) if os.path.exists(fc_p) else {}
    seite = N.seite_fuer(datum); bl = dict(N.Z.bloecke(seite)); alles_ok = True
    for m in entwurf["meldungen"]:
        if nur and m["id"] != nur: continue
        haupt = N.haupttext(seite, bl, m)
        hart, warn = pruefe_meldung(m["id"], m.get("starts", []), haupt, fc)
        print("== %s %s" % (m["id"], "OK" if not hart else "STOPP"))
        for f in hart: print("   HART:", f)
        for f in warn: print("   Warnung:", f)
        alles_ok &= not hart
    sys.exit(0 if alles_ok else 1)


if __name__ == "__main__": main()
