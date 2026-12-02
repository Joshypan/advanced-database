"""Proximity and region queries using GeoJSON throughout."""
import os
from pymongo import MongoClient

STUDY_AREA = {
    "type": "Polygon",
    "coordinates": [[
        [-74.025, 40.700], [-73.925, 40.700],
        [-73.925, 40.880], [-74.025, 40.880],
        [-74.025, 40.700],
    ]],
}


def main():
    with MongoClient(os.environ.get("MONGODB_URI", "mongodb://localhost:27017"),
                     serverSelectionTimeoutMS=5000) as client:
        places = client.geospatial_demo.places
        results = places.find({
            "location": {"$near": {
                "$geometry": {"type": "Point", "coordinates": [-73.9855, 40.7580]},
                "$maxDistance": 1000,
            }}
        })
        print("Within 1 km of Times Square, nearest first:")
        for place in results:
            print(place["name"])

        results = places.find({
            "location": {"$geoWithin": {"$geometry": STUDY_AREA}}
        }).sort("name", 1)
        print("Inside the teaching region, ordered by name:")
        for place in results:
            print(place["name"])


if __name__ == "__main__":
    main()
