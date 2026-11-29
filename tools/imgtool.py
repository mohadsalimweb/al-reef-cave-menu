import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
from PIL import Image

cmd = sys.argv[1]

if cmd == "crop":
    src, out, box = sys.argv[2], sys.argv[3], sys.argv[4]
    l, t, r, b = (int(x) for x in box.split(","))
    im = Image.open(src).crop((l, t, r, b))
    im.save(out)
    print(out, im.size)

elif cmd == "size":
    for p in sys.argv[2:]:
        print(Image.open(p).size, p)

elif cmd == "sqthumb":
    # center-crop to square, resize, save as jpeg
    src, out, side = sys.argv[2], sys.argv[3], int(sys.argv[4])
    im = Image.open(src).convert("RGB")
    w, h = im.size
    s = min(w, h)
    # bias crop slightly above center: subjects sit mid-frame
    top = max(0, int((h - s) * 0.42))
    im = im.crop(((w - s) // 2, top, (w - s) // 2 + s, top + s))
    im = im.resize((side, side), Image.LANCZOS)
    im.save(out, "JPEG", quality=88, optimize=True)
    print(out, im.size)
