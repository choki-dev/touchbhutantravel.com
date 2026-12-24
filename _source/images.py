"""Makes web-size photos from the original folders. Usage: python _source/images.py "D:/WEBSITE TOUCH BHUTAN TRAVEL"
Location (GPS) and camera data are not copied to the web versions."""
import os, sys
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
SRC = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, 'assets', 'img')
# web name : (folder prefix, position in the sorted folder)
P = {
 'tigers-nest':('C',268),'punakha-jacaranda':('C',191),'monks-prayer':('C',205),'buckwheat':('C',258),'dochula-snow':('L',247),
 'ridge-view':('A',66),'golden-lake':('L',255),'alpine-lake':('L',195),'jomolhari-lake':('L',240),'pack-horses':('L',216),
 'caravan':('L',218),'village-road':('L',188),'couple-overlook':('C',245),'hiker-rock':('A',96),'cyclist-flags':('A',104),
 'cyclists-pass':('A',71),'mtb-trail':('L',210),'motorbike-road':('L',202),'motorbike-bend':('L',201),'sunbird':('FF',10),
 'pheasant':('FF',11),'vulture':('FF',12),'mahseer':('FF',17),'river-peak':('L',183),'paro-dzong':('C',207),'thimphu-tshechu':('L',205),
 'thimphu-crowd':('L',249),'phobjikha':('L',232),'phobjikha-green':('L',235),'bumthang':('L',167),'twin-lakes':('L',214),'yak-lakes':('L',213),
 'black-hat':('F',37),'dancers-wide':('F',38),'dancers-line':('F',36),'mask-dance':('C',315),'highland-drums':('F',43),'yak-pompom':('F',54),
 'yak-herder':('F',46),'laya-women':('F',53),'window-clouds':('C',284),'food-spread':('C',209),'food-table':('L',248),'tent-sunrise':('L',199),
 'tent-night':('L',256),'monk-dochula':('C',6),'dochula-walk':('C',7),'chortens':('C',307),'prayer-flags-view':('C',257),'sunrise-chorten':('C',190),
 'snow-valley':('L',217),'rhododendron':('FF',16),'cranes':('FF',15),'clouds-sunset':('C',248),'punakha-valley':('L',261),'rice-terraces':('C',171),
 'covered-bridge':('C',312),'chorten-peaks':('C',272),'camp-snow':('L',260),'gangtey-flags':('L',162),'bikes-wall':('L',207),'cyclist-yaks':('A',63),
 'buddha-gold':('C',198),'paro-mountains':('C',183),'jomolhari-flags':('L',184),'highland-festival':('F',48),'harvest':('C',306),'motorbikes-chorten':('A',112),
}
dirs = {}
for d in os.listdir(SRC):
    p = os.path.join(SRC, d)
    if os.path.isdir(p):
        k = 'FF' if d.startswith('Flora') else d[0]
        dirs[k] = [os.path.join(b, f) for b, _, ff in os.walk(p) for f in sorted(ff)]
for name, (k, i) in P.items():
    im = Image.open(dirs[k][i]); im.draft('RGB', (2400, 2400)); im = ImageOps.exif_transpose(im).convert('RGB')
    for w, suf, q in ((1920, '', 74), (800, '-sm', 72)):
        c = im.copy(); c.thumbnail((w, int(w * 1.4)), Image.LANCZOS); c.save(os.path.join(OUT, name + suf + '.webp'), quality=q, method=5)
bg = Image.open(os.path.join(ROOT, 'background.PNG')).convert('RGB'); bg.save(os.path.join(OUT, 'paper.webp'), quality=82, method=6)
tall = os.path.join(SRC, 'FA2BB67D-0C17-4DFA-8CDF-2D95A50A4EFD.PNG')
if os.path.exists(tall): Image.open(tall).convert('RGB').save(os.path.join(OUT, 'paper-tall.webp'), quality=80, method=6)
logo = Image.open(os.path.join(ROOT, 'logo.png')).convert('RGBA'); a = logo.getchannel('A')
a = a.point(lambda v: 0 if v < 70 else min(255, int((v - 70) * 255 / 150)))   # drop the faint haze round the letters
white = Image.new('RGBA', logo.size, (255, 255, 255, 0)); white.putalpha(a)
def crop(box, out, w):
    c = white.crop(box); c = c.crop(c.getchannel('A').getbbox()); c.thumbnail((w, w), Image.LANCZOS); c.save(os.path.join(OUT, out)); print(out, c.size)
crop((160, 100, 1080, 720), 'logo-white.png', 640); crop((220, 100, 1010, 535), 'mark-white.png', 780); crop((160, 545, 1080, 635), 'wordmark-white.png', 640); crop((220, 640, 1010, 705), 'tagline-white.png', 520)
for n in ('logo', 'mark', 'wordmark', 'tagline'):   # black version, for use on paper
    im = Image.open(os.path.join(OUT, n + '-white.png')); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); o.putalpha(im.getchannel('A')); o.save(os.path.join(OUT, n + '-ink.png'))
m = Image.open(os.path.join(OUT, 'mark-ink.png')); m.putalpha(m.getchannel('A').point(lambda v: int(v * .09))); m.save(os.path.join(OUT, 'mark-faint.png'))
fav = bg.convert('RGBA').resize((320, 180)).crop((0, 0, 180, 180)); m = Image.open(os.path.join(OUT, 'mark-ink.png')); m.thumbnail((156, 156)); fav.alpha_composite(m, ((180 - m.width)//2, (180 - m.height)//2)); fav.save(os.path.join(OUT, 'favicon.png'))
print(sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))//1024, 'KB total')
