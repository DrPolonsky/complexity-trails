# Read-only reader for loose objects of a SHA-256 object store. No git command is run.
import sys, zlib, os
GD = sys.argv[1]; start = sys.argv[2]; want = sys.argv[3].split('/'); out = sys.argv[4]
HL = 32  # sha256 raw length
def load(h):
    p = os.path.join(GD, 'objects', h[:2], h[2:])
    if not os.path.exists(p):
        raise SystemExit('not loose: ' + h)
    raw = zlib.decompress(open(p, 'rb').read())
    hdr, body = raw.split(b'\0', 1)
    return hdr.decode(), body
def tree_entries(body):
    i = 0; res = {}
    while i < len(body):
        sp = body.index(b' ', i); nul = body.index(b'\0', sp)
        mode = body[i:sp].decode(); name = body[sp+1:nul].decode()
        h = body[nul+1:nul+1+HL].hex(); res[name] = (mode, h); i = nul+1+HL
    return res
hdr, body = load(start)
print(hdr)
print(body.decode().split('\n\n')[0])
tree = body.decode().split('\n')[0].split()[1]
cur = tree
for part in want:
    hdr, b = load(cur); ents = tree_entries(b); cur = ents[part][1]
hdr, b = load(cur)
if hdr.startswith('tree'):
    ents = tree_entries(b)
    os.makedirs(out, exist_ok=True)
    for name, (mode, h) in ents.items():
        hh, bb = load(h)
        if hh.startswith('blob'):
            open(os.path.join(out, name), 'wb').write(bb); print('wrote', name, h)
