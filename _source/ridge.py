"""Makes the faint mountains (assets/img/peaks.webp) and the footer skyline (_source/ridge.txt) from the caravan photo.
Run from the website folder: python _source/ridge.py"""
import os
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, '..', 'assets', 'img')
im = Image.open(os.path.join(IMG, 'caravan.webp')).convert('RGB'); W, H = im.size; px = im.load()
sky = lambda p: p[2] - p[0] > 62                                   # deep blue sky; snow and rock are close to grey
top = []
for x in range(W):
    y = 100
    while y < 760 and not all(not sky(px[x, min(y + k, H - 1)]) for k in (0, 3, 6, 10, 14, 40)): y += 1
    top.append(y)
top = [sorted(top[max(0, x - 4):x + 5])[len(top[max(0, x - 4):x + 5]) // 2] for x in range(W)]
g = im.convert('L').filter(ImageFilter.UnsharpMask(3, 120, 2)).load()
base = lambda x: 500 + x * .11                                     # fades out above the animals and stones
a = Image.new('L', (W, H), 0); ap = a.load()
for x in range(W):
    b = max(base(x), top[x] + 60)
    for y in range(top[x], int(b)):
        ap[x, y] = int(255 * (.10 + .55 * (1 - g[x, y] / 255)) * min(1, (b - y) / 130))
out = Image.new('RGBA', (W, H), (58, 42, 28, 0)); out.putalpha(a)
y0 = min(top) - 6; out.crop((0, y0, W, 720)).save(os.path.join(IMG, 'peaks.webp'), quality=60, method=6)
pts = [(W - x, round((top[x] - y0) * .42, 1)) for x in range(W - 1, -1, -8)]   # mirrored and lowered for the footer
h = int(max(p[1] for p in pts)) + 14
open(os.path.join(HERE, 'ridge.txt'), 'w').write(f'{W} {h}\nM0 {h}V{pts[0][1]}L' + ' '.join(f'{x} {y}' for x, y in pts) + f' {W} {pts[-1][1]}V{h}z')
print(out.size, y0, h, os.path.getsize(os.path.join(IMG, 'peaks.webp')) // 1024, 'KB')
