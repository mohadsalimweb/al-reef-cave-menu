import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
lo, hi = 120, 198
g = Image.open(src).convert("L").crop((303, 85, 461, 178))
def ramp(v):
    if v <= lo: return 255
    if v >= hi: return 0
    return int(255 * (hi - v) / (hi - lo))
a = g.point([ramp(v) for v in range(256)])
m = Image.new("RGBA", g.size, (58, 36, 22, 255)); m.putalpha(a)
m = m.resize((g.size[0]*4, g.size[1]*4), Image.LANCZOS)
m.save(out); print(out, m.size)
