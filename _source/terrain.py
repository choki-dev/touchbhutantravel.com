"""Makes the route map pictures (assets/img/terrain) and the road and trail lines (lines.json). Only needed again if a route or place changes.
Needs: pip install numpy pillow. Usage, in this order, FOLDER being any empty folder for the downloads (about 150 MB):
  python _source/terrain.py fetch FOLDER     elevation (AWS Terrain Tiles) and OpenStreetMap data; run again if the server is busy
  python _source/terrain.py lines FOLDER     about two minutes
  python _source/terrain.py draw FOLDER [tour ...]     all tours, or the ones named
Then run build.py."""
import heapq, json, math, os, re, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import routemap as R
from routes import PLACES, BENDS, ROADS_, ROUTE
Z, N = 11, 2**11; TILE = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium"
TX = lambda x: (88.75+(x-125)/292+180)/360*N                       # map units to tile numbers
TY = lambda y: (180-(R.merc(28.4)-(y-25)/292))/360*N
HW = "trunk|primary|secondary|tertiary|unclassified|residential|track|path|footway|trunk_link|primary_link"
ASK = {"ways": f'way[highway~"^({HW})$"](26.65,88.85,28.2,91.8);', "rivers": 'way[waterway=river](26.3,88.2,28.6,92.6);'}

def tiles():
    V = [R.view(s) for s in ROUTE]; x0, y0, x1, y1 = min(v[0] for v in V), min(v[1] for v in V), max(v[0]+v[2] for v in V), max(v[1]+v[3] for v in V)
    return range(int(TX(x0)), int(TX(x1))+1), range(int(TY(y0)), int(TY(y1))+1)
def fetch(D):
    os.makedirs(D+"/tiles", exist_ok=True); xs, ys = tiles()
    def get(t):
        f = f"{D}/tiles/{t[0]}_{t[1]}.png"
        if not os.path.exists(f):
            b = urllib.request.urlopen(f"{TILE}/{Z}/{t[0]}/{t[1]}.png", timeout=30).read(); open(f, "wb").write(b)
    with ThreadPoolExecutor(8) as p: list(p.map(get, [(x, y) for x in xs for y in ys]))
    print(len(xs)*len(ys), "tiles")
    for name, q in ASK.items():
        if os.path.exists(f"{D}/{name}.json"): continue
        for wait in (20, 40, 80, 0):
            try:
                b = subprocess.run(["curl", "-sSf", "-m", "150", "-A", "map-build-script", "--data-urlencode", f"data=[out:json][timeout:120];({q});out geom qt;", "https://overpass-api.de/api/interpreter"], capture_output=True, check=True).stdout; json.loads(b); open(f"{D}/{name}.json", "wb").write(b); print(name, len(b)); break
            except Exception as e:
                if not wait: raise SystemExit(f"{name}: {e}. Usually the map server is busy; run fetch again later.")
                time.sleep(wait)

km = lambda a, b: math.hypot((a[0]-b[0])*98.6, (a[1]-b[1])*110.8)
ROADCOST = {"trunk":1,"primary":1,"secondary":1.15,"tertiary":1.4,"unclassified":1.8,"residential":2,"trunk_link":1.1,"primary_link":1.1}
def trace(kind, D):                                  # follows the mapped roads (or trails) between two places
    legs = ROADS_ if kind == "road" else sorted({e for s in ROUTE for e in R.route(s)[3]}); G = {}
    for e in json.load(open(D+"/ways.json", encoding="utf-8"))["elements"]:
        c = e["tags"]["highway"]; m = ROADCOST.get(c) if kind == "road" else {"path":1,"footway":1,"track":1.15}.get(c, 1.5)
        if not m: continue
        g = [(round(p["lon"], 6), round(p["lat"], 6)) for p in e["geometry"]]
        for a, b in zip(g, g[1:]): d = km(a, b)*m; G.setdefault(a, []).append((b, d)); G.setdefault(b, []).append((a, d))
    part, size = {}, {}
    for n in G:
        if n in part: continue
        todo, part[n], k = [n], n, 0
        while todo:
            k += 1
            for y, _ in G[todo.pop()]:
                if y not in part: part[y] = n; todo.append(y)
        size[n] = k
    big = max(size, key=size.get); P = {**{k: v[:2] for k, v in PLACES.items()}, **BENDS}; near = {}; out = {}
    def close(n):                                    # nearest point of each connected network within 1.5 km
        if n not in near:
            near[n] = {}
            for d, p in sorted((km(p, P[n]), p) for p in G if abs(p[0]-P[n][0]) < .02 and abs(p[1]-P[n][1]) < .02 and (kind == "foot" or part[p] == big)):
                if d < (1.5 if kind == "foot" else 2.5): near[n].setdefault(part[p], (d, p))
        return near[n]
    for a, b in legs:
        A, B = close(a), close(b); C = sorted((A[c][0]+B[c][0], A[c][1], B[c][1]) for c in A if c in B); r = None
        if C:
            _, s, t = C[0]; q, best, prev, done = [(0, s)], {s: 0}, {}, set()
            while q:
                d, n = heapq.heappop(q)
                if n in done: continue
                done.add(n)
                if n == t: break
                for m, w in G[n]:
                    if d+w < best.get(m, 1e9): best[m] = d+w; prev[m] = n; heapq.heappush(q, (d+w, m))
            if t in done:
                r = [t]
                while r[-1] != s: r.append(prev[r[-1]])
                r.reverse(); r = ([P[a]] if a in PLACES else []) + r + ([P[b]] if b in PLACES else [])
                far, long = km(P[a], P[b]), sum(km(p, q) for p, q in zip(r, r[1:]))
                if kind == "foot" and long > 3.2*far: r = None
        if r: out[f"{kind}|{a}|{b}"] = [[round(x, 1), round(y, 1)] for x, y in thin([R.xy(*p) for p in r], .25)]
        else: print(f"no {kind} mapped: {a} to {b} (drawn as a curve)")
    return out
def thin(p, tol):                                    # Douglas-Peucker: drops points that do not change the line
    keep, todo = {0, len(p)-1}, [(0, len(p)-1)]
    while todo:
        i, j = todo.pop()
        if j-i < 2: continue
        (x, y), (u, v) = p[i], p[j]; L = math.hypot(u-x, v-y)
        far = lambda q: abs((u-x)*(y-q[1])-(x-q[0])*(v-y))/L if L else math.hypot(q[0]-x, q[1]-y)
        d, m = max((far(p[n]), n) for n in range(i+1, j))
        if d > tol: keep.add(m); todo += [(i, m), (m, j)]
    return [p[i] for i in sorted(keep)]

def draw(D, only):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    out = R.ROOT+"/assets/img/terrain"; os.makedirs(out, exist_ok=True); U = 256*N/360/292     # picture points in one map unit
    shapes = [[tuple(map(float, q)) for q in re.findall(r"([-\d.]+) ([-\d.]+)", ring)] for d in json.load(open(R.HERE+"/maps.json"))["districts"] for ring in d.split("z") if ring]
    rivers = [[R.xy(p["lon"], p["lat"]) for p in e["geometry"]] for e in json.load(open(D+"/rivers.json", encoding="utf-8"))["elements"]]
    stops = [0, 250, 900, 1700, 2500, 3300, 4000, 4600, 5100, 5600, 8000]
    cols = np.array([(176,188,142),(160,178,130),(166,182,136),(188,194,150),(212,202,162),(214,196,158),(204,184,152),(206,194,176),(236,233,227),(252,252,251),(255,255,255)], float)
    def one(s):
        vx, vy, w, hh = R.view(s); m = 32; X0, Y0 = TX(vx)*256-m, TY(vy)*256-m; W, H = round(w*U)+2*m, round(hh*U)+2*m; ix, iy = int(X0), int(Y0)
        im = Image.new("RGB", (W, H))
        for tx in range(ix//256, (ix+W)//256+1):
            for ty in range(iy//256, (iy+H)//256+1): im.paste(Image.open(f"{D}/tiles/{tx}_{ty}.png").convert("RGB"), (tx*256-ix, ty*256-iy))
        a = np.asarray(im, float); z = a[..., 0]*256+a[..., 1]+a[..., 2]/256-32768
        size = min(2000, W-2*m); f = (W-2*m)/size                                              # shade at the size it is shown
        big = Image.fromarray(z.astype("float32")).resize((size+16, round((H-2*m)/f)+16), Image.BOX if f > 1.5 else Image.BICUBIC, box=(m-8*f, m-8*f, W-m+8*f, H-m+8*f))

        z = lift = np.asarray(big, float)
        for _ in range(3):                                                                     # calms the small ridges
            q = np.pad(z, 1, mode="edge"); q = (q[:-2]+2*q[1:-1]+q[2:])/4; z = (q[:, :-2]+2*q[:, 1:-1]+q[:, 2:])/4
        z = z*.75+lift*.25; cell = 156543*math.cos(math.radians(27.5))/N*f
        gy, gx = np.gradient(z, cell); ex = .9+min(1.3, cell/90); gx, gy = gx*ex, gy*ex; nn = np.sqrt(gx*gx+gy*gy+1); shade = 0
        for az, share in ((315, .6), (270, .15), (0, .15), (45, .1)):
            r, el = math.radians(az), math.radians(42); lx, ly, lz = math.sin(r)*math.cos(el), -math.cos(r)*math.cos(el), math.sin(el)
            shade = shade+share*np.clip((-gx*lx-gy*ly+lz)/nn, 0, 1)
        c = np.stack([np.interp(z, stops, cols[:, i]) for i in range(3)], -1); t = np.clip(shade/math.sin(math.radians(42)), .35, 1.4)[..., None]
        dark = np.array((74, 66, 72), float); c = np.where(t < 1, c*t+dark*(1-t)*.6+c*(1-t)*.4, c+(255-c)*(t-1)*.75)
        c = np.clip(c, 0, 255)[8:-8, 8:-8]; HH, WW = c.shape[:2]; g = WW/w; to = lambda p: ((p[0]-vx)*g, (p[1]-vy)*g)
        ov = Image.new("L", (WW, HH)); dr = ImageDraw.Draw(ov); mask = Image.new("L", (WW, HH)); dm = ImageDraw.Draw(mask)
        for r_ in rivers: dr.line([to(p) for p in r_], fill=150, width=max(2, round(w/430*g*1.1)), joint="curve")
        for sh in shapes: dm.polygon([to(p) for p in sh], fill=255, outline=255, width=4)
        inside = np.asarray(mask.filter(ImageFilter.GaussianBlur(3)), float)[..., None]/255
        rv = np.asarray(ov.filter(ImageFilter.GaussianBlur(.8)), float)[..., None]/255*inside; c = c*(1-rv)+np.array((92, 142, 172.))*rv; paper = np.array((241, 232, 217.)); c = c*inside+(c*.3+paper*.7)*(1-inside)
        pic = Image.fromarray(np.clip(c, 0, 255).astype("uint8")); pic.save(f"{out}/{s}-large.webp", quality=80, method=5)
        pic.resize((900, round(900*HH/WW)), Image.LANCZOS).save(f"{out}/{s}.webp", quality=78, method=5)
        return f"{s} {WW}x{HH} {os.path.getsize(f'{out}/{s}.webp')//1024} KB, large {os.path.getsize(f'{out}/{s}-large.webp')//1024} KB"
    with ThreadPoolExecutor(3) as p:
        for x in p.map(one, only or ROUTE): print(x)

if __name__ == "__main__":
    what, D = sys.argv[1:3]
    if what == "fetch": fetch(D)
    elif what == "lines":
        from multiprocessing import Pool
        with Pool(2) as p: L = p.starmap(trace, [("road", D), ("foot", D)])
        json.dump({**L[0], **L[1]}, open(R.HERE+"/lines.json", "w"), separators=(",", ":")); print(len(L[0]), "roads,", len(L[1]), "trails")
    elif what == "draw": draw(D, sys.argv[3:])
