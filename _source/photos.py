"""Makes the web copies of the tour and gallery photos and updates photos.txt.
Run: python _source/photos.py "D:/WEBSITE TOUCH BHUTAN TRAVEL" [folder of iPhone and RAW photos already saved as JPG, named like IMG_1.HEIC.jpg]
Each photo is made once, however many tours use it. Location data in the originals is left out.
Descriptions already written in photos.txt are kept. New photos arrive with an empty description to fill in."""
import hashlib, io, os, re, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageCms, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), "assets", "img", "photos"); LIST = HERE + "/photos.txt"
FOLDERS = [("gallery","Gallary"),("7-day-cultural-tour","culture/7 days pic"),("10-day-cultural-tour","culture/10 Days pic"),("13-day-cultural-tour","culture/13 days"),
 ("bhutan-freedom-cycling","cycling/12 days cycling Pic"),("hidden-trails-of-himalayas","cycling/Hidden Trails Pics"),("great-bhutan-bicycle-journey","cycling/Timeless Bhutan pic"),
 ("short-hikes-in-bhutan","Hike/Short hikes pic"),("trans-bhutan-trail","Hike/Trans Bhutan Trail"),("motorcycle-grand-tour","Motorbike/Moto Pic"),("bird-watching-tour","Special intrest tour/Bird Pic"),("fly-fishing-tour","Special intrest tour/Flyfishing pic"),
 ("dagala-thousand-lakes-trek","TREKKING/Dagala Trek"),("druk-path-trek","TREKKING/Drukpath Picture"),("jomolhari-trek","TREKKING/Jhomolhari trek pic"),("snow-leopard-trek","TREKKING/Laya gasa trek pic"),("nub-tshonapata-trek","TREKKING/Nubtshonpata pics"),("snowman-trek","TREKKING/snowman trek")]
def real(top, p):                                    # some folder names end in an invisible character
    for part in p.split("/"): top += "/" + next(d for d in os.listdir(top) if re.sub(r"[^\x21-\x7e]", "", d) == part.replace(" ", "") and os.path.isdir(f"{top}/{d}"))
    return top
def opened(p):
    im = ImageOps.exif_transpose(Image.open(p)); icc = im.info.get("icc_profile")
    im = im.convert("RGB") if im.mode != "RGB" else im
    if icc:
        try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"))
        except ImageCms.PyCMSError: pass
    return im
def look(p):                                         # a small fingerprint, the same for two saved copies of one photo
    im = Image.open(p); im.draft("L", (300, 300)); im = ImageOps.exif_transpose(im).convert("L").resize((17, 16), Image.LANCZOS); d = list(im.tobytes())
    return sum((d[r*17+c] > d[r*17+c+1]) << (r*16+c) for r in range(16) for c in range(16))
def make(job):
    p, n = job; out = f"{OUT}/{n}.webp"
    if not os.path.exists(out): im = opened(p); im.thumbnail((1200, 1200), Image.LANCZOS); im.save(out, "WEBP", quality=66, method=4)
def main(top, heic=None):
    old = {}
    if os.path.exists(LIST):
        for l in open(LIST, encoding="utf-8"):
            if l.count("|") == 4 and l[0] != "#": n, k, a, t, o = l.rstrip("\n").split("|"); old[o] = (n, k, a)
    files = []
    for s, f in FOLDERS:
        d = real(top, f)
        for x in sorted(os.listdir(d)):
            if x.startswith((".", "~")) or not re.search(r"\.(jpe?g|png|webp|hei[cf]|arw)$", x, re.I): continue
            p = f"{d}/{x}"
            if re.search(r"\.(hei[cf]|arw)$", x, re.I):
                p = f"{heic}/{x}.jpg" if heic else p
                if not os.path.exists(p) or not heic: print("skipped, save it as JPG first:", f, x); continue
            files.append((s, f"{f}/{x}", p))
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor() as ex:
        marks = list(ex.map(look, [p for *_, p in files], chunksize=8)); photos = []
        for (s, o, p), m in zip(files, marks):
            same = next((q for q in photos if bin(q["m"] ^ m).count("1") <= 6), None)
            if same:
                if s not in same["t"]: same["t"].append(s)
            else: photos.append(dict(m=m, t=[s], o=o, p=p))
        used = {v[0] for v in old.values()}; count = {}
        for q in photos:
            if q["o"] in old: q["n"], q["k"], q["a"] = old[q["o"]]; continue
            s = q["t"][0]
            while True:
                count[s] = count.get(s, 0) + 1; n = f"{s}-{count[s]:03}"
                if n not in used: break
            q.update(n=n, k="", a="")
        list(ex.map(make, [(q["p"], q["n"]) for q in photos], chunksize=2))
    with open(LIST, "w", encoding="utf-8", newline="\n") as f:
        f.write("# photo | kind, for the gallery page buttons | description | pages that show it | original file\n")
        for q in photos: f.write("|".join((q["n"], q["k"], q["a"], " ".join(q["t"]), q["o"])) + "\n")
    print(len(files), "files,", len(photos), "different photos")
if __name__ == "__main__": main(*sys.argv[1:3])
