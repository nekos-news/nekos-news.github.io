#!/usr/bin/env python3
"""Deutschlandkarte für die Wahlen-Seite (2026-11-29): schneidet die 16 Länder aus Natural Earth 10m admin-1 (gemeinfrei)
und schreibt vereinfachte SVG-Pfade nach daten/de_karte.json.
Nutzung: python3 karte_bauen.py ~/NekoTools/geodaten/ne_10m_admin_1_states_provinces.geojson"""
import json, math, os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(sys.argv[1], encoding="utf-8"))
TOL = 0.012  # Grad, Vereinfachung
K = math.cos(math.radians(51.2))
def proj(lon, lat): return (lon - 5.8) * K * 100, (55.1 - lat) * 100
def dp(pts, tol):
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; dmax, idx = 0, 0
    for i in range(1, len(pts) - 1):
        p = pts[i]; dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy)
        d = math.hypot(p[0] - a[0], p[1] - a[1]) if n == 0 else abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / n
        if d > dmax: dmax, idx = d, i
    if dmax > tol: return dp(pts[:idx + 1], tol)[:-1] + dp(pts[idx:], tol)
    return [a, b]
laender = {}; xs = []; ys = []
for f in D["features"]:
    pr = f["properties"]
    if pr.get("adm0_a3") != "DEU": continue
    k = pr["iso_3166_2"][3:]
    g = f["geometry"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    teile = []; flaeche_max = 0; mitte = None
    for poly in polys:
        for ri, ring in enumerate(poly):
            r = dp(ring, TOL)
            if len(r) < 4: continue
            pts = [proj(*p) for p in r]; xs += [p[0] for p in pts]; ys += [p[1] for p in pts]
            teile.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
            if ri == 0:
                A = sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts))) / 2
                if abs(A) > flaeche_max and A != 0:
                    cx = sum((pts[i][0] + pts[i - 1][0]) * (pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1]) for i in range(len(pts))) / (6 * A)
                    cy = sum((pts[i][1] + pts[i - 1][1]) * (pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1]) for i in range(len(pts))) / (6 * A)
                    flaeche_max, mitte = abs(A), (round(cx, 1), round(cy, 1))
    laender[k] = {"d": "".join(teile), "mitte": mitte, "flaeche": round(flaeche_max)}
box = [math.floor(min(xs)) - 2, math.floor(min(ys)) - 2, math.ceil(max(xs) - min(xs)) + 4, math.ceil(max(ys) - min(ys)) + 4]
out = {"quelle": "Natural Earth 10m admin-1 (gemeinfrei), vereinfacht", "viewBox": " ".join(map(str, box)), "laender": laender}
json.dump(out, open(os.path.join(HIER, "daten", "de_karte.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("daten/de_karte.json", os.path.getsize(os.path.join(HIER, "daten", "de_karte.json")) // 1024, "KB, viewBox", out["viewBox"])
