# Chapter 18: Geospatial examples

The [chapter manuscript](../chapter-18-geospatial.md) explains GeoJSON points and polygons, spatial indexes, proximity, region queries, overlapping zones, and the Ohio extension.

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

`fall-2024-gis-operations/` contains city points, county boundaries, and older notebooks. The city file is a GeoJSON FeatureCollection: index each feature's `geometry` field, rather than the whole feature or its properties. City points represent locations, not full municipal areas. Demographic properties are historical teaching data without a verified current provenance.

`fall-2024-map-examples/` contains older map-display examples. These notebooks remain historical references; use the chapter and root scripts for the current query sequence.

## Verification status

Python syntax and eight offline behavior checks passed. The chapter PDF was built and visually reviewed. Live MongoDB execution remains pending: MongoDB 8.0.16 could be downloaded and its version checked, but server startup failed with `Operation not permitted` in this authoring environment. Offline checks cannot validate the server's spatial operators.

## Official references

- [Geospatial queries](https://www.mongodb.com/docs/manual/geospatial-queries/)
- [GeoJSON](https://www.mongodb.com/docs/manual/reference/geojson/)
- [$near](https://www.mongodb.com/docs/manual/reference/operator/query/near/)
- [$geoWithin](https://www.mongodb.com/docs/manual/reference/operator/query/geoWithin/)
- [$geoIntersects](https://www.mongodb.com/docs/manual/reference/operator/query/geoIntersects/)
