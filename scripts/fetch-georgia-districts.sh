#!/usr/bin/env bash
# Optional. Saves Georgia's State Senate and State House district lines into georgia/data so the
# Georgia map loads them from your own site instead of asking the Census Bureau on every visit.
# Run from the project root:  bash scripts/fetch-georgia-districts.sh   then commit the two new files.
set -euo pipefail
BASE="https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Legislative/MapServer"
Q="where=STATE%3D%2713%27&outFields=GEOID,BASENAME,NAME&returnGeometry=true&outSR=4326&geometryPrecision=6&maxAllowableOffset=0.00002&f=geojson"
mkdir -p georgia/data
curl -fsS "$BASE/1/query?$Q" -o georgia/data/ga-senate.geojson
curl -fsS "$BASE/2/query?$Q" -o georgia/data/ga-house.geojson
grep -o '"GEOID"' georgia/data/ga-senate.geojson | wc -l | xargs echo "Senate districts saved (expect 56):"
grep -o '"GEOID"' georgia/data/ga-house.geojson  | wc -l | xargs echo "House districts saved (expect 180):"
