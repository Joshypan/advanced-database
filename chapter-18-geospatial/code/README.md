# Chapter 18: Geospatial examples

The [published chapter](../index.html) explains GeoJSON points and polygons, spatial indexes, proximity, region queries, overlapping zones, and the Ohio extension.

## Run

Use a real MongoDB server. From this directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python load_geo_data.py
python load_zones.py
python basic_queries.py
python geofence.py
python zone_analysis.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.
The scripts default to `mongodb://localhost:27017`. Set `MONGODB_URI` for another connection, including Atlas. Never put a connection string containing credentials into source.

The loaders replace the `places` and `zones` collections in `geospatial_demo`. Use a disposable demonstration database. Run from this directory so the point loader can find its JSON input.

## Streamlit map

Follow [Start MongoDB, load the data, and open the map](run-map.md) for the exact commands.

After loading the landmarks, run `python -m streamlit run geospatial_map.py --server.address 0.0.0.0` and open port 8501. Try both queries. The map and the table show the rows returned by MongoDB. To extend the map with a political boundary, use the supplied Franklin County or Cuyahoga County GeoJSON and the Ohio city points as described in the chapter.

## Example behavior

- `basic_queries.py`: nearby landmarks, then points inside a GeoJSON teaching polygon. Proximity results are nearest first; region results are sorted by name.
- `geofence.py`: all matching zone names, alphabetically. The demonstration point is inside both the Manhattan and Uptown rectangles. `in_zones(latitude, longitude)` returns all names; the compatibility helper `in_zone` raises an error if membership is ambiguous.
- `zone_analysis.py`: every point-zone membership, with unassigned places shown separately. Group totals can exceed the distinct place count because zones overlap.

The rectangles are teaching shapes, not authoritative borough boundaries. A geofence lookup evaluates current membership; entry/exit detection requires earlier state.

## Supporting data

The bundled Ohio fixtures in `fall-2024-gis-operations/` contain city points and the Franklin and Cuyahoga county polygons. The city file is a GeoJSON FeatureCollection: index each feature's `geometry` field. A city point does not represent its full municipal area. Treat the demographic properties as historical teaching data.

## Verification status

On December 2, 2026, both Streamlit query modes passed against a disposable MongoDB 8.0.16 server. The landmark demo returned 7 matches at 1,000 meters, 12 at 2,000 meters, and 31 inside the teaching polygon. The Ohio city-point queries returned Columbus for Franklin County and Cleveland, Lakewood, and Parma for Cuyahoga County.

## Official references

- [Geospatial queries](https://www.mongodb.com/docs/manual/geospatial-queries/)
- [GeoJSON](https://www.mongodb.com/docs/manual/reference/geojson/)
- [$near](https://www.mongodb.com/docs/manual/reference/operator/query/near/)
- [$geoWithin](https://www.mongodb.com/docs/manual/reference/operator/query/geoWithin/)
- [$geoIntersects](https://www.mongodb.com/docs/manual/reference/operator/query/geoIntersects/)
