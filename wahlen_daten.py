#!/usr/bin/env python3
"""Bereitet die recherchierten Wahldaten für die Wahlen-Seite auf (2026-11-29).
Nutzung: python3 wahlen_daten.py RECHERCHE.json  →  schreibt daten/wahlen.json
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
json.dump(D, open(os.path.join(HIER, "daten", "wahlen.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("daten/wahlen.json geschrieben, Stand", D.get("stand"))
