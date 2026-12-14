"""Independent point-in-polygon check. Not an execution of MongoDB."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent/"data"
def ring_contains(point,ring):
    x,y=point; inside=False
    assert len(ring)>=4 and ring[0]==ring[-1]
    for (ax,ay),(bx,by) in zip(ring,ring[1:]):
        if (ay>y)!=(by>y) and x < ax+(bx-ax)*(y-ay)/(by-ay):
            inside=not inside
    return inside
def contains(point,geom):
    assert geom["type"] in ("Polygon","MultiPolygon")
    polygons=[geom["coordinates"]] if geom["type"]=="Polygon" else geom["coordinates"]
    return any(ring_contains(point,r[0]) and not any(ring_contains(point,h) for h in r[1:]) for r in polygons)
expected={"akron":{"ellet"},"kent":{"kent-city-hall"},"summit":{"ellet","springfield"},"portage":{"kent-city-hall","brimfield","lions"},"zcta-44312":{"ellet","springfield"},"zcta-44240":{"kent-city-hall","brimfield","lions"}}
points=json.loads((root/"addresses.json").read_text())
for name, ids in expected.items():
    obj=json.loads((root/f"{name}.geojson").read_text())
    assert obj["type"]=="FeatureCollection" and len(obj["features"])==1
    result={p["_id"] for p in points if contains(p["location"]["coordinates"],obj["features"][0]["geometry"])}
    print(name,sorted(result))
    assert result==ids,(name,ids,result)
