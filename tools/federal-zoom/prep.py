"""Turn an OpenStreetMap extract (.osm) into the small map.json that zoom.html draws. Needs shapely.

  python3 prep.py map.osm midvalley.json

map.osm is https://api.openstreetmap.org/api/0.6/map?bbox=101.664,3.108,101.686,3.126 (the site's Export button). Data © OpenStreetMap contributors."""
import json, math, sys
import xml.etree.ElementTree as ET

from shapely.geometry import LineString, box
from shapely.ops import polygonize, unary_union

LON, LAT = 101.675, 3.117  # metres are measured from here
KX, KY = 111320 * math.cos(math.radians(LAT)), 110574

root = ET.parse(sys.argv[1]).getroot()
nodes = {n.get("id"): (round((float(n.get("lon")) - LON) * KX, 1), round((float(n.get("lat")) - LAT) * KY, 1)) for n in root.iter("node")}
tags = lambda e: {t.get("k"): t.get("v") for t in e.findall("tag")}
ways = {w.get("id"): ([nodes[d.get("ref")] for d in w.findall("nd") if d.get("ref") in nodes], tags(w)) for w in root.iter("way")}


b = root.find("bounds")
BOX = box((float(b.get("minlon")) - LON) * KX, (float(b.get("minlat")) - LAT) * KY, (float(b.get("maxlon")) - LON) * KX, (float(b.get("maxlat")) - LAT) * KY)
RIVERS = [LineString(p) for p, t in ways.values() if t.get("waterway") == "river" and "tunnel" not in t and len(p) > 1]


def rings(rel, river):
    """A multipolygon's shapes inside the box. The extract cuts big ones (the Klang River) open, so close them along the box's edge."""
    lines = [LineString(ways[m.get("ref")][0]).intersection(BOX) for m in rel.findall("member") if m.get("type") == "way" and m.get("role") != "inner" and m.get("ref") in ways]
    whole = list(polygonize(unary_union(lines)))
    if not whole and river:
        cut = polygonize(unary_union([*lines, BOX.exterior]))
        whole = [p for p in cut if sum(p.intersection(r).length for r in RIVERS) > 0.5 * p.length / 2]
    return [[(round(x, 1), round(y, 1)) for x, y in p.exterior.coords] for p in whole]


out = {"road": [], "rail": [], "river": [], "water": [], "green": [], "building": []}


def area(t):
    if "building" in t:
        return "building"
    if t.get("natural") == "water" or t.get("waterway") == "riverbank":
        return "water"
    if t.get("leisure") in ("park", "garden", "pitch", "golf_course") or t.get("landuse") in ("grass", "forest", "cemetery", "recreation_ground") or t.get("natural") in ("wood", "scrub", "grassland"):
        return "green"


for wid, (pts, t) in ways.items():
    if len(pts) < 2:
        continue
    layer = int(t.get("layer", "0")) if t.get("layer", "0").lstrip("-").isdigit() else 0
    if area(t):
        out[area(t)].append({"id": wid, "p": pts, "n": t.get("name", "")})
    elif "highway" in t and t["highway"] not in ("proposed", "construction", "platform") and t.get("area") != "yes":
        out["road"].append({"p": pts, "k": t["highway"], "n": t.get("name", ""), "z": layer, "t": "tunnel" in t})
    elif t.get("railway") in ("rail", "light_rail"):
        out["rail"].append({"p": pts, "n": t.get("name", ""), "z": layer, "t": t.get("tunnel") == "yes"})
    elif t.get("waterway") == "river" and "tunnel" not in t:
        out["river"].append({"p": pts, "n": t.get("name", "")})
for rel in root.iter("relation"):
    t = tags(rel)
    if t.get("type") == "multipolygon" and area(t):
        out[area(t)] += [{"id": rel.get("id"), "p": r, "n": t.get("name", "")} for r in rings(rel, area(t) == "water") if len(r) > 2]
json.dump(out, open(sys.argv[2], "w"), separators=(",", ":"), ensure_ascii=False)
print({k: len(v) for k, v in out.items()})
