"""Report every point-zone membership, plus unmatched places."""
import os
from collections import defaultdict
from pymongo import MongoClient


def group_places(places, zones):
    members = defaultdict(list)
    unassigned = []
    for place in places.find():
        # One query per place; no first-match rule hidden in a nested loop.
        matches = list(zones.find({
            "area": {"$geoIntersects": {"$geometry": place["location"]}}
        }))
        if not matches:
            unassigned.append(place["name"])
        for zone in matches:
            members[zone["zone"]].append(place["name"])
    return members, unassigned


def main():
    with MongoClient(os.environ.get("MONGODB_URI", "mongodb://localhost:27017"),
                     serverSelectionTimeoutMS=5000) as client:
        db = client.geospatial_demo
        groups, unassigned = group_places(db.places, db.zones)
        print("Places grouped by zone (overlapping memberships retained):")
        for zone in sorted(groups):
            print("\nZone:", zone)
            for name in sorted(groups[zone]):
                print("  -", name)
        print("\nUnassigned places:")
        for name in sorted(unassigned):
            print("  -", name)


if __name__ == "__main__":
    main()
