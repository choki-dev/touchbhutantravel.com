"""The route map beside each itinerary: terrain picture, real roads and trails, stops. Pictures and lines are made by terrain.py."""
import heapq, json, math, os
from html import escape
from tours import PICMAPS
from routes import SIDES, PLACES, BENDS, ROADS_, ROUTE
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
merc = lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
xy = lambda lo, la: (125+(lo-88.75)*292, 25+(merc(28.4)-merc(la))*292)
XY = lambda n: xy(*(PLACES.get(n) or BENDS.get(n))[:2])
try: LINES = json.load(open(HERE+'/lines.json', encoding='utf-8'))   # "road|a|b" and "foot|a|b": traced from OpenStreetMap
except FileNotFoundError: LINES = {}
# landmarks shown when they fall inside the map and near the route: longitude, latitude, side of the name, p = peak, l = pass
MARKS = {"Jomolhari":(89.270,27.827,"l","p"),"Dochu La":(89.750,27.490,"t","l"),"Chele La":(89.347,27.370,"b","l"),"Pele La":(90.207,27.532,"t","l"),"Gangkhar Puensum":(90.455,28.047,"t","p"),"Thrumshing La":(90.995,27.401,"t","l")}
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
def points(kind, a, b):                              # a gentle curve where no road or trail is mapped
    p = LINES.get(f"{kind}|{a}|{b}") or LINES.get(f"{kind}|{b}|{a}")
    if p: return p
    (x, y), (u, v) = XY(a), XY(b); s = .12 if (a < b) else -.12; m, n = (x+u)/2-(v-y)*s, (y+v)/2+(u-x)*s
    return [[x+(u-x)*t+4*t*(1-t)*(m-(x+u)/2), y+(v-y)*t+4*t*(1-t)*(n-(y+v)/2)] for t in (i/12 for i in range(13))]
AT = {"r":(10,4.5,"start"),"l":(-10,4.5,"end"),"t":(0,-11,"middle"),"b":(0,21,"middle"),"bl":(-7,18,"end"),"br":(7,18,"start"),"tl":(-2,-11,"end"),"":(0,0,"middle")}
def name_box(x, y, side, n, size, k):                # the space a name takes up
    dx, dy, an = AT[side]; W = len(n)*size*.53*k; x += dx*k-(W if an == "end" else W/2 if an == "middle" else 0); y += dy*k; return x, y-size*k, x+W, y+size*.3*k
def view(s):                                         # the part of the country a tour's map shows: x, y, width, height
    st, ends, road, foot, stops = route(s); P = [XY(n) for n in stops] + [q for k, L in (("road",road),("foot",foot)) for e in L for q in points(k, *e)]
    x0, x1, y0, y1 = min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P)
    w = max((x1-x0)*1.5, (y1-y0)*1.45, 250); hh = max(w*.8, (y1-y0)*1.35)
    k = w/430; side = lambda n: SIDES.get(s, {}).get(n, PLACES[n][2])
    B = [name_box(*XY(n), side(n), n, 14, k) for n in stops if side(n)]; l, r = min(b[0] for b in B)-8*k, max(b[2] for b in B)+8*k
    w = max(w, r-l); hh = max(hh, w*.8); vx = max(min((x0+x1)/2-w/2, l), r-w)        # wider or further along if a name would be cut off
    return round(vx), round((y0+y1)/2-hh/2), round(w), round(hh)
def rmap(s, title):
    st, ends, road, foot, stops = route(s); S_ = SIDES.get(s, {}); vx, vy, w, hh = view(s)
    k = w/430                                        # one screen pixel when the map is about 430 wide
    L = [(c, points(kind, *e)) for kind, c, E in (("road","rd",road),("foot","ft",foot)) for e in E]
    d = {c: "".join("M"+" ".join(f"{x:.1f} {y:.1f}" for x, y in p) for c_, p in L if c_ == c) for c in ("rd","ft")}
    lines = "".join(f'<path class="{c} under" d="{d[c]}"/>' for c in d if d[c]) + "".join(f'<path class="{c}" d="{d[c]}"/>' for c in d if d[c])
    box = lambda x, y, side, n, size: name_box(x, y, side, n, size, k)
    hit = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    side_of = lambda n: S_.get(n, PLACES[n][2])
    used = [box(*XY(n), side_of(n), n, 13) for n in stops if side_of(n)] + [(x-6*k, y-6*k, x+6*k, y+6*k) for x, y in map(XY, stops)]
    track = [(x+(u-x)*i/4, y+(v-y)*i/4) for _, p in L for (x, y), (u, v) in zip(p, p[1:]) for i in range(4)]
    over = lambda b: sum(b[0] < x < b[2] and b[1] < y < b[3] for x, y in track)      # how much of the route a name would cover
    o = ""
    for n, (lo, la, side, what) in MARKS.items():
        x, y = xy(lo, la); reach = 60*k if what == "p" else 6*k
        if not (vx+45*k < x < vx+w-45*k and vy+18*k < y < vy+hh-12*k) or min(math.dist((x, y), q) for _, p in L for q in p) > reach: continue
        room = [s_ for s_ in dict.fromkeys((side,"t","tl","r","br","b","bl","l")) if not any(hit(box(x, y, s_, n, 11), u) for u in used)]
        if not room: continue                        # no room on this map
        side = min(room, key=lambda s_: over(box(x, y, s_, n, 11)))
        if over(box(x, y, side, n, 11)) > 12: continue       # it would hide the road
        used.append(box(x, y, side, n, 11)); dx, dy, an = AT[side]; o += f'<g class="mk {what}"><path d="M{x-4.5*k:.1f} {y+3*k:.1f}L{x:.1f} {y-5*k:.1f}L{x+4.5*k:.1f} {y+3*k:.1f}z"/><text x="{x+dx*k:.1f}" y="{y+dy*k:.1f}" text-anchor="{an}">{n}</text></g>'
    for n in stops:
        (x, y), side = XY(n), S_.get(n, PLACES[n][2]); r = (5 if side else 3)*k; dx, dy, an = AT[side]
        o += f'<g class="pt" data-p="{n}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}"/>' + (f'<text x="{x+dx*k:.1f}" y="{y+dy*k:.1f}" text-anchor="{an}">{n}</text>' if side else f'<title>{n}</title>') + '</g>'
    key = ('<span class="kd">By road</span>' if road else '') + ('<span class="kf">On foot</span>' if foot else '')
    pic = f"assets/img/terrain/{s}"
    img = f'<image href="{pic}.webp" data-large="{pic}-large.webp" x="{vx}" y="{vy}" width="{w}" height="{hh}" preserveAspectRatio="none"/>' if os.path.exists(f"{ROOT}/{pic}.webp") else '<image href="assets/img/map-bhutan.svg" width="1200" height="670"/>'
    if s in PICMAPS:                                 # a map supplied as a picture takes the place of the drawn one
        from PIL import Image
        f, a = PICMAPS[s]; pw, ph = Image.open(f"{ROOT}/assets/img/maps/{f}-sm.webp").size
        return st, ends, stops, f'<figure class="rmap"><button type="button" class="zoom" aria-label="Open the route map in full view"><img src="assets/img/maps/{f}-sm.webp" data-large="assets/img/maps/{f}.webp" width="{pw}" height="{ph}" alt="{escape(a)}"><span>Click for full view</span></button></figure>'
    svg = f'<svg viewBox="{vx} {vy} {w} {hh}" style="--k:{k:.3f}px" role="img" aria-label="Route map of {escape(title)}: {escape(", ".join(n for n in stops if PLACES[n][2]))}">{img}{lines}{o}</svg>'
    return st, ends, stops, f'<figure class="rmap"><button type="button" class="zoom" aria-label="Open the route map in full view">{svg}<span>Click for full view</span></button><figcaption>{key}<small>Map data © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>.{' Trek camps are approximate.' if foot else ''}</small></figcaption></figure>'
