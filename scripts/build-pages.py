#!/usr/bin/env python3
"""Builds the per-map pages (/senate-map/, /1960-election-map/ ...), the link list on every page, and sitemap.xml.

Run from the repo root after ANY change to index.html:   python3 scripts/build-pages.py
Each page is index.html with its own title, description and intro text, opening on its own map. Search engines ignore
everything after # in a link, so each map needs a real address of its own to be found."""
import json, re, html, os, datetime, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.mapto270.com"
src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
HIST = json.load(open(os.path.join(ROOT, "hist.json")))
E = html.escape

# 1976 on: [Democrat, Republican, electoral votes of the states each carried on the map]
MODERN = {2024: ("Kamala Harris", "Donald Trump", 226, 312), 2020: ("Joe Biden", "Donald Trump", 306, 232), 2016: ("Hillary Clinton", "Donald Trump", 232, 306),
  2012: ("Barack Obama", "Mitt Romney", 332, 206), 2008: ("Barack Obama", "John McCain", 365, 173), 2004: ("John Kerry", "George W. Bush", 252, 286),
  2000: ("Al Gore", "George W. Bush", 267, 271), 1996: ("Bill Clinton", "Bob Dole", 379, 159), 1992: ("Bill Clinton", "George H. W. Bush", 370, 168),
  1988: ("Michael Dukakis", "George H. W. Bush", 112, 426), 1984: ("Walter Mondale", "Ronald Reagan", 13, 525), 1980: ("Jimmy Carter", "Ronald Reagan", 49, 489),
  1976: ("Jimmy Carter", "Gerald Ford", 297, 241)}
NOTES = {1800: " Jefferson and his running mate Aaron Burr tied at 73 electoral votes each, so the House of Representatives chose Jefferson.",
  1824: " No candidate had a majority of the electoral votes, so the House of Representatives chose John Quincy Adams."}
TAIL = " Tap a state to see its result, or change states to see how a different outcome adds up."

pages = []   # slug, start, title, description, heading, paragraph, link label
def add(slug, start, title, desc, head, para, label): pages.append(dict(slug=slug, start=start, title=title, desc=desc, head=head, para=para, label=label))

add("2028-electoral-map", {"b": "n28"}, "2028 Electoral Map · Interactive 2028 Presidential Election Map",
    "Interactive 2028 electoral map. Start from each state's built-in tilt, set the national lean, and paint your own 2028 presidential election map on the road to 270 electoral votes.",
    "2028 electoral map", "An interactive 2028 presidential election map. Every state starts from its own partisan tilt. Move the national lean, change any state, and watch the Electoral College count toward the 270 electoral votes needed to win. Share your 2028 electoral map with a link or save it as an image.", "2028 electoral map")
add("swing-state-map", {"b": "w28"}, "Swing State Map · 2028 Battleground States Electoral Map",
    "Interactive swing state map for 2028. The battleground states start blank and every other state is filled in. Pick the swing states and see who reaches 270 electoral votes.",
    "Swing state map", "A 2028 swing state map. The battleground states start blank and the rest of the country is already filled in, so you only decide the states that decide the election. Pick each swing state and see who gets to 270 electoral votes.", "Swing state map")
add("blank-electoral-map", {"b": "b28"}, "Blank Electoral Map · Fill In Your Own Electoral College Map",
    "A blank electoral map of the United States. Fill in all 50 states and DC to make your own Electoral College map, with a running count to 270 electoral votes.",
    "Blank electoral map", "A blank Electoral College map with all 50 states and Washington, D.C. Fill in each state yourself and the electoral vote count adds up as you go, toward the 270 electoral votes needed to win.", "Blank electoral map")
add("senate-map", {"m": "s"}, "2028 Senate Map · Interactive Senate Election Map",
    "Interactive 2028 Senate map. Rate every Senate seat that is up, see the seats that are not, and build your own Senate election map and majority.",
    "2028 Senate map", "An interactive Senate election map for 2028. Rate each Senate seat that is up for election and see which party ends up with the majority, counting the seats that are not on the ballot.", "Senate map")
add("governor-map", {"m": "g"}, "Governor Map · Interactive Map of All 50 Governors by Party",
    "Interactive governor map. See all 50 governors by party, then rate each governor's race to build your own gubernatorial election map.",
    "Governor map", "An interactive map of all 50 governors by party. Rate each governor's race to build your own gubernatorial election map and see how many states each party would hold.", "Governor map")
add("house-map", {"m": "h"}, "House Map · Interactive Map of All 435 Congressional Districts",
    "Interactive U.S. House map with all 435 congressional districts. Open any state, see each district's history, and build your own House election map and majority.",
    "U.S. House map", "An interactive U.S. House election map with all 435 congressional districts. Tap a state to open its districts, see each district's recent results, and rate the seats to build your own House majority.", "House map")
add("state-legislature-map", {"m": "l"}, "State Legislature Map · State Senate and State House Control by Party",
    "Interactive state legislature map. See which party controls each state senate and state house, and open any state to see its legislative districts.",
    "State legislature map", "An interactive map of state legislatures. See which party controls each state senate and state house, then open any state to see its state senate and state house districts, down to street level.", "State legislature map")

years = sorted([int(y) for y in HIST] + list(MODERN))
for y in years:
    if y in MODERN:
        d, r, nd, nr = MODERN[y]; lead = [d, r] if nd > nr else [r, d]
        res = f"{d} (Democratic) carried states worth {nd} electoral votes and {r} (Republican) carried states worth {nr}."
        short = f"{lead[0]} vs. {lead[1]}"
        extra = " Open any state to see its county results." if y >= 2008 else ""
        start = {"b": "y" + str(y)[2:]}
    else:
        c = sorted(HIST[str(y)]["c"], key=lambda a: -a[3])
        res = "Electoral votes: " + ", ".join(f"{a[0]} ({a[1]}) {a[3]}" for a in c) + "." + NOTES.get(y, "")
        short = c[0][0] if len(c) == 1 else f"{c[0][0]} vs. {c[1][0]}"
        extra = ""; start = {"b": "h" + str(y)}
    add(f"{y}-election-map", start, f"{y} Presidential Election Map: {short}",
        f"Interactive map of the {y} presidential election. {res} See every state's result on the electoral map.",
        f"{y} presidential election map", f"The {y} presidential election, state by state. {res}{extra}{TAIL}", str(y))

# ---- the link list, shown on every page ----
types = [p for p in pages if not p["slug"][0:4].isdigit() or p["slug"].startswith("2028")]
yrs = [p for p in pages if p not in types]
links = ('<section class="notes maplinks" id="moreMaps">\n<style>.maplinks p{line-height:2}.maplinks a{display:inline-block;margin-right:12px;color:inherit}</style>\n'
  '  <h2>More election maps</h2>\n  <p><a href="/">Interactive election map</a> ' + " ".join(f'<a href="/{p["slug"]}/">{E(p["label"])}</a>' for p in types)
  + ' <a href="/streets/">State legislative districts, street level</a></p>\n  <h2>Presidential election maps by year</h2>\n  <p>'
  + " ".join(f'<a href="/{p["slug"]}/">{p["label"]}</a>' for p in reversed(yrs)) + '</p>\n</section>')
def between(s, tag, new):
    a, b = f"<!--SEO:{tag}-->", f"<!--/SEO:{tag}-->"; i, j = s.index(a), s.index(b); return s[:i + len(a)] + new + s[j:]
src = between(src, "links", links)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(src)

def sub1(s, pat, rep):
    out, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S); assert n == 1, pat; return out
about0 = src[src.index("<!--SEO:about-->") + 16: src.index("<!--/SEO:about-->")]
for i, p in enumerate(pages):
    url = f"{SITE}/{p['slug']}/"; t = p["title"] + " · Map to 270" if len(p["title"]) < 52 else p["title"]; s = src
    s = sub1(s, r"<title>.*?</title>", f"<title>{E(t)}</title>")
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
        s = sub1(s, pat, re.search(pat, s).group(1) + E(p["desc"]))
    for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'): s = sub1(s, pat, re.search(pat, s).group(1) + E(p["title"]))
    s = sub1(s, r'(<meta property="og:url" content=")[^"]*', '<meta property="og:url" content="' + url)
    s = sub1(s, r'(<link rel="canonical" href=")[^"]*', '<link rel="canonical" href="' + url)
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "WebPage", "url": url, "name": p["title"], "description": p["desc"], "isPartOf": {"@type": "WebSite", "name": "Map to 270", "url": SITE + "/"},
       "publisher": {"@type": "Organization", "name": "The Democrat App", "url": "https://www.thedemocrat.app/"}},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Map to 270", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": p["head"][0].upper() + p["head"][1:], "item": url}]}]}
    s = sub1(s, r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">' + json.dumps(ld, separators=(",", ":")).replace("</", "<\\/") + "</script>\n<script>window.M270_START=" + json.dumps(p["start"]) + "</script>")
    nav = ""
    if p in yrs:
        k = yrs.index(p); nav = "  <p>" + " · ".join(x for x in [f'<a href="/{yrs[k-1]["slug"]}/" style="color:inherit">Previous: {yrs[k-1]["label"]} election map</a>' if k else "", f'<a href="/{yrs[k+1]["slug"]}/" style="color:inherit">Next: {yrs[k+1]["label"]} election map</a>' if k + 1 < len(yrs) else ""] if x) + "</p>\n"
    intro = f'<section class="notes" id="about">\n  <h1>{E(p["head"][0].upper() + p["head"][1:])}</h1>\n  <p>{E(p["para"])}</p>\n{nav}</section>\n' + about0.replace(' id="about"', "").replace("<h1>", "<h2>").replace("</h1>", "</h2>")
    s = between(s, "about", intro)
    s = between(s, "faq", "")   # the questions live on the home page only
    d = os.path.join(ROOT, p["slug"]); os.makedirs(d, exist_ok=True); open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(s)

today = datetime.date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      f"  <url><loc>{SITE}/</loc><lastmod>{today}</lastmod><priority>1.0</priority></url>"]
sm += [f"  <url><loc>{SITE}/{p['slug']}/</loc><lastmod>{today}</lastmod><priority>{'0.9' if p in types else '0.7'}</priority></url>" for p in pages]
sm += [f"  <url><loc>{SITE}/streets/</loc><lastmod>{today}</lastmod><priority>0.6</priority></url>", "</urlset>", ""]
open(os.path.join(ROOT, "sitemap.xml"), "w").write("\n".join(sm))
print(len(pages), "pages built")
