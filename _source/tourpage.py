"""The tour pages: brushed photo, title, folder tabs, then overview, itinerary with map, price, gallery and reviews."""
import heapq, math
from routes import SIDES, PLACES, BENDS, ROADS_, ROUTE
I = lambda d: f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
ICON = {
 "bed":"M3 19V6M3 16h18v3M21 16v-3a3 3 0 0 0-3-3h-8v6M6.500 13a1.700 1.700 0 1 0 0-3.400 1.700 1.700 0 0 0 0 3.400z",
 "meal":"M3 11h18a9 9 0 0 1-5.500 8h-7A9 9 0 0 1 3 11zM9 8c-1-1.500 1-2 0-4M13 8c-1-1.500 1-2 0-4",
 "guide":"M12 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM5 20c0-4 3-6.500 7-6.500s7 2.500 7 6.500",
 "car":"M3 16v-4l2.500-5h11l4.500 5v4h-2M7 16h8M3 16h1M5 12h15M5.500 18a1.700 1.700 0 1 0 0-3.400 1.700 1.700 0 0 0 0 3.400zM17.500 18a1.700 1.700 0 1 0 0-3.400 1.700 1.700 0 0 0 0 3.400z",
 "ticket":"M3 8h18v3a1.500 1.500 0 0 0 0 3v3H3v-3a1.500 1.500 0 0 0 0-3zM14 8v9",
 "doc":"M6 3h9l4 4v14H6zM15 3v4h4M9 12h7M9 16h5",
 "drop":"M12 3.500c3.500 4.500 5.500 7 5.500 10a5.500 5.500 0 0 1-11 0c0-3 2-5.500 5.500-10z",
 "tent":"M12 5L3 19h18zM12 11l-3.500 8M12 11l3.500 8",
 "horse":"M5 20l1-6-2-3 6-6 1-2 2 3 5 5-2 2-3-1-1 3 3 5",
 "aid":"M4 8h16v11H4zM9 8V5h6v3M12 11v5M9.500 13.500h5",
 "plane":"M12 3c.900 0 1.200 1 1.200 2v4l7.300 4.500v2L13.200 13v4.500l2 1.500v1.500L12 19.500l-3.200 1V19l2-1.500V13l-7.300 2.500v-2L10.800 9V5c0-1 .300-2 1.200-2z",
 "shield":"M12 3l7 2.500V11c0 5-3 8-7 10-4-2-7-5-7-10V5.500zM9 12l2 2 4-4",
 "glass":"M7 4h10l-1 6a4 4 0 0 1-8 0zM12 14v6M8.500 20h7",
 "bag":"M5 8h14l1 12H4zM9 8V6.500a3 3 0 0 1 6 0V8",
 "tip":"M4 7h16v10H4zM12 14.500a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5zM7 7v2M17 15v2",
 "bike":"M6 18a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM18 18a3.500 3.500 0 1 0 0-7 3.500 3.500 0 0 0 0 7zM6 14.500L9.500 8h6l2.500 6.500M9.500 8l3 6.500H6M12.500 14.500l3-6.500M8.500 6.500h2.500",
 "bath":"M3 12h18v2a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5zM9 9c-1-1.500 1-2 0-4M14 9c-1-1.500 1-2 0-4",
 "star":"M12 4l2.400 5 5.600.700-4.100 3.800 1.100 5.500-5-2.800-5 2.800 1.100-5.500L4 9.700 9.600 9z",
 "list":"M9 6h11M9 12h11M9 18h11M4 6h1M4 12h1M4 18h1","cal":"M4 6h16v14H4zM4 10h16M8 3.500V7M16 3.500V7","photo":"M4 5h16v14H4zM4 16l5-5 4 4 2.500-2.500L20 17M15.500 9.500h.010","phone":"M6 3.500h3l1.500 4.500-2 1.500a11 11 0 0 0 6 6l1.500-2 4.500 1.500v3a2 2 0 0 1-2 2C11 20 4 13 4 5.500a2 2 0 0 1 2-2z"}
WORDS = [("guide","guided tour guides?"),("doc","visas? sustainable government permits bank"),("horse","horses"),("aid","first"),("tent","tents sleeping"),("bike","bikes? mechanic"),("meal","meals chef fruit"),("bed","hotels? accommodation"),("car","vehicle driver airport"),("ticket","entry entrance"),("glass","alcoholic cocktails"),("drop","tea water drinks"),("shield","insurance"),("plane","flights"),("bath","bath"),("bag","laundry personal"),("tip","tips")]
def icon(x):                                         # picks the drawing from the first word it knows; tips come first
    x = x.lower()
    if x.startswith("tips"): return I(ICON["tip"])
    if x.startswith("vehicle") or x.startswith("tour vehicle") or x.startswith("support vehicle"): return I(ICON["car"])
    if x.startswith("bank"): return I(ICON["tip"])
    if "english-speaking" in x or "private guided" in x: return I(ICON["guide"])
    if x.startswith("tea"): return I(ICON["drop"])
    if x.startswith("alcoholic") or x.startswith("cocktails"): return I(ICON["glass"])
    for k, w in WORDS:
        if re.search(r"\b(" + "|".join(w.split()) + r")\b", x): return I(ICON[k])
    return I(ICON["star"])
il = lambda L: '<ul class="il">' + "".join(f"<li>{icon(x)}<span>{h(x)}</span></li>" for x in L) + "</ul>"

# ---- route maps
XY = lambda n: (lambda p: (125+(p[0]-88.75)*292, 25+(math.degrees(math.log(math.tan(math.pi/4+math.radians(28.4)/2)))-math.degrees(math.log(math.tan(math.pi/4+math.radians(p[1])/2))))*292))((PLACES.get(n) or BENDS.get(n)))
NEAR = {}
for a_, b_ in ROADS_:
    w_ = math.dist(XY(a_), XY(b_)); NEAR.setdefault(a_, []).append((b_, w_)); NEAR.setdefault(b_, []).append((a_, w_))
def drive(a, b):                                     # shortest way by road, as a list of points
    q, seen = [(0, a, [a])], set()
    while q:
        d, n, p = heapq.heappop(q)
        if n == b: return p
        if n in seen: continue
        seen.add(n)
        for m, w in NEAR.get(n, []): heapq.heappush(q, (d+w, m, p+[m]))
    raise SystemExit(f"No road between {a} and {b}: add one in routes.py")
def route(s):
    st, seq = ROUTE[s].split(" | "); st = st.replace("_", " "); at, ends, road, foot, stops = st, [], [], [], [st]
    for day in seq.split():
        for x in day.split(">"):
            kind, n = (x[0], x[1:]) if x[0] in "~*" else ("", x); n = n.replace("_", " ")
            if n != at and kind == "~":
                if (at, n) not in foot: foot.append((at, n))
            elif n != at and not kind:
                p = drive(at, n)
                for e in zip(p, p[1:]):
                    if e not in road and e[::-1] not in road: road.append(e)
            at = n
            if n not in stops and n in PLACES: stops.append(n)
        ends.append(at)
    return st, ends, road, foot, stops
def rmap(s, title):
    st, ends, road, foot, stops = route(s); P = [XY(n) for n in stops] + [XY(n) for e in road+foot for n in e]; S_ = SIDES.get(s, {})
    x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
    w = max((x1-x0)*1.58, (y1-y0)*1.45, 250); hh = max(w*.8, (y1-y0)*1.35); vx, vy = (x0+x1)/2-w/2, (y0+y1)/2-hh/2
    k = w/430                                        # one screen pixel when the map is about 430 wide
    ln = lambda E, c: "".join(f'<path class="{c}" d="M{XY(a)[0]:.1f} {XY(a)[1]:.1f}L{XY(b)[0]:.1f} {XY(b)[1]:.1f}"/>' for a, b in E)
    o = ""
    for n in stops:
        (x, y), side = XY(n), S_.get(n, PLACES[n][2]); r = (5 if side else 3)*k
        dx, dy, an = {"r":(10,4.5,"start"),"l":(-10,4.5,"end"),"t":(0,-11,"middle"),"b":(0,21,"middle"),"bl":(-7,18,"end"),"br":(7,18,"start"),"tl":(-2,-11,"end"),"":(0,0,"middle")}[side]
        o += f'<g class="pt" data-p="{n}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' + (f'<text x="{x+dx*k:.1f}" y="{y+dy*k:.1f}" text-anchor="{an}">{n}</text>' if side else f'<title>{n}</title>') + '</g>'
    key = ('<span class="kd">By road</span>' if road else '') + ('<span class="kf">On foot</span>' if foot else '')
    svg = f'<svg viewBox="{vx:.0f} {vy:.0f} {w:.0f} {hh:.0f}" style="--k:{k:.3f}px" role="img" aria-label="Route map of {h(title)}: {h(", ".join(n for n in stops if PLACES[n][2]))}"><image href="assets/img/map-bhutan.svg" width="1200" height="670"/>{ln(road,"rd")}{ln(foot,"ft")}{o}</svg>'
    return st, ends, stops, f'<figure class="rmap"><button type="button" class="zoom" aria-label="Open the route map in full view">{svg}<span>Click for full view</span></button><figcaption>{key}</figcaption></figure>'

# ---- reviews: the same ones as the homepage, set as quotes
def quote(n, when, c, t, ta=""):
    u = TRIP.replace("Attraction_Review","ShowUserReviews").replace("-Reviews-",f"-{ta}-") if ta else GOOGLE; w = "Tripadvisor" if ta else "Google"
    return f'<blockquote class="qt">{BUBBLES if ta else STARS}<p>{h(t)}</p><footer>{h(n)}, {when}, <a href="{u}" target="_blank" rel="noopener" aria-label="Read {h(n)}\'s review on {w}">on {w}</a></footer></blockquote>'
QUOTES = (REVIEWS if TRUSTINDEX else f'<div class="qts">{"".join(quote(*x) for x in SAID+TOLD)}</div>') + f'<p class="qmore"><a href="{TRIP}" target="_blank" rel="noopener">Write a review on Tripadvisor</a></p>'
MEAL = {"B":"Breakfast","L":"Lunch","D":"Dinner"}; EAT = r'\(\s*([BLD](?:\s*,\s*[BLD])*)\s*\)\.?'
def meals(x):                                        # takes "(B, L, D)" out of the text and returns it in words
    got = ""
    def take(m):
        nonlocal got; got = ", ".join(MEAL[c] for c in re.findall("[BLD]", m[1])); return ""
    x['night'] = re.sub(EAT, take, x['night']).strip(" .,"); x['ps'] = [p for p in (re.sub(EAT, take, p).strip() for p in x['ps']) if p]; x['sub'] = re.sub(EAT, take, x['sub']).strip(); x['meta'] = [m for m in (re.sub(EAT, take, m).strip(" ,") for m in x['meta']) if m]
    return got.capitalize()
def meter(l):                                        # "3.5 out of 5" also drawn as five small boxes
    m = re.match(r"([\d.]+) out of 5", l)
    return "" if not m else '<span class="mt" aria-hidden="true">' + "".join(f'<i style="--f:{max(0,min(1,float(m[1])-i)):g}"></i>' for i in range(5)) + '</span>'

for t in T:
    f, s, title, g, d, lv, sea, blurb, main, card, gal = t
    intro, pre, days = parse(f, s)
    if s.startswith('7-day'): intro = [INTRO7]
    extra = ""
    if s == 'fly-fishing-tour':
        i = pre.index('Fishing equipment information'); hi = [p for p in pre[:i] if len(p) > 100 and not p.startswith('*')]
        gear = [p for p in pre[i+1:] if not p.startswith('~') and not p.startswith('help you')]
        intro = [blurb, "Please note that fishing permits are required in Bhutan, and it's essential to adhere to local regulations and respect the environment. Also, keep in mind that the specific itinerary and fishing locations may vary based on your preferences, the season, and local conditions. Your local guide will be able to provide more specific details and tailor the itinerary to your needs."]
        extra = '<h2>Highlights</h2>' + ul(hi) + '<h2>Tackle to bring</h2>' + "".join(f'<h3>{h(p.rstrip(":"))}</h3>' if p.endswith('recommendations:') else f'<p>{h(p)}</p>' for p in gear) + '<p>These recommendations are tailored for fishing in Bhutan and should help you have an enjoyable fishing experience.</p>'
    intro = intro + NOTES.get(s, [])
    if s in CUT:                                    # the Snow Leopard trek described inside the Wanderlust document
        L = CUT[s]; extra += '<h2>The Snow Leopard Trek</h2><p>For the adventurous nature lovers. 10 nights and 11 days, level 3.5 out of 5. Highest altitude 5,010 m at Shinchen La, on average 15 km and 6 hours of walking a day.</p>' + "".join(f"<p>{h(p)}</p>" for p in L if len(p) > 125 and 'refer to the map' not in p and 'Altitude Trekked' not in p) + '<p>This trek is open during April, May, September, October and November. The route covers more than half of the famous <a href="snowman-trek.html">Snowman trek</a>.</p>'
    facts = [("Length", f"{d} days, {d-1} nights"), ("Level", lv), ("Best time", sea)]
    if s in STATS: facts += list(zip(("Highest point", "Average distance", "Average walking"), (STATS[s][0], STATS[s][1] and STATS[s][1] + " a day", STATS[s][2] and STATS[s][2] + " a day")))
    if g == 'ride' and 'motor' in s: facts.append(("Distance", "1,100 km, 683 miles"))
    if s in TREKDAYS: facts += [("Trekking", TREKDAYS[s]), ("Meals on trek", "Breakfast, lunch, dinner, snacks")]
    if s == 'trans-bhutan-trail': facts.append(("Trail length", "403 km"))
    inc, exc = (TINC, TEXC) if g == 'trek' else (RINC, REXC) if g == 'ride' and 'motor' not in s else (INC, EXC)
    if s == 'hidden-trails-of-himalayas':
        inc = ["Bhutan tourist visa fees and processing","Airport transfers, arrival and departure","Sustainable Development Fee, US$100 per person per night for 11 nights","Accommodation in 3-star premium and 4-star hotels, double occupancy","Three meals a day: breakfast, lunch and dinner","Private guided tour with personalised service","Licensed English-speaking cultural and trail guide","Experienced driver and support crew","Tour vehicle, and a pickup truck for luggage and bikes","All monument and museum entry fees","Government fees, royalties, taxes and surcharges","Professional bike mechanic, with daily service and bike wash","Fresh fruit and refreshments during activities","Cocktails and local drinks on selected evenings"]
        exc = ["Travel insurance, mandatory for all travellers","Alcoholic drinks, except those offered during the included cocktail sessions","Personal expenses such as laundry, phone calls and shopping","Optional hot stone bath or spa treatments","Tips for guides, drivers and mechanic","Flights, domestic and international","The 5-star hotel (Zhiwaling)"]
    if s == 'great-bhutan-bicycle-journey':
        inc = ["Visas for Bhutan","Airport transfers","Sustainable Development Fee, US$100 per person per day for ten nights","3-star hotels","Three meals a day","Private guided tour","Qualified, licensed English-speaking guide","Tour vehicle and experienced driver","Entry fees and road permits","Government fees, royalties, taxes and surcharges","Professional mechanic, with bike wash and daily service","Fruit and refreshments during all the activities","Bank charges"]
        exc = ["Flights, domestic and international","Travel insurance","Bike rental","Alcoholic drinks","Hot stone bath","Personal expenses","Tips for the guide, drivers and bike mechanic"]
    if s == '6-day-happiness-tour': inc = [INC[0], "Hotels in Thimphu, Punakha and Paro"] + INC[2:]
    rel = [x for x in T if x[3] == g and x is not t] + [x for x in T if cat(x) == cat(t) and x[3] != g]; rel = (rel + [x for x in T if x[3] == 'culture' and x is not t and x not in rel])[:3]
    trekp = '<p>Going high takes preparation. Read our <a href="trekking-information.html">trekking information and packing list</a>.</p>' if g == 'trek' else ''
    if low(s): facts.append(("Price", f"From {usd(low(s))} per person"))
    st, ends, stops, mp = rmap(s, title)
    fin = "Guwahati, India" if s == "great-bhutan-bicycle-journey" else ends[-1]      # the last day leaves the map
    dl = "".join(f"<div><dt>{a}</dt><dd>{h(str(b))}{meter(b) if a == 'Level' else ''}</dd></div>" for a, b in facts if b and a != "Price")
    dh, i = "", -1
    for x in days:
        if not x["opt"]: i += 1
        eat = meals(x); night = x['night'][:1].upper()+x['night'][1:]
        short = "".join(f'<p class="meta">{h(m)}</p>' for m in x['meta']) + (f'<p class="fact">{I(ICON["tent" if "tent" in night.lower() or "glamping" in night.lower() else "bed"])}<span>Overnight: {h(night)}</span></p>' if night else '') + (f'<p class="fact">{I(ICON["meal"])}<span>Meals included: {eat}</span></p>' if eat else '')
        inner = (f'<h4>{h(x["sub"])}</h4>' if x['sub'] else '') + short + (f'<div class="long">{"".join(f"<p>{h(p)}</p>" for p in x["ps"])}</div><button type="button" class="readday">Read the full day</button>' if x['ps'] else '')
        dh += f'<details{" open" if i == 0 and not x["opt"] else ""} data-at="{h(ends[max(i,0)])}"><summary><span>{"Option" if x["opt"] else "Day " + x["n"]}</span><span>{h(x["t"])}</span></summary><div class="ans">{inner}</div></details>'
    detail = ""
    if s in MAPS:
        m_, ma, mc = MAPS[s]; mw, mh = Image.open(f"{ROOT}/assets/img/{m_}.webp").size
        detail = f'<h3>Detailed route map</h3><figure class="map"><a href="assets/img/{m_}.webp" target="_blank" aria-label="Open the detailed route map full size"><img src="assets/img/{m_}.webp" width="{mw}" height="{mh}" loading="lazy" alt="{h(ma)}"></a><figcaption>{h(mc)} Select the map to see it full size.</figcaption></figure>'
    ask = f"contact.html?tour={s}"
    if low(s):
        cost = '<div class="fares">' + "".join(f'<div class="fare"><div><h3>{h(a)}</h3><p>{d} days, {d-1} nights, {h(title)}</p></div><dl><div><dt>Adult</dt><dd>{usd(b)}</dd></div>{f"<div><dt>Child under 12</dt><dd>{usd(c)}</dd></div>" if c else ""}</dl>{btn(ask,"Ask about this price")}</div>' for a, b, c in PRICES[s]) + '</div><p>Prices are per person.</p>'
    else: cost = f'<div class="fares"><div class="fare"><div><h3>Price on request</h3><p>Tell us your dates and we will send a price for your group.</p></div><dl><div><dt>Length</dt><dd>{d} days</dd></div></dl>{btn(ask,"Ask for a price")}</div></div>'
    side = f'<p class="big">{d} days <small>excluding flights</small></p>' + (f'<p class="pr">From {usd(low(s))} <small>per person</small></p>' if low(s) else '<p class="pr">Price on request</p>') 
    pics = "".join(f'<figure>{img(n,sizes="(max-width:760px) 92vw, 440px")}</figure>' for n in dict.fromkeys(gal))
    tabs_ = "".join(f'<a href="#{u}">{I(ICON[k])}{n}</a>' for u, n, k in (("overview","Overview","doc"),("itinerary","Itinerary","list"),("price","Dates and prices","cal"),("photos","Gallery","photo"),("reviews","Reviews","star")))
    body = f"""<div class="brush">{full(main,eager=True)}</div>
<div class="wrap tour"><div class="ttl"><h1>{h(title)}</h1><p>{h(TAG.get(s) or blurb)}</p></div>
<div class="tgrid"><div class="tmain"><nav class="folder" aria-label="On this page">{tabs_}</nav>
<section id="overview" class="pane"><h2>Overview</h2>{"".join(f"<p>{h(p)}</p>" for p in ([blurb] if s in TAG and blurb not in intro else []) + intro)}{trekp}
<dl class="kv">{dl}</dl><h3>What’s included</h3>{il(inc)}<h3>Not included</h3>{il(exc)}{extra}</section>
<section id="itinerary" class="pane" data-view="map"><h2>Itinerary</h2><div class="views" role="group" aria-label="How to show the itinerary"><button type="button" data-v="map" aria-pressed="true">Map view</button><button type="button" data-v="full" aria-pressed="false">Full itinerary</button></div>
<div class="fromto"><strong>{h(st) + " to " + h(fin) if fin != st else "Starts and ends in " + h(st)}</strong><button class="expand" type="button">Open all days</button></div>
<div class="plan"><div class="days">{dh}</div>{mp}</div>{detail}</section>
<section id="price" class="pane"><h2>Dates and prices</h2><p>This is a private tour, so you choose the dates. {"Best time to travel: " + h(sea) + "." if sea != "On request" else ""}</p><div class="fly"><p>Need flights? We can book them at no extra charge.</p><a href="flights.html">See the flights to Bhutan</a></div>{cost}</section>
<section id="photos" class="pane"><h2>Gallery</h2><div class="shots">{pics}</div>{docpics(s).replace('class="wrap wall docwall"','class="wall docwall"')}</section>
<section id="reviews" class="pane"><h2>Reviews</h2><p>What travellers say about Touch Bhutan Travel.</p>{QUOTES}</section></div>
<aside class="side"><div>{side}{btn("#price","View dates and prices")}</div><div><h3>Let’s talk</h3><p>Private and adjustable. Tell us your dates and group size.</p><p><a href="tel:{PHONE.replace(" ","")}">{PHONE}</a></p>{btn(ask,"Send enquiry")}</div></aside></div></div>
<section class="sec"><div class="wrap"><div class="center"><h2>You may also like</h2></div><div class="tours" style="margin-top:46px">{"".join(tcard(x,filt=False) for x in rel)}</div></div></section>"""
    page(f"{s}.html", f"{title} | Touch Bhutan Travel", blurb, body, active="tours.html", pic=main)
    print(f"{s:34} days {d:>2}  parsed {len(days):>2}  empty {sum(not x['ps'] for x in days)}")
