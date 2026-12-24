# Loaded by pages.py: the Flights page. Facts come from drukair.com.bt and bhutanairlines.bt; check them each season.
# Last checked: December 2026
# city, label side, airlines (d = Drukair, b = Bhutan Airlines), how often, flight time to Paro
AIR = [
 ("Bangkok","r","db","Daily","3 h 15 min"),
 ("Delhi","l","db","Daily","2 h 10 min"),
 ("Kathmandu","l","db","Daily","About 1 h"),
 ("Kolkata","l","db","4 a week","About 1 h"),
 ("Dhaka","b","d","2 a week","1 h"),
 ("Guwahati","r","d","2 a week","55 min"),
 ("Bagdogra","lb","d","2 a week","50 min"),
 ("Bodh Gaya","l","d","2 a week, December to February only","Ask us"),
 ("Singapore","l","d","2 a week, with a stop in Guwahati","6 h 15 min with the stop"),
 ("Dubai","b","d","2 a week","4 h 40 min"),
]
DOM = [
 ("Bumthang","Bathpalathang airport","5 a week","35 min"),
 ("Yonphula","For Trashigang and the east","3 a week","45 min"),
 ("Gelephu","For the south","At least 1 a week","40 min"),
]
import json
MAP = json.load(open(f"{HERE}/maps.json")); AT, DT = MAP["air"], MAP["dom"]
ROADS = ["Phuentsholing","Gelephu","Samdrup Jongkhar"]
SEA = [("INDIA",540,400),("CHINA",960,95),("BAY OF BENGAL",800,520),("ARABIAN SEA",290,520)]
BEND = {"Dubai":.3,"Delhi":.22,"Singapore":-.32}      # how far a line curves, to keep it clear of names
DIST = [("Gasa",470,135),("Thimphu",356,268),("Punakha",446,240),("Wangdue Phodrang",562,225),("Trongsa",655,385),("Lhuentse",815,225),("Trashiyangtse",922,262),("Mongar",850,330),("Trashigang",1015,358),("Zhemgang",745,462),("Sarpang",560,520),("Tsirang",524,492),("Dagana",455,490),("Chhukha",355,470),("Haa",240,395),("Samtse",225,478),("Pemagatshel",868,476),("Samdrup Jongkhar",990,505)]
def arc(x1, y1, x2, y2, k): mx, my = (x1+x2)/2, (y1+y2)/2; return f'M{x1} {y1}Q{mx-(y2-y1)*k:.0f} {my+(x2-x1)*k:.0f} {x2} {y2}'
PLANE = "M0-7C.8-7 1.2-6 1.2-5V-1.6L7 1.8V3.4L1.2 1.6V5L3 6.4V7.6L0 6.7-3 7.6V6.4L-1.2 5V1.6L-7 3.4V1.8L-1.2-1.6V-5C-1.2-6-.8-7 0-7z"
def spot(x, y, t, side="r", c="", z=1):            # an airport; choosing one traces its route
    home = c == "home"; dx, dy, an = {"r":(24*z,7,"start"),"l":(-24*z,7,"end"),"c":(0,-32*z,"middle"),"b":(0,19*z+18,"middle"),"lb":(-12,30,"end")}[side]
    pick = "" if home else f' data-city="{t}" tabindex="0" role="button" aria-pressed="false" aria-label="Show the {t} route"'
    ring = f'<circle class="pulse" cx="{x}" cy="{y}" r="{17*z:g}"/>' if home else f'<circle class="area" cx="{x}" cy="{y}" r="{26*z:g}"/>'
    return f'<g class="spot {c}"{pick}>{ring}<circle class="dot" cx="{x}" cy="{y}" r="{(17 if home else 13)*z:g}"/><path class="ico" transform="translate({x} {y}) scale({(1.35 if home else 1)*z:g})" d="{PLANE}"/><text x="{x+dx:g}" y="{y+dy:g}" text-anchor="{an}">{t}</text></g>'
def ground(fn, w, h_, body):                       # the land behind the routes, saved as its own small picture
    open(f"{ROOT}/assets/img/{fn}.svg", 'w', encoding='utf-8', newline='\n').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h_}">{body}</svg>')
    return f'<image href="assets/img/{fn}.svg" width="{w}" height="{h_}"/>'
def names(L): return '<g class="names" aria-hidden="true">' + "".join(f'<text x="{x}" y="{y}" text-anchor="middle">{t}</text>' for t, x, y in L) + '</g>'
def amap():
    o, (px, py) = "", AT["Paro"]
    land = ground("map-asia", 1200, 850, f'<path d="{MAP["land"]}" fill="#efe4d0" stroke="#fdf9f1" stroke-width="1.6" stroke-linejoin="round"/><path d="{MAP["bt"]}" fill="#c9ad80"/>')
    for n, side, a, *_ in AIR:
        (x, y), (sx, sy) = AT[n], AT["Guwahati"] if n == "Singapore" else (px, py); k = BEND.get(n, -.16 if x > px else .16)
        for c in a: o += f'<path class="{c}" data-to="{n+" Singapore" if n=="Guwahati" else n}" d="{arc(sx,sy,x,y,k if c=="d" else k*.4 if n=="Delhi" else -k*.35)}"/>'
    return f'<svg viewBox="0 0 1200 850" class="asia" role="group" aria-label="Flight routes into Paro. Choose a city to trace its route. The table below lists every route.">{land}{names(SEA)}{o}{"".join(spot(*AT[n],n,s,"only-"+a,.72) for n,s,a,*_ in AIR)}{spot(px,py,"Paro","c","home",.72)}</svg>'
def dmap():
    px, py = DT["Paro"]
    land = ground("map-bhutan", 1200, 670, f'<g fill="#e6d5ba" stroke="#fdf9f1" stroke-width="2" stroke-linejoin="round">{"".join(f"<path d=\'{d}\'/>" for d in MAP["districts"])}</g>')
    return (f'<svg viewBox="0 0 1200 670" class="outward" role="group" aria-label="Domestic flights from Paro to Bumthang, Yonphula and Gelephu, and the road borders in the south. The table below lists every route.">{land}{names(DIST)}'
     + "".join(f'<path class="d" data-to="{n}" d="{arc(px,py,*DT[n],-.12)}"/>' for n, *_ in DOM)
     + "".join(f'<g class="road"><path d="M{DT["r"+n][0]} {DT["r"+n][1]}V622"/><rect x="{DT["r"+n][0]-7}" y="622" width="14" height="14"/><text x="{DT["r"+n][0]+20}" y="636">{n}{" by road" if n=="Gelephu" else ""}</text></g>' for n in ROADS)
     + "".join(spot(*DT[n],n,"r") for n, *_ in DOM) + spot(px,py,"Paro","c","home") + '</svg>')
out = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
# Bhutan Airlines' own details for the cities both airlines serve; the list at the top holds Drukair's
BHA = {"Bangkok":("Daily by way of Kolkata, plus some nonstop flights","3 h nonstop"),"Delhi":("Daily","2 h 20 min"),"Kathmandu":("Daily","About 1 h"),"Kolkata":("Daily","About 1 h")}
line = lambda c, n, o, t: f'<tr class="on-{c}"><td>{n}</td><td>{o}</td><td>{t}</td></tr>'
rows = "".join(line("d",n,o,t) for n,_,a,o,t in AIR) + "".join(line("b",n,*BHA[n]) for n,_,a,*_ in AIR if "b" in a)
page("flights.html","Flights to Bhutan | Touch Bhutan Travel","International flights to Paro with Drukair and Bhutan Airlines, domestic flights to Bumthang, Yonphula and Gelephu, baggage allowances and how we book your tickets.",
 hero("paro-airport","Flights","Two airlines fly to Paro, Bhutan’s international airport. We can book your tickets with either one, with no commission fees.")+f'''<section class="sec air" id="international" data-show="d"><div class="wrap"><div class="bar"><h2>International flights</h2><a class="more" href="#domestic">Domestic flights <span class="ring">{ARR}</span></a></div>
<div class="tabs air" role="group" aria-label="Show routes by airline"><button type="button" data-air="d" aria-pressed="true">Drukair</button><button type="button" data-air="b" aria-pressed="false">Bhutan Airlines</button></div>
<div class="airmap" tabindex="0" role="region" aria-label="International route map, scrolls sideways on small screens">{amap()}</div><p class="key"><span>Choose a city to trace its route.</span></p>
<div class="tbl" tabindex="0"><table><thead><tr><th scope=col>From</th><th scope=col>How often</th><th scope=col>Flight time to Paro</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine">Flights change with the season. We confirm yours when we plan your trip.</p></div></section>

<section class="sec air" id="domestic" style="padding-top:0"><div class="wrap"><div class="bar"><h2>Domestic flights</h2></div><p class="lead2">Drukair flies from Paro to three airports inside Bhutan.</p>
<div class="airmap" tabindex="0" role="region" aria-label="Domestic route map, scrolls sideways on small screens">{dmap()}</div><p class="key"><span class="kr">Road border with India</span></p>
{table(("To","How often","Flight time from Paro"),[(n,o,t) for n,_,o,t in DOM])}</div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><h2 style="margin-bottom:40px">Baggage and timetables</h2>
{table(("Economy class","Drukair","Bhutan Airlines"),[
 ("Checked bags","30 kg, or 20 kg on domestic flights","30 kg"),
 ("Cabin bag","5 kg","7 kg"),
 ("Timetable",out("https://drukair.com.bt/plan/plan-your-trip/flight-schedule/","See Drukair flights"),out("https://www.bhutanairlines.bt/flight-information/flight-schedule/","See Bhutan Airlines flights"))])}
<p class="fine">Book your connecting flight only after your flights to and from Bhutan are booked.</p></div></section>''',pic="paro-airport",photos=False)
