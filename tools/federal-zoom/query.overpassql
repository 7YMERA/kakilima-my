// Map data for the Klang Valley to Mid Valley zoom. NOT RUN YET: overpass-api.de dropped every connection from the cloud on 2 January 2027.
// Run it at overpass-turbo.eu, then Export > "raw OSM data". Show "© OpenStreetMap contributors" wherever it's used.
[out:json][timeout:180];
// Klang to KL: big roads, rail lines, rivers and stations
(
  way["highway"~"^(motorway|trunk|primary)(_link)?$"](2.98,101.38,3.20,101.74);
  way["railway"~"^(rail|light_rail|subway|monorail)$"](2.98,101.38,3.20,101.74);
  way["waterway"="river"](2.98,101.38,3.20,101.74);
  nwr["railway"="station"](2.98,101.38,3.20,101.74);
);
out tags geom;
// Mid Valley, close up: every road and path, the tracks, the river and the buildings
(
  way["highway"](3.108,101.664,3.126,101.686);
  way["railway"](3.108,101.664,3.126,101.686);
  way["waterway"](3.108,101.664,3.126,101.686);
  nwr["natural"="water"](3.108,101.664,3.126,101.686);
  nwr["building"](3.108,101.664,3.126,101.686);
);
out tags geom;
