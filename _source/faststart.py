"""Moves the index of an .mp4 to the front so it starts playing before it has fully downloaded. python _source/faststart.py file.mp4 ..."""
import struct, sys
def atoms(b, i, end):
    while i + 8 <= end:
        n, k = struct.unpack('>I4s', b[i:i+8]); hd = 8
        if n == 1: n = struct.unpack('>Q', b[i+8:i+16])[0]; hd = 16
        elif n == 0: n = end - i
        yield k, i, n, hd; i += n
def shift(m, i, end, by):
    for k, s, n, hd in atoms(m, i, end):
        if k in (b'trak', b'mdia', b'minf', b'stbl'): shift(m, s + hd, s + n, by)
        elif k in (b'stco', b'co64'):
            f, w = ('>I', 4) if k == b'stco' else ('>Q', 8)
            for j in range(struct.unpack('>I', m[s+12:s+16])[0]):
                p = s + 16 + j * w; m[p:p+w] = struct.pack(f, struct.unpack(f, m[p:p+w])[0] + by)
for fn in sys.argv[1:]:
    b = open(fn, 'rb').read(); top = list(atoms(b, 0, len(b))); d = {k: (s, n, hd) for k, s, n, hd in top}
    if d[b'moov'][0] < d[b'mdat'][0]: print(fn, 'already fine'); continue
    s, n, hd = d[b'moov']; m = bytearray(b[s:s+n]); shift(m, hd, n, n)
    cut = d[b'mdat'][0]; assert all(x[1] < s for x in top if x[0] == b'mdat')
    open(fn, 'wb').write(b[:cut] + m + b[cut:s] + b[s+n:]); print(fn, 'ok')
