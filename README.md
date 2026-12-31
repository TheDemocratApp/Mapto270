# Map to 270 (beta)

MapTo270.com is published by The Democrat App (https://www.thedemocrat.app/). Every page carries a "Presented by The Democrat App" strip and a footer line; the home page has a "From our publisher" section (`#publisher`).

Static site for mapto270.com. No build step and no server code.

## What's here

- `index.html` – the main app: President, Senate, Governors, House and Legislatures maps
- `us.json` – state and county shapes
- `results.json` – 2008–2024 presidential results by state and county
- `districts.json` – 2026 congressional district shapes
- `house.json` – 2026 House results by district
- `leg.json` – current state legislators by state, chamber and district (Open States roster, Dec 29, 2026; CC0)
- `georgia/index.html` – street-level map of Georgia State Senate and House districts
- `scripts/fetch-georgia-districts.sh` – optional, saves Georgia district lines into the site

## Deploy on Vercel, click by click

First time:

1. Unzip `mapto270-site.zip`. Open the `mapto270-site` folder so you can see `index.html`.
2. Go to github.com and sign in. Click the + at the top right, then "New repository".
3. Name it `mapto270`, leave everything else as it is, and click "Create repository".
4. On the next page click "uploading an existing file".
5. Drag everything inside the `mapto270-site` folder into the upload box (the files and the `georgia` and `scripts` folders, not the outer folder itself). Wait for the uploads to finish.
6. Click "Commit changes".
7. Go to vercel.com and sign in. Click "Add New…", then "Project".
8. Find `mapto270` in the list and click "Import".
9. Leave Framework Preset as "Other" and the build settings empty. Click "Deploy".
10. When it finishes, click "Continue to Dashboard", then Settings, then Domains.
11. Type `mapto270.com`, click "Add", and accept the suggestion to add `www.mapto270.com` too.
12. Vercel now shows the DNS records it needs. Sign in where you bought the domain, open its DNS settings, and enter those records exactly as shown.
13. Back in Vercel, wait for both domains to show as valid. This can take from a few minutes to a few hours.

Updating later: open the repository on GitHub, click "Add file", then "Upload files", drag in the changed files, and click "Commit changes". Vercel redeploys by itself within a minute or two.

To preview locally: `npx serve .` (opening index.html by double-click will not load the data).

## Check after the first deploy

- Every page shows the "Presented by The Democrat App" strip; tapping "The Democrat App" scrolls to the publisher section, and "Visit thedemocrat.app" opens in a new tab.
- Main page: all five tabs load, the House tab shows district shapes, and "Copy link to this map" gives a link that reopens the same map.
- Georgia page: streets appear when you zoom in, and the panel shows 56 Senate and 180 House districts. This page has never run against live data.

## Known gaps (why it says Beta)

- 2026 Senate, governor and House figures were extracted automatically from Wikipedia (copy dated Dec 14, 2026) and need checking against official results.
- California, New York, Ohio and Virginia House districts show winners only; winners there were derived from state seat totals and a list of close races.
- District history covers 2026 only.
- State legislative districts load from the Census Bureau when a state is opened, so they need an internet connection and have only been tested with stand-in shapes. They show the current member, not election results.
- Missouri and Louisiana House districts may show pre-2026 lines.
- 2012 and 2016 presidential margins are near-final counts, about a point off certified in places.
- Lean figures for 2000–2022 were entered from memory and should be verified.

## Credits and licenses

- Congressional district shapes: amCharts geodata. Its license is free to use while the amCharts credit link stays visible (see the footer). For a version with no conditions, replace `districts.json` with shapes built from U.S. Census TIGER files.
- State and county shapes: U.S. Census Bureau via the `us-atlas` package.
- County results: github.com/tonmcg/US_County_Level_Election_Results_08-24.
- Street map on the Georgia page: OpenFreeMap / OpenStreetMap contributors.

- Presidential results by state, 1976 to 2004: MIT Election Data and Science Lab, "U.S. President 1976-2020" (state totals for the Democratic and Republican candidates).
- Presidential results by state, 1788 to 1972: Wikipedia state-by-state tables via github.com/MapifyStats/US-Presidential-Election-Data (repository licensed AGPL-3.0); 1916 from github.com/christokita/us-party-system-clustering; 1808 and 1812 electoral votes entered by hand and checked against the official totals. Built into hist.json.

- 2028 demographic projection: citizen voting-age population by state from the U.S. Census Bureau CVAP special tabulation (2014-2018 and 2019-2023 ACS), read from the processed files in christopherkenny/cvap_data; white educational attainment from ACS table C15002H; 2024 group vote from Pew Research Center, "Behind Trump's 2024 Victory" (June 2025).

## Per-map pages

Each map type and each presidential election has its own page (`/senate-map/`, `/1960-election-map/` ...) so search engines can find it. They are copies of `index.html` with their own title and text. After any change to `index.html`, run `python3 scripts/build-pages.py` to rebuild them, the link list and `sitemap.xml`.
