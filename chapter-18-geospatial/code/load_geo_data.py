import os
from pymongo import MongoClient, GEOSPHERE
import json



# Create a new client and connect to the server
client = MongoClient(os.environ.get("MONGODB_URI", "mongodb://localhost:27017"),
                     serverSelectionTimeoutMS=5000)

db = client.geospatial_demo
places = db.places
places.drop()

with open("geo_locations.json") as f:
    data = json.load(f)
    places.insert_many(data)

places.create_index([("location", GEOSPHERE)])
print("Inserted and indexed locations.")
