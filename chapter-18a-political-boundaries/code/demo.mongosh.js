const fs = require("fs");
const read = name => JSON.parse(fs.readFileSync(`data/${name}`, "utf8"));
const places = db.getSiblingDB("ohio_geofence_demo").addresses;
const fixtures = read("addresses.json");
places.bulkWrite(fixtures.map(doc => ({
  replaceOne: { filter: {_id: doc._id}, replacement: doc, upsert: true },
})));
places.createIndex({location: "2dsphere"});
const projection = {_id: 0, name: 1, mailingCity: 1, zip: 1};
const query = (title, filter) => {
  print(title);
  printjson(places.find({_id: {$in: fixtures.map(p => p._id)}, ...filter}, projection).sort({name: 1}).toArray());
};
const within = name => ({location: {$geoWithin: {$geometry: read(`${name}.geojson`).features[0].geometry}}});
query("Postal Akron 44312", {mailingCity: "Akron", zip: "44312"});
query("Inside Akron city limits", within("akron"));
query("Inside Summit County", within("summit"));
query("Postal Kent 44240", {mailingCity: "Kent", zip: "44240"});
query("Inside Kent city limits", within("kent"));
query("Inside Portage County", within("portage"));
