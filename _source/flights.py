# Loaded by pages.py: the Flights page. Facts come from drukair.com.bt and bhutanairlines.bt; check them each season.
# Last checked: December 2026
# city, label side, airlines (d = Drukair, b = Bhutan Airlines), how often, flight time to Paro
AIR = [
 ("Bangkok","r","db","Daily","3 h 15 min"),
 ("Delhi","l","db","Daily","2 h 10 min"),
 ("Kathmandu","l","db","Daily","About 1 h"),
 ("Kolkata","l","db","4 a week","About 1 h"),
 ("Dhaka","r","d","2 a week","1 h"),
 ("Guwahati","r","d","2 a week","55 min"),
 ("Bagdogra","lb","d","2 a week","50 min"),
 ("Bodh Gaya","l","d","2 a week, December to February only","Ask us"),
 ("Singapore","l","d","2 a week, with a stop in Guwahati","6 h 15 min with the stop"),
 ("Dubai","b","d","2 a week","4 h 40 min"),
]
# airports inside Bhutan: map name, airport and code, how often, time from Paro, what it serves (times and areas supplied December 2026)
DOM = [
 ("Bumthang","Bathpalathang, Bumthang (BUT)","5 a week","About 30–40 min","For the central valleys of Jakar, Ura, Tang and Chumey"),
 ("Yonphula","Yonphula, Trashigang (YON)","3 a week","About 1 h","For the east: Trashigang, Mongar, Trashiyangtse and Samdrup Jongkhar"),
 ("Gelephu","Gelephu, Sarpang (GLU)","At least 1 a week","About 30–40 min","For the south, and the roads to Zhemgang and Trongsa"),
]
import json
MAP = json.load(open(f"{HERE}/maps.json")); AT, DT = MAP["air"], MAP["dom"]
# road borders: name, border, drive, good to know
ROADS = [
 ("Phuentsholing","Border with Jaigaon, West Bengal, India","About 5–6 h by road to Thimphu","The main way in and out in the west. The closest airports in India are Bagdogra and Hasimara."),
 ("Gelephu","Border with Assam, India","About 7–8 h by road to Thimphu","The way in and out in the central south. Most travellers come through Guwahati in India."),
 ("Samdrup Jongkhar","Border with Darranga, Assam, India","About 5–6 h by road to Trashigang","The way in and out in the east, good for crossing Bhutan from east to west. Most travellers come through Guwahati in India."),
]
# colours of the two maps: the theme's dark brown land, tan routes
LAND, SEAC, HILL, GOLD, CREAM = "#000", "#000", "#3a3a3a", "#eadecf", "#fff"
SEA = [("INDIA",540,400),("CHINA",1010,190),("BAY OF BENGAL",830,520),("ARABIAN SEA",290,520)]
BEND = {"Dubai":.3,"Delhi":.22,"Singapore":-.32}      # how far a line curves, to keep it clear of names
DIST = [("Gasa",470,135),("Thimphu",356,268),("Punakha",446,240),("Wangdue Phodrang",562,225),("Trongsa",655,385),("Lhuentse",815,225),("Trashiyangtse",922,262),("Mongar",850,330),("Trashigang",1015,358),("Zhemgang",745,462),("Sarpang",560,520),("Tsirang",524,492),("Dagana",455,490),("Chhukha",355,470),("Haa",240,395),("Samtse",225,478),("Pemagatshel",868,476),("Samdrup Jongkhar",990,505)]
def arc(x1, y1, x2, y2, k): mx, my = (x1+x2)/2, (y1+y2)/2; return f'M{x1} {y1}Q{mx-(y2-y1)*k:.0f} {my+(x2-x1)*k:.0f} {x2} {y2}'
PLANE = "M0-7C.8-7 1.2-6 1.2-5V-1.6L7 1.8V3.4L1.2 1.6V5L3 6.4V7.6L0 6.7-3 7.6V6.4L-1.2 5V1.6L-7 3.4V1.8L-1.2-1.6V-5C-1.2-6-.8-7 0-7z"
CAR = "M-8 2.5l1.900-5.600A2.400 2.400 0 0 1-3.800-4.800h7.600a2.400 2.400 0 0 1 2.300 1.700L8 2.500V7.500H5V5.500H-5V7.500H-8zM-5.300 1h10.600l-1.100-3.300h-8.400z"
def spot(x, y, t, side="r", c="", z=1):            # an airport; choosing one traces its route
    home = c == "home"; dx, dy, an = {"r":(24*z,7,"start"),"l":(-24*z,7,"end"),"c":(0,-32*z,"middle"),"b":(0,19*z+18,"middle"),"lb":(-12,30,"end")}[side]
    pick = "" if home and z < 1 else f' data-city="{t}" tabindex="0" role="button" aria-pressed="false" aria-label="{"About Paro airport" if home else f"Show the {t} route"}"'
    ring = (f'<circle class="pulse" cx="{x}" cy="{y}" r="{17*z:g}"/>' if home else "") + f'<circle class="area" cx="{x}" cy="{y}" r="{26*z:g}"/>'
    return f'<g class="spot {c}"{pick}>{ring}<circle class="dot" cx="{x}" cy="{y}" r="{(17 if home else 13)*z:g}"/><path class="ico" transform="translate({x} {y}) scale({(1.35 if home else 1)*z:g})" d="{PLANE}"/><text x="{x+dx:g}" y="{y+dy:g}" text-anchor="{an}">{t}</text></g>'
def ground(fn, w, h_, body):                       # the land behind the routes, saved as its own small picture
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h_}">{body}</svg>'
    open(f"{ROOT}/assets/img/{fn}.svg", 'w', encoding='utf-8', newline='\n').write(s)
    return f'<image href="assets/img/{fn}.svg?v={zlib.crc32(s.encode()):08x}" width="{w}" height="{h_}"/>'
def names(L): return '<g class="names" aria-hidden="true">' + "".join(f'<text x="{x}" y="{y}" text-anchor="middle">{t}</text>' for t, x, y in L) + '</g>'
def amap():                                        # international: the land fades out at the edges of the picture
    o, (px, py) = "", AT["Paro"]; g = lambda n, a: f'<linearGradient id="{n}" {a}><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
    land = ground("map-asia", 1200, 850, f'<defs>{g("l",'x2="1" y2="0"')}{g("r",'x1="1" x2="0" y2="0"')}{g("t",'x2="0" y2="1"')}{g("b",'y1="1" x2="0" y2="0"')}<mask id="m"><rect width="1200" height="850" fill="#fff"/><rect x="10" width="150" height="850" fill="url(#l)"/><rect x="1020" width="150" height="850" fill="url(#r)"/><rect x="1169" width="31" height="850" fill="#000"/><rect width="11" height="850" fill="#000"/><rect y="130" width="1200" height="110" fill="url(#t)"/><rect width="1200" height="131" fill="#000"/><rect y="770" width="1200" height="80" fill="url(#b)"/></mask></defs><g mask="url(#m)"><path d="{MAP["land"]}" fill="{HILL}" stroke="{SEAC}" stroke-width="1.600" stroke-linejoin="round"/></g><path d="{MAP["bt"]}" fill="{GOLD}"/>')
    for n, side, a, *_ in AIR:
        (x, y), (sx, sy) = AT[n], AT["Guwahati"] if n == "Singapore" else (px, py); k = BEND.get(n, -.16 if x > px else .16)
        for c in a: o += f'<path class="{c}" data-to="{n+"|Singapore" if n=="Guwahati" else n}" d="{arc(sx,sy,x,y,k if c=="d" else k*.4 if n=="Delhi" else -k*.35)}"/>'
    return f'<svg viewBox="10 130 1160 716" class="asia" role="group" aria-label="Flight routes into Paro. Choose a city to trace its route. The table lists every route.">{land}{names(SEA)}{o}{"".join(spot(*AT[n],n,s,"only-"+a,.86) for n,s,a,*_ in AIR)}{spot(px,py,"Paro","c","home",.86)}</svg>'
def inside(x, y):                                  # is this point on Bhutan's land?
    for d in MAP["districts"]:
        for r in d.strip("Mz").split("zM"):
            v = [float(n) for n in r.split()]; p = list(zip(v[::2], v[1::2])); c = False
            for (a, b), (e, f) in zip(p, p[1:]+p[:1]):
                if (b > y) != (f > y) and x < (e-a)*(y-b)/(f-b)+a: c = not c
            if c: return True
    return False
def split(p0, p1, p2):                             # cuts the incoming route at the border, so each half has a colour that shows
    mix = lambda a, b, t: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
    for i in range(1, 200):
        t = i/200; a, b = mix(p0,p1,t), mix(p1,p2,t); c = mix(a,b,t)
        if inside(*c): break
    q = lambda a, b, c: "M{:.0f} {:.0f}Q{:.0f} {:.0f} {:.0f} {:.0f}".format(*a, *b, *c)
    return q(p0, a, c), q(c, b, p2)
def dmap():                                        # Bhutan: airports, road borders and the way in from abroad
    px, py = DT["Paro"]; abroad, home = split((-30,205), (150,110), (px,py))
    land = ground("map-bhutan", 1200, 670, f'<g fill="{LAND}" stroke="{CREAM}" stroke-opacity=".42" stroke-width="1.300" stroke-linejoin="round">{"".join(f"<path d=\'{d}\'/>" for d in MAP["districts"])}</g>')
    road = "".join(f'<g class="spot road" data-city="{n} by road" tabindex="0" role="button" aria-pressed="false" aria-label="Show the {n} road border"><path class="r" data-to="{n} by road" d="M{DT["r"+n][0]} {DT["r"+n][1]}V640"/><circle class="area" cx="{DT["r"+n][0]}" cy="655" r="28"/><circle class="dot" cx="{DT["r"+n][0]}" cy="655" r="16"/><path class="ico" transform="translate({DT["r"+n][0]} 654)" d="{CAR}"/><text x="{DT["r"+n][0]}" y="696" text-anchor="middle">{n}</text></g>' for n, *_ in ROADS)
    return (f'<svg viewBox="-60 10 1240 700" class="outward" role="group" aria-label="Map of Bhutan with the airports at Paro, Bumthang, Yonphula and Gelephu, and three road borders with India.">{land}{names(DIST)}'
     + f'<a href="#international" class="abroad"><path class="in" d="{abroad}"/><path class="d" d="{home}"/><text class="big" x="-50" y="252">International flights</text><text x="-50" y="278">Bangkok, Delhi, Singapore</text><text x="-50" y="299">and seven more cities</text></a>'
     + "".join(f'<path class="d" data-to="{n}" d="{arc(px,py,*DT[n],-.12)}"/>' for n, *_ in DOM) + road
     + "".join(spot(*DT[n],n,"c") for n, *_ in DOM) + spot(px,py,"Paro","c","home") + '</svg>')
assert len(AIR) == 10                              # the map says "and seven more cities"
out = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
# Bhutan Airlines' own details for the cities both airlines serve; the list at the top holds Drukair's
BHA = {"Bangkok":("Daily by way of Kolkata, plus some nonstop flights","3 h nonstop"),"Delhi":("Daily","2 h 20 min"),"Kathmandu":("Daily","About 1 h"),"Kolkata":("Daily","About 1 h")}
line = lambda c, n, o, t: f'<tr class="on-{c}"><td><button type="button" class="city">{n}</button></td><td>{o}</td><td>{t}</td></tr>'
rows = "".join(line("d",n,o,t) for n,_,a,o,t in AIR) + "".join(line("b",n,*BHA[n]) for n,_,a,*_ in AIR if "b" in a)
# one line in the domestic and road lists: symbol, place, detail, time and what the time is
pin = lambda d: f'<svg class="pin" viewBox="-17 -17 34 34" aria-hidden="true"><circle r="16"/><path d="{d}"/></svg>'
def leg(icon, name, sub, big, small): return f'<li>{pin(icon)}<div><h3>{name}</h3><p>{sub}</p></div><p class="time"><b>{big}</b>{small}</p></li>'
hop = lambda t: t.replace("About ", "")
# how we book: headings here, wording from the FAQ
BOOK = [
 ("Tell us when you book","Let us know at the time of booking if you would like us to arrange your flights into and out of Bhutan."),
 ("We book your tickets","We can book with either Druk Air or Bhutan Airlines, depending on the flight timings and your schedule. There are no commission fees."),
 ("Tickets come by email","Please carry a printed copy of your airline ticket, as well as printouts of your passport, visa and other necessary documents."),
 ("Book your connection last","Book the connecting flight from your country only after your flights to and from Bhutan are booked."),
]
def airline(name, checked, note, cabin, url): return f'''<article><h3>{name}</h3><dl><div><dt>Checked bags</dt><dd>{checked}<small>{note}</small></dd></div><div><dt>Cabin bag</dt><dd>{cabin}</dd></div></dl><p>{out(url,f"See the {name} timetable")}</p></article>'''
# the card that opens beside a place on the map of Bhutan
NOTE = "Schedules and road conditions change. We confirm all timings when we plan your trip."
KEEP = lambda x: re.sub(r"(?<=\d) (?=h\b|min\b)|(?<=\dh) (?=\d)|(?<=\d h) (?=\d)", "\u00a0", x)      # "3 h 15 min" stays on one line
def info(key, kind, title, *lines): return f'<div data-for="{key}" hidden><p class="kind">{kind}</p><h3>{title}</h3>{"".join(f"<p>{x}</p>" for x in lines)}<p class="small">{NOTE}</p></div>'
INFO = (info("Paro","International airport","Paro International Airport (PBH)","Bhutan’s only international airport, and the start of every domestic flight","Flights leave here for Bumthang, Yonphula and Gelephu.")
 + "".join(info(n,"Domestic flight",a,f"Paro to {n}, {t[:1].lower()+t[1:]}",w+".") for n,a,o,t,w in DOM) + "".join(info(n+" by road","Road entry and exit",n,f"{b}. {d}.",w) for n,b,d,w in ROADS))
JUMP = '<nav class="jump" aria-label="On this page"><a href="#international">International</a><a href="#domestic">Domestic</a><a href="#road">By road</a><a href="#booking">How we book</a><a href="#baggage">Baggage</a></nav>'
page("flights.html","Flights to Bhutan | Touch Bhutan Travel","International flights to Paro with Drukair and Bhutan Airlines, domestic flights to Bumthang, Yonphula and Gelephu, road borders, baggage allowances and how we book your tickets.",
 f'''{hero("paro-airport","Flights to Bhutan","50% 100%")}<div class="wrap">{JUMP}</div>
<section class="sec air gates" id="gateways"><div class="wrap"><h2 class="center">Flights and road borders</h2>
<div class="stage"><div class="airmap" tabindex="0" role="region" aria-label="Map of Bhutan, scrolls sideways on small screens">{dmap()}</div><p class="swipe">Swipe the map to see more</p>
<div class="pop" aria-live="polite" hidden><button type="button" aria-label="Close">×</button>{INFO}</div></div>
<p class="pick">Point to or tap an airport or a road border for details.</p>
<p class="center">{btn("contact.html","Ask about flights")}</p></div></section>

<section class="air band" id="international" data-show="d"><div class="wrap"><div class="bar"><h2>International flights</h2>
<div class="tabs air" role="group" aria-label="Show routes by airline"><button type="button" data-air="d" aria-pressed="true">Drukair</button><button type="button" data-air="b" aria-pressed="false">Bhutan Airlines</button></div></div>
<div class="board"><div><div class="airmap" tabindex="0" role="region" aria-label="International route map, scrolls sideways on small screens">{amap()}</div><p class="swipe">Swipe the map to see more</p></div>
<div class="list"><table><thead><tr><th scope=col>From</th><th scope=col>How often</th><th scope=col>Time to Paro</th></tr></thead><tbody>{KEEP(rows)}</tbody></table></div></div>
<p class="fine">Point to or tap a city to trace its route. Flights change with the season. We confirm yours when we plan your trip.</p></div></section>

<section class="sec" id="domestic"><div class="wrap legs"><figure>{img("paro-mountains",sizes="(max-width:900px) 92vw, 600px")}</figure><div><h2>Domestic flights</h2><p class="lead2">Drukair flies from Paro to three airports inside Bhutan. Flight times are approximate.</p>
<ul>{"".join(leg(PLANE,n,s,hop(t),o) for n,s,o,t,_ in DOM)}</ul></div></div></section>

<section class="sec" id="road"><div class="wrap legs flip"><figure>{img("motorbike-road",sizes="(max-width:900px) 92vw, 600px")}</figure><div><h2>By road from India</h2><p class="lead2">Three road borders with India, in the south of Bhutan. Driving times are approximate.</p>
<ul>{"".join(leg(CAR,n,s,hop(f.split(" by road ")[0]),f.split(" by road ")[1]) for n,s,f,_ in ROADS)}</ul></div></div><div class="wrap"><p class="fine">Schedules and road conditions change. We confirm all timings when we plan your trip.</p></div></section>

<section class="sec" id="booking"><div class="wrap"><h2>How we book your flights</h2><ol class="way">{"".join(f"<li><i>{i+1}</i><h3>{a}</h3><p>{b}</p></li>" for i,(a,b) in enumerate(BOOK))}</ol></div></section>

<section class="sec" id="baggage"><div class="wrap"><h2>Baggage and timetables</h2><p class="lead2">Allowances for each person in economy class.</p>
<div class="bags">{airline("Drukair","30 kg","20 kg on domestic flights","5 kg","https://drukair.com.bt/plan/plan-your-trip/flight-schedule/")}{airline("Bhutan Airlines","30 kg","","7 kg","https://www.bhutanairlines.bt/flight-information/flight-schedule/")}</div></div></section>''',pic="paro-airport")
