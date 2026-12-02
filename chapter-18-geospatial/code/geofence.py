"""Return all matching zones; sample zones intentionally overlap."""
import os
from pymongo import MongoClient


def matching_zones(zones, longitude, latitude):
    point = {"type": "Point", "coordinates": [longitude, latitude]}
    return list(zones.find({
        "area": {"$geoIntersects": {"$geometry": point}}
    }).sort("zone", 1))


def in_zones(latitude, longitude):
    """Return every matching zone name, in alphabetical order."""
    with MongoClient(os.environ.get("MONGODB_URI", "mongodb://localhost:27017"),
                     serverSelectionTimeoutMS=5000) as client:
        zones = client.geospatial_demo.zones
        return [zone["zone"] for zone in matching_zones(zones, longitude, latitude)]


def in_zone(latitude, longitude):
    """Compatibility helper for callers requiring a unique zone.

    Return None for no match; raise ValueError for ambiguous membership.
    Use in_zones() when overlapping zones are expected.
    """
    names = in_zones(latitude, longitude)
    if len(names) > 1:
        raise ValueError("Multiple matching zones: " + ", ".join(names))
    return names[0] if names else None


if __name__ == "__main__":
    names = in_zones(40.85, -73.97)
    print("Matching zones:", ", ".join(names) if names else "(none)")
