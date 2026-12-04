"""Build geo.js (pre-projected SVG paths for NER zone / province / amphur maps).

Boundaries: OCHA Thailand admin boundaries (ADM1/ADM2, CC BY-IGO), as shipped
simplified in the npm package `thai-geolocate` (assets/accuracy_level_1/amphoe).
Zone membership of each province comes from the dashboard Excel export.

Usage: python3 tools/build_geo.py <amphoe_asset_dir> <Splitter_L2_High_Loss.xlsx> [out=geo.js]
Needs: pandas, openpyxl, shapely
"""
import json, math, sys
import pandas as pd
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely.ops import unary_union, polylabel, transform

asset_dir, xlsx = sys.argv[1], sys.argv[2]
out = sys.argv[3] if len(sys.argv) > 3 else "geo.js"
NER = range(30, 50)  # province codes TH30..TH49 = the 20 north-eastern provinces
LON0, LAT0, K = 100.8, 18.6, 180.0
CX = math.cos(math.radians(16.3))

def proj(x, y, z=None):
    return ((x - LON0) * CX * K, (LAT0 - y) * K)

df = pd.read_excel(xlsx)
zone_of = dict(df[["PROVINCE", "ZONE"]].drop_duplicates().values)

feats = []
for c in NER:
    feats += json.load(open(f"{asset_dir}/province_TH{c}.json", encoding="utf-8"))["features"]

def polys(g):
    return [g] if isinstance(g, Polygon) else list(g.geoms)

def path(g):
    parts = []
    for p in polys(g):
        if p.area < 2:  # drop specks (< ~2 px²)
            continue
        for ring in [p.exterior, *p.interiors]:
            pts = [(round(x), round(y)) for x, y in ring.coords[:-1]]
            ded = [pts[0]] + [q for i, q in enumerate(pts[1:], 1) if q != pts[i - 1]]
            if len(ded) < 3:
                continue
            s = f"M{ded[0][0]} {ded[0][1]}"
            px, py = ded[0]
            for x, y in ded[1:]:
                s += f"l{x - px} {y - py}"
                px, py = x, y
            parts.append(s + "z")
    return "".join(parts)

def label(g):
    big = max(polys(g), key=lambda p: p.area)
    pt = polylabel(big, tolerance=1)
    return [round(pt.x), round(pt.y)]

def bbox(g):
    return [round(v) for v in g.bounds]

amp, by_prov = [], {}
for f in feats:
    p = f["properties"]
    g = transform(proj, shape(f["geometry"])).buffer(0)
    by_prov.setdefault(p["ADM1_TH"], []).append(g)
    gs = g.simplify(0.7, preserve_topology=True)
    amp.append([p["ADM1_TH"], p["ADM2_TH"], path(gs), *label(g), bbox(g)])

prov, by_zone = [], {}
for name, gl in by_prov.items():
    g = unary_union(gl).buffer(0.5).buffer(-0.5)
    by_zone.setdefault(zone_of.get(name, "-"), []).append(g)
    prov.append([name, zone_of.get(name, "-"), path(g.simplify(0.9, preserve_topology=True)), *label(g), bbox(g)])

zone = []
for name, gl in sorted(by_zone.items()):
    g = unary_union(gl).buffer(0.8).buffer(-0.8)
    zone.append([name, path(g.simplify(1.1, preserve_topology=True)), *label(g), bbox(g)])

allg = unary_union([shape_ for gl in by_zone.values() for shape_ in gl])
geo = {"bbox": bbox(allg), "amp": amp, "prov": prov, "zone": zone,
       "src": "OCHA Thailand admin boundaries ADM1/ADM2 (CC BY-IGO)"}
js = "window.SPL_GEO=" + json.dumps(geo, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(out, "w", encoding="utf-8").write(js)
print(f"{out}: {len(amp)} amphur, {len(prov)} province, {len(zone)} zone, bbox {geo['bbox']}, {len(js)//1024} KB")
