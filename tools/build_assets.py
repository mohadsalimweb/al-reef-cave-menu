import os
import random
import sys
sys.path.insert(0, "/Users/malshuaili/Library/Python/3.14/lib/python/site-packages")
from PIL import Image

SRC = "/Users/malshuaili/Downloads/whatsapp-2026-11-29"
OUT = "/Users/malshuaili/Downloads/kahf-al-reef-menu/assets"
A = os.path.join(SRC, "batch-a")
B = os.path.join(SRC, "batch-b")


def key_mark(src, box, out, lo, hi, rgb=(58, 36, 22), scale=3):
    l, t, r, b = box
    g = Image.open(src).convert("L").crop((l, t, r, b))

    def ramp(v):
        if v <= lo:
            return 255
        if v >= hi:
            return 0
        return int(255 * (hi - v) / (hi - lo))

    alpha = g.point([ramp(v) for v in range(256)])
    mark = Image.new("RGBA", g.size, rgb + (255,))
    mark.putalpha(alpha)
    mark = mark.resize((g.size[0] * scale, g.size[1] * scale), Image.LANCZOS)
    mark.save(out)
    print("mark ->", out, mark.size)


def thumb(src, out, side=560, ybias=0.42):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    s = min(w, h)
    top = max(0, min(h - s, int((h - s) * ybias)))
    left = (w - s) // 2
    im = im.crop((left, top, left + s, top + s)).resize((side, side), Image.LANCZOS)
    im.save(out, "JPEG", quality=86, optimize=True)
    print("thumb ->", out, im.size)


def paper(out, side=220, amount=10):
    rnd = random.Random(7)
    im = Image.new("L", (side, side))
    im.putdata([rnd.randint(128 - amount, 128 + amount) for _ in range(side * side)])
    rgba = Image.new("RGBA", (side, side), (90, 62, 38, 255))
    rgba.putalpha(im.point(lambda v: abs(v - 128) * 3))
    rgba.save(out)
    print("paper ->", out)


key_mark(os.path.join(B, "WhatsApp Image 2026-11-28 at 08.38.40.jpeg"),
         (240, 78, 528, 176), os.path.join(OUT, "mark.png"), 120, 198)

photos = [
    ("WhatsApp Image 2026-11-28 at 08.29.34.jpeg", A, "drink-mountain-mist.jpg", 0.30),
    ("WhatsApp Image 2026-11-28 at 08.30.00.jpeg", A, "drink-valley-breeze.jpg", 0.30),
    ("WhatsApp Image 2026-11-28 at 08.30.48.jpeg", A, "drink-cave-signature.jpg", 0.34),
    ("WhatsApp Image 2026-11-28 at 08.37.30.jpeg", B, "drink-al-hamra-dawn.jpg", 0.26),
    ("WhatsApp Image 2026-11-28 at 08.37.12.jpeg", B, "drink-latte.jpg", 0.28),
    ("WhatsApp Image 2026-11-28 at 08.30.26.jpeg", A, "sweet-cheesecake.jpg", 0.44),
    ("WhatsApp Image 2026-11-28 at 08.32.05.jpeg", A, "sweet-tiramisu.jpg", 0.42),
    ("WhatsApp Image 2026-11-28 at 08.36.41.jpeg", B, "sweet-honey-cake.jpg", 0.46),
    ("WhatsApp Image 2026-11-28 at 08.36.56.jpeg", B, "sweet-date-rock.jpg", 0.46),
]
for fn, d, out, bias in photos:
    thumb(os.path.join(d, fn), os.path.join(OUT, out), 560, bias)

paper(os.path.join(OUT, "paper.png"))
