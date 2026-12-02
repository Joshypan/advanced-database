"""Show MongoDB proximity and containment results on the same map."""
import os

import streamlit as st
from pymongo import MongoClient
from pymongo.errors import PyMongoError

from basic_queries import STUDY_AREA

TIMES_SQUARE = {"type": "Point", "coordinates": [-73.9855, 40.7580]}


def find_places(places, mode, radius):
    """Ask MongoDB which landmarks match the selected question."""
    if mode == "Near Times Square":
        return list(places.find({"location": {"$near": {
            "$geometry": TIMES_SQUARE, "$maxDistance": radius
        }}}))
    return list(places.find({"location": {"$geoWithin": {
        "$geometry": STUDY_AREA
    }}}).sort("name", 1))


def map_rows(places):
    """Name the longitude and latitude columns for Streamlit."""
    rows = []
    for place in places:
        longitude, latitude = place["location"]["coordinates"]
        rows.append({
            "name": place["name"], "latitude": latitude, "longitude": longitude
        })
    return rows


def main():
    st.title("Which landmarks match?")
    mode = st.radio("Ask MongoDB", ["Near Times Square", "Inside the study region"])
    radius = None
    if mode == "Near Times Square":
        radius = st.slider("Radius in meters", 100, 10000, 1000, step=100)
        st.caption("The table lists places from nearest to farthest.")
    else:
        st.caption("The table lists places inside the teaching polygon, by name.")

    try:
        with MongoClient(os.environ.get("MONGODB_URI", "mongodb://localhost:27017"),
                         serverSelectionTimeoutMS=3000) as client:
            places = find_places(client.geospatial_demo.places, mode, radius)
    except PyMongoError:
        st.error("Could not run the query. Check MongoDB and run load_geo_data.py.")
        return

    rows = map_rows(places)
    st.write(f"Matches: {len(rows)}")
    if not rows:
        st.info("No matching landmarks.")
        return
    st.map(rows, latitude="latitude", longitude="longitude")
    st.dataframe(rows, hide_index=True)
    st.caption("The map shows matches, without drawing the radius or the polygon.")


if __name__ == "__main__":
    main()
