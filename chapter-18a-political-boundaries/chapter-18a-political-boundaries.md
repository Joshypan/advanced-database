# Chapter 18a: Postal Addresses and Political Boundaries

An address can say "Akron, OH 44312" without being in the city of
Akron. Springfield Township Hall is one example. Ellet Community
Center has the same mailing city and ZIP Code, but it is inside Akron
city limits. What does a database have to know to tell them apart?

## Ask three different questions

| Question | What the query uses |
| --- | --- |
| Does the address say Akron? | The stored mailing city and postal ZIP Code |
| Is the location inside Akron? | The point and the municipal boundary |
| Is it inside Summit County? | The same point and a different boundary |

The first is a text comparison. The other two ask whether a
coordinate lies inside a polygon. Do not use one answer in place
of another. A city can extend into more than one county; check the
county boundary separately.

## Read the maps

![Akron and Kent municipal boundaries, county boundaries, Census ZIP Code Tabulation Areas, and the five public example locations.](boundary-map.svg)

The solid blue outline is the city. The dashed orange outline is the
Census ZIP Code Tabulation Area (ZCTA). The light green area shows the
named county in each panel. These maps are cropped to the areas around
the examples. A ZCTA is a Census approximation based on postal ZIP
Codes, not an official U.S. Postal Service delivery boundary. Keep
the address's postal ZIP separate from the result of a spatial query
against a ZCTA.

## Predict, then check

Read the mailing addresses before looking at the coordinates. Which
locations do you expect to be inside the named city? Inside the county?

| Map point | Public location | Mailing address | Inside the named city? | County |
| --- | --- | --- | --- | --- |
| A1 | Ellet Community Center | Akron 44312 | Yes | Summit |
| A2 | Springfield Township Hall | Akron 44312 | No | Summit |
| K1 | Kent City Hall | Kent 44240 | Yes | Portage |
| K2 | Brimfield Community Center | Kent 44240 | No | Portage |
| K3 | Lions Community Park | Kent 44240 | No | Portage |

The exercise uses five public locations, not private addresses. The
Kent-area coordinates are street-range estimates. We are using the
supplied points for a database exercise, not making parcel-level or
legal determinations.

## Get the results from the database

In the course Codespace, go to the chapter's code folder. Start with
the package-free check:

~~~bash
cd chapter-18a-political-boundaries/code
python3 verify.py
~~~

GeoJSON stores point coordinates as longitude, then latitude. Open
`data/addresses.json` to see the points. The six `.geojson` files in that
folder hold two cities, two counties, and two Census ZCTAs.

In MongoDB, a text query can find records by the address as written:

~~~javascript
db.addresses.find({mailingCity: "Akron", zip: "44312"})
~~~

The spatial query instead compares the stored point to the geometry of
the city polygon. The demo reads the geometry from
`data/akron.geojson`, not from an address field.

~~~javascript
db.addresses.find({
  location: {$geoWithin: {$geometry: akronGeometry}}
})
~~~

After you start the authenticated Chapter 16 MongoDB server on port
`27117`, run the demo from the same code folder. Use the lab account you
set up in Chapter 16; this example uses `siteAdmin`. Enter its password
when prompted.

~~~bash
mongosh --host 127.0.0.1 --port 27117 --username siteAdmin \
  --authenticationDatabase admin --file demo.mongosh.js
~~~

The script creates a `2dsphere` index and writes only the five fixture
records to `ohio_geofence_demo.addresses`. It does not write to IMDb.
A limited account needs write and index privileges on the demo
database. The original ZIP is included for offline use; its README
also shows the shorter command for a default unauthenticated server.

## Try it

1. Explain why the Akron text query returns two results and the Akron
   city query returns one.
2. Ask the same question for Kent. What changes when you query Portage
   County instead of Kent city limits?
3. Which field would you use to mail a letter? Which geometry would you
   use to test whether a point is inside a municipality?

## Sources

- U.S. Census Bureau TIGERweb, incorporated places, counties, and 2020
  ZIP Code Tabulation Areas: https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Current/MapServer
- U.S. Census Bureau, ZIP Code Tabulation Areas: https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html
- Summit County GIS address points: https://scgis.summitoh.net/hosted/rest/services/Address_Points/MapServer/0
- Census Geocoder: https://geocoding.geo.census.gov/geocoder/
- Each facility's published address source is recorded in `code/data/addresses.json`.
