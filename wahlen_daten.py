#!/usr/bin/env python3
"""Bereitet die recherchierten Wahldaten für die Wahlen-Seite auf (2026-11-29).
Nutzung: python3 wahlen_daten.py RECHERCHE.json [PARTEIEN_BEGRIFFE.json] [VERFASSUNGSSCHUTZ.json]  →  schreibt daten/wahlen.json
Die Recherche-Datei hat Quellen je Bundestag/Land/Partei; hier wird nur vereinheitlicht, nichts erfunden."""
import json, os, sys, re
HIER = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding="utf-8"))

# Amtsbezeichnung der Regierungsspitze
TITEL = {"HB": "Bürgermeister", "HH": "Erster Bürgermeister", "BE": "Regierender Bürgermeister"}
FRAUEN = {"Manuela Schwesig", "Anke Rehlinger"}
NAMEN = {"Thüringen.Gerecht (ehem. BSW-Fraktion)": "Thüringen.Gerecht", "Bürger in Wut (BIW)": "Bürger in Wut"}

for f in D["bundestag"]["fraktionen"]:
    if f["partei"].startswith("fraktionslos"): f["partei"] = "fraktionslos"
for l in D["laender"]:
    r = l.get("regierung") or {}
    r["koalition"] = [NAMEN.get(p, p) for p in r.get("koalition") or []]
    mp = r.get("ministerpraesident") or ""
    r["titel"] = TITEL.get(l["kuerzel"], "Ministerpräsidentin" if mp in FRAUEN else "Ministerpräsident")
    st = (r.get("status") or "").strip()
    r["laeuft"] = not st.startswith("im Amt") and st.startswith("Regierungsbildung")   # Regierungsbildung läuft
    h = re.sub(r"^im Amt\s*\(([^)]*)\)\s*;?\s*", r"\1; ", st).strip().strip(";").strip()
    r["hinweis"] = re.sub(r"^im Amt\s*", "", h)
    for e in l["ergebnis"]:
        e["partei"] = NAMEN.get(e["partei"], e["partei"])
        if e["partei"] == "Sonstige": e["sitze"] = None
# Parteifakten (Gründung, Gründer, wofür sie steht) und „Woher kommen die Zahlen?“ aus zweiter Recherche
if len(sys.argv) > 2:
    P = json.load(open(sys.argv[2], encoding="utf-8")); nach = {p["partei"]: p for p in D["parteien"]}
    for q in P["parteien"]:
        k = {"Die Linke": "Linke"}.get(q["partei"], q["partei"]); z = nach.get(k)
        if not z: continue
        z["gegruendet_text"] = q.get("gegruendet"); z["gruender"] = q.get("gruender"); z["steht_fuer"] = q.get("steht_fuer")
        if q.get("hinweis"): z["zusatz"] = q["hinweis"]
        z["quellen"] = list(dict.fromkeys((z.get("quellen") or []) + (q.get("quellen") or [])))
    D["statistik"] = P.get("statistik") or []
# Verfassungsschutz-Einstufungen (Wunsch Nicolas 2026-11-29), Bund und Länder, mit Quellen
if len(sys.argv) > 3:
    V = json.load(open(sys.argv[3], encoding="utf-8"))
    def norm(e):
        n = re.sub(r"\s*\(.*?\)\s*", " ", e["partei"]).strip()
        if n.startswith("AfD –"): e["teil"] = n[5:].strip(); n = "AfD"
        n = {"Generation Deutschland NRW": "Generation Deutschland"}.get(n, n)
        e["partei"] = n; lang = e.get("einstufung") or ""
        if re.search(r"erheblicher Bedeutung", lang): kurz = "Beobachtungsobjekt von erheblicher Bedeutung"
        elif re.match(r"^\s*(gesichert|erwiesen)", lang): kurz = "gesichert " + ("linksextremistisch" if "links" in lang else "rechtsextremistisch")
        elif re.match(r"^\s*Verdachtsfall", lang): kurz = "Verdachtsfall"
        elif re.match(r"^\s*beobachtet", lang): kurz = "beobachtet"
        else: kurz = lang
        e["einstufung"] = kurz
        if lang.strip() != kurz: e["einstufung_lang"] = lang
        for f in ("seit", "gerichtlich", "text"):
            if (e.get(f) or "").strip() in ("—", "-", "–", ""): e[f] = None
        return e
    bund = [norm(e) for e in V.get("bund") or []]
    laender = {k: [norm(e) for e in L] for k, L in (V.get("laender") or {}).items()}
    D["verfassungsschutz"] = {"bund": bund, "laender": laender, "begriffe": V.get("begriffe") or {}, "linke": V.get("linke"), "stand": V.get("stand")}
json.dump(D, open(os.path.join(HIER, "daten", "wahlen.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("daten/wahlen.json geschrieben, Stand", D.get("stand"))
