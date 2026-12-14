# Akron and Kent: postal addresses versus political boundaries

Five public buildings or parks, no personal addresses. The polygon files are GeoJSON FeatureCollections. The address file is a JSON array with GeoJSON points in longitude, latitude order.

## In a Codespace

Download this ZIP from the course repository or pull it into your existing checkout. Then, from the directory containing the ZIP:

```bash
unzip ohio-geofencing.zip -d ohio-geofencing
cd ohio-geofencing
python3 verify.py
```

No packages or network calls are needed for the geometry check. If MongoDB is running as in the other course exercises, run:

```bash
mongosh --file demo.mongosh.js
```

If your class MongoDB uses a different connection string, give it to mongosh before `--file`. The demo uses the separate `ohio_geofence_demo` database. Rerunning it replaces only its five fixture records by ID.

## Questions for class

1. Find records whose `mailingCity` is Akron and whose `zip` is 44312. Predict which records actually lie inside Akron city limits.
2. Test the prediction with `$geoWithin` using the geometry of the Akron feature. Try again with Summit County.
3. Repeat for Kent and 44240, then Portage County. How can the same postal city and ZIP appear on opposite sides of a city boundary?
4. Compare the ZIP Code Tabulation Area (ZCTA) and municipal polygons. The ZCTA is a Census approximation of delivery coverage, not a USPS boundary. Keep postal ZIP stored independently.

## Sources

- Census TIGERweb (current incorporated places and counties; 2020 Census ZCTAs): https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Current/MapServer
- Layers and GEOIDs: incorporated places layer 28 (Akron 3901000, Kent 3939872); counties layer 82 (Summit 39153, Portage 39133); ZCTAs layer 2 (44312 and 44240). GeoJSON requested in EPSG:4326.
- The Akron and Kent exercise geometries split two rings at repeated vertices so MongoDB can read them. Both parts of each ring and all original coordinates are retained.
- What a ZCTA means: https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html
- Akron-area point coordinates: Summit County GIS address points, https://scgis.summitoh.net/hosted/rest/services/Address_Points/MapServer/0
- Kent-area point coordinates: Census Geocoder, https://geocoding.geo.census.gov/geocoder/ . These are street-range estimates, not surveyed parcel locations. The facility address source for each point is recorded in `data/addresses.json`.
- Exercise fixtures, not parcel-level or legal determinations.
