"""Draws the land shapes for the Flights page into maps.json. Only needed again if the map area changes.
Usage: python _source/maps.py FOLDER   (holds Natural Earth's countries.json and bt.json; public domain, naturalearthdata.com)"""
import json, math, os, sys
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
merc = lambda la: math.degrees(math.log(math.tan(math.pi/4 + math.radians(la)/2)))
def view(lon0, lat1, k, ox=0, oy=0): return lambda lo, la: (ox + (lo-lon0)*k, oy + (merc(lat1)-merc(la))*k)
asia = view(52.6, 37, 21.1); bhutan = view(88.75, 28.4, 292, 125, 25)
def rings(f): g = f['geometry']; return [r for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']) for r in p[:1]]
def clip(pts, x0, y0, x1, y1):
    for i, lim, sign in ((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)):
        out = []
        for a, b in zip(pts, pts[1:]+pts[:1]):
            ia, ib = (a[i]-lim)*sign >= 0, (b[i]-lim)*sign >= 0
            if ia: out.append(a)
            if ia != ib: t = (lim-a[i])/(b[i]-a[i]); out.append(tuple(a[j]+(b[j]-a[j])*t for j in (0,1)))
        pts = out
        if not pts: break
    return pts
def path(f, to, w, h, tiny=0):
    d = ""
    for r in rings(f):
        p = clip([to(lo, max(-60, min(80, la))) for lo, la in r], -20, -20, w+20, h+20); q = []
        for x, y in p:
            c = (round(x, 1), round(y, 1))
            if not q or abs(c[0]-q[-1][0]) + abs(c[1]-q[-1][1]) >= .8: q.append(c)
        if len(q) < 4 or (max(x for x,_ in q)-min(x for x,_ in q)) < tiny: continue
        d += "M" + " ".join(f"{x:g} {y:g}" for x, y in q) + "z"
    return d
C = json.load(open(D+'/countries.json', encoding='utf-8'))['features']; BT = json.load(open(D+'/bt.json', encoding='utf-8'))
land = {f['properties']['ADM0_A3']: path(f, asia, 1200, 820, 3) for f in C}
P = {"Paro":(89.425,27.403),"Bangkok":(100.75,13.69),"Delhi":(77.1,28.56),"Kathmandu":(85.36,27.70),"Kolkata":(88.45,22.65),"Dhaka":(90.40,23.84),"Guwahati":(91.59,26.11),"Bagdogra":(88.33,26.68),"Bodh Gaya":(84.95,24.74),"Singapore":(103.99,1.36),"Dubai":(55.36,25.25)}
Q = {"Paro":(89.425,27.403),"Bumthang":(90.747,27.562),"Yonphula":(91.514,27.256),"Gelephu":(90.464,26.885),"rPhuentsholing":(89.39,26.86),"rGelephu":(90.49,26.87),"rSamdrup Jongkhar":(91.50,26.80)}
json.dump({"bt": land.pop("BTN"), "land": "".join(land.values()), "districts": [path(f, bhutan, 1200, 620) for f in BT],
 "air": {n: [round(v) for v in asia(*c)] for n, c in P.items()}, "dom": {n: [round(v) for v in bhutan(*c)] for n, c in Q.items()}}, open(HERE+'/maps.json','w'))
